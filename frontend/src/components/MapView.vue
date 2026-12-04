<template>
  <div class="mapwrap">
    <div ref="el" class="map"></div>
    <!-- 실시간 표시 켜고 끄기 (실시간 돌발·정체 자료가 있을 때만) -->
    <div v-if="traffic" class="layers">
      <div class="lt">실시간 표시</div>
      <label title="노선 줄 바깥 띠: 평소 같은 시간 대비 도로 속도"><input v-model="layers.band" type="checkbox" /><i class="band-g" aria-hidden="true"></i>도로 교통</label>
      <label><input v-model="layers.acc" type="checkbox" /><span class="acc-g" aria-hidden="true"><IncidentIcon kind="event" :size="10" /></span>돌발<span class="n">{{ incidents.length }}</span></label>
    </div>
  </div>
  <!-- 범례: 1줄 승객 혼잡, 2줄 도로 교통·돌발 (실시간 표시가 켜졌을 때만) -->
  <div class="legend">
    <div class="lg-row">
      <span class="lg-t">승객 혼잡</span>
      <span><i class="chip b0"></i>여유 ~0.45</span>
      <span><i class="chip b1"></i>보통 ~0.80</span>
      <span><i class="chip b2"></i>혼잡 ~1.00</span>
      <span><i class="chip b3"></i>매우혼잡 1.00~</span>
      <span title="테두리 = 노선색 (여러 노선이면 나눠 칠함), 숫자 = 묶인 혼잡 구간 수, 깜빡임 = 노선마다 가장 혼잡한 곳">
        <i class="lg-ring" aria-hidden="true"></i>혼잡 지점 0.8~ <small>테두리 노선색 · 숫자 = 묶인 구간 수</small>
      </span>
    </div>
    <div v-if="bandShown || accShown" class="lg-row">
      <template v-if="bandShown">
        <span class="lg-t" title="노선 줄 바깥 띠: 평소 같은 시간 대비 도로 속도">도로 교통</span>
        <span v-for="(t, k) in tiers" :key="t"><i class="tband-chip" :class="`t${k + 1}`"></i>{{ BAND[k + 1]?.name }} <small>{{ tierLabel(t) }}</small></span>
        <span><small>띠 없음 평소대로</small></span>
      </template>
      <span v-if="bandShown && accShown" class="lg-sep" aria-hidden="true"></span>
      <span v-if="accShown" title="숫자 = 걸친 노선 수"><span class="acc-g" aria-hidden="true"><IncidentIcon kind="event" :size="10" /></span>돌발</span>
    </div>
  </div>
</template>

<script setup>
// 서울 지도 위 노선도 (이슈 #47 채택안: 혼잡 지점 B안 + 노선 ② 나란한 줄)
// - 노선: 같은 도로를 함께 지나는 노선은 지하철 노선도처럼 나란한 줄로 붙여 그림 (routeLanes.js). 줄마다 정류장 구간 혼잡도 색
// - 혼잡 지점: 혼잡도 0.8 이상 구간을 노선마다 이어진 것끼리 묶어 점 하나 + 묶인 구간 수. 테두리는 노선색
// 실시간 돌발·정체(이슈 #42 방법 2): 노선 줄 바깥 도로 교통 띠(평소 대비 속도), 경로 위 돌발 표식
import { computed, onBeforeUnmount, onMounted, reactive, ref, watch } from 'vue'
import L from 'leaflet'
import { fmtCongestion, HOT_CONGESTION, levelColor } from '../api'
import { busSvg } from '../busIcon'
import { routeShape } from '../routeShape'
import { createRouteLanes } from '../routeLanes'
import { isNight, palette } from '../theme'
import { cleanInfo, criteriaOf, iconSvg, kindOf, speedTier, tierLabel } from '../traffic'
import { bandRuns, drawBands, tierPerPoint, unifyBundles } from '../trafficBands'
import IncidentIcon from './IncidentIcon.vue'

const props = defineProps({
  geometries: { type: Object, default: () => ({}) },
  overview: { type: Object, default: null },
  selected: { type: String, default: null },
  // 길안내 팝업(GuideModal)에서 고른 경로: { options, index, user: {lat, lng} | null }
  guide: { type: Object, default: null },
  // 실시간 돌발·정체 응답 (GET /api/bus/traffic/alerts). TrafficPanel이 받아서 넘김. 없으면 지도는 혼잡도만
  traffic: { type: Object, default: null },
  // 패널에서 "지도에서 보기"를 누른 돌발: { id, n } (n은 같은 돌발을 다시 눌러도 반응하게)
  focusIncident: { type: Object, default: null },
})
const emit = defineEmits(['select', 'toggle', 'select-incident'])

const el = ref(null)
let map = null
let routeLayer = null
let bandLayer = null
let hotspotLayer = null
let accLayer = null
let tagLayer = null
let guideLayer = null
let fitted = false

// ---- 설정값 ----
const CASING = '#18181B' // 노선 테두리 (주간·야간 모두 검정: 띠 바깥 테두리 하나로 묶여 보이게)
const DIM_LINE = 0.55 // 다른 노선을 골랐을 때 흐린 노선의 색 비율 (바탕색과 섞음)
const DIM_CASING = 0.45
const DIM_BAND = 0.45 // 흐린 노선의 도로 교통 띠 색 비율 (바탕색과 섞음)
const HOT_MERGE_PX = 14 // 혼잡 점끼리 화면에서 이 거리 안이면 한 점으로 (점 지름)
const HOT_SPAN_PX = 70 // 혼잡 묶음 점 하나가 맡는 화면 반경 (확대하면 긴 묶음이 여러 점으로 나뉨)
const SAME_STOP_M = 15 // 다른 노선의 혼잡 정류장이 이 거리 안이면 같은 정류장으로 보고 한 점으로
const TAG_AVOID_PX = 30 // 번호표가 혼잡 점·합류·분기 지점에서 떨어질 거리
const ROUTE_PANE = 'routeLines' // 노선 선 칸 (overlayPane 400 바로 아래)
const BAND_PANE = 'trafficBand' // 도로 교통 띠 칸 (노선 선 칸 바로 아래)
const ACC_PANE = 'trafficAcc' // 돌발 표식 칸 (번호표·혼잡 점 위)
const BAND_PAD = 3 // 띠가 노선 줄 테두리 바깥으로 나오는 폭 (한쪽, 화면 px)

// ---- 도로 교통 띠 색: 주간·야간 같은 색. 노랑 → 주황 → 빨강 순으로 밝기도 달라 겹쳐도 구분됨 ----
const BAND = {
  1: { fill: '#FACC15', edge: '#CA8A04', name: '조금 느림' }, // 평소 속도의 band_tiers[0] 아래
  2: { fill: '#F97316', edge: '#C2410C', name: '느림' }, // band_tiers[1] 아래
  3: { fill: '#B91C1C', edge: '#7F1D1D', name: '매우 느림' }, // band_tiers[2] 아래
}
// 단계 기준(0.85·0.67·0.5)은 응답의 criteria.band_tiers (app/config.py TOPIS_BAND_TIERS)
const tiers = computed(() => criteriaOf(props.traffic).band_tiers)

