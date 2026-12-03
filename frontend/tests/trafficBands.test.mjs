// 노선 지도 도로 교통 띠 조각 계산 (src/trafficBands.js)
import { test } from 'node:test'
import assert from 'node:assert/strict'
import { bandRuns, drawOrder, tierPerPoint, unifyBundles } from '../src/trafficBands.js'

// 점 n개 줄. edgeAt(j) → 간선(없으면 null), uAt(j) → 간선 위 자리
function lane(n, { idx, edgeAt = () => null, uAt = (j) => j * 10, keep } = {}) {
  const ll = Array.from({ length: n }, (_, j) => ({ j }))
  const edge = ll.map((_, j) => edgeAt(j))
  return {
    ll,
    keep: Uint8Array.from(ll, (_, j) => (keep ? keep(j) : 1)),
    remap: Int32Array.from(ll, (_, j) => j),
    idx,
    edge,
    u: ll.map((_, j) => (edge[j] ? uAt(j) : null)),
  }
}

test('정류장 구간 단계를 점에 채움 (경계 점은 다음 구간)', () => {
  const T = tierPerPoint(lane(7, { idx: [0, 3, 6] }), [1, 2])
  assert.deepEqual([...T], [1, 1, 1, 2, 2, 2, 2])
})

test('정류장 자리가 없는 구간은 비움', () => {
  const T = tierPerPoint(lane(5, { idx: [0, 2] }), [3, 1])
  assert.deepEqual([...T], [3, 3, 3, 0, 0])
})

test('묶음 점만 함께 가는 노선 중 가장 높은 단계로, 갈라진 뒤는 자기 단계', () => {
  const e = { key: 'a,b' }
  // a: 점 0~9, 점 3~6이 묶음 (u = 30~60). b: 점 0~5, 점 0~3이 같은 묶음 (u = 30~60)
  const a = { route: 'a', lane: lane(10, { idx: [0, 9], edgeAt: (j) => (j >= 3 && j <= 6 ? e : null) }), T: Uint8Array.from([1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) }
  const b = { route: 'b', lane: lane(6, { idx: [0, 5], edgeAt: (j) => (j <= 3 ? e : null), uAt: (j) => 30 + j * 10 }), T: Uint8Array.from([3, 3, 3, 3, 0, 0]) }
  unifyBundles([a, b])
  assert.deepEqual([...a.U], [1, 1, 1, 3, 3, 3, 3, 1, 1, 1])
  assert.deepEqual([...b.U], [3, 3, 3, 3, 0, 0])
})

test('다른 간선·범위 밖 자리는 맞추지 않음', () => {
  const e1 = { key: 'a,b' }
  const e2 = { key: 'a,b,c' }
  const a = { route: 'a', lane: lane(4, { idx: [0, 3], edgeAt: () => e1 }), T: Uint8Array.from([1, 1, 1, 1]) }
  const b = { route: 'b', lane: lane(4, { idx: [0, 3], edgeAt: () => e2 }), T: Uint8Array.from([3, 3, 3, 3]) }
  const c = { route: 'c', lane: lane(2, { idx: [0, 1], edgeAt: () => e1, uAt: (j) => 500 + j }), T: Uint8Array.from([2, 2]) }
  unifyBundles([a, b, c])
  assert.deepEqual([...a.U], [1, 1, 1, 1])
})

test('같은 단계는 한 조각, 단계가 바뀌면 한 칸 겹쳐 이어지고 맞닿는 끝은 둥글게 하지 않음', () => {
  const it = { route: 'a', lane: lane(6, { idx: [0, 5] }), T: Uint8Array.from([0, 1, 1, 2, 2, 0]), dim: false, active: true }
  const runs = bandRuns([it])
  assert.equal(runs.length, 2)
  assert.deepEqual(runs[0].pts.map((p) => p.j), [1, 2, 3])
  assert.deepEqual(runs[1].pts.map((p) => p.j), [2, 3, 4, 5])
  assert.deepEqual([runs[0].capStart, runs[0].capEnd], [true, false])
  assert.deepEqual([runs[1].capStart, runs[1].capEnd], [false, true])
})

test('줄인 점은 건너뛰되 단계가 바뀌는 곳은 줄인 점이라도 넣음 (노선마다 같은 자리에서 바뀌게)', () => {
  const it = { route: 'a', lane: lane(7, { idx: [0, 6], keep: (j) => j === 0 || j === 6 }), T: Uint8Array.from([1, 1, 1, 1, 3, 3, 3]) }
  const runs = bandRuns([it])
  assert.deepEqual(runs.map((r) => r.pts.map((p) => p.j)), [[0, 4], [3, 4, 6]])
})

test('점 하나뿐인 조각은 버림', () => {
  const it = { route: 'a', lane: lane(3, { idx: [0, 2] }), T: Uint8Array.from([0, 0, 2]) }
  assert.equal(bandRuns([it]).length, 0)
})

test('그리는 순서: 흐린 노선 먼저, 테두리 전부 → 채움 (낮은 단계 → 높은 단계)', () => {
  const runs = [
    { tier: 3, dim: false, active: false },
    { tier: 1, dim: false, active: true },
    { tier: 2, dim: true, active: false },
  ]
  const g = drawOrder(runs)
  assert.deepEqual(g[0].fills.map((r) => r.tier), [2])
  assert.deepEqual(g[1].fills.map((r) => r.tier), [1, 3])
  assert.equal(g[1].edges.length, 2)
})
