// 실시간 돌발·정체 화면 공용 함수 (src/traffic.js). 의존성 없는 모듈이라 바로 불러 씀
import assert from 'node:assert/strict'
import { test } from 'node:test'
import { DEFAULT_CRITERIA, INCIDENT_SHAPES, cleanInfo, criteriaOf, iconSvg, kindOf, speedTier, tierLabel } from '../src/traffic.js'

test('speedTier: 평소 대비 비율을 띠 단계로 (경계값 포함)', () => {
  const tiers = [0.85, 0.67, 0.5]
  assert.deepEqual([1.2, 0.85, 0.84, 0.67, 0.66, 0.5, 0.49, 0].map((r) => speedTier(r, tiers)), [0, 0, 1, 1, 2, 2, 3, 3])
  // 서버가 기준을 바꾸면 그대로 따름
  assert.equal(speedTier(0.75, [0.8, 0.6, 0.4]), 1)
})

test('tierLabel: 범례 글자', () => {
  assert.deepEqual([0.85, 0.67, 0.5, 0.7].map(tierLabel), ['85%↓', '⅔↓', '절반↓', '70%↓'])
})

test('criteriaOf: 응답 기준값 우선, 없으면 기본값', () => {
  assert.deepEqual(criteriaOf(null), DEFAULT_CRITERIA)
  assert.equal(criteriaOf({ criteria: { warn_ratio: 0.2 } }).warn_ratio, 0.2)
  assert.deepEqual(criteriaOf({ criteria: { warn_ratio: 0.2 } }).band_tiers, DEFAULT_CRITERIA.band_tiers)
})

test('kindOf·iconSvg: 종류별 그림은 정의 한 곳에서, 모르는 종류는 공사 그림', () => {
  assert.equal(kindOf('A01'), 'crash')
  assert.equal(kindOf('A10'), 'event')
  assert.equal(kindOf('A04'), 'work')
  assert.equal(kindOf('ZZZ'), 'work')
  for (const kind of Object.keys(INCIDENT_SHAPES)) {
    const svg = iconSvg(kind, 12)
    assert.match(svg, /^<svg width="12" height="12"/)
    assert.equal((svg.match(/<(path|rect|circle) /g) ?? []).length, INCIDENT_SHAPES[kind].parts.length)
  }
  assert.equal(iconSvg('nope'), iconSvg('work'))
})

test('cleanInfo: 머리말·요일별 시간 안내를 떼어 제목으로', () => {
  assert.equal(cleanInfo('[통제] 청계천로 차 없는 거리 행사(청계광장~삼일교, 양방향) (토) 14:00 ~ (일) 22:00'),
    '청계천로 차 없는 거리 행사(청계광장~삼일교, 양방향)')
  assert.equal(cleanInfo(null), '')
})
