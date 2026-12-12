# ==================================================
# 버스 길안내 (F-28)
# ==================================================
# 출발 위치(GPS 좌표 또는 정류장 이름)와 도착 정류장을 받아 직행 또는 1회 환승 경로를 찾습니다.
#
# 아는 노선
#   - 전체 노선 정류장 파일이 있으면(data/interim/network, scripts/fetch_network_stops.py) 서울 버스 전체
#   - 없으면 이 서비스가 예측하는 노선만 (합성 데이터·테스트 포함)
#   혼잡도 예측은 이 서비스가 예측하는 노선(self.routes)에만 있습니다. 나머지 노선은 경로·배차간격·대략의 시간만 안내합니다.
#
# 처리 흐름
#   출발·도착 후보 정류장 (걸어갈 수 있는 거리 안의 정류장 / 이름이 맞는 정류장 전부)
#     ↓
#   직행: 같은 노선에서 출발 순번 < 도착 순번
#   환승: 출발 노선을 타고 가며 지나는 정류장(과 걸어서 옮길 수 있는 가까운 정류장)에서
#         도착지를 지나는 노선으로 갈아탈 수 있는지 확인 (정류장 → 지나는 노선 색인 사용)
#     ↓
#   경로마다 탈 구간의 예상 혼잡도(F-03) · 배차간격 · 대략의 소요 시간
#     ↓
#   가장 빠른 경로와 덜 붐비는 경로를 표시하고 하나를 추천
#
# 한계 (응답의 assumption에도 적음)
# - 버스만 안내합니다. 지하철은 다루지 않습니다. 환승은 한 번까지입니다.
# - 소요 시간은 "한 바퀴 운행시간 × 탄 정류장 수 비율"로 어림한 값입니다. 실시간 교통 정보가 아닙니다.
# - 혼잡도·배차간격은 기점 출발 시간대 기준 값이라, 탈 정류장에 닿는 시각에서 기점 → 그 정류장 소요 시간을 빼서
#   그 버스가 기점을 떠난 시간대의 값을 읽습니다. 환승 뒤 구간은 앞 구간의 걷기·대기·탑승 시간만큼 지난 시각으로 계산합니다.

import math
import threading
from collections import Counter, defaultdict

import numpy as np
import pandas as pd

from app.config import (
    BUS_CAPACITY,
    GUIDE_CANDIDATES,
    GUIDE_CLOCK_MINUTE,
    GUIDE_CROWD_MIN_GAP,
    GUIDE_CROWD_TRADEOFF_MIN,
    GUIDE_DEFAULT_KMH,
    GUIDE_DEFAULT_MIN_PER_STOP,
    GUIDE_DIRECTION_MIN_M,
    GUIDE_EARLY_HOUR,
    GUIDE_FIRST_BUS_WAIT_MAX_MIN,
    GUIDE_MAX_OPTIONS,
    GUIDE_NEAR_STOPS,
    GUIDE_PEAK_FACTOR,
    GUIDE_PEAK_HOURS,
    GUIDE_PLACE_M,
    GUIDE_PLACE_TRIES,
    GUIDE_SAME_PLACE_M,
    GUIDE_SCAN_FACTOR,
    GUIDE_SHORT_LEG_MIN,
    GUIDE_SPEED_RANGE_KMH,
    GUIDE_TRANSFER_M,
    GUIDE_WALK_M,
    GUIDE_WALK_M_PER_MIN,
    INTERIM_DIR,
)
from app.domains.bus.advisor import BusAdvisor, _num, congestion_level

NETWORK_DIR = INTERIM_DIR / "network"      # scripts/fetch_network_stops.py 결과

PARTICLES = ("까지", "으로", "에서", "로", "에", "을", "를", "은", "는")
# "서울역"이라고 하면 "서울역버스환승센터", "서울역앞"도 같은 곳으로 봄 ("서울역사박물관"은 아님)
NAME_SUFFIXES = ("", "앞", "입구", "역", "버스환승센터", "환승센터", "정류장", "광장", "사거리", "교차로")
GRID_LAT, GRID_LNG = 0.0015, 0.0019        # 약 165m 격자 (가까운 정류장을 빨리 찾기 위한 칸)


class GuideError(ValueError):
    """안내할 수 없는 요청 (없는 정류장 이름 등). API에서 422로 바꿈"""


class NotRunningError(GuideError):
    """그 시각에 이 정류장을 지나는 버스가 없음 (막차가 지났거나 첫차 전). 경로 후보에서만 빠지고 요청은 422가 아님"""


def distance_m(lat1: float, lng1: float, lat2: float, lng2: float) -> float:
    """두 좌표 사이 거리(m). 서울 안에서는 평면 근사로 충분"""
    dy = (lat2 - lat1) * 111_320
    dx = (lng2 - lng1) * 111_320 * math.cos(math.radians((lat1 + lat2) / 2))
    return math.hypot(dx, dy)


COMPASS = ("북", "북동", "동", "남동", "남", "남서", "서", "북서")


