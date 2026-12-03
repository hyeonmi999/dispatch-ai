// 실시간 돌발·정체 화면에서 같이 쓰는 것 (지도 MapView · 패널 TrafficPanel)
// 돌발 그림은 정의 한 곳: 지도 표식(Leaflet은 HTML 문자열)은 iconSvg(), 화면 요소는 IncidentIcon.vue가 같은 정의로 그림

// 돌발 종류별 그림 (사고·고장 / 공사 / 행사·통제). 24×24 선 그림
export const INCIDENT_SHAPES = {
  crash: {
    strokeWidth: 2.2,
    parts: [
      ['path', { d: 'M12 3 2.5 20h19z' }],
      ['path', { d: 'M12 10v4.5' }],
      ['circle', { cx: 12, cy: 17.4, r: 0.6, fill: 'currentColor' }],
    ],
  },
  work: {
    strokeWidth: 2,
    parts: [
      ['path', { d: 'M9.5 4h5l4 15h-13z' }],
      ['path', { d: 'M7.6 11.5h8.8M6.3 16h11.4' }],
      ['path', { d: 'M3 20h18' }],
    ],
  },
  event: {
    strokeWidth: 2,
    parts: [
      ['rect', { x: 2.5, y: 7, width: 19, height: 6, rx: 1 }],
      ['path', { d: 'M7 7l-3 6M13 7l-3 6M19 7l-3 6' }],
      ['path', { d: 'M5 13v7M19 13v7' }],
    ],
  },
}

// A01 교통사고 · A02 차량고장 · A03 보행사고 / A06·A10 행사·집회 / 그 밖(A04 공사 등)은 공사 그림
export const kindOf = (type) => (['A01', 'A02', 'A03'].includes(type) ? 'crash' : ['A06', 'A10'].includes(type) ? 'event' : 'work')

// Leaflet divIcon용 SVG 문자열. 값은 위의 고정 정의뿐이라 외부 문자열이 들어가지 않음
export function iconSvg(kind, size = 18) {
  const shape = INCIDENT_SHAPES[kind] ?? INCIDENT_SHAPES.work
  const attrs = (o) => Object.entries(o).map(([k, v]) => `${k}="${v}"`).join(' ')
  const parts = shape.parts.map(([tag, a]) => `<${tag} ${attrs(a)}/>`).join('')
  return `<svg width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="${shape.strokeWidth}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${parts}</svg>`
}

// TOPIS 돌발 내용 앞의 "[통제]" 같은 머리말과 뒤의 요일별 시간 안내를 떼어 제목으로
export const cleanInfo = (s) => String(s || '').replace(/^\[[^\]]+\]\s*/, '').replace(/\s*\((월|화|수|목|금|토|일)\).*$/, '')

// 응답에 기준값(criteria)이 없을 때(예전 서버) 쓰는 값. app/config.py와 같음
export const DEFAULT_CRITERIA = { warn_ratio: 0.15, acc_near_m: 150, slow_ratio: 0.67, band_tiers: [0.85, 0.67, 0.5] }
export const criteriaOf = (data) => ({ ...DEFAULT_CRITERIA, ...(data?.criteria ?? {}) })

// 평소 대비 속도 비율 → 띠 단계 (0 평소대로 · 1 조금 느림 · 2 느림 · 3 매우 느림)
export function speedTier(ratio, tiers = DEFAULT_CRITERIA.band_tiers) {
  const i = tiers.findIndex((t) => ratio >= t)
  return i === -1 ? tiers.length : i
}

// 단계 기준을 범례 글자로: 0.85 → "85%↓", 0.67 → "⅔↓", 0.5 → "절반↓"
export function tierLabel(t) {
  if (Math.abs(t - 2 / 3) < 0.01) return '⅔↓'
  if (Math.abs(t - 0.5) < 0.001) return '절반↓'
  return `${Math.round(t * 100)}%↓`
}
