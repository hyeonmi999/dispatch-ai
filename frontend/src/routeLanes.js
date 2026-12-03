// 노선 지도 "나란한 줄" 그리기 (이슈 #47 ② 채택, LOOM 방식)
//
// 1) 노선 쌍마다 같은 도로를 함께 달리는 구간을 찾아(SHARE_TOL m 안, 같은 방향, MIN_SHARE m 이상) 노선마다
//    "함께 가는 노선 묶음"으로 나눔 → 묶음이 같은 구간 = 간선
// 2) 간선마다 노선이 갈라지는 쪽(왼쪽·오른쪽)과 이웃 간선의 순서를 보고 교차가 가장 적은 줄 순서를 고름 (노선 5개라 모든 순서를 따짐)
// 3) 줄 위치는 이웃 간선과 맞춰 고정(다른 노선이 빠져도 계속 가는 노선은 그대로), 바뀌는 곳은 갈라지는 지점에서만 짧게 옮김
// 4) 선 모양은 기준 배율(REF_Z)에서 한 번만 다듬고(굴곡 펴기·짧은 선분 합치기) 모든 배율에 같이 씀 → 확대·축소해도 흔들리지 않음.
//    꺾이는 곳 원호와 줄 간격만 지금 배율 화면 px로 다시 계산
//
// 사용: const lanes = createRouteLanes(() => map, () => props.geometries, shapeOf)
//       lanes.laneOf(route) → { ll: [LatLng], keep, idx(정류장 자리), size(그 점의 묶음 노선 수), ramp, s }


// ---- 설정값 (모두 여기서만 바꿈) ----
// 함께 가는 구간 찾기 (m)
const SAMPLE = 5 // 노선 좌표를 이 간격으로 찍어 비교
const SHARE_TOL = 18 // 같은 도로의 양방향 차로·중앙버스차로처럼 이 거리 안에서 나란히 가면 같은 길로 봄
const SHARE_COS = 0.8 // 진행 방향이 이만큼 나란해야(또는 정반대) 같은 길
const MIN_SHARE = 50 // 이보다 짧게 스치는 곳(교차로)은 함께 가는 것으로 보지 않음
const GAP_FILL = 25 // 함께 가다 이보다 짧게 끊기면(정류장 진입로) 이어 붙임
const MIN_RUN = 30 // 이보다 짧은 묶음 구간은 이웃 구간에 붙임
const CELL = 50 // 가까운 선분 찾기 격자 크기
// 선 다듬기: 기준 배율(REF_Z) 화면 px에서 한 번만 → 모든 배율에 같이 씀 (확대·축소해도 선 모양이 그대로)
const REF_Z = 15
const TIER_LANE = { [REF_Z]: 6 } // 기준 배율의 줄 간격(px): 합류 갈고리 자르기 기준
const TIER = { [REF_Z]: { tol: 5, minSeg: 6, radius: 18 } } // 굴곡 펴기 폭, 짧은 선분 합치기, 기본 원호
// 줄 그리기 (지금 배율 화면 px)
const TRANS_PX = 22 // 묶음끼리 이어질 때 줄 위치를 옮기는 길이
const RAD_M = 45 // 꺾이는 곳 원호 반지름(땅 위 m)
const DECAY_PX = 36 // 묶음에서 꺾여 빠진 노선이 자기 도로 가운데로 돌아가는 길이
const DECAY_STRAIGHT_PX = 110 // 곧게 이어 빠지면 더 길게(계단처럼 보이지 않게)
const LOOP_PX = 60 // 꺾이는 곳 안쪽 줄의 자기 교차를 찾는 범위