// ---- 실시간 표시 켜고 끄기 (이 브라우저에 저장) ----
const LAYER_KEY = 'dispatch-traffic-layers'
function loadLayers() {
  try {
    return { band: true, acc: true, ...JSON.parse(localStorage.getItem(LAYER_KEY) || '{}') }
  } catch {
    return { band: true, acc: true }
  }
}
const layers = reactive(loadLayers())
watch(layers, (v) => {
  try {
    localStorage.setItem(LAYER_KEY, JSON.stringify(v))
  } catch {
    /* 저장 못 해도 화면은 그대로 */
  }
})

// 노선별 정류장 구간 → 지금 속도 ÷ 평소 속도
const speeds = computed(() => new Map((props.traffic?.routes ?? []).map((r) => [r.route, new Map((r.segments ?? []).map((s) => [s.seq, s.ratio]))])))
const bandShown = computed(() => !!props.traffic && layers.band && [...speeds.value.values()].some((m) => m.size))
const accShown = computed(() => !!props.traffic && layers.acc && incidents.value.length > 0)

// 같은 돌발이 여러 노선 경로에 걸치므로 돌발 기준으로 묶음
const incidents = computed(() => {
  const byId = new Map()
  for (const r of props.traffic?.routes ?? []) {
    for (const i of r.incidents ?? []) {
      if (!byId.has(i.acc_id)) byId.set(i.acc_id, { ...i, hits: [] })
      byId.get(i.acc_id).hits.push({ route: r.route, stop: i.near_stop, m: i.distance_m })
    }
  }
  return [...byId.values()]
})

// 노선별 상·하행 구조는 좌표가 바뀔 때만 다시 계산
const shapes = new Map()
function shapeOf(route) {
  const geo = props.geometries[route]
  if (shapes.get(route)?.geo !== geo) shapes.set(route, { geo, shape: routeShape(geo) })
  return shapes.get(route).shape
}
const lanes = createRouteLanes(() => map, () => props.geometries, shapeOf)

function segmentLookup(route) {
  const r = props.overview?.routes.find((x) => x.route === route)
  return new Map((r?.segments || []).map((s) => [s.seq, s]))
}

// 툴팁은 HTML 문자열로 들어가므로, 서버에서 온 이름은 글자 그대로 보이게 바꿔서 넣음
const escapeHtml = (text) => String(text ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c])
const pct = (x) => (x == null ? '자료 없음' : `평소의 ${Math.round(x * 100)}% 속도`)
// 색 a를 바탕색 b와 섞음 (k = a의 비율). 흐린 노선도 불투명하게 그려야 선 이음매에 점이 찍히지 않음
function mixHex(a, b, k) {
  const h = (c) => [1, 3, 5].map((i) => parseInt(c.slice(i, i + 2), 16))
  const A = h(a)
  const B = h(b)
  return '#' + A.map((v, i) => Math.round(v * k + B[i] * (1 - k)).toString(16).padStart(2, '0')).join('')
}

let laneStops = new Map() // 노선별 정류장의 줄 위 자리 (배율마다 바뀜)
let nodeMarks = [] // 합류·분기 지점 (번호표가 피함)
let hotMarks = [] // 혼잡 점 자리 (번호표가 피함)

