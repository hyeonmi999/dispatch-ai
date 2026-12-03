// 노선 지도 "도로 교통 띠" 조각 계산 (Leaflet 없이 계산만 → tests/trafficBands.test.mjs)
//
// 1) 노선 줄의 점마다 단계(0 = 띠 없음, 1·2·3 = 조금 느림·느림·매우 느림)를 정류장 구간 단계로 채움
// 2) 묶음(여러 노선이 나란히 가는 간선) 위의 점은 같은 간선·같은 자리(u)를 지나는 다른 노선 점의 단계 중
//    가장 높은 것으로 맞춤 → 한 도로가 줄마다 다른 색으로 갈라져 상·하행처럼 보이지 않게.
//    정류장 구간 단위가 아니라 점 단위라 구간 일부만 묶인 곳, 묶음에서 갈라진 뒤에도 번지거나 빠지지 않음
// 3) 같은 단계가 이어지는 점을 한 선으로. 단계가 바뀌는 곳은 줄이기 전 점까지 넣어 노선마다 같은 자리에서 바뀜
//
// lane: routeLanes.laneOf(route) 결과 { ll, keep, remap, idx, edge, u }

// 다른 노선 점을 찾을 때 그 노선이 간선 위에 있는 범위 밖으로 이만큼(m)까지는 끝 점 단계를 씀
const EDGE_TOL_M = 20

// 정류장 구간 i(lane.idx[i] ~ lane.idx[i + 1])의 단계를 그 구간 점에 채움. 경계 점은 다음 구간 단계
export function tierPerPoint(lane, segTiers) {
  const n = lane.ll.length
  const T = new Uint8Array(n)
  segTiers.forEach((t, i) => {
    const a = lane.idx[i]
    const b = lane.idx[i + 1]
    if (a == null || b == null) return
    for (let j = a; j <= Math.max(b, a + 1) && j < n; j++) T[j] = t || 0
  })
  return T
}

const usable = (lane, j) => !!lane.keep[j] || lane.remap?.[j] === j

// 간선 위 자리 x에서 가장 가까운 점의 단계 (L: [u, 단계] u 오름차순)
function tierAt(L, x) {
  if (!L.length || x < L[0][0] - EDGE_TOL_M || x > L[L.length - 1][0] + EDGE_TOL_M) return 0
  let lo = 0
  let hi = L.length - 1
  while (lo < hi) {
    const mid = (lo + hi) >> 1
    if (L[mid][0] < x) lo = mid + 1
    else hi = mid
  }
  const k = lo > 0 && Math.abs(L[lo - 1][0] - x) <= Math.abs(L[lo][0] - x) ? lo - 1 : lo
  return L[k][1]
}

// items: [{ route, lane, T }] → 각 item.U (묶음 점은 함께 가는 노선 중 가장 높은 단계)
export function unifyBundles(items) {
  const byEdge = new Map()
  for (const it of items) {
    const { edge, u } = it.lane
    if (!edge) continue
    for (let j = 0; j < edge.length; j++) {
      const e = edge[j]
      if (!e || u[j] == null || !usable(it.lane, j)) continue
      let m = byEdge.get(e)
      if (!m) byEdge.set(e, (m = new Map()))
      let L = m.get(it.route)
      if (!L) m.set(it.route, (L = []))
      L.push([u[j], it.T[j]])
    }
  }
  for (const m of byEdge.values()) for (const L of m.values()) L.sort((a, b) => a[0] - b[0])
  for (const it of items) {
    const U = Uint8Array.from(it.T)
    const { edge, u } = it.lane
    if (edge)
      for (let j = 0; j < U.length; j++) {
        const m = edge[j] && byEdge.get(edge[j])
        if (!m || u[j] == null) continue
        for (const [route, L] of m) {
          if (route === it.route) continue
          const t = tierAt(L, u[j])
          if (t > U[j]) U[j] = t
        }
      }
    it.U = U
  }
  return items
}

// items: [{ route, lane, T, U?, dim, active }] → [{ route, tier, dim, active, pts, capStart, capEnd }] (점 2개 이상만)
// capStart·capEnd: 그 끝이 띠의 진짜 끝(띠 없음·노선 끝)인지. 다른 단계와 맞닿는 끝은 둥글게 하지 않음
// (둥근 끝이 옆 단계 띠 위로 반원처럼 튀어나와, 묶음 폭이 바뀌는 곳에서 혹처럼 보이므로)
export function bandRuns(items) {
  const out = []
  for (const it of items) {
    const { ll, keep, remap } = it.lane
    const U = it.U || it.T
    const pt = (j) => ll[usable(it.lane, j) ? j : remap[j]]
    let run = null
    for (let j = 0; j < U.length; j++) {
      const t = U[j]
      const changed = j > 0 && t !== U[j - 1]
      if (changed) {
        if (run) {
          run.pts.push(pt(j)) // 앞 조각은 바뀌는 점까지 (다음 조각과 한 칸 겹쳐 틈 없음)
          run.capEnd = !t
        }
        run = null
      }
      if (!t) continue
      if (!run) {
        const capStart = !changed || !U[j - 1]
        out.push((run = { route: it.route, tier: t, dim: !!it.dim, active: !!it.active, pts: changed && !capStart ? [pt(j - 1)] : [], capStart, capEnd: true }))
      }
      if (keep[j] || changed || !run.pts.length) run.pts.push(pt(j))
    }
  }
  return out.filter((r) => r.pts.length > 1)
}

// 그리는 순서: 흐린 노선 띠 먼저. 같은 묶음 안에서는 테두리를 모두 그린 뒤 채움을 그림
// (단계가 바뀌는 곳·줄끼리 맞닿는 곳에 다른 조각의 테두리 둥근 끝이 검은 호로 보이지 않게). 채움은 낮은 단계 → 높은 단계
export function drawOrder(runs) {
  const groups = [runs.filter((r) => r.dim), runs.filter((r) => !r.dim)]
  return groups.map((g) => ({
    edges: [...g].sort((a, b) => a.active - b.active || a.tier - b.tier),
    fills: [...g].sort((a, b) => a.tier - b.tier || a.active - b.active),
  }))
}

// 띠 그리기 (Leaflet L을 받아서): 몸통은 평평한 끝(butt), 진짜 끝만 원으로 둥글게.
// color(b, 'edge' | 'fill') → 색 (흐린 노선은 투명도 대신 바탕색과 섞은 불투명 색: 겹친 곳이 더 진해지지 않게)
export function drawBands(L, layer, runs, { pane, weight, color }) {
  const line = (b, kind, w) => L.polyline(b.pts, { pane, color: color(b, kind), weight: w, opacity: 1, interactive: false, lineCap: 'butt', lineJoin: 'round', smoothFactor: 0 }).addTo(layer)
  const cap = (b, kind, w) => {
    const ends = [b.capStart && b.pts[0], b.capEnd && b.pts[b.pts.length - 1]].filter(Boolean)
    for (const p of ends) L.circleMarker(p, { pane, radius: w / 2, stroke: false, fill: true, fillColor: color(b, kind), fillOpacity: 1, interactive: false }).addTo(layer)
  }
  for (const g of drawOrder(runs)) {
    for (const b of g.edges) line(b, 'edge', weight + 2), cap(b, 'edge', weight + 2)
    for (const b of g.fills) line(b, 'fill', weight), cap(b, 'fill', weight)
  }
}