export function createRouteLanes(getMap, getGeometries, shapeOf) {
  // map은 그릴 때마다 지금 지도를 씀 (만들 때는 아직 없음)
  const map = new Proxy({}, { get: (_, k) => { const m = getMap(); const v = m[k]; return typeof v === 'function' ? v.bind(m) : v } })
  const M_LAT = 110540
  const M_LNG = 111320 * Math.cos((37.55 * Math.PI) / 180)
  const toM = ([a, b]) => [b * M_LNG, a * M_LAT]
  const toLL = ([x, y]) => [y / M_LAT, x / M_LNG]

  function cumOf(pts) {
    const c = [0]
    for (let k = 1; k < pts.length; k++) c.push(c[k - 1] + Math.hypot(pts[k][0] - pts[k - 1][0], pts[k][1] - pts[k - 1][1]))
    return c
  }
  function projOn(p, pts, cum, k) {
    const [ax, ay] = pts[k - 1]
    const [bx, by] = pts[k]
    const dx = bx - ax
    const dy = by - ay
    const l2 = dx * dx + dy * dy || 1
    const t = Math.max(0, Math.min(1, ((p[0] - ax) * dx + (p[1] - ay) * dy) / l2))
    return { d: Math.hypot(p[0] - ax - t * dx, p[1] - ay - t * dy), s: cum[k - 1] + t * (cum[k] - cum[k - 1]), k }
  }
  function gridOf(pts) {
    const g = new Map()
    for (let k = 1; k < pts.length; k++) {
      const x0 = Math.floor(Math.min(pts[k - 1][0], pts[k][0]) / CELL)
      const x1 = Math.floor(Math.max(pts[k - 1][0], pts[k][0]) / CELL)
      const y0 = Math.floor(Math.min(pts[k - 1][1], pts[k][1]) / CELL)
      const y1 = Math.floor(Math.max(pts[k - 1][1], pts[k][1]) / CELL)
      for (let x = x0; x <= x1; x++) for (let y = y0; y <= y1; y++) {
        const key = `${x},${y}`
        if (!g.has(key)) g.set(key, [])
        g.get(key).push(k)
      }
    }
    return g
  }
  function nearestOn(p, line) {
    const cx = Math.floor(p[0] / CELL)
    const cy = Math.floor(p[1] / CELL)
    let best = null
    for (let x = cx - 1; x <= cx + 1; x++) for (let y = cy - 1; y <= cy + 1; y++) {
      for (const k of line.grid.get(`${x},${y}`) || []) {
        const q = projOn(p, line.pts, line.cum, k)
        if (!best || q.d < best.d) best = q
      }
    }
    return best
  }
  function pointAt(pts, cum, s) {
    let lo = 1
    let hi = pts.length - 1
    while (lo < hi) {
      const mid = (lo + hi) >> 1
      if (cum[mid] < s) lo = mid + 1
      else hi = mid
    }
    const k = lo
    const t = Math.max(0, Math.min(1, (s - cum[k - 1]) / (cum[k] - cum[k - 1] || 1)))
    const dx = pts[k][0] - pts[k - 1][0]
    const dy = pts[k][1] - pts[k - 1][1]
    const l = Math.hypot(dx, dy) || 1
    return { k, p: [pts[k - 1][0] + dx * t, pts[k - 1][1] + dy * t], t: [dx / l, dy / l] }
  }
  // 선 위 s0 → s1 (s1 < s0이면 거꾸로)의 꼭짓점들
  function sliceLine(pts, cum, s0, s1) {
    const rev = s1 < s0
    const [lo, hi] = rev ? [s1, s0] : [s0, s1]
    const A = pointAt(pts, cum, lo)
    const B = pointAt(pts, cum, hi)
    const out = [A.p]
    for (let k = A.k; k < B.k; k++) out.push(pts[k])
    out.push(B.p)
    return rev ? out.reverse() : out
  }
  // 잠깐 되돌아가는 짧은 꺾임(정류장 진입로, 선을 이어 붙인 곳)을 뺌 → 줄을 옆으로 밀 때 화살표 모양 뾰족점이 생기지 않게
  function dropSpikes(list, get = (v) => v) {
    let changed = true
    while (changed && list.length > 2) {
      changed = false
      for (let k = 1; k < list.length - 1; k++) {
        const a = get(list[k - 1])
        const b = get(list[k])
        const c = get(list[k + 1])
        const u = [b[0] - a[0], b[1] - a[1]]
        const v = [c[0] - b[0], c[1] - b[1]]
        const lu = Math.hypot(u[0], u[1])
        const lv = Math.hypot(v[0], v[1])
        if (lu < 0.3 || lv < 0.3 || ((u[0] * v[0] + u[1] * v[1]) / (lu * lv) < -0.5 && Math.min(lu, lv) < 12)) {
          list.splice(k, 1)
          changed = true
          break
        }
      }
    }
    return list
  }
  function permutations(arr) {
    if (arr.length <= 1) return [arr]
    return arr.flatMap((x, i) => permutations([...arr.slice(0, i), ...arr.slice(i + 1)]).map((p) => [x, ...p]))
  }

  let net = null
  function network() {
    if (net?.geos === getGeometries()) return net
    const order = Object.keys(getGeometries()).sort()
    const R = new Map()
    // 1) 원본 좌표
    for (const route of order) {
      const shape = shapeOf(route)
      const raw = []
      const starts = [] // 구간(정류장)마다 시작 좌표
      for (const o of shape.outbound) {
        const pts = o.coords.map(toM)
        if (pts.length) starts.push(pts[0])
        for (const q of pts) {
          const z = raw[raw.length - 1]
          if (!z || Math.hypot(z[0] - q[0], z[1] - q[1]) >= 0.05) raw.push(q)
        }
      }
      dropSpikes(raw)
      if (raw.length < 2) continue
      const cum = cumOf(raw)
      const total = cum[cum.length - 1]
      const line = { pts: raw, cum, grid: gridOf(raw) }
      const seqs = [...shape.outbound.map((o) => o.seq), shape.turn]
      // 정류장 자리 = 그 구간 시작 좌표를 (앞 정류장보다 뒤쪽에서) 선에 내린 곳. 점을 지운 뒤에 계산해야 번호가 밀리지 않음
      const at = new Map()
      let prevS = 0
      let kk = 1
      seqs.forEach((seq, i) => {
        if (i >= starts.length) {
          at.set(seq, total)
          return
        }
        let best = null
        for (let k = kk; k < raw.length; k++) {
          const q = projOn(starts[i], raw, cum, k)
          if (q.s < prevS - 1e-6) continue
          if (!best || q.d < best.d) best = q
          if (best.d < 0.5 || cum[k - 1] - (best?.s ?? 0) > 600) break
        }
        const sv = best ? best.s : prevS
        at.set(seq, sv)
        prevS = sv
        kk = best ? best.k : kk
      })
      const samples = []
      for (let sv = 0; sv < total; sv += SAMPLE) samples.push(sv)
      samples.push(total)
      const sp = samples.map((sv) => pointAt(raw, cum, sv))
      R.set(route, { route, raw, cum, total, line, seqs, at, samples, sp, share: new Map() })
    }
    const routes = [...R.values()]

    // 2) 노선 쌍마다 함께 가는 구간 (한쪽에서 찾고 다른 쪽은 끝점을 내려 맞춤 → 양쪽이 같은 구간을 봄)
    for (let i = 0; i < routes.length; i++)
      for (let j = i + 1; j < routes.length; j++) {
        const a = routes[i]
        const b = routes[j]
        const n = a.samples.length
        const hit = a.sp.map((x) => {
          const q = nearestOn(x.p, b.line)
          if (!q || q.d > SHARE_TOL) return false
          const bt = pointAt(b.raw, b.cum, q.s).t
          return Math.abs(bt[0] * x.t[0] + bt[1] * x.t[1]) > SHARE_COS
        })
        // 짧은 끊김은 메우고(정류장 진입 등), 짧게 스치는 곳(교차로)은 뺌
        const runsOf = (v) => {
          const out = []
          for (let k = 0; k < n; ) {
            let e = k
            while (e + 1 < n && v[e + 1] === v[k]) e++
            out.push([k, e, v[k]])
            k = e + 1
          }
          return out
        }
        for (const [k0, k1, val] of runsOf(hit)) if (!val && k0 > 0 && k1 < n - 1 && a.samples[k1] - a.samples[k0] < GAP_FILL) for (let k = k0; k <= k1; k++) hit[k] = true
        for (const [k0, k1, val] of runsOf(hit)) {
          if (!val) continue
          const sa0 = a.samples[k0]
          const sa1 = a.samples[k1]
          if (sa1 - sa0 < MIN_SHARE) continue
          const pb0 = nearestOn(a.sp[k0].p, b.line)
          const pb1 = nearestOn(a.sp[k1].p, b.line)
          if (!pb0 || !pb1) continue
          if (!a.share.has(b.route)) a.share.set(b.route, [])
          if (!b.share.has(a.route)) b.share.set(a.route, [])
          a.share.get(b.route).push([sa0, sa1])
          b.share.get(a.route).push([Math.min(pb0.s, pb1.s), Math.max(pb0.s, pb1.s)])
        }
      }

    // 3) 노선마다 점별 묶음 → 같은 묶음이 이어지는 구간(run). 아주 짧은 구간은 이웃에 붙임
    for (const r of routes) {
      const keyAt = r.samples.map((sv) => {
        const S = [r.route]
        for (const [q, ivs] of r.share) if (ivs.some(([x, y]) => sv >= x - SAMPLE / 2 && sv <= y + SAMPLE / 2)) S.push(q)
        return S.sort((x, y) => order.indexOf(x) - order.indexOf(y)).join(',')
      })
      let runs = []
      for (let k = 0; k < keyAt.length; ) {
        let e = k
        while (e + 1 < keyAt.length && keyAt[e + 1] === keyAt[k]) e++
        runs.push({ k0: k, k1: e, key: keyAt[k] })
        k = e + 1
      }
      const len = (x) => r.samples[x.k1] - r.samples[x.k0] + SAMPLE
      for (;;) {
        let w = -1
        runs.forEach((x, i) => {
          if (runs.length > 1 && len(x) < MIN_RUN && (w < 0 || len(x) < len(runs[w]))) w = i
        })
        if (w < 0) break
        const pv = runs[w - 1]
        const nx = runs[w + 1]
        const to = !nx || (pv && len(pv) >= len(nx)) ? pv : nx
        to.k0 = Math.min(to.k0, runs[w].k0)
        to.k1 = Math.max(to.k1, runs[w].k1)
        runs.splice(w, 1)
        const merged = []
        for (const x of runs) {
          const z = merged[merged.length - 1]
          if (z && z.key === x.key) z.k1 = x.k1
          else merged.push(x)
        }
        runs = merged
      }
      r.runs = runs.map((x, i) => ({
        S: x.key.split(','),
        a: i === 0 ? 0 : (r.samples[x.k0 - 1] + r.samples[x.k0]) / 2,
        b: i === runs.length - 1 ? r.total : (r.samples[x.k1] + r.samples[x.k1 + 1]) / 2,
      }))
    }

    // 4) 간선: 묶음이 같고 대표 노선(묶음의 첫 노선) 위에서 겹치는 구간끼리 하나로
    const edges = []
    for (const r of routes)
      for (const run of r.runs) {
        if (run.S.length < 2) continue
        const c = R.get(run.S[0])
        let ca = run.a
        let cb = run.b
        if (c !== r) {
          ca = nearestOn(pointAt(r.raw, r.cum, run.a).p, c.line)?.s ?? 0
          cb = nearestOn(pointAt(r.raw, r.cum, run.b).p, c.line)?.s ?? 0
        }
        run.c = c
        run.ca = ca
        run.cb = cb
        run.sign = cb >= ca ? 1 : -1
        const lo = Math.min(ca, cb)
        const hi = Math.max(ca, cb)
        const key = run.S.join(',')
        let e = edges.find((x) => x.key === key && Math.min(x.hi, hi) - Math.max(x.lo, lo) > 0.3 * Math.min(x.hi - x.lo, hi - lo))
        if (!e) edges.push((e = { key, c, lo, hi, members: new Map(), base: 0 }))
        e.lo = Math.min(e.lo, lo)
        e.hi = Math.max(e.hi, hi)
        e.members.set(r.route, run)
        run.edge = e
      }

    // 5) 줄 순서: 노선 쌍마다 '함께 가다 실제로 갈라지는 곳'(앞쪽·뒤쪽)에서 어느 쪽으로 빠지는지 봄
    //    → 같이 가는 여러 간선에서 같은 갈림 지점을 보므로 순서가 일관됨. 앞뒤가 엇갈리면(꼭 건너야 하면)
    //    아래 노선 번호 노선의 진행 방향 기준 '들어오는 쪽 갈림'에서 한 번만 건너게 앞쪽 관계를 조금 더 중시
    const SPLIT_LOOK = 40
    const relAt = (A, B, split, dir) => {
      const O = pointAt(A.raw, A.cum, split)
      const t = [O.t[0] * dir, O.t[1] * dir]
      const q = nearestOn(O.p, B.line)
      if (!q) return { v: 0, w: 1 }
      const tb = pointAt(B.raw, B.cum, q.s).t
      const bdir = tb[0] * t[0] + tb[1] * t[1] >= 0 ? 1 : -1
      // 갈라진 뒤 어느 쪽으로 가는지: 가까이서 차이가 안 나면(완만한 Y자) 더 멀리 봄
      let la = 0
      let lb = 0
      let pa0 = O.p
      let pb0 = O.p
      for (const D of [SPLIT_LOOK, 80, 150, 300, 600]) {
        const pa = pointAt(A.raw, A.cum, Math.max(0, Math.min(A.total, split + dir * D))).p
        const pb = pointAt(B.raw, B.cum, Math.max(0, Math.min(B.total, q.s + bdir * D))).p
        la = t[0] * (pa[1] - O.p[1]) - t[1] * (pa[0] - O.p[0])
        lb = t[0] * (pb[1] - O.p[1]) - t[1] * (pb[0] - O.p[0])
        pa0 = pa
        pb0 = pb
        if (Math.abs(la - lb) >= Math.max(3, D * 0.12)) break
      }
      if (Math.abs(la - lb) < 3) return { v: 0, w: 1 }
      const rel = la > lb ? -1 : 1 // 보는 방향 기준 A가 왼쪽이면 -1
      // 꼭 한 번 건너야 하는 쌍이면 어디서 건널지: 갈라질 때 '작은 무리'(혼자 빠지는 쪽)가 꺾여 나가는 곳에서 건너면 깔끔한 X자,
      // 작은 무리가 곧게 가고 큰 무리가 꺾이는 곳(모퉁이 안쪽)에서 건너면 얕게 겹쳐 지저분 → 그곳은 건너지 않게 무게를 줌
      const sizeAt = (Rr, sv) => (Rr.runs?.find((x) => sv >= x.a && sv <= x.b)?.S.length ?? 1)
      const na = sizeAt(A, Math.max(0, Math.min(A.total, split + dir * 30)))
      const nb = sizeAt(B, Math.max(0, Math.min(B.total, q.s + bdir * 30)))
      // 갈라진 뒤 진행 방향과 이루는 각 (0 = 곧게, 90 = 직각, 180 = 되돌아감)
      const ang = (pp) => {
        const v = [pp[0] - O.p[0], pp[1] - O.p[1]]
        const c = (v[0] * t[0] + v[1] * t[1]) / (Math.hypot(v[0], v[1]) || 1)
        return (Math.acos(Math.max(-1, Math.min(1, c))) * 180) / Math.PI
      }
      const angA = ang(pa0)
      const angB = ang(pb0)
      // 건너는 비용: 혼자(작은 무리) 빠지는 쪽이 직각 가깝게 꺾여 나가면 깔끔한 X자 → 싸게,
      // 비스듬히(20~60도) 빠지거나 되돌아가면(120도 넘게) 얕게 겹치거나 고리처럼 보임 → 비싸게
      let w = 1
      const small = na < nb ? angA : na > nb ? angB : Math.max(angA, angB)
      const big = na < nb ? angB : na > nb ? angA : Math.min(angA, angB)
      if (small >= 60 && small <= 120) w = 0.5
      else if (small > 120) w = 1.5
      else if (small >= 20) w = 1.5
      else if (big > 30) w = 1.6
      return { v: dir > 0 ? rel : -rel, w } // A의 진행 방향 기준으로
    }
    for (const e of edges) {
      const ms = [...e.members.keys()]
      const rel = new Map() // "a|b" → { ahead, behind } (간선 방향 기준, -1 = a가 왼쪽)
      for (const x of ms)
        for (const y of ms) {
          if (order.indexOf(x) >= order.indexOf(y)) continue
          const A = R.get(x)
          const B = R.get(y)
          const run = e.members.get(x)
          const mid = (run.a + run.b) / 2
          const ivs = A.share.get(y) || []
          const I = ivs.find(([u, v]) => mid >= u - 1 && mid <= v + 1) || ivs.reduce((m, iv) => (!m || Math.abs((iv[0] + iv[1]) / 2 - mid) < Math.abs((m[0] + m[1]) / 2 - mid) ? iv : m), null)
          if (!I) continue
          const sg = run.sign
          const ah = relAt(A, B, I[1], 1)
          const bh = relAt(A, B, I[0], -1)
          rel.set(`${x}|${y}`, { ahead: sg * ah.v, behind: sg * bh.v, wa: ah.w * 1.01, wb: bh.w })
        }
      let best = null
      let bestCost = Infinity
      for (const perm of permutations(ms)) {
        let cost = 0
        for (let i = 0; i < perm.length; i++)
          for (let j = i + 1; j < perm.length; j++) {
            const [x, y] = order.indexOf(perm[i]) < order.indexOf(perm[j]) ? [perm[i], perm[j]] : [perm[j], perm[i]]
            const xLeft = x === perm[i]
            const r2 = rel.get(`${x}|${y}`)
            if (!r2) continue
            const bad = (v) => (v === -1 && !xLeft) || (v === 1 && xLeft)
            cost += bad(r2.ahead) * r2.wa + bad(r2.behind) * r2.wb
          }
        if (cost < bestCost - 1e-9) {
          bestCost = cost
          best = perm
        }
      }
      e.order = best
      e.relMap = rel
      }
    // 5-2) 간선끼리 이어 보며 순서를 다시 고름 (LOOM의 노드 비용):
    //   두 노선이 함께 가다 갈라지는/만나는 끝 = 위 relAt 비용, 함께 계속 가는데 이웃 간선과 좌우가 바뀌면 = 띠 안에서 줄이 서로 건너는 비용(SWAP)
    //   → 곧게 가는 노선과 꺾는 무리가 모퉁이에서 겹치게 건너는 대신, 다른 노선이 빠져 줄이 비는 곳에서 깔끔하게 건너게
    const SWAP = 1.2
    const sideOf = (e, perm, x, y) => {
      // x가 y의 왼쪽이면(x의 진행 방향 기준) true
      const ix = perm.indexOf(x)
      const iy = perm.indexOf(y)
      return (ix < iy) === (e.members.get(x).sign > 0)
    }
      const neighbor = (e, x, d) => {
      // 노선 x를 따라 e의 앞(d=1)·뒤(d=-1) 구간
      const r = R.get(x)
      const i = r.runs.indexOf(e.members.get(x))
      return r.runs[i + d] || null
    }
    const costOf = (e, perm) => {
      let c = 0
      const ms = [...e.members.keys()]
      for (const x of ms)
        for (const y of ms) {
          if (order.indexOf(x) >= order.indexOf(y)) continue
          const xl = sideOf(e, perm, x, y)
          const r2 = e.relMap.get(`${x}|${y}`)
          for (const d of [1, -1]) {
            const nb = neighbor(e, x, d)
            if (nb?.edge && nb.edge.members.has(y)) {
              // 함께 계속 감: 이웃 간선 순서와 좌우가 다르면 건넘
              if (sideOf(nb.edge, nb.edge.order, x, y) !== xl) c += SWAP / 2
            } else if (r2) {
              // 여기서 둘이 갈라지거나 만남
              const v = d > 0 ? r2.ahead : r2.behind
              const w = d > 0 ? r2.wa : r2.wb
              if ((v === -1 && !xl) || (v === 1 && xl)) c += w
            }
          }
        }
      return c
    }
    for (let it = 0; it < 12; it++) {
      let changed = false
      for (const e of edges) {
        let best = e.order
        let bc = costOf(e, e.order)
        for (const perm of permutations([...e.members.keys()])) {
          const c = costOf(e, perm)
          if (c < bc - 1e-9) {
            bc = c
            best = perm
          }
        }
        if (best !== e.order) {
          e.order = best
          changed = true
        }
        e.cost = bc
      }
      if (!changed) break
    }
    for (const e of edges) e.lane = new Map(e.order.map((rt, i) => [rt, (e.order.length - 1) / 2 - i])) // + = 왼쪽

    // 6) 줄 위치 맞추기: 앞뒤 간선에서 같은 노선이 같은 자리에 오도록 간선마다 전체를 옆으로 옮김 (중간값)
    for (const r of routes) {
      const shared = r.runs.filter((x) => x.edge)
      shared.forEach((x, i) => {
        x.prevShared = shared[i - 1] || null
        x.nextShared = shared[i + 1] || null
      })
    }
    const offOf = (run, rt) => run.sign * (run.edge.base + run.edge.lane.get(rt))
    for (let it = 0; it < 40; it++)
      for (const e of edges) {
        const cands = []
        for (const [rt, run] of e.members)
          for (const nb of [run.prevShared, run.nextShared]) if (nb && nb.edge !== e) cands.push(run.sign * offOf(nb, rt) - e.lane.get(rt))
        // 후보 중 하나를 그대로 고름(평균을 내면 1/4칸씩 어긋나 모든 노선이 조금씩 꺾임)
        e.base = cands.length ? cands.reduce((m, c) => (cands.reduce((t, d) => t + Math.abs(d - c), 0) < cands.reduce((t, d) => t + Math.abs(d - m), 0) - 1e-9 ? c : m), cands[0]) : 0
      }

    // 7) 노선마다 그릴 선(간선 구간은 대표 노선의 좌표를 그대로 써서 줄이 정확히 나란함)과 구간별 줄 위치
    const byRoute = new Map()
    for (const r of routes) {
      // 혼자 가는 구간은 도로 위 그대로(0), 묶음 안에서만 옆으로 → 합류·분기 지점에서만 줄을 옮김
      for (const run of r.runs) run.off = run.edge ? offOf(run, r.route) : 0
      const verts = []
      const push = (p, sv, run) => {
        const z = verts[verts.length - 1]
        if (z && Math.hypot(z.p[0] - p[0], z.p[1] - p[1]) < 0.3) return
        verts.push({ p, s: Math.max(sv, z ? z.s : 0), run })
      }
      for (const run of r.runs) {
        if (!run.edge || run.c === r) {
          const pts = sliceLine(r.raw, r.cum, run.a, run.b)
          const cc = cumOf(pts)
          pts.forEach((p, k) => push(p, run.a + cc[k], run))
        } else {
          const pts = sliceLine(run.c.raw, run.c.cum, run.ca, run.cb)
          const cc = cumOf(pts)
          const scale = (run.b - run.a) / (cc[cc.length - 1] || 1)
          pts.forEach((p, k) => push(p, run.a + cc[k] * scale, run))
        }
      }
      // 정류장 자리를 꼭짓점으로 넣음 (정류장 점·구간 색 경계가 같은 꼭짓점을 씀)
      const vs = dropSpikes(verts, (v) => v.p)
      const stopV = []
      for (const seq of r.seqs) {
        const sa = r.at.get(seq)
        let k = vs.findIndex((v) => v.s >= sa - 1e-6)
        if (k < 0) k = vs.length - 1
        else if (k > 0 && Math.abs(vs[k].s - sa) >= 0.5) {
          const A = vs[k - 1]
          const B = vs[k]
          const t = Math.max(0, Math.min(1, (sa - A.s) / (B.s - A.s || 1)))
          vs.splice(k, 0, { p: [A.p[0] + (B.p[0] - A.p[0]) * t, A.p[1] + (B.p[1] - A.p[1]) * t], s: sa, run: A.run })
        }
        stopV.push(k)
      }
      // 줄 위치가 바뀌는 곳 (구간 경계)
      const turns = []
      for (let i = 1; i < r.runs.length; i++) {
        const A = r.runs[i - 1]
        const B = r.runs[i]
        // 합류(혼자→묶음)는 묶음 안쪽 뒤로, 분기(묶음→혼자)는 묶음 안쪽 앞으로, 묶음끼리는 가운데로 옮김 (모퉁이에 걸치면 갈고리가 생김)
        const place = !A.edge && B.edge ? 1 : A.edge && !B.edge ? -1 : 0
        if (Math.abs(A.off - B.off) > 1e-6) turns.push({ s: B.a, from: A.off, to: B.off, place, rank: Math.min(A.S.length, B.S.length) })
      }
      const flat = vs.map((v) => toLL(v.p))
      byRoute.set(r.route, {
        route: r.route,
        vs,
        stopV,
        turns,
        runs: r.runs,
        raw: r,
        stopArcs: r.seqs.map((seq) => r.at.get(seq)),
        seqs: r.seqs,
        flat,
        size: vs.map((v) => v.run.S.length),
      })
    }
    net = { geos: getGeometries(), byRoute, edges }
    return net
  }

  // 줄 간격·굵기(화면 px). 색 줄은 간격보다 1px 가늘게 → 같은 색 노선이 붙어도 사이에 테두리색 1px 구분선이 보임
  const laneWidths = () => {
    // 확대 단계에 따라 끊김 없이 바뀜 (단계마다 굵기가 툭 바뀌면 확대·축소할 때 선이 들썩임)
    const z = map.getZoom()
    const lane = Math.max(4, Math.min(6.5, 4 + (z - 12) * 0.7))
    return { lane, line: lane - 1.2, casing: lane + 2 }
  }
  // Douglas–Peucker (화면 좌표, 끝점 유지)
  function dpPx(P, tol) {
    const n = P.length
    if (n < 3) return P.map((_, k) => k)
    const keep = new Uint8Array(n)
    keep[0] = keep[n - 1] = 1
    const stack = [[0, n - 1]]
    while (stack.length) {
      const [i, j] = stack.pop()
      const ax = P[i].x, ay = P[i].y
      const dx = P[j].x - ax, dy = P[j].y - ay
      const l2 = dx * dx + dy * dy || 1
      let best = -1
      let bd = tol
      for (let k = i + 1; k < j; k++) {
        const t = Math.max(0, Math.min(1, ((P[k].x - ax) * dx + (P[k].y - ay) * dy) / l2))
        const d = Math.hypot(P[k].x - ax - t * dx, P[k].y - ay - t * dy)
        if (d > bd) {
          bd = d
          best = k
        }
      }
      if (best > 0) {
        keep[best] = 1
        stack.push([i, best], [best, j])
      }
    }
    const out = []
    for (let k = 0; k < n; k++) if (keep[k]) out.push(k)
    return out
  }
  // 꺾이는 꼭짓점을 원호로 (원호가 이웃 선분의 절반을 넘지 않게). 점마다 s(노선 위 거리)는 사이값으로
  function filletPx(V, R) {
    // 꼭짓점마다 원하는 접선 길이 → 한 선분을 양 끝 꼭짓점이 나눠 쓸 때 넘치면 비율대로 줄임 (급한 꺾임도 가능한 한 크게 둥글게)
    const want = V.map((B, i) => {
      if (i === 0 || i === V.length - 1) return 0
      const A = V[i - 1], C = V[i + 1]
      const ux = B.x - A.x, uy = B.y - A.y, vx = C.x - B.x, vy = C.y - B.y
      const lu = Math.hypot(ux, uy), lv = Math.hypot(vx, vy)
      if (lu < 1e-6 || lv < 1e-6) return 0
      const th = Math.acos(Math.max(-1, Math.min(1, (ux * vx + uy * vy) / (lu * lv))))
      if (th < (12 * Math.PI) / 180) return 0
      return Math.min((typeof R === 'function' ? R(B) : R) * Math.tan(th / 2), 1e6)
    })
    const segL = V.map((B, i) => (i ? Math.hypot(B.x - V[i - 1].x, B.y - V[i - 1].y) : 0))
    const tan = want.map((w, i) => {
      if (!w) return 0
      const fit = (len, a, b) => (a + b > len * 0.95 ? (len * 0.95 * a) / (a + b) : a)
      return Math.min(fit(segL[i], w, want[i - 1]), fit(segL[i + 1], w, want[i + 1]))
    })
    const out = [V[0]]
    for (let i = 1; i < V.length - 1; i++) {
      const A = V[i - 1], B = V[i], C = V[i + 1]
      const ux = B.x - A.x, uy = B.y - A.y, vx = C.x - B.x, vy = C.y - B.y
      const lu = Math.hypot(ux, uy), lv = Math.hypot(vx, vy)
      if (lu < 1e-6 || lv < 1e-6) continue
      const cos = (ux * vx + uy * vy) / (lu * lv)
      const th = Math.acos(Math.max(-1, Math.min(1, cos))) // 꺾이는 각
      if (!tan[i]) {
        out.push(B)
        continue
      }
      const t = tan[i]
      const r = t / Math.tan(th / 2)
      const P0 = { x: B.x - (ux / lu) * t, y: B.y - (uy / lu) * t, s: B.s - (B.s - A.s) * (t / lu) }
      const P1 = { x: B.x + (vx / lv) * t, y: B.y + (vy / lv) * t, s: B.s + (C.s - B.s) * (t / lv) }
      // 원의 중심: P0에서 꺾이는 쪽으로 r
      const turn = Math.sign(ux * vy - uy * vx) || 1
      const nx = (-uy / lu) * turn, ny = (ux / lu) * turn
      const cx = P0.x + nx * r, cy = P0.y + ny * r
      const a0 = Math.atan2(P0.y - cy, P0.x - cx)
      const steps = Math.max(2, Math.ceil(th / ((8 * Math.PI) / 180)))
      for (let k = 0; k <= steps; k++) {
        const f = k / steps
        const a = a0 + turn * th * f
        out.push({ x: cx + Math.cos(a) * r, y: cy + Math.sin(a) * r, s: P0.s + (P1.s - P0.s) * f, run: B.run })
      }
    }
    out.push(V[V.length - 1])
    return out
  }
  const smooth = (t) => t * t * (3 - 2 * t)
  function mergeShort(V, MERGE) {
      for (let guard = 0; guard < 5000; guard++) {
        let bi = -1
        let bl = Infinity
        for (let i = 1; i < V.length - 2; i++) {
          const l = Math.hypot(V[i + 1].x - V[i].x, V[i + 1].y - V[i].y)
          if (l < MERGE && l < bl) {
            // 곧게 이어지는 짧은 선분은 그대로(합칠 꺾임이 없음)
            const P0 = V[i - 1], A = V[i], B = V[i + 1], P3 = V[i + 2]
            const u = [A.x - P0.x, A.y - P0.y], w = [P3.x - B.x, P3.y - B.y]
            const cos = (u[0] * w[0] + u[1] * w[1]) / ((Math.hypot(...u) * Math.hypot(...w)) || 1)
            if (cos > 0.995) continue
            bl = l
            bi = i
          }
        }
        if (bi < 0) break
        const P0 = V[bi - 1], A = V[bi], B = V[bi + 1], P3 = V[bi + 2]
        const r1 = [A.x - P0.x, A.y - P0.y]
        const r2 = [P3.x - B.x, P3.y - B.y]
        const den = r1[0] * r2[1] - r1[1] * r2[0]
        let X = { x: (A.x + B.x) / 2, y: (A.y + B.y) / 2 }
        if (Math.abs(den) > 1e-9) {
          const t = ((B.x - P0.x) * r2[1] - (B.y - P0.y) * r2[0]) / den
          const cand = { x: P0.x + r1[0] * t, y: P0.y + r1[1] * t }
          // 만나는 점이 너무 멀면(거의 나란한 선) 가운데 점으로
          if (Math.hypot(cand.x - X.x, cand.y - X.y) < Math.max(3 * bl, MERGE)) X = cand
        }
        V.splice(bi, 2, { x: X.x, y: X.y, s: (A.s + B.s) / 2, n: Math.max(A.n, B.n), alone: A.alone && B.alone })
      }
    return V
  }
  // 노선 중심선(tier 배율 px). 묶음 구간은 묶음 중심선을 같이 씀
  let geomCache = null
  function centerOf(nr, zt = REF_Z) {
    if (geomCache?.zt !== zt || geomCache?.net !== net) geomCache = { zt, net, edges: new Map(), routes: new Map() }
    if (geomCache.routes.has(nr)) return geomCache.routes.get(nr)
    const T = TIER[zt]
    const proj = (q) => map.project(toLL(q), zt)
    const edgeGeom = (e) => {
      if (geomCache.edges.has(e)) return geomCache.edges.get(e)
      const raw = sliceLine(e.c.raw, e.c.cum, e.lo, e.hi).map(proj)
      const G = mergeShort(dpPx(raw, T.tol).map((k) => ({ ...raw[k], s: 0, n: 1 })), T.radius * 1.5).map((q) => ({ x: q.x, y: q.y }))
      const cum = [0]
      for (let k = 1; k < G.length; k++) cum.push(cum[k - 1] + Math.hypot(G[k].x - G[k - 1].x, G[k].y - G[k - 1].y))
      const g = { G, cum, L: cum[cum.length - 1] }
      geomCache.edges.set(e, g)
      return g
    }
    const subPx = (G, cum, d0, d1) => {
      const rev = d1 < d0
      const [lo, hi] = rev ? [d1, d0] : [d0, d1]
      const at = (d) => {
        let k = 1
        while (k < G.length - 1 && cum[k] < d) k++
        const t = Math.max(0, Math.min(1, (d - cum[k - 1]) / (cum[k] - cum[k - 1] || 1)))
        return { k, p: { x: G[k - 1].x + (G[k].x - G[k - 1].x) * t, y: G[k - 1].y + (G[k].y - G[k - 1].y) * t } }
      }
      const A = at(lo)
      const B = at(hi)
      const out = [A.p]
      for (let k = A.k; k < B.k; k++) out.push(G[k])
      out.push(B.p)
      return rev ? out.reverse() : out
    }
    const V = []
    const laneT = TIER_LANE[zt]
    const distTo = (q, G) => {
      let d = Infinity
      for (let i = 1; i < G.length; i++) {
        const a = G[i - 1], b = G[i]
        const dx = b.x - a.x, dy = b.y - a.y, l2 = dx * dx + dy * dy || 1
        const t = Math.max(0, Math.min(1, ((q.x - a.x) * dx + (q.y - a.y) * dy) / l2))
        d = Math.min(d, Math.hypot(q.x - a.x - t * dx, q.y - a.y - t * dy))
      }
      return d
    }
    nr.runs.forEach((run, ri) => {
      let piece
      if (run.edge) {
        const g = edgeGeom(run.edge)
        const span = run.edge.hi - run.edge.lo || 1
        piece = subPx(g.G, g.cum, ((run.ca - run.edge.lo) / span) * g.L, ((run.cb - run.edge.lo) / span) * g.L)
      } else {
        let raw = sliceLine(nr.raw.raw, nr.raw.cum, run.a, run.b).map(proj)
        // 묶음에 들어가기 직전·빠진 직후, 혼자 가는 쪽 원래 좌표가 띠 안에서 맴도는 부분(교차로 안 갈고리)은 버림
        // → 띠 가장자리 밖의 점에서 묶음 선으로 바로 이어지고, 그 모서리는 원호로 둥글게
        const prevE = nr.runs[ri - 1]?.edge
        const nextE = nr.runs[ri + 1]?.edge
        if (prevE) {
          const G = edgeGeom(prevE).G
          const trim = laneT * (prevE.members.size / 2 + 1)
          let c = 0
          while (c < raw.length - 2 && distTo(raw[c], G) < trim) c++
          raw = raw.slice(c)
        }
        if (nextE) {
          const G = edgeGeom(nextE).G
          const trim = laneT * (nextE.members.size / 2 + 1)
          let c = raw.length
          while (c > 2 && distTo(raw[c - 1], G) < trim) c--
          raw = raw.slice(0, c)
        }
        piece = dpPx(raw, T.tol).map((k) => raw[k])
      }
      const pl = [0]
      for (let k = 1; k < piece.length; k++) pl.push(pl[k - 1] + Math.hypot(piece[k].x - piece[k - 1].x, piece[k].y - piece[k - 1].y))
      const L = pl[pl.length - 1] || 1
      piece.forEach((q, k) => {
        const z2 = V[V.length - 1]
        if (z2 && Math.hypot(z2.x - q.x, z2.y - q.y) < 0.5) return
        V.push({ x: q.x, y: q.y, s: Math.max(run.a + ((run.b - run.a) * pl[k]) / L, z2 ? z2.s : 0), n: run.S.length, alone: !run.edge })
      })
    })
    // 이어 붙인 곳의 짧은 되돌아감 제거 → 짧은 선분 합치기 → 꺾이는 곳 원호
    for (let i = 1; i < V.length - 1; ) {
      const A = V[i - 1], B = V[i], C = V[i + 1]
      const ux = B.x - A.x, uy = B.y - A.y, vx = C.x - B.x, vy = C.y - B.y
      const lu = Math.hypot(ux, uy), lv = Math.hypot(vx, vy)
      if (lu > 1e-6 && lv > 1e-6 && (ux * vx + uy * vy) / (lu * lv) < -0.5 && Math.min(lu, lv) < 12) V.splice(i, 1)
      else i++
    }
    // 짧은 선분(원호가 들어갈 자리보다 짧음)은 앞뒤 선을 연장해 만나는 점 하나로 합침
    // → 계단·작은 V자·교차로 안 갈고리가 꼭짓점 하나가 되고, 그 꼭짓점을 큰 원호로 둥글게
    mergeShort(V, T.radius * 1.5)
    const g = { V }
    geomCache.routes.set(nr, g)
    return g
  }

  function laneOf(nr) {
    const z = map.getZoom()
    const zt = z // 지금 배율의 화면 px로 계산
    const k = 1
    const LANE = laneWidths().lane
    const { V } = centerOf(nr)
    const sc = 2 ** (z - REF_Z)
    const mpp = metersPerTierPx(z)
    // 꺾이는 곳 원호: 반지름은 땅 위 RAD_M(확대하면 커지고 축소하면 작아짐)과 띠 폭 기준 최소값 중 큰 것
    const Vz = V.map((v) => ({ ...v, x: v.x * sc, y: v.y * sc }))
    const F = filletPx(Vz, (B) => Math.max(RAD_M / mpp, 8) + ((B.n || 1) + 1) * LANE * 0.6)
    const D = [F[0]]
    for (let i = 1; i < F.length; i++) {
      const A = F[i - 1], B = F[i]
      const m = Math.max(1, Math.ceil(Math.hypot(B.x - A.x, B.y - A.y) / 3))
      for (let j = 1; j <= m; j++) D.push({ x: A.x + ((B.x - A.x) * j) / m, y: A.y + ((B.y - A.y) * j) / m, s: A.s + ((B.s - A.s) * j) / m })
    }
    const runs = nr.runs
    const runAt = (sv) => runs.find((run) => sv >= run.a - 1e-6 && sv <= run.b + 1e-6) || runs[runs.length - 1]
    const W = TRANS_PX * k
    // 점과 선(tier px) 사이 거리
    const distTo = (q, G) => {
      let d = Infinity
      for (let i = 1; i < G.length; i++) {
        const a = G[i - 1], b = G[i]
        if (Math.min(a.x, b.x) - d > q.x || Math.max(a.x, b.x) + d < q.x || Math.min(a.y, b.y) - d > q.y || Math.max(a.y, b.y) + d < q.y) continue
        const dx = b.x - a.x, dy = b.y - a.y, l2 = dx * dx + dy * dy || 1
        const t = Math.max(0, Math.min(1, ((q.x - a.x) * dx + (q.y - a.y) * dy) / l2))
        d = Math.min(d, Math.hypot(q.x - a.x - t * dx, q.y - a.y - t * dy))
      }
      return d
    }
    // 합류·분기 지점(s)에서 노선이 꺾이는 각도 (앞뒤 40px 점으로)
    const turnCache = new Map()
    const turnAt = (sv) => {
      if (turnCache.has(sv)) return turnCache.get(sv)
      let i = 0
      while (i < D.length - 1 && D[i].s < sv) i++
      let a = i
      let b = i
      let w = 0
      while (a > 0 && w < 40) w += Math.hypot(D[a].x - D[a - 1].x, D[a].y - D[a - 1].y), a--
      w = 0
      while (b < D.length - 1 && w < 40) w += Math.hypot(D[b + 1].x - D[b].x, D[b + 1].y - D[b].y), b++
      const u = [D[i].x - D[a].x, D[i].y - D[a].y]
      const v = [D[b].x - D[i].x, D[b].y - D[i].y]
      const c = (u[0] * v[0] + u[1] * v[1]) / ((Math.hypot(...u) * Math.hypot(...v)) || 1)
      const ang = (Math.acos(Math.max(-1, Math.min(1, c))) * 180) / Math.PI
      turnCache.set(sv, ang)
      return ang
    }
    // 줄 위치(o, 줄 간격 단위)와 줄을 옮기는 중인지(rank: 0 = 아님, 1 = 혼자 빠지거나 들어옴, n = 묶음끼리)
    const n = D.length
    const O = new Float64Array(n)
    const rank = new Array(n).fill(0)
    for (let i = 0; i < n; i++) {
      const sv = D[i].s
      const ri = runs.indexOf(runAt(sv))
      const run = runs[ri]
      if (run.edge) {
        O[i] = run.off
        // 묶음끼리 이어지는 곳: 경계 앞뒤 W/2 안에서 옮김 (경계에서 두 줄 위치의 가운데)
        const half = (W * mpp) / 2
        for (const [nb, edgeS] of [[runs[ri - 1], run.a], [runs[ri + 1], run.b]]) {
          if (!nb?.edge || Math.abs(nb.off - run.off) < 1e-6) continue
          const dS = Math.abs(sv - edgeS)
          if (dS >= half) continue
          O[i] = nb.off + (run.off - nb.off) * smooth(0.5 + (dS / half) * 0.5)
          rank[i] = Math.min(run.S.length, nb.S.length)
        }
      } else {
        // 혼자 가는 구간: 이웃 묶음 띠 안에 아직 들어 있으면 그 묶음에서의 자기 줄 자리를 지킴, 띠를 벗어나는 만큼 자기 도로로
        let best = 0
        let bestF = 0
        for (const [nb, edgeS] of [[runs[ri - 1], run.a], [runs[ri + 1], run.b]]) {
          if (!nb?.edge) continue
          const ds = Math.abs(sv - edgeS)
          if (ds > 1500) continue
          // 곧게 이어지면(30도 안) 길고 완만하게, 꺾여 나가면 짧게
          const decay = (turnAt(edgeS) < 30 ? DECAY_STRAIGHT_PX : DECAY_PX) * mpp // m
          // 합류·분기 지점에서 DECAY_PX 안에서만 자기 줄 자리 ↔ 자기 도로 가운데로 옮김 (짧고 비스듬하게)
          const f = 1 - smooth(Math.max(0, Math.min(1, ds / decay)))
          if (f > bestF) {
            bestF = f
            best = nb.off * f
          }
        }
        O[i] = best
        if (bestF > 0.001) rank[i] = 1
      }
    }
    // 줄 위치만큼 진행 방향 왼쪽으로 (방향은 앞뒤 2줄 간격 떨어진 점으로 재서 흔들리지 않게)
    const Q = new Array(n)
    const reach = Math.max(3, LANE * 1.5)
    let lo = 0
    let hi = 0
    const cum = [0]
    for (let i = 1; i < n; i++) cum.push(cum[i - 1] + Math.hypot(D[i].x - D[i - 1].x, D[i].y - D[i - 1].y))
    let lastT = [1, 0]
    for (let i = 0; i < n; i++) {
      while (cum[i] - cum[lo] > reach) lo++
      if (hi < i) hi = i
      while (hi < n - 1 && cum[hi] - cum[i] < reach) hi++
      const dx = D[hi].x - D[lo].x
      const dy = D[hi].y - D[lo].y
      const l = Math.hypot(dx, dy)
      const t = l > 1e-6 ? [dx / l, dy / l] : lastT
      lastT = t
      const o = O[i] * LANE
      Q[i] = [D[i].x + t[1] * o, D[i].y - t[0] * o]
    }
    // 꺾이는 곳 안쪽 줄의 자기 교차(작은 고리) 자르기
    const keep = new Uint8Array(n).fill(1)
    const remap = new Int32Array(n).map((_, i) => i)
    const cross = (a, b, c, d) => {
      const r1 = [b[0] - a[0], b[1] - a[1]]
      const r2 = [d[0] - c[0], d[1] - c[1]]
      const den = r1[0] * r2[1] - r1[1] * r2[0]
      if (Math.abs(den) < 1e-9) return null
      const t = ((c[0] - a[0]) * r2[1] - (c[1] - a[1]) * r2[0]) / den
      const u = ((c[0] - a[0]) * r1[1] - (c[1] - a[1]) * r1[0]) / den
      return t > 1e-6 && t < 1 - 1e-6 && u > 1e-6 && u < 1 - 1e-6 ? [a[0] + r1[0] * t, a[1] + r1[1] * t] : null
    }
    const loopPx = LOOP_PX * k
    for (let i = 0; i < n - 3; i++) {
      let walked = 0
      let hit = -1
      let X = null
      for (let j = i + 2; j < n - 1 && walked < loopPx; j++) {
        walked += Math.hypot(Q[j][0] - Q[j - 1][0], Q[j][1] - Q[j - 1][1])
        const x = cross(Q[i], Q[i + 1], Q[j], Q[j + 1])
        if (x && (walked < 20 * k || !cross([D[i].x, D[i].y], [D[i + 1].x, D[i + 1].y], [D[j].x, D[j].y], [D[j + 1].x, D[j + 1].y]))) {
          hit = j
          X = x
        }
      }
      if (hit < 0) continue
      Q[i + 1] = X
      for (let m = i + 2; m <= hit; m++) {
        keep[m] = 0
        remap[m] = i + 1
      }
      i = hit
    }
    const dropSpikes2 = () => {
    for (let changed = true; changed; ) {
      changed = false
      let a = -1
      let b = -1
      for (let i = 0; i < n; i++) {
        if (!keep[i]) continue
        if (a >= 0 && b >= 0) {
          const u = [Q[b][0] - Q[a][0], Q[b][1] - Q[a][1]]
          const v = [Q[i][0] - Q[b][0], Q[i][1] - Q[b][1]]
          const lu = Math.hypot(u[0], u[1])
          const lv = Math.hypot(v[0], v[1])
          if (lu < 0.2 * k || lv < 0.2 * k || ((u[0] * v[0] + u[1] * v[1]) / (lu * lv) < -0.5 && Math.min(lu, lv) < 15 * k)) {
            keep[b] = 0
            for (let j = 0; j < n; j++) if (remap[j] === b) remap[j] = a
            changed = true
            b = i
            continue
          }
        }
        a = b
        b = i
      }
    }
    }
    dropSpikes2()
    // 정류장 자리 (가장 가까운 점)
    const idx = nr.stopArcs.map((sv) => {
      let lo2 = 0
      let hi2 = n - 1
      while (lo2 < hi2) {
        const mid = (lo2 + hi2) >> 1
        if (D[mid].s < sv) lo2 = mid + 1
        else hi2 = mid
      }
      let j = lo2
      while (j > 0 && !keep[j]) j--
      return remap[j]
    })
    for (let i = 1; i < idx.length; i++) if (idx[i] < idx[i - 1]) idx[i] = idx[i - 1]
    // 화면에 보낼 점은 화면 0.3px 안의 점을 빼서 줄임 (정류장·줄 옮김 경계는 남김)
    const must = new Uint8Array(n)
    must[0] = must[n - 1] = 1
    for (const j of idx) must[j] = 1
    for (let i = 1; i < n; i++) if (rank[i] !== rank[i - 1]) must[i] = must[i - 1] = 1
    const kidx = []
    for (let i = 0; i < n; i++) if (keep[i]) kidx.push(i)
    const KP = kidx.map((i) => ({ x: Q[i][0], y: Q[i][1] }))
    const dpk = new Set(dpPx(KP, 0.3 * k).map((j) => kidx[j]))
    for (let i = 0; i < n; i++) if (keep[i] && !must[i] && !dpk.has(i)) keep[i] = 0
    dropSpikes2() // 점을 줄인 뒤에 새로 생긴 되돌아감도 제거
    const ll = Q.map((q) => map.unproject(q, zt))
    const size = D.map((d) => runAt(d.s).S.length)
    // 묶음 점: 함께 가는 간선과 그 간선 위 자리(대표 노선 좌표) → 같은 자리의 다른 노선 점을 찾는 데 씀
    const edge = D.map((d) => runAt(d.s).edge || null)
    const u = D.map((d, i) => {
      const run = runAt(d.s)
      if (!edge[i]) return null
      return run.ca + ((run.cb - run.ca) * (d.s - run.a)) / ((run.b - run.a) || 1)
    })
    return { ll, ramp: rank, keep, remap, idx, size, edge, u, s: D.map((d) => d.s) }
  }
  const metersPerTierPx = (zt) => (40075016.686 * Math.cos((map.getCenter().lat * Math.PI) / 180)) / 2 ** (zt + 8)
  const byRoute = (route) => network().byRoute.get(route) || null
  return {
    laneOf: (route) => {
      const nr = byRoute(route)
      return nr ? laneOf(nr) : null
    },
    seqs: (route) => byRoute(route)?.seqs ?? [],
    // 노선의 다듬기 전 상행 좌표 (지도 맞춤·번호표 후보용)
    flat: (route) => byRoute(route)?.flat ?? [],
    laneWidths,
    network,
  }
}