let drawing = false
function draw() {
  if (!map || drawing) return
  // 처음 한 번 노선 전체에 맞춤 (줄 간격이 배율에 따라 달라지므로 맞춘 뒤에 그림)
  if (!fitted) {
    const all = Object.keys(props.geometries).flatMap((r) => lanes.flat(r))
    if (all.length) {
      fitted = true
      routeBounds = all
      drawing = true // 맞추면서 나는 zoomend로 다시 그리지 않게
      fitRoutes()
      drawing = false
    }
  }
  routeLayer.clearLayers()
  bandLayer.clearLayers()
  const bounds = []
  // 노선 선은 길안내 점선(overlayPane)보다 아래 칸에: 확대·축소마다 다시 그려도 길안내를 덮지 않게
  const round = { pane: ROUTE_PANE, lineCap: 'round', lineJoin: 'round', smoothFactor: 0 }
  const lw = lanes.laneWidths()
  const band = bandShown.value
  const pieces = []
  const bandItems = [] // 노선마다 줄 점별 도로 교통 띠 단계 (../trafficBands.js)
  nodeMarks = []
  laneStops = new Map()
  let stopDraw = null

  for (const route of Object.keys(props.geometries)) {
    const geo = props.geometries[route]
    const lane = lanes.laneOf(route)
    if (!lane) continue
    const active = route === props.selected
    const dim = !!props.selected && !active
    const segs = segmentLookup(route)
    const shape = shapeOf(route)
    const names = new Map(geo.stops.map((s) => [s.seq, s.name]))
    const seqs = lanes.seqs(route)
    const sp = band ? speeds.value.get(route) : null

    // 상행·하행 구간 혼잡도와 소통을 지도에 그리는 상행 구간 하나로 모음
    const merged = new Map(shape.outbound.map((o) => [o.seq, { up: null, down: null, upSpeed: null, downSpeed: null }]))
    for (const seg of geo.segments) {
      const target = merged.get(shape.mapTo.get(seg.seq))
      if (!target) continue
      const side = seg.seq < shape.turn ? 'up' : 'down'
      const s = segs.get(seg.seq)
      if (s && s.congestion != null && (!target[side] || s.congestion > target[side].congestion)) target[side] = s
      const v = sp?.get(seg.seq)
      const key = `${side}Speed`
      if (v != null && (target[key] == null || v < target[key])) target[key] = v
    }
    const worstSpeed = (m) => [m.upSpeed, m.downSpeed].filter((x) => x != null).sort((a, b) => a - b)[0]

    laneStops.set(route, new Map(seqs.map((seq, i) => [seq, lane.ll[lane.idx[i]]])))
    for (let k = 1; k < lane.ll.length; k++) if (lane.size[k] !== lane.size[k - 1]) nodeMarks.push(lane.ll[k])

    const segLine = (pts, seq) => {
      const m = merged.get(seq)
      const worst = [m.up, m.down].filter(Boolean).sort((a, b) => b.congestion - a.congestion)[0]
      const color = levelColor(worst?.level || '정보없음')
      const line = L.polyline(pts, { color: dim ? mixHex(color, palette.value.panel, DIM_LINE) : color, weight: lw.line, opacity: 1, ...round })
      const fmt = (x) => (x ? `${fmtCongestion(x.congestion)} (${x.level})` : '-')
      const speedRows = sp?.size
        ? `<br/><span class="tt-sub">도로 교통 (평소 같은 시간 대비 속도)</span><br/>→ ${escapeHtml(shape.directions.up || '상행')}: ${pct(m.upSpeed)}<br/>→ ${escapeHtml(shape.directions.down || '하행')}: ${pct(m.downSpeed)}`
        : ''
      line.bindTooltip(
        `<b>${escapeHtml(route)}번</b> ${escapeHtml(names.get(seq) || '')} 부근<br/>` +
          `→ ${escapeHtml(shape.directions.up || '상행')}: ${fmt(m.up)}<br/>` +
          `→ ${escapeHtml(shape.directions.down || '하행')}: ${fmt(m.down)}` +
          speedRows,
        { sticky: true },
      )
      line.on('click', () => emit('toggle', route)) // 고른 노선을 다시 누르면 선택 해제
      return line
    }

    // 정류장 구간마다, 그리고 묶음/혼자/줄 옮김(ramp)이 바뀌는 곳마다 조각으로 나눔 → 아래에서 겹 순서대로 그림
    shape.outbound.forEach((seg, i) => {
      const from = lane.idx[i]
      const to = Math.max(lane.idx[i + 1], from + 1)
      let cur = null
      let prev = from
      for (let k = from + 1; k <= to && k < lane.ll.length; k++) {
        if (!lane.keep[k]) continue
        const ramp = Math.max(lane.ramp[prev], lane.ramp[k])
        const alone = Math.min(lane.size[prev], lane.size[k]) === 1 && !ramp
        if (!cur || cur.ramp !== ramp || cur.alone !== alone) pieces.push((cur = { ramp, alone, active, dim, pts: [lane.ll[prev]], make: null }))
        cur.pts.push(lane.ll[k])
        if (!cur.make) {
          const c = cur
          c.make = () => segLine(c.pts, seg.seq)
        }
        prev = k
      }
    })
    if (sp?.size) {
      const segTier = (seq) => {
        const w = worstSpeed(merged.get(seq))
        return w == null ? 0 : speedTier(w, tiers.value)
      }
      bandItems.push({ route, lane, T: tierPerPoint(lane, shape.outbound.map((seg) => segTier(seg.seq))), dim, active })
    }
    lanes.flat(route).forEach((p) => bounds.push(p))

    if (active) {
      stopDraw = () => {
        for (const st of geo.stops.filter((s) => s.seq <= shape.turn)) {
          L.circleMarker(laneStops.get(route).get(st.seq) || [st.lat, st.lng], { pane: ROUTE_PANE, radius: 3.5, color: palette.value.ink2, weight: 1.5, fillColor: palette.value.panel, fillOpacity: 1 })
            .bindTooltip(`${escapeHtml(st.name)} (${st.seq})`)
            .addTo(routeLayer)
        }
      }
    }
  }

  // 도로 교통 띠: 노선 줄과 같은 좌표로 노선 칸 아래에. 줄 테두리보다 BAND_PAD씩 넓어 묶음 바깥에 띠가 보임.
  // 묶음(여러 노선이 나란히 가는 곳)은 같은 자리를 지나는 노선 중 가장 높은 단계로 맞춰 한 색 (줄마다 갈라져 상·하행처럼 보이지 않게)
  // 흐린 노선 → 단계 낮은 것 → 높은 것 순으로 위에. 테두리를 모두 그린 뒤 채움 (src/trafficBands.js)
  drawBands(L, bandLayer, bandRuns(unifyBundles(bandItems)), {
    pane: BAND_PANE,
    weight: lw.casing + BAND_PAD * 2,
    color: (b, kind) => (b.dim ? mixHex(BAND[b.tier][kind], palette.value.panel, DIM_BAND) : BAND[b.tier][kind]),
  })

  // 겹 순서: ① 묶음(띠): 모든 테두리 → 색 줄 (줄끼리 틈 없이 붙어 띠 하나처럼)
  //         ② 혼자 가는 구간  ③ 묶음에서 혼자 빠지거나 들어오는 줄 옮김: 맨 위 (교차하는 곳에서 갈라지는 노선이 보이게)
  //         선택한 노선은 각 겹 안에서 나중에(위에)
  const casingOf = (x, cap) => ({ color: x.dim ? mixHex(CASING, palette.value.panel, DIM_CASING) : CASING, weight: lw.casing, opacity: 1, interactive: false, ...round, ...(cap ? { lineCap: cap } : {}) })
  const group = (list, cap) => {
    for (const x of list) L.polyline(x.pts, casingOf(x, cap)).addTo(routeLayer)
    for (const x of list) x.make().addTo(routeLayer)
  }
  const ok = pieces.filter((x) => x.pts.length > 1)
  const byActive = (a, b) => a.active - b.active
  group(ok.filter((x) => !x.alone && x.ramp !== 1).sort((a, b) => (a.ramp ? 1 : 0) - (b.ramp ? 1 : 0) || byActive(a, b)))
  group(ok.filter((x) => x.alone).sort(byActive), 'butt')
  for (const x of ok.filter((x) => x.ramp === 1).sort(byActive)) group([x], 'butt')
  stopDraw?.()

  routeBounds = bounds
  drawHotspots()
  placeTags()
}

// ---- 혼잡 지점 (혼잡도 0.8 이상 구간 전부 = 제목의 "혼잡 구간 N곳"과 같은 기준) ----
// 서버의 hotspots는 노선마다 상위 5개뿐이라 지도와 제목 수가 어긋나므로 segments에서 직접 고름
// 하행 구간도 지도에 그린 상행 구간 자리로 옮기고, 같은 자리에 겹치면 한 점으로 묶고 구간 수는 더함
function hotspotsOf(route) {
  const r = props.overview?.routes.find((x) => x.route === route)
  const geo = props.geometries[route]
  if (!r || !geo) return []
  const shape = shapeOf(route)
  const order = new Map(shape.outbound.map((o, i) => [o.seq, i]))
  const stops = new Map(geo.stops.map((st) => [st.seq, st]))
  const bySeg = new Map()
  for (const x of r.segments || []) {
    if (x.congestion == null || x.congestion < HOT_CONGESTION) continue
    const seq = shape.mapTo.get(x.seq)
    const i = order.get(seq)
    const st = stops.get(x.seq)
    // 자리: 그 구간이 시작하는 정류장 (= 여기서 타서 다음 정류장까지 혼잡)
    const pos = i != null ? shape.outbound[i].coords[0] : st ? [st.lat, st.lng] : null
    if (!pos) continue
    const key = i ?? `x${x.seq}`
    const prev = bySeg.get(key)
    const count = (prev?.count ?? 0) + 1
    if (!prev || x.congestion > prev.congestion) bySeg.set(key, { route, seq, i: i ?? Infinity, pos, name: st?.name ?? '', congestion: x.congestion, count })
    else prev.count = count
  }
  return [...bySeg.values()].sort((a, b) => a.i - b.i)
}

// 같은 노선에서 이어진 혼잡 구간은 한 묶음 (예: 272번 연속 3정류장 → 점 하나)
function hotRuns(route) {
  const runs = []
  for (const h of hotspotsOf(route)) {
    const r = runs[runs.length - 1]
    if (r && h.i === r[r.length - 1].i + 1) r.push(h)
    else runs.push([h])
  }
  return runs
}