def direction_of(lat1: float, lng1: float, lat2: float, lng2: float) -> str | None:
    """첫 지점에서 둘째 지점을 보는 방향을 8방위로 ("북동쪽"). 너무 가까우면 None"""
    dy = (lat2 - lat1) * 111_320
    dx = (lng2 - lng1) * 111_320 * math.cos(math.radians((lat1 + lat2) / 2))
    if math.hypot(dx, dy) < GUIDE_DIRECTION_MIN_M:
        return None
    return COMPASS[int((math.degrees(math.atan2(dx, dy)) % 360 + 22.5) // 45) % 8] + "쪽"


def walk_minutes(meters: float) -> int:
    """걷는 시간(분). 직선거리 ÷ 걷는 속도를 올림"""
    return math.ceil(meters / GUIDE_WALK_M_PER_MIN)


def _nearest(points: list[dict], to: dict) -> dict:
    return min(points, key=lambda p: distance_m(p["lat"], p["lng"], to["lat"], to["lng"]))


def _key(name: str) -> str:
    """정류장 이름 비교용: 공백·점 제거 ("이태원역.보광동입구" = "이태원역 보광동입구")"""
    return "".join(ch for ch in name if ch not in " .·,()").lower()


def _parts(name: str) -> list[str]:
    """정류장 이름을 점으로 나눈 조각 ("종로3가역.탑골공원" → 종로3가역, 탑골공원)"""
    return [_key(p) for p in name.replace("·", ".").replace(",", ".").split(".") if _key(p)]


MINUTES_PER_DAY = 24 * 60


def _minute_of(clock: str | None) -> int | None:
    """'04:20' → 260 (그날 0시부터 분). 읽을 수 없으면 None"""
    try:
        h, m = str(clock).split(":")[:2]
        return int(h) * 60 + int(m)
    except (TypeError, ValueError):
        return None


def _clock_of(minute: float) -> str:
    """260 → '04:20'"""
    minute = int(round(minute)) % MINUTES_PER_DAY
    return f"{minute // 60:02d}:{minute % 60:02d}"


class BusGuide:
    def __init__(self, advisor: BusAdvisor, routes: list[str], network: tuple[pd.DataFrame, pd.DataFrame] | None = None):
        """routes: 혼잡도를 예측하는 노선. network: (정류장 표, 노선 표). 없으면 파일에서 읽고, 파일도 없으면 routes만"""
        self.advisor = advisor
        self.routes = routes
        self._network = network
        self._built = False
        self._build_lock = threading.Lock()     # 요청이 겹쳐도 색인은 한 번만, 다 만든 뒤에 보이게

    # ==================================================
    # 1. 정류장·노선 색인 (처음 쓸 때 한 번 만듦)
    # ==================================================

    def _load_network(self) -> tuple[pd.DataFrame, pd.DataFrame] | None:
        if self._network is not None:
            return self._network
        stops_file, routes_file = NETWORK_DIR / "stops.parquet", NETWORK_DIR / "routes.parquet"
        if self.advisor.ds.mode == "real" and stops_file.exists() and routes_file.exists():
            return pd.read_parquet(stops_file), pd.read_parquet(routes_file)
        return None

    def _build(self) -> None:
        if self._built:
            return
        with self._build_lock:
            if not self._built:
                self._build_index()

    def _build_index(self) -> None:
        stops: list[dict] = []
        self.route_meta: dict[str, dict] = {}
        network = self._load_network()
        if network is not None:
            table, meta = network
            num = lambda v: None if v is None or pd.isna(v) else float(v)
            for r in table.itertuples():
                stops.append({"route": str(r.route), "seq": int(r.seq), "station_id": str(r.station_id), "name": r.name,
                              "lat": float(r.lat), "lng": float(r.lng), "direction": getattr(r, "direction", None),
                              # 소요 시간 계산용 (없는 파일도 있음): 누적 도로 거리(m), 시간표 누적 분(첫차·막차)
                              "cum_m": num(getattr(r, "cum_m", None)), "t_first": num(getattr(r, "t_first", None)),
                              "t_last": num(getattr(r, "t_last", None))})
            self.route_meta = {str(m["route"]): m for m in meta.to_dict("records")}
        have = {s["route"] for s in stops}
        for route in self.routes:      # 예측하는 노선은 항상 포함 (전체 노선 파일에 없더라도)
            if route in have:
                continue
            for s in (self.advisor.ds.geo(route) or {"stops": []})["stops"]:
                if s.get("lat") is None or s.get("lng") is None:
                    continue
                stops.append({"route": route, "seq": int(s["seq"]), "station_id": str(s["station_id"]), "name": s["name"],
                              "lat": float(s["lat"]), "lng": float(s["lng"]), "direction": s.get("direction")})

        self.stops = stops
        self.by_route: dict[str, list[dict]] = defaultdict(list)
        self.by_station: dict[str, list[dict]] = defaultdict(list)
        self.stations: dict[str, dict] = {}
        self.grid: dict[tuple[int, int], list[str]] = defaultdict(list)
        self.names: dict[str, dict] = {}
        for s in stops:
            self.by_route[s["route"]].append(s)
            self.by_station[s["station_id"]].append(s)
            if s["station_id"] not in self.stations:
                self.stations[s["station_id"]] = s
                self.grid[self._cell(s["lat"], s["lng"])].append(s["station_id"])
            item = self.names.setdefault(s["name"], {"name": s["name"], "lat": s["lat"], "lng": s["lng"], "routes": [],
                                                    "key": _key(s["name"]), "parts": _parts(s["name"])})
            if s["route"] not in item["routes"]:
                item["routes"].append(s["route"])
        for line in self.by_route.values():
            line.sort(key=lambda s: s["seq"])
        self._lat = np.array([s["lat"] for s in stops])
        self._lng = np.array([s["lng"] for s in stops])
        self._near_stations: dict[str, list[tuple[str, float]]] = {}
        self.whole_network = network is not None
        self._built = True

    @staticmethod
    def _cell(lat: float, lng: float) -> tuple[int, int]:
        return int(lat / GRID_LAT), int(lng / GRID_LNG)

    def near_stations(self, station_id: str) -> list[tuple[str, float]]:
        """걸어서 갈아탈 수 있는 정류장: 자기 자신(0m) + GUIDE_TRANSFER_M 이내의 다른 정류장"""
        if station_id not in self._near_stations:
            me = self.stations[station_id]
            cy, cx = self._cell(me["lat"], me["lng"])
            out = [(station_id, 0.0)]
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    for other in self.grid.get((cy + dy, cx + dx), ()):
                        if other == station_id:
                            continue
                        o = self.stations[other]
                        d = distance_m(me["lat"], me["lng"], o["lat"], o["lng"])
                        if d <= GUIDE_TRANSFER_M:
                            out.append((other, d))
            self._near_stations[station_id] = out
        return self._near_stations[station_id]

    def last_seq(self, route: str) -> int:
        return self.by_route[route][-1]["seq"]

    # ==================================================
    # 탑승 시간: 정류장별 공식 시간표(첫차·막차)와 도로 거리로 계산
    # ==================================================

    def _timetable_speed(self, route: str, table: str) -> float | None:
        """노선 전체의 시간표 평균 속도(km/h, 정차 포함). 시간표가 이상하면 None"""
        cache = self.__dict__.setdefault("_speed_cache", {})
        if (route, table) not in cache:
            timed = [s for s in self.by_route[route] if s.get(table) is not None and s.get("cum_m") is not None]
            speed = None
            if len(timed) >= 2:
                minutes, km = timed[-1][table] - timed[0][table], (timed[-1]["cum_m"] - timed[0]["cum_m"]) / 1000
                if minutes > 0 and GUIDE_SPEED_RANGE_KMH[0] <= km / (minutes / 60) <= GUIDE_SPEED_RANGE_KMH[1]:
                    speed = km / (minutes / 60)
            cache[(route, table)] = speed
        return cache[(route, table)]

    def ride_minutes(self, board: dict, alight: dict, hour: int) -> tuple[float | None, float | None]:
        """(탑승 시간 분, 거리 km). 시간표·거리가 없으면 (None, None) → 부르는 쪽이 예전 방식으로 어림

        새벽은 첫차 시간표, 그 밖은 막차 시간표를 기준으로 하고 출퇴근 시간에는 GUIDE_PEAK_FACTOR를 곱함.
        시간표가 분 단위라 짧은 구간이나, 시간표 속도가 말이 안 되는 구간은 거리 ÷ 노선 평균 속도로 계산.
        """
        if board.get("cum_m") is None or alight.get("cum_m") is None:
            return None, None
        km = (alight["cum_m"] - board["cum_m"]) / 1000
        if km <= 0:
            return None, None
        # 쓰려는 시간표가 비었거나 이상하면 다른 쪽 시간표를 씀 (두 시간표의 소요 시간은 노선 중앙값 기준으로 같음)
        tables = ("t_first", "t_last") if hour <= GUIDE_EARLY_HOUR else ("t_last", "t_first")
        minutes = None
        for table in tables:
            if board.get(table) is None or alight.get(table) is None:
                continue
            timed = alight[table] - board[table]
            if timed >= GUIDE_SHORT_LEG_MIN and GUIDE_SPEED_RANGE_KMH[0] <= km / (timed / 60) <= GUIDE_SPEED_RANGE_KMH[1]:
                minutes = timed
                break
        if minutes is None:
            route = board["route"]
            speed = self._timetable_speed(route, tables[0]) or self._timetable_speed(route, tables[1]) or GUIDE_DEFAULT_KMH
            minutes = km / speed * 60
        if hour in GUIDE_PEAK_HOURS:
            minutes *= GUIDE_PEAK_FACTOR
        return minutes, km

    # ==================================================
    # 2. 정류장 찾기
    # ==================================================

    def search(self, query: str, limit: int = 10) -> list[dict]:
        """이름에 검색어가 들어간 정류장 (같은 이름은 한 줄로, 지나는 노선 목록 포함)"""
        self._build()
        q = _key(query)
        if not q:
            return []
        found = [n for n in self.names.values() if q in n["key"]]
        # 검색어와 똑같은 이름 → 검색어로 시작하는 이름 → 짧은 이름 순
        found.sort(key=lambda x: (x["key"] != q, not x["key"].startswith(q), len(x["name"])))
        return [{"name": n["name"], "lat": n["lat"], "lng": n["lng"], "routes": n["routes"]} for n in found[:limit]]

    def by_name(self, name: str) -> list[dict]:
        """이름으로 정류장 찾기.

        "서울역" → 이름(또는 점으로 나눈 조각)이 서울역·서울역앞·서울역버스환승센터인 정류장 전부.
        그런 정류장이 없으면 이름에 검색어가 들어간 정류장 중 가장 잘 맞는 이름 하나.
        """
        self._build()
        # "종로3가역으로"처럼 조사가 붙은 말도 받음: 그대로 찾아보고, 없으면 조사를 떼고 다시 찾음
        tries = [name] + [name[: -len(p)] for p in PARTICLES if name.endswith(p) and len(name) > len(p) + 1]
        best = []
        for candidate in tries:
            q = _key(candidate)
            if not q:
                continue
            wanted = {q + suffix for suffix in NAME_SUFFIXES}
            matched = {n["name"] for n in self.names.values() if n["key"] in wanted or any(p in wanted for p in n["parts"])}
            if matched:
                return [s for s in self.stops if s["name"] in matched]
            best = best or self.search(candidate, 1)
        if not best:
            scope = "서울 버스 정류장" if self.whole_network else f"이 서비스의 노선({', '.join(self.routes)}번)이 지나는 정류장"
            raise GuideError(f"'{name}' 정류장을 찾을 수 없습니다. {scope} 이름으로 알려 주세요.")
        return [s for s in self.stops if s["name"] == best[0]["name"]]

    @staticmethod
    def places(matched: list[dict]) -> list[list[dict]]:
        """이름으로 찾은 정류장을 '곳'으로 묶음: GUIDE_SAME_PLACE_M 안에서 이어지는 정류장끼리 한 곳.

        "서울역"·"서울역버스환승센터"는 한 곳, 서로 수 km 떨어진 "농수산물센터" 3곳은 세 곳.
        """
        groups: list[list[dict]] = []
        for stop in matched:
            near = [g for g in groups
                    if any(distance_m(stop["lat"], stop["lng"], o["lat"], o["lng"]) <= GUIDE_SAME_PLACE_M for o in g)]
            for g in near:
                groups.remove(g)
            groups.append([s for g in near for s in g] + [stop])
        return groups

    @staticmethod
    def gap_m(a: list[dict], b: list[dict]) -> float:
        """두 묶음에서 가장 가까운 정류장 사이의 직선거리"""
        return min(distance_m(x["lat"], x["lng"], y["lat"], y["lng"]) for x in a for y in b)

    def around(self, matched: list[dict]) -> list[dict]:
        """이름으로 찾은 정류장 + 그 주변(GUIDE_PLACE_M)의 정류장. 길 건너편이나 다른 출구에서 타는 노선을 놓치지 않기 위함.

        이름이 맞은 정류장은 walk_m 0, 주변 정류장은 가장 가까운 이름 맞은 정류장까지의 거리.
        """
        walk: dict[str, float] = {s["station_id"]: 0.0 for s in matched}
        reach = math.ceil(GUIDE_PLACE_M / 160)
        for station_id in list(walk):
            me = self.stations[station_id]
            cy, cx = self._cell(me["lat"], me["lng"])
            for dy in range(-reach, reach + 1):
                for dx in range(-reach, reach + 1):
                    for other in self.grid.get((cy + dy, cx + dx), ()):
                        if walk.get(other) == 0.0:
                            continue
                        o = self.stations[other]
                        d = distance_m(me["lat"], me["lng"], o["lat"], o["lng"])
                        if d <= GUIDE_PLACE_M and d < walk.get(other, float("inf")):
                            walk[other] = d
        return [{**s, "walk_m": walk[station_id]} for station_id in walk for s in self.by_station[station_id]]

    def near(self, lat: float, lng: float) -> tuple[list[dict], bool]:
        """걸어갈 수 있는 거리 안의 정류장 (walk_m 포함). 없으면 가장 가까운 정류장들을 돌려주고 far=True"""
        self._build()
        if not self.stops:
            raise GuideError("정류장 좌표가 없습니다. python scripts/fetch_route_geo.py 를 먼저 실행하세요.")
        dy = (self._lat - lat) * 111_320
        dx = (self._lng - lng) * 111_320 * math.cos(math.radians(lat))
        dist = np.hypot(dx, dy)
        order = np.argsort(dist)
        within = [{**self.stops[i], "walk_m": float(dist[i])} for i in order[: 400] if dist[i] <= GUIDE_WALK_M]
        if within:
            return within, False
        # 너무 멀면 가장 가까운 정류장과 같은 이름의 정류장들로 안내하고, 멀다는 사실을 알림
        nearest = self.stops[order[0]]
        close = [{**self.stops[i], "walk_m": float(dist[i])} for i in order[: GUIDE_NEAR_STOPS * 8]]
        return [s for s in close if s["name"] == nearest["name"]], True

    # ==================================================
    # 3. 경로 찾기
    # ==================================================

    def _candidates(self, origins: list[dict], dests: list[dict]) -> list[list[dict]]:
        """경로 후보: [탈 구간, ...]. 노선 조합마다 비용(정류장 수 + 걷기)이 가장 작은 것 하나"""
        best: dict[tuple, tuple[float, list[dict]]] = {}

        def keep(key, cost, legs):
            if key not in best or cost < best[key][0]:
                best[key] = (cost, legs)

        walk_cost = lambda s: s.get("walk_m", 0) / 400      # 걷는 거리도 비용에 (정류장 하나 = 약 400m)

        # 노선마다 가까운 출발 정류장 몇 개만 (양방향 정류장을 모두 보려고 2개 이상)
        by_origin_route: dict[str, list[dict]] = defaultdict(list)
        for o in sorted(origins, key=walk_cost):
            if len(by_origin_route[o["route"]]) < 4:
                by_origin_route[o["route"]].append(o)
        dest_by_route: dict[str, list[dict]] = defaultdict(list)
        for d in dests:
            dest_by_route[d["route"]].append(d)

        for route, starts in by_origin_route.items():
            # 직행
            for o in starts:
                for d in dest_by_route.get(route, ()):
                    if o["seq"] < d["seq"]:
                        keep((route,), d["seq"] - o["seq"] + walk_cost(o) + walk_cost(d), [{"board": o, "alight": d}])
            # 환승: 이 노선을 타고 가며 지나는 정류장에서 도착지를 지나는 노선으로 갈아탐
            for o in starts:
                for x in self.by_route[route]:
                    if x["seq"] <= o["seq"]:
                        continue
                    for station, walk in self.near_stations(x["station_id"]):
                        for y in self.by_station[station]:
                            other = y["route"]
                            if other == route or other not in dest_by_route:
                                continue
                            for d in dest_by_route[other]:
                                if y["seq"] < d["seq"]:
                                    cost = (x["seq"] - o["seq"]) + (d["seq"] - y["seq"]) + walk_cost(o) + walk_cost(d) + walk / 400 + 3
                                    keep((route, other), cost, [{"board": o, "alight": x}, {"board": {**y, "walk_m": walk}, "alight": d}])
        # 한 번에 가는 노선이 있으면 그 노선을 타는 환승 경로는 뺌 (그 노선으로 시작하든, 중간에 갈아타든)
        direct = {key[0] for key in best if len(key) == 1}
        kept = [v for key, v in best.items() if len(key) == 1 or not (set(key) & direct)]
        return [legs for _, legs in sorted(kept, key=lambda v: v[0])]

    def minutes_from_start(self, board: dict, hour: int) -> float | None:
        """기점(첫 정류장) → 탈 정류장 소요 분. 시간표·거리가 없으면 None (advisor가 운행시간 비율로 어림)"""
        first = self.by_route[board["route"]][0]
        if board["seq"] <= first["seq"]:
            return 0.0
        return self.ride_minutes(first, board, hour)[0]

    def first_bus_arrival(self, board: dict) -> float | None:
        """그 노선 첫차가 이 정류장에 닿는 시각(그날 0시부터 분) = 기점 첫차 시각 + 첫차 시간표의 기점 → 정류장 소요.
        첫차 시각을 모르는 노선(전체 노선 파일이 없을 때 등)은 None"""
        start = _minute_of(self.route_meta.get(board["route"], {}).get("first_bus"))
        if start is None:
            return None
        offset = self.minutes_from_start(board, start // 60)
        return start + (offset or 0.0)

    def last_bus_arrival(self, board: dict) -> float | None:
        """그 노선 막차가 이 정류장에 닿는 시각(그날 0시부터 분, 자정을 넘기면 1440 이상)
        = 기점 막차 시각 + 기점 → 정류장 소요. 막차 시각이 첫차보다 이르면 다음 날 새벽에 끝나는 노선. 모르면 None"""
        meta = self.route_meta.get(board["route"], {})
        first, last = _minute_of(meta.get("first_bus")), _minute_of(meta.get("last_bus"))
        if last is None:
            return None
        offset = self.minutes_from_start(board, last // 60)
        if first is not None and last < first:
            last += MINUTES_PER_DAY
        return last + (offset or 0.0)

    def _day(self, route: str, date) -> dict:
        try:
            return self.advisor.analyze_day(route, date)
        except GuideError:
            raise
        except ValueError as e:            # 예측 범위 밖의 날 (자정을 넘긴 구간이 다음 날로 가는 경우 등)
            raise GuideError(str(e)) from e

    def _leg(self, leg: dict, date, clock_minute: float) -> dict:
        """탈 구간 하나의 혼잡도 · 배차간격 · 대략의 탑승 시간

        clock_minute: 탈 정류장에 닿는 시각 (그날 0시부터 분, 자정을 넘기면 1440 이상).
        예측 노선은 그 시각에 오는 버스의 기점 출발 시간대 값을 읽음.
        첫차가 아직 오지 않았으면 GUIDE_FIRST_BUS_WAIT_MAX_MIN 안에 오는 경우만 첫차를 기다려 탐 (first_bus_at).
        """
        board, alight = leg["board"], leg["alight"]
        route = board["route"]
        first_at = self.first_bus_arrival(board)
        wait_first = None
        day_clock = clock_minute % MINUTES_PER_DAY
        # 첫차가 곧 올 때만 기다림. 더 뒤면 아래의 운행 여부 판단에 맡김 (밤에 첫차가 뜨는 심야버스는 새벽에도 운행 중)
        # 첫차가 자정을 넘겨 닿는 심야버스(first_at ≥ 1440, 예: 기점 23:50 → 정류장 00:20)도 하루를 돌려 이어서 셈
        until_first = (first_at - day_clock) % MINUTES_PER_DAY if first_at is not None else None
        if until_first is not None and 0 < until_first <= GUIDE_FIRST_BUS_WAIT_MAX_MIN:
            wait_first = until_first
            clock_minute += wait_first
        hour = int(clock_minute // 60) % 24          # 승객이 타는 시계 시각의 시간대
        start_hour = None
        stops = alight["seq"] - board["seq"]
        span = max(self.last_seq(route) - 1, 1)

        if route in self.routes:
            # 이 서비스가 예측하는 노선: 그 시간대 운행횟수와 구간 혼잡도
            from_start = self.minutes_from_start(board, hour)
            day = self._day(route, date)
            if self.advisor.departure_minute(route, day["daytype"], board["seq"], clock_minute, from_start) >= MINUTES_PER_DAY:
                # 자정을 넘겨 기점을 떠난 버스 → 다음 날 값을 읽음 (그날 23시로 묶지 않음)
                date, clock_minute = pd.Timestamp(date) + pd.Timedelta(days=1), clock_minute - MINUTES_PER_DAY
                day = self._day(route, date)
            start_hour = self.advisor.departure_hour(route, day["daytype"], board["seq"], clock_minute, from_start)
            hourly = day["hourly"]
            running = hourly.loc[hourly["trips"] > 0, "hour"]
            if (first_at is not None and clock_minute % MINUTES_PER_DAY >= first_at
                    and not running.empty and start_hour < running.min()):
                # 첫차가 이미 이 정류장에 닿은 시각인데 그 버스가 떠난 시간대에 자료상 출발이 없음
                # (예: 기점 03:57 첫차가 자료에는 4시대 출발로 잡힘) → 자료의 첫 출발 시간대 값을 읽음
                start_hour = int(running.min())
            hrow = hourly[hourly["hour"] == start_hour]
            if hrow.empty or not (hrow["trips"].iloc[0] > 0):
                raise NotRunningError(f"{route}번은 {hour}시에 이 정류장을 지나는 버스의 운행 데이터가 없습니다")
            interval = 60.0 / float(hrow["trips"].iloc[0])
            seg = day["segments"]
            ridden = seg[(seg["hour"] == start_hour) & (seg["stop_seq"] >= board["seq"]) & (seg["stop_seq"] < alight["seq"])]
            c = ridden["congestion"].max() if not ridden.empty else None
            has_c = c is not None and pd.notna(c)
            run_minutes = float(self.advisor.ds.route_info_for(route, day["daytype"]).get("run_minutes") or 0)
        else:
            # 그 밖의 노선: 노선 기본정보의 평일 배차간격·운행시간만 (혼잡도 예측 없음)
            meta = self.route_meta.get(route, {})
            # 운행 여부는 기점의 시(時)가 아니라 **이 정류장에 첫차·막차가 닿는 시각**으로 봄.
            # (기점 막차 23:00인 노선이 23시 30분에 기점 근처에서 안내되거나, 먼 정류장에 아직 올 막차가 빠지던 문제)
            last_at = self.last_bus_arrival(board)
            if first_at is not None and last_at is not None:
                now = clock_minute % MINUTES_PER_DAY
                if not any(first_at <= t <= last_at for t in (now, now + MINUTES_PER_DAY)):
                    raise NotRunningError(f"{route}번은 {_clock_of(now)}에 이 정류장을 지나는 버스가 없습니다 "
                                     f"(첫차 {_clock_of(first_at)} · 막차 {_clock_of(last_at)}쯤)")
            interval = meta.get("interval")
            if interval is None or pd.isna(interval) or interval <= 0:
                raise GuideError(f"{route}번은 배차간격 정보가 없습니다")
            interval = float(interval)
            c, has_c = None, False
            run = meta.get("run_minutes")
            run_minutes = float(run) if run is not None and pd.notna(run) else 0.0

        ride, km = self.ride_minutes(board, alight, hour)
        if ride is None:      # 시간표·거리 정보가 없는 노선(합성 데이터 등): 한 바퀴 운행시간을 정류장 수로 나눔
            ride = run_minutes * stops / span if run_minutes > 0 else stops * GUIDE_DEFAULT_MIN_PER_STOP
        walk_m = float(board.get("walk_m", 0))
        exit_walk_m = float(alight.get("walk_m", 0))      # 내린 정류장에서 도착지까지 (이름으로 찾은 곳의 주변 정류장일 때)
        line = self.by_route[route]
        return {
            "route": route,
            "board": {"name": board["name"], "seq": board["seq"], "lat": board["lat"], "lng": board["lng"]},
            "alight": {"name": alight["name"], "seq": alight["seq"], "lat": alight["lat"], "lng": alight["lng"]},
            "direction": board.get("direction"),
            "stops": stops,
            "walk_m": round(walk_m),
            "walk_min": walk_minutes(walk_m) + walk_minutes(exit_walk_m),
            "board_walk_min": walk_minutes(walk_m),          # 타러 가는 걷기만 (walk_min은 타러 + 내려서)
            "exit_walk_m": round(exit_walk_m),
            "exit_walk_min": walk_minutes(exit_walk_m),
            "walk_dir": None, "exit_walk_dir": None,         # 걷는 방향은 _walk_directions가 채움
            "interval_min": round(interval, 1),
            "wait_min": round(wait_first if wait_first is not None else interval / 2, 1),
            "first_bus_at": _clock_of(clock_minute) if wait_first is not None else None,
            "ride_min": max(round(ride), 1),
            "distance_km": round(km, 1) if km is not None else None,
            "congestion": _num(c, 3) if has_c else None,
            "level": congestion_level(c) if has_c else None,
            "predicted": route in self.routes,
            "start_hour": start_hour,
            "path": [[s["lat"], s["lng"]] for s in line if board["seq"] <= s["seq"] <= alight["seq"]],
        }

    def _legs(self, legs: list[dict], date, hour: int) -> list[dict]:
        """구간을 차례로 계산: 다음 구간은 앞 구간의 걷기·대기·탑승 시간만큼 지난 시각에 탐"""
        clock = hour * 60 + GUIDE_CLOCK_MINUTE
        detail = []
        for leg in legs:
            clock += walk_minutes(float(leg["board"].get("walk_m", 0)))
            d = self._leg(leg, date, clock)
            detail.append(d)
            clock += d["wait_min"] + d["ride_min"]
        return detail

    @staticmethod
    def _walk_directions(detail: list[dict], starts: list[dict], dests: list[dict]) -> None:
        """구간마다 걷는 방향을 채움: 첫 구간은 출발 지점 → 탈 정류장, 갈아탈 때는 내린 정류장 → 탈 정류장,
        마지막 구간은 내린 정류장 → 도착지. 걷지 않는 구간과 방향을 말하기엔 너무 가까운 곳은 None"""
        for i, leg in enumerate(detail):
            if leg["walk_m"]:
                start = detail[i - 1]["alight"] if i else _nearest(starts, leg["board"])
                leg["walk_dir"] = direction_of(start["lat"], start["lng"], leg["board"]["lat"], leg["board"]["lng"])
        last = detail[-1]
        if last["exit_walk_m"]:
            end = _nearest(dests, last["alight"])
            last["exit_walk_dir"] = direction_of(last["alight"]["lat"], last["alight"]["lng"], end["lat"], end["lng"])

    def basis(self) -> list[dict]:
        """안내에 나오는 값마다 어떻게 계산했고 어디서 온 자료인지 (화면이 '출처·계산 기준'으로 따로 보여 줌)"""
        network = "공공데이터포털 「서울특별시 버스노선정보조회」 (scripts/fetch_network_stops.py로 받은 정류장·시간표)"
        rows = [
            {"item": "걷는 거리·시간",
             "how": f"두 지점 사이의 직선거리를 분당 {GUIDE_WALK_M_PER_MIN}m로 나눠 올림. 실제 보행로·횡단보도·계단은 반영하지 않아 더 걸릴 수 있음",
             "source": "정류장 좌표 (" + (network if self.whole_network else "이 서비스의 노선 정류장 좌표") + ")"},
            {"item": "기다리는 시간",
             "how": "배차간격의 절반. 첫차가 아직 오지 않은 정류장은 첫차가 닿을 때까지의 시간",
             "source": "예측하는 노선은 그 시간대 운행횟수(서울시 버스 운행 자료), 그 밖의 노선은 노선 기본정보의 평일 배차간격"},
            {"item": "버스 타는 시간",
             "how": (f"정류장별 공식 시간표의 구간 소요 시간. 출퇴근 시간({', '.join(map(str, GUIDE_PEAK_HOURS))}시)은 "
                     f"{GUIDE_PEAK_FACTOR}배(가정값). 시간표가 없는 구간은 거리 ÷ 평균 속도. 실시간 교통 상황은 반영하지 않음")
                    if self.whole_network else "한 바퀴 운행시간을 탄 정류장 수 비율로 나눈 어림값",
             "source": network if self.whole_network else "노선 기본정보의 운행시간"},
            {"item": "혼잡도",
             "how": (f"예측한 승객 수(XGBoost)로 구한 구간별 버스 안 인원을 운행횟수와 정원({BUS_CAPACITY}명)으로 나눈 값 중 "
                     f"탈 구간에서 가장 높은 값. {', '.join(self.routes)}번만 예측하고 나머지 노선은 '예측 없음'으로 표시"),
             "source": "서울시 버스 승하차 자료로 학습한 이 서비스의 예측 모델"},
            {"item": "추천 경로",
             "how": (f"가장 빠른 경로. 다만 혼잡도가 {GUIDE_CROWD_MIN_GAP} 이상 낮은 경로가 "
                     f"{GUIDE_CROWD_TRADEOFF_MIN}분 이하로만 더 걸리면 그 경로를 추천"),
             "source": "위 소요 시간과 혼잡도로 계산 (LLM을 쓰지 않음)"},
        ]
        return rows

    CROWD_TIMING = ("혼잡도는 탈 정류장에 그 시각에 오는 버스가 기점을 떠난 시간대의 예측값이고, "
                    "갈아탄 뒤 구간은 앞 구간의 걷기·대기·탑승 시간만큼 지난 시각으로 계산했습니다.")

    def assumption(self) -> str:
        if self.whole_network:
            return (f"버스만 안내합니다(환승 한 번까지, 지하철 제외). 혼잡도 예측은 {', '.join(self.routes)}번만 있고, "
                    "나머지 노선은 평일 기준 배차간격만 안내합니다. 탑승 시간은 정류장별 공식 시간표로 계산했고 실시간 교통 상황은 반영하지 않습니다. "
                    + self.CROWD_TIMING)
        return "이 서비스가 다루는 노선만 안내합니다. 소요 시간은 운행시간에서 어림한 값이고, 혼잡도는 예측값입니다. " + self.CROWD_TIMING

    def _plan(self, date, hour: int, origin_place: list[dict] | None, named_dests: list[dict],
              lat: float | None, lng: float | None) -> dict:
        """출발지 한 곳과 도착지 한 곳 사이의 경로 후보를 계산 (origin_place가 없으면 현재 위치에서 출발)"""
        dest_name = Counter(s["name"] for s in named_dests).most_common(1)[0][0]
        if origin_place:
            origin_name = Counter(s["name"] for s in origin_place).most_common(1)[0][0]
            origins, far, origin_label = self.around(origin_place), False, origin_name
        else:
            origins, far = self.near(lat, lng)
            origin_label = "현재 위치"
            origin_name = min(origins, key=lambda s: s.get("walk_m", 0))["name"]
        dests = self.around(named_dests)
        # 출발지가 도착지 바로 옆이면 버스를 탈 필요가 없음 → 경로 대신 걸어갈 거리만 알림
        gap = self.gap_m(origin_place or [{"lat": lat, "lng": lng}], named_dests)
        walk_only = {"walk_m": round(gap), "walk_min": max(1, math.ceil(gap / GUIDE_WALK_M_PER_MIN))} if gap <= GUIDE_PLACE_M else None

        # 정류장이 걸어갈 거리 밖이면 걷는 시간은 계산에서 빼고, 거리만 따로 알림
        origin_walk_m = round(min(s.get("walk_m", 0) for s in origins))
        if far:
            origins = [{**s, "walk_m": 0} for s in origins]

        options, not_running = [], 0
        # 정류장 수가 적은 후보부터 계산. 그 시간대에 안 다니는 노선(심야버스 등)은 빼고, 쓸 수 있는 후보가 찰 때까지 더 봄
        # 현재 위치가 도착지 바로 옆이면 걸어갈 거리만 알림. 정류장 이름으로 출발했으면 버스 경로도 함께 찾음:
        # 걸을 거리는 직선거리라 다리·고가처럼 걸어서 건널 수 없는 길일 수 있음 (이슈 #22)
        skip_bus = walk_only is not None and not origin_place
        for legs in ([] if skip_bus else self._candidates(origins, dests)[:GUIDE_CANDIDATES * GUIDE_SCAN_FACTOR]):
            if len(options) >= GUIDE_CANDIDATES:
                break
            try:
                detail = self._legs(legs, date, hour)
            except NotRunningError:
                not_running += 1          # 경로가 하나도 없을 때 "그 시각엔 안 다님"을 이유로 알리려고 셈
                continue
            except GuideError:
                continue
            # 정류장이 걸어갈 거리 밖(far)이면 첫 구간의 walk_m이 0이라 방향이 붙지 않음 (출발지 안내 origin.walk_dir에서만 말함)
            self._walk_directions(detail, origin_place or [{"lat": lat, "lng": lng}], named_dests)
            levels = [l["congestion"] for l in detail if l["congestion"] is not None]
            worst = max(levels) if levels else None
            total = round(sum(l["walk_min"] + l["wait_min"] + l["ride_min"] for l in detail))
            walk_total, ride_total = sum(l["walk_min"] for l in detail), sum(l["ride_min"] for l in detail)
            options.append({
                "kind": "direct" if len(detail) == 1 else "transfer",
                "routes": [l["route"] for l in detail],
                "legs": detail,
                "total_min": total,
                # 소요 시간의 내역 (셋을 더하면 total_min). 기다림은 반올림한 나머지라 구간별 wait_min 합과 1분 안에서 다를 수 있음
                "walk_min": walk_total, "ride_min": ride_total, "wait_min": total - walk_total - ride_total,
                "max_congestion": worst,
                "level": congestion_level(worst) if worst is not None else None,
                "fastest": False, "least_crowded": False, "recommended": False,
            })
        options.sort(key=lambda o: o["total_min"])
        return {"origins": origins, "named_dests": named_dests, "options": options[:GUIDE_MAX_OPTIONS], "walk_only": walk_only,
                "origin_name": origin_name, "origin_label": origin_label, "dest_name": dest_name, "far": far,
                "origin_walk_m": origin_walk_m, "not_running": not_running}

    def find(self, date, hour: int, destination: str, origin: str | None = None,
             lat: float | None = None, lng: float | None = None) -> dict:
        self._build()
        if not origin and (lat is None or lng is None):
            raise GuideError("출발 정류장 이름이나 현재 위치(lat, lng)가 필요합니다")
        named_dests = self.by_name(destination)
        named = self.by_name(origin) if origin else []
        if origin and {s["station_id"] for s in named} & {s["station_id"] for s in named_dests}:
            raise GuideError("출발 정류장과 도착 정류장이 같습니다")

        # 같은 이름의 정류장이 멀리 떨어진 여러 곳에 있으면, 출발지와 도착지가 서로 가까운 곳부터 찾아보고
        # 경로가 있는(또는 걸어갈 수 있는) 첫 번째 곳으로 안내. 어디에도 경로가 없으면 가장 가까운 곳 기준으로 답함
        here = [{"lat": lat, "lng": lng}]
        origin_places, dest_places = (self.places(named) if origin else [here]), self.places(named_dests)
        # 출발 정류장 이름이 여러 곳인데 현재 위치를 알면, 사용자와 가까운 곳을 먼저 봄 (도착지 기준 추정보다 확실함, 이슈 #22)
        by_location = bool(origin) and lat is not None and lng is not None and len(origin_places) > 1
        if by_location:
            pairs = sorted(((o, d) for o in origin_places for d in dest_places),
                           key=lambda pair: (round(self.gap_m(here, pair[0])), self.gap_m(*pair)))
        else:
            pairs = sorted(((o, d) for o in origin_places for d in dest_places), key=lambda pair: self.gap_m(*pair))
        plan = None
        for origin_place, dest_place in pairs[:GUIDE_PLACE_TRIES]:
            tried = self._plan(date, hour, origin_place if origin else None, dest_place, lat, lng)
            plan = plan or tried
            if tried["walk_only"] or tried["options"]:
                plan = tried
                break
        origins, named_dests, options, walk_only = plan["origins"], plan["named_dests"], plan["options"], plan["walk_only"]
        origin_name, origin_label, dest_name, far, origin_walk_m = (
            plan["origin_name"], plan["origin_label"], plan["dest_name"], plan["far"], plan["origin_walk_m"])

        day = self.advisor.analyze_day(self.routes[0], date)
        first_origin = min(origins, key=lambda s: s.get("walk_m", 0))
        near_dest = min(named_dests, key=lambda s: distance_m(first_origin["lat"], first_origin["lng"], s["lat"], s["lng"]))
        result = {
            "date": f"{day['date']:%Y-%m-%d}", "hour": hour, "is_forecast": day["is_future"],
            "origin": {"label": origin_label, "stop": origin_name, "lat": first_origin["lat"], "lng": first_origin["lng"],
                       "walk_m": origin_walk_m, "far": far, "ambiguous": len(origin_places) > 1,
                       # 같은 이름이 여러 곳일 때 무엇을 기준으로 골랐는지: location(현재 위치) / other_end(도착지에서 가까운 곳)
                       "picked_by": ("location" if by_location else "other_end") if len(origin_places) > 1 else None,
                       # 현재 위치에서 가장 가까운 정류장까지 걷는 시간·방향 (정류장 이름으로 출발하면 0분·None)
                       "walk_min": walk_minutes(origin_walk_m),
                       "walk_dir": (direction_of(lat, lng, first_origin["lat"], first_origin["lng"])
                                    if not origin and origin_walk_m else None)},
            "destination": {"stop": dest_name, "lat": near_dest["lat"], "lng": near_dest["lng"], "ambiguous": len(dest_places) > 1},
            "options": options, "recommendation": None, "walk_only": walk_only, "assumption": self.assumption(),
            # 경로 후보 가운데 그 시각에 안 다녀서(막차 지남·첫차 전) 뺀 수. 경로가 없을 때 이유를 알리는 데 씀
            "not_running": plan["not_running"],
            "basis": self.basis(),
        }
        if not options:
            return result

        fastest = options[0]
        fastest["fastest"] = True
        # 혼잡도를 비교할 수 있는 경로: 모든 구간에 예측이 있는 것만 (예측 없는 구간을 낀 경로는 얼마나 붐빌지 모름)
        rated = [o for o in options if o["max_congestion"] is not None and all(leg["predicted"] for leg in o["legs"])]
        calm = min(rated, key=lambda o: (o["max_congestion"], o["total_min"])) if rated else None
        # 가장 빠른 경로보다 뚜렷하게 덜 붐빌 때만 '덜 붐빔' (가장 빠른 경로의 혼잡도를 모르면 비교하지 않음)
        clearly_calmer = (
            calm is not None and calm is not fastest and fastest in rated
            and fastest["max_congestion"] - calm["max_congestion"] >= GUIDE_CROWD_MIN_GAP
        )
        if clearly_calmer:
            calm["least_crowded"] = True
        elif calm is fastest:
            fastest["least_crowded"] = True      # 가장 빠른 경로가 가장 덜 붐비기도 함

        # 덜 붐비는 경로가 조금만 더 걸리면 그쪽을 추천, 아니면 가장 빠른 경로
        slower_by = (calm["total_min"] - fastest["total_min"]) if clearly_calmer else 0
        pick = calm if clearly_calmer and slower_by <= GUIDE_CROWD_TRADEOFF_MIN else fastest
        pick["recommended"] = True
        reason = "less_crowded" if pick is not fastest else "fastest"
        result["recommendation"] = {"index": options.index(pick), "reason": reason, "slower_by_min": max(slower_by, 0) if pick is not fastest else 0}
        return result