// 빨간 원 + 노선색 테두리(4px). 노선이 여럿이면 테두리를 그 수만큼 나눠 칠함 (12시 방향부터 시계 방향, 노선 번호 순)
// count > 1이면 묶인 혼잡 구간 수를 숫자로 (발표 화면처럼 마우스를 못 올려도 몇 곳인지 보이게)
function ringIcon(routes, pulse, count) {
  const R = 7.5
  const core = 3.8 // 테두리와 빨간 속 사이에 바탕색 틈을 둬 분홍·빨강 노선색도 구분
  const sw = 4
  const n = routes.length
  const half = R + sw / 2 + 1.5
  const gap = n > 1 ? 0.06 : 0
  // 노선 번호는 서버가 주는 값이라 CSS 변수 이름에 넣기 전에 숫자·영문만 남김
  const safe = (r) => String(r).replace(/[^0-9A-Za-z-]/g, '')
  const arcs = routes
    .map((r, k) => `<circle r="${R}" fill="none" style="stroke:var(--r${safe(r)}, var(--ink2))" stroke-width="${sw}" pathLength="${n}" stroke-dasharray="${n > 1 ? `${1 - gap} ${n - 1 + gap}` : '1 0'}" stroke-dashoffset="${-k}" transform="rotate(-90)"/>`)
    .join('')
  const size = half * 2
  const html =
    `<div class="hs-ring${pulse ? ' pulse' : ''}" style="width:${size}px;height:${size}px"><svg width="${size}" height="${size}" viewBox="${-half} ${-half} ${size} ${size}">` +
    `<circle r="${R + sw / 2 + 1}" style="fill:var(--panel)"/>${arcs}<circle r="${core}" style="fill:var(--c3)"/></svg>` +
    (count > 1 ? `<span class="hs-n">${count}</span>` : '') +
    '</div>'
  return L.divIcon({ className: '', html, iconSize: [size, size], iconAnchor: [size / 2, size / 2] })
}

const M_LAT = 110540
const M_LNG = 111320 * Math.cos((37.55 * Math.PI) / 180)
const meters = (a, b) => Math.hypot((a[0] - b[0]) * M_LAT, (a[1] - b[1]) * M_LNG)

// ① 노선마다 이어진 혼잡 구간을 한 묶음으로 ② 다른 노선 묶음과 정류장을 같이 쓰면 합침
// ③ 묶음이 화면에서 길면 HOT_SPAN_PX 반경씩 나눠 점을 여러 개로(축소하면 하나, 확대하면 나뉨)
// ④ 서로 다른 점이 화면에서 겹치면(HOT_MERGE_PX 안) 하나로. 깜빡임은 노선마다 가장 혼잡한 곳이 든 점만
function drawHotspots() {
  if (!map || !hotspotLayer) return
  hotspotLayer.clearLayers()
  hotMarks = []
  const items = []
  for (const r of props.overview?.routes || []) {
    const runs = hotRuns(r.route)
    if (!runs.length) continue
    const worst = runs.flat().reduce((a, b) => (b.congestion > a.congestion ? b : a))
    for (const run of runs) items.push({ route: r.route, spots: run, pulse: run.includes(worst), worst })
  }
  const parent = items.map((_, i) => i)
  const find = (i) => (parent[i] === i ? i : (parent[i] = find(parent[i])))
  for (let x = 0; x < items.length; x++)
    for (let y = x + 1; y < items.length; y++)
      if (items[x].route !== items[y].route && items[x].spots.some((h) => items[y].spots.some((g) => meters(h.pos, g.pos) < SAME_STOP_M))) parent[find(y)] = find(x)
  const byRoot = new Map()
  items.forEach((it, i) => {
    const k = find(i)
    if (!byRoot.has(k)) byRoot.set(k, [])
    byRoot.get(k).push(it)
  })
  const groups = []
  for (const its of byRoot.values()) {
    const pool = its.flatMap((it) => it.spots.map((h) => ({ h, it, p: map.latLngToLayerPoint(h.pos) })))
    while (pool.length) {
      const c = pool.reduce((a, b) => (b.h.congestion > a.h.congestion ? b : a))
      const take = pool.filter((x) => x.p.distanceTo(c.p) <= HOT_SPAN_PX)
      for (const x of take) pool.splice(pool.indexOf(x), 1)
      const byItem = new Map()
      for (const x of take) {
        if (!byItem.has(x.it)) byItem.set(x.it, [])
        byItem.get(x.it).push(x.h)
      }
      const parts = [...byItem].map(([it, hs]) => ({ route: it.route, spots: hs.sort((m, n) => m.i - n.i), pulse: it.pulse && hs.includes(it.worst) }))
      const near = groups.find((g) => g.p.distanceTo(c.p) <= HOT_MERGE_PX)
      if (near) near.items.push(...parts)
      else groups.push({ p: c.p, top: c.h, items: parts })
    }
  }
  const order = Object.keys(props.geometries).sort()
  const byOrder = (a, b) => order.indexOf(a.route) - order.indexOf(b.route)
  for (const g of groups) {
    const routes = [...new Set(g.items.map((it) => it.route))].sort((a, b) => order.indexOf(a) - order.indexOf(b))
    const pulse = g.items.some((it) => it.pulse)
    const count = g.items.reduce((n, it) => n + it.spots.reduce((m, h) => m + h.count, 0), 0)
    const tip = g.items
      .slice()
      .sort(byOrder)
      .map((it) => {
        const top = it.spots.reduce((a, b) => (b.congestion > a.congestion ? b : a))
        const nSeg = it.spots.reduce((m, h) => m + h.count, 0)
        const where =
          it.spots.length > 1
            ? `${escapeHtml(it.spots[0].name)} → ${escapeHtml(it.spots[it.spots.length - 1].name)} <small>연속 ${it.spots.length}정류장 · 혼잡 구간 ${nSeg}곳</small>`
            : `${escapeHtml(top.name)}${nSeg > 1 ? ` <small>(상·하행 ${nSeg}곳)</small>` : ''}`
        return `<span class="rno r${escapeHtml(it.route)}">${escapeHtml(it.route)}</span> ${where} · 최고 <b>${fmtCongestion(top.congestion)}</b>${it.pulse ? ' <small>(노선 최고)</small>' : ''}`
      })
      .join('<br/>')
    // 노선 하나뿐이면 그 노선 줄 위에, 여럿이면 묶음 가운데에
    const pos = routes.length === 1 ? laneStops.get(routes[0])?.get(g.top.seq) || g.top.pos : g.top.pos
    hotMarks.push(pos)
    L.marker(pos, { icon: ringIcon(routes, pulse, count), zIndexOffset: pulse ? 1100 : 1000 })
      .bindTooltip(`<b>혼잡 구간 ${count}곳</b> <small>(혼잡도 ${HOT_CONGESTION}~)</small><br/>${tip}`, { direction: 'top', offset: [0, -10] })
      .on('click', () => emit('select', g.top.route))
      .addTo(hotspotLayer)
  }
}

// ---- 돌발 표식 ----
const pad = (n) => String(n).padStart(2, '0')
const dayText = (s) => { const d = new Date(s); return `${d.getMonth() + 1}/${d.getDate()}` }
const dayOf = (s) => (s ? s.slice(0, 10) : '')
function when(s) {
  if (!s) return '-'
  const d = new Date(s)
  const hm = `${pad(d.getHours())}:${pad(d.getMinutes())}`
  return dayOf(s) === dayOf(props.traffic?.fetched_at) ? hm : `${d.getMonth() + 1}/${d.getDate()} ${hm}`
}

function popupHtml(i) {
  const hits = i.hits
    .map((h) => `<li><span class="rno r${escapeHtml(h.route)}">${escapeHtml(h.route)}</span><span>${h.stop ? `${h.stop.seq}번째 ${escapeHtml(h.stop.name)}` : '경로 위'} <span class="sm">· ${h.m ?? '-'}m</span></span></li>`)
    .join('')
  return `<div class="acc-pop"><h3>${escapeHtml(i.dtype_name || i.type_name)} <span class="sm">· ${i.hits.length}개 노선 경로</span></h3>
    <div>${escapeHtml(cleanInfo(i.info))}</div>
    <div class="when">${when(i.start)} 시작 → <b>${i.clear_time_unknown ? `${dayText(i.expected_clear)} (시각 미정)` : when(i.expected_clear)}</b> 해제 예정${i.overdue ? ' <b class="late">· 해제 예정 지남</b>' : ''}</div>
    <p class="sm">${escapeHtml(i.info)}</p>
    <ul>${hits}</ul>
    <p class="sm">배차는 바꾸지 않았습니다. 담당자 검토</p></div>`
}

const accMarkers = new Map()
let accOn = null
function drawIncidents() {
  if (!map) return
  accLayer.clearLayers()
  accMarkers.clear()
  if (!props.traffic || !layers.acc) return
  for (const i of incidents.value) {
    const m = L.marker([i.lat, i.lng], {
      pane: ACC_PANE,
      zIndexOffset: 2000,
      keyboard: true,
      title: `${i.dtype_name || i.type_name} 돌발`,
      icon: L.divIcon({
        className: '',
        iconSize: [34, 40],
        iconAnchor: [17, 41],
        popupAnchor: [0, -40],
        html: `<div class="acc ${accOn === i.acc_id ? 'on' : ''}"><span class="pin">${iconSvg(kindOf(i.type))}</span>${i.hits.length > 1 ? `<span class="cnt">${i.hits.length}</span>` : ''}</div>`,
      }),
    })
      .bindPopup(popupHtml(i), { maxWidth: 320, autoPanPadding: [40, 40], className: 'acc-popup' })
      .on('click', () => {
        markIncident(i.acc_id)
        emit('select-incident', i.acc_id)
      })
    m.addTo(accLayer)
    accMarkers.set(i.acc_id, m)
  }
}
function markIncident(id) {
  accOn = id
  accMarkers.forEach((mk, key) => mk.getElement()?.querySelector('.acc')?.classList.toggle('on', key === id))
}

// 패널에서 "지도에서 보기": 그 자리로 옮기고 팝업. 이미 그 자리면 바로 팝업
const FOCUS_ZOOM = 13.5
function focusIncidentOnMap() {
  if (props.focusIncident?.fromMap) return // 지도에서 표식을 누른 것: 이미 팝업이 열림
  const id = props.focusIncident?.id
  const i = incidents.value.find((x) => x.acc_id === id)
  if (!map || !i) return
  if (!layers.acc) layers.acc = true
  drawIncidents()
  markIncident(id)
  const open = () => accMarkers.get(id)?.openPopup()
  const here = map.getCenter().distanceTo([i.lat, i.lng]) < 30 && Math.abs(map.getZoom() - FOCUS_ZOOM) < 0.01
  userMoved = true
  if (here) return open()
  // 움직임 줄이기 설정이면 바로 옮김. 애니메이션이 끝나지 않으면(백그라운드 탭 등) 1초 뒤 바로 옮겨서 팝업
  if (window.matchMedia?.('(prefers-reduced-motion: reduce)').matches) {
    map.setView([i.lat, i.lng], FOCUS_ZOOM, { animate: false })
    return open()
  }
  let done = false
  const finish = () => {
    if (done) return
    done = true
    clearTimeout(timer)
    open()
  }
  const timer = setTimeout(() => {
    map.off('moveend', finish)
    map.setView([i.lat, i.lng], FOCUS_ZOOM, { animate: false })
    finish()
  }, 1000)
  map.once('moveend', finish)
  map.flyTo([i.lat, i.lng], FOCUS_ZOOM, { duration: 0.6 })
}

// 노선 전체가 패널에 꽉 차게 맞춤. 사용자가 직접 확대·이동한 뒤에는 그 화면을 유지
let routeBounds = []
let fitting = false
let userMoved = false
function fitRoutes() {
  if (!routeBounds.length) return
  fitting = true
  map.fitBounds(routeBounds, { padding: [34, 34], animate: false })
  fitting = false
}

// 노선 번호표: 처음 맞춘 화면에서 다른 노선·번호표와 가장 떨어진 지점을 노선별 기본 자리로 정함
// 확대·축소·이동해도 기본 자리에 고정. 화면 밖으로 나가거나 다른 번호표와 겹칠 때만 그 번호표를 옮기고,
// 다시 들어갈 수 있게 되면 기본 자리로 돌아옴. 혼잡 점과 합류·분기 지점은 가리지 않게 피함
const TAG_W = 60
const TAG_H = 24
const tagHomes = new Map()
const tagSpots = new Map()

// 번호표 후보 자리: 다른 노선과 함께 가지 않는 구간(mine)을 우선, 거기에 자리가 없으면 노선 전체(all)
function samplePath(route) {
  const lane = lanes.laneOf(route)
  if (!lane) return { mine: [], all: [] }
  const pick = (coords) => {
    const step = Math.max(1, Math.floor(coords.length / 80))
    return coords.filter((_, i) => i % step === 0)
  }
  return { mine: pick(lane.ll.filter((_, k) => lane.keep[k] && lane.size[k] === 1)), all: pick(lane.ll.filter((_, k) => lane.keep[k])) }
}

function placeTags() {
  if (!map || !tagLayer) return
  tagLayer.clearLayers()
  const size = map.getSize()

  const routes = Object.keys(props.geometries).sort()
  const toPts = (list) => list.map((ll) => ({ ll, p: map.latLngToContainerPoint(ll) }))
  const samples = new Map(routes.map((r) => [r, samplePath(r)]))
  const paths = new Map(routes.map((r) => [r, toPts(samples.get(r).mine)]))
  const fulls = new Map(routes.map((r) => [r, toPts(samples.get(r).all)]))
  const hots = hotMarks.map((ll) => map.latLngToContainerPoint(ll))
  const avoid = [...hots, ...nodeMarks.map((ll) => map.latLngToContainerPoint(ll))]
  // 혼잡 점(숫자 배지)을 가리는 자리는 피할 곳이 없을 때도 고르지 않음
  const onHot = (p) => hots.some((h) => Math.abs(h.x - p.x) < TAG_W / 2 + 12 && Math.abs(h.y - p.y) < TAG_H / 2 + 12)

  // 지도 안쪽, 확대 버튼·출처 표기·실시간 표시 상자를 가리지 않는 자리만 후보. 혼잡 점·합류 지점 가까이는 피함(피할 곳이 없으면 겹쳐도 표시)
  const box = props.traffic ? { w: 140, h: 70 } : { w: 0, h: 0 }
  const inside = (p) =>
    p.x > TAG_W / 2 + 4 && p.x < size.x - TAG_W / 2 - 4 && p.y > TAG_H / 2 + 4 && p.y < size.y - TAG_H / 2 - 24 && !(p.x < 60 && p.y < 90) &&
    !(p.x > size.x - box.w && p.y < box.h)
  const clear = (p) => !avoid.some((h) => Math.abs(h.x - p.x) < TAG_W / 2 + TAG_AVOID_PX && Math.abs(h.y - p.y) < TAG_H / 2 + TAG_AVOID_PX)
  const usable = (p) => inside(p) && clear(p)
  // 새 자리를 고를 때는 여유를 두고, 이미 있는 자리는 실제로 겹칠 때만 옮김 (자주 움직이지 않게)
  const clashes = (a, b, gap = 6) => Math.abs(a.x - b.x) < TAG_W + gap && Math.abs(a.y - b.y) < TAG_H + gap
  const dist = (a, b) => Math.hypot(a.x - b.x, a.y - b.y)
  const stay = (ll, placedSoFar) => {
    if (!ll) return null
    const p = map.latLngToContainerPoint(ll)
    return usable(p) && !placedSoFar.some((q) => clashes(p, q, 0)) ? { ll, p } : null
  }

  const placed = []
  // 자리를 고를 수 있는 곳이 적은 노선부터 (먼저 놓인 번호표가 그 노선의 몇 안 되는 자리를 차지하지 않게)
  const room = (r) => fulls.get(r).filter((c) => inside(c.p) && !onHot(c.p)).length
  const byRoom = [...routes].sort((a, b) => room(a) - room(b) || (a < b ? -1 : 1))
  for (const route of byRoom) {
    // 혼자 가는 구간 → 노선 전체 → (피할 곳이 없으면) 혼잡 점만 피해서 → 화면 안 아무 데나.
    // 각 단계에서 다른 번호표와 겹치지 않는 자리를 먼저
    const tiers = [
      paths.get(route).filter((c) => usable(c.p)),
      fulls.get(route).filter((c) => usable(c.p)),
      fulls.get(route).filter((c) => inside(c.p) && !onHot(c.p)),
      fulls.get(route).filter((c) => inside(c.p)),
    ]
    const free = (list) => list.filter((c) => !placed.some((q) => clashes(c.p, q)))
    // 혼잡 점(숫자)을 가리는 것이 번호표끼리 겹치는 것보다 나쁨 → 혼잡 점을 피하는 단계(1~3)를 다 본 뒤에만 4단계
    const order = [free(tiers[0]), free(tiers[1]), free(tiers[2]), tiers[2], free(tiers[3]), tiers[3]]
    let candidates = order.find((t) => t.length) || []
    if (!candidates.length) continue // 이 노선이 화면 밖

    let spot = stay(tagHomes.get(route), placed) || stay(tagSpots.get(route), placed)

    if (!spot) {
      const others = routes.filter((r) => r !== route).flatMap((r) => fulls.get(r))
      let best = -Infinity
      for (const c of candidates) {
        const fromLines = Math.min(60, ...others.map((o) => dist(c.p, o.p)))
        const fromTags = Math.min(160, ...placed.map((q) => dist(c.p, q)))
        const fromMarks = Math.min(90, ...avoid.map((h) => dist(c.p, h)))
        const score = fromLines * 2 + fromTags + fromMarks * 3 - (placed.some((q) => clashes(c.p, q)) ? 10000 : 0) - (onHot(c.p) ? 5000 : 0)
        if (score > best) {
          best = score
          spot = c
        }
      }
    }

    if (!tagHomes.has(route)) tagHomes.set(route, spot.ll)
    tagSpots.set(route, spot.ll)
    placed.push(spot.p)
    const active = route === props.selected
    L.marker(spot.ll, {
      icon: L.divIcon({
        className: '',
        html: `<div class="rno route-tag r${escapeHtml(route)} ${active ? 'on' : ''}">${busSvg(14)}${escapeHtml(route)}</div>`,
        iconSize: [TAG_W, TAG_H],
        iconAnchor: [TAG_W / 2, TAG_H / 2],
      }),
      zIndexOffset: active ? 900 : 800,
    })
      .on('click', () => emit('toggle', route)) // 고른 노선 번호표를 다시 누르면 선택 해제
      .addTo(tagLayer)
  }
}

// 길안내 경로: 타는 구간을 점선으로, 승차·환승·도착 지점과 현재 위치를 표시
function drawGuide() {
  if (!map || !guideLayer) return
  guideLayer.clearLayers()
  const option = props.guide?.options?.[props.guide?.index ?? 0]
  const walkOnly = !option && props.guide?.walk_only ? props.guide : null
  if (!option && !walkOnly) return
  const points = []
  const pin = (lat, lng, kind, html, tip) =>
    L.marker([lat, lng], {
      icon: L.divIcon({ className: '', html: `<div class="gpin ${kind}">${html}</div>`, iconSize: [28, 28], iconAnchor: [14, 14] }),
      zIndexOffset: 1200,
    })
      .bindTooltip(tip)
      .addTo(guideLayer)

  const user = props.guide.user
  if (user) {
    pin(user.lat, user.lng, 'me', '', '현재 위치')
    points.push([user.lat, user.lng])
  }
  if (walkOnly) {
    // 걸어가기: 버스 구간이 없으므로 출발·도착 지점과 그 사이(직선)를 표시 (이슈 #22)
    const { origin, destination } = walkOnly
    const from = user ?? origin
    const line = [[from.lat, from.lng], [destination.lat, destination.lng]]
    L.polyline(line, { color: palette.value.panel, weight: 9, opacity: 0.95 }).addTo(guideLayer)
    L.polyline(line, { color: palette.value.accent, weight: 4, opacity: 1, dashArray: '6 8', lineCap: 'round' }).addTo(guideLayer)
    if (!user) pin(origin.lat, origin.lng, 'board', '출발', `<b>출발</b><br/>${escapeHtml(origin.stop)}`)
    pin(destination.lat, destination.lng, 'end', '도착', `<b>도착</b><br/>${escapeHtml(destination.stop)}`)
    points.push(...line)
  }
  const legs = option?.legs ?? []
  // 걷는 구간(직선): 버스 구간보다 가는 점선. 어디서 어디까지 몇 m·몇 분인지는 선에 마우스를 올리면 보임
  const walkLine = (from, to, meters, minutes) => {
    const line = [[from.lat, from.lng], [to.lat, to.lng]]
    L.polyline(line, { color: palette.value.panel, weight: 7, opacity: 0.95 }).addTo(guideLayer)
    L.polyline(line, { color: palette.value.ink, weight: 3, opacity: 1, dashArray: '2 7', lineCap: 'round' })
      .bindTooltip(`걷기 약 ${Number(meters)}m${minutes ? ` · 약 ${Number(minutes)}분` : ''}`, { sticky: true })
      .addTo(guideLayer)
    points.push(...line)
  }
  const dest = props.guide.destination
  legs.forEach((leg, i) => {
    // 타러 가는 걷기: 첫 구간은 현재 위치(없으면 출발 정류장)에서, 갈아탈 때는 앞 구간에서 내린 정류장에서
    const start = i ? legs[i - 1].alight : (user ?? props.guide.origin)
    if (leg.walk_m && start?.lat != null) walkLine(start, leg.board, leg.walk_m, leg.board_walk_min)
    // 서버가 준 정류장 좌표를 쓰고(전체 노선), 없으면 화면이 가진 노선 좌표에서 뽑음
    const stops = props.geometries[leg.route]?.stops ?? []
    const line = leg.path?.length
      ? leg.path
      : stops.filter((s) => s.seq >= leg.board.seq && s.seq <= leg.alight.seq).map((s) => [s.lat, s.lng])
    if (line.length > 1) {
      L.polyline(line, { color: palette.value.panel, weight: 9, opacity: 0.95, smoothFactor: 0 }).addTo(guideLayer)
      L.polyline(line, { color: palette.value.accent, weight: 5, opacity: 1, dashArray: '1 9', lineCap: 'round', smoothFactor: 0 }).addTo(guideLayer)
    }
    const last = i === legs.length - 1
    // 내려서 도착지까지 더 걷는 경로는 내린 정류장을 '하차', 도착지를 '도착'으로 따로 표시
    const walksOn = last && leg.exit_walk_m && dest?.lat != null
    pin(leg.board.lat, leg.board.lng, 'board', busSvg(18), `<b>${escapeHtml(leg.route)}번 승차</b><br/>${escapeHtml(leg.board.name)}`)
    if (walksOn) {
      pin(leg.alight.lat, leg.alight.lng, 'xfer', '하차', `<b>${escapeHtml(leg.route)}번 하차</b><br/>${escapeHtml(leg.alight.name)}`)
      walkLine(leg.alight, dest, leg.exit_walk_m, leg.exit_walk_min)
      pin(dest.lat, dest.lng, 'end', '도착', `<b>도착</b><br/>${escapeHtml(dest.stop)}`)
    } else {
      pin(leg.alight.lat, leg.alight.lng, last ? 'end' : 'xfer', last ? '도착' : '환승', `<b>${last ? '도착' : `${escapeHtml(leg.route)}번 하차 · 환승`}</b><br/>${escapeHtml(leg.alight.name)}`)
    }
    points.push(...line, [leg.board.lat, leg.board.lng], [leg.alight.lat, leg.alight.lng])
  })
  if (points.length) {
    fitting = true
    map.fitBounds(points, { padding: [44, 44], animate: false, maxZoom: walkOnly ? 17 : 15 })
    fitting = false
    userMoved = true // 길안내 화면을 유지 (패널 크기를 바꿔도 전체 노선으로 되돌리지 않음)
  }
}

// 키 없이 쓸 수 있는 회색 배경지도 (노선 색이 잘 보이도록) - Esri Canvas, 야간은 어두운 지도
const ESRI = 'https://server.arcgisonline.com/ArcGIS/rest/services/Canvas'
const tileUrl = (part) => `${ESRI}/World_${isNight.value ? 'Dark' : 'Light'}_Gray_${part}/MapServer/tile/{z}/{y}/{x}`
let baseTiles = null
let labelTiles = null
let resizeObserver = null

// 테마를 바꿀 때 setUrl은 쓰지 않음: 소수 확대 상태에서 재요청하면 10.5 같은 없는 확대값으로 타일을 요청함
function setTiles() {
  baseTiles?.remove()
  labelTiles?.remove()
  // 서울 기준 Esri 밝은 배경과 지명 층은 확대 13까지만 있고, 14부터는 "Map data not yet available" 이미지만 옴.
  // maxNativeZoom: 그 이상 확대하면 13 타일을 늘려서 표시 (어두운 배경은 16까지 있음)
  const LAST_REAL_ZOOM = 13
  baseTiles = L.tileLayer(tileUrl('Base'), {
    attribution: 'Tiles &copy; Esri &mdash; Esri, HERE, Garmin, &copy; OpenStreetMap contributors',
    maxZoom: 16,
    maxNativeZoom: isNight.value ? 16 : LAST_REAL_ZOOM,
  }).addTo(map)
  labelTiles = L.tileLayer(tileUrl('Reference'), { maxZoom: 16, maxNativeZoom: LAST_REAL_ZOOM }).addTo(map)
}

// 줄 간격·원호·혼잡 점 묶음·띠 굵기는 화면 px 기준이라 확대·축소가 끝나면 다시 그림 (선 모양 자체는 고정이라 흔들리지 않음)
const onZoomEnd = () => draw()

onMounted(() => {
  // zoomSnap을 잘게 해야 정수 확대에 묶이지 않고 패널에 꽉 차게 맞음
  map = L.map(el.value, { zoomControl: true, preferCanvas: false, zoomSnap: 0.25, zoomDelta: 1 }).setView([37.5665, 126.978], 12)
  map.on('dragstart zoomstart', () => {
    if (!fitting) userMoved = true
  })
  // 칸 순서(아래 → 위): 도로 교통 띠 385 → 노선 선 390 → overlayPane 400(길안내) → … → 돌발 표식 640
  map.createPane(BAND_PANE).style.zIndex = 385
  map.createPane(ROUTE_PANE).style.zIndex = 390
  map.createPane(ACC_PANE).style.zIndex = 640
  setTiles()
  bandLayer = L.layerGroup().addTo(map)
  routeLayer = L.layerGroup().addTo(map)
  hotspotLayer = L.layerGroup().addTo(map)
  tagLayer = L.layerGroup().addTo(map)
  accLayer = L.layerGroup().addTo(map)
  guideLayer = L.layerGroup().addTo(map)
  map.on('moveend resize', placeTags)
  map.on('zoomend', onZoomEnd)
  draw()
  drawIncidents()
  drawGuide()
  // 패널 크기를 바꾸면 지도도 다시 맞춤
  resizeObserver = new ResizeObserver(() => {
    if (!map) return
    map.invalidateSize({ animate: false })
    if (!userMoved) fitRoutes()
  })
  resizeObserver.observe(el.value)
})

watch(() => [props.geometries, props.overview, props.selected, props.traffic, layers.band], draw)
watch(() => [props.traffic, layers.acc], drawIncidents)
watch(() => props.focusIncident, focusIncidentOnMap)
watch(() => props.guide, drawGuide)
watch(isNight, () => {
  setTiles()
  draw()
  drawGuide()
})

onBeforeUnmount(() => {
  resizeObserver?.disconnect()
  // 확대 애니메이션 중에 패널을 닫아도 다시 그리기·번호표 계산이 호출되지 않게 먼저 해제
  map?.off('moveend resize', placeTags)
  map?.off('zoomend', onZoomEnd)
  map?.remove()
  map = null
})
</script>

<style>
.mapwrap { position: relative; flex: 1; min-height: 0; display: flex; }
.map { width: 100%; flex: 1; min-height: 0; }
.route-tag { width: 60px; height: 24px; font-size: 13px; line-height: 20px; padding: 0; cursor: pointer; display: flex; align-items: center; justify-content: center; gap: 3px; color: var(--rc, var(--ink)); }
.route-tag.on { color: var(--on); }
/* 길안내 지점 표시 */
.gpin { width: 28px; height: 28px; border-radius: 50%; display: grid; place-items: center; font-size: 10px; font-weight: 700; border: 2px solid var(--panel); background: var(--ink); color: var(--panel); box-shadow: 0 1px 4px rgba(0, 0, 0, 0.35); }
.gpin.board { background: var(--accent); color: var(--on); }
.gpin.xfer { background: var(--panel); color: var(--ink); border-color: var(--ink); }
.gpin.me { width: 16px; height: 16px; margin: 6px; background: var(--baseline, #1668a8); border: 3px solid var(--panel); }
.legend { display: flex; flex-direction: column; gap: 1px; padding: 3px 8px; border-top: 1px solid var(--line); font-size: 10px; line-height: 1.35; color: var(--ink2); flex: none; }
.lg-row { display: flex; flex-wrap: wrap; gap: 1px 10px; align-items: center; }
.legend span { display: inline-flex; align-items: center; gap: 4px; white-space: nowrap; }
.legend small { color: var(--ink3); font-size: 9px; }
.legend .lg-t { font-weight: 600; color: var(--ink); }
.legend .lg-sep { width: 1px; height: 10px; background: var(--line); }
.legend .chip { width: 8px; height: 8px; }
/* 혼잡 지점: 빨간 원 + 노선색 테두리 + 묶인 구간 수 */
.hs-ring { position: relative; border-radius: 50%; }
.hs-ring svg { display: block; overflow: visible; }
.hs-ring.pulse { animation: hs-pulse 1.6s infinite; }
@keyframes hs-pulse {
  0% { box-shadow: 0 0 0 0 rgba(208, 59, 59, 0.55); }
  70% { box-shadow: 0 0 0 12px rgba(208, 59, 59, 0); }
  100% { box-shadow: 0 0 0 0 rgba(208, 59, 59, 0); }
}
@media (prefers-reduced-motion: reduce) { .hs-ring.pulse { animation: none; } }
.hs-n {
  position: absolute; left: 62%; top: -7px; min-width: 15px; height: 15px; padding: 0 3px; box-sizing: border-box;
  background: var(--c3); color: #fff; border: 1.5px solid var(--panel); border-radius: 8px;
  font: 700 10px/12px var(--mono, inherit); text-align: center; pointer-events: none;
}
.lg-ring {
  display: inline-block; width: 11px; height: 11px; border-radius: 50%;
  background: radial-gradient(circle, var(--c3) 0 3px, var(--panel) 3px 3.7px, transparent 3.7px), conic-gradient(var(--r143) 0 50%, var(--r272) 50% 100%);
}
/* 도로 교통 띠 견본: 주간·야간 같은 색 (MapView BAND와 같은 값) */
.tband-chip { display: inline-block; width: 16px; height: 8px; border-radius: 4px; }
.tband-chip.t1 { background: #facc15; box-shadow: inset 0 0 0 1px #ca8a04; }
.tband-chip.t2 { background: #f97316; box-shadow: inset 0 0 0 1px #c2410c; }
.tband-chip.t3 { background: #b91c1c; box-shadow: inset 0 0 0 1px #7f1d1d; }
.band-g { display: inline-block; width: 16px; height: 8px; border-radius: 4px; background: linear-gradient(90deg, #facc15 0 33%, #f97316 33% 66%, #b91c1c 66%); position: relative; flex: none; }
.band-g::after { content: ''; position: absolute; left: 0; right: 0; top: 3px; height: 2px; background: var(--c0); }
.acc-g { width: 14px; height: 14px; border-radius: 4px; background: var(--ink); color: var(--panel); display: inline-grid; place-items: center; flex: none; }
.acc-g svg { width: 10px; height: 10px; display: block; }
/* 실시간 표시 상자 */
.layers { position: absolute; top: 8px; right: 8px; z-index: 800; display: flex; flex-direction: column; gap: 0; background: var(--panel); border: 1px solid var(--line); border-radius: 8px; padding: 3px 4px; box-shadow: var(--shadow, 0 2px 8px rgba(0, 0, 0, 0.15)); }
.layers .lt { font-size: 10px; color: var(--ink3); padding: 1px 4px 0; }
.layers label { display: flex; align-items: center; gap: 6px; font-size: 11px; padding: 2px 4px; border-radius: 5px; cursor: pointer; white-space: nowrap; }
.layers label:hover { background: var(--panel2); }
.layers input { accent-color: var(--accent); margin: 0; width: 13px; height: 13px; }
.layers .n { margin-left: auto; padding-left: 6px; font-family: var(--mono); color: var(--ink3); font-size: 10px; }
@media (max-width: 820px) { .layers label { min-height: 40px; } }
/* 돌발 표식 */
.acc { position: relative; width: 34px; height: 40px; }
.acc .pin { position: absolute; left: 0; top: 0; width: 34px; height: 34px; border-radius: 10px; background: var(--ink); color: var(--panel); display: grid; place-items: center; border: 2px solid var(--panel); box-shadow: 0 2px 6px rgba(0, 0, 0, 0.35); }
.acc .pin::after { content: ''; position: absolute; left: 50%; bottom: -7px; width: 10px; height: 10px; background: var(--ink); border-right: 2px solid var(--panel); border-bottom: 2px solid var(--panel); transform: translateX(-50%) rotate(45deg); z-index: -1; }
.acc .cnt { position: absolute; right: -8px; top: -7px; min-width: 18px; height: 18px; border-radius: 9px; padding: 0 4px; background: var(--accent-fill, var(--accent)); color: var(--on-accent, var(--on)); font: 600 11px/14px var(--mono); text-align: center; border: 2px solid var(--panel); }
.acc.on .pin { outline: 3px solid var(--accent); outline-offset: 1px; }
.acc-popup .leaflet-popup-content-wrapper, .acc-popup .leaflet-popup-tip { background: var(--panel); color: var(--ink); }
.acc-popup .leaflet-popup-content { margin: 12px 14px; width: 280px !important; font-size: 12px; line-height: 1.5; }
.acc-pop h3 { margin: 0 0 2px; font-size: 13px; }
.acc-pop .when { color: var(--ink2); }
.acc-pop ul { list-style: none; margin: 8px 0 0; padding: 8px 0 0; border-top: 1px solid var(--line); display: grid; gap: 4px; }
.acc-pop li { display: flex; gap: 8px; align-items: center; }
.acc-pop .rno { min-width: 38px; height: 20px; font-size: 11px; display: inline-flex; align-items: center; justify-content: center; }
.acc-pop p { margin: 6px 0 0; }
.tt-sub { color: var(--ink3); font-size: 11px; }
.acc-pop .late { color: var(--c2); }
</style>
