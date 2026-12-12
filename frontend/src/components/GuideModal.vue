<template>
  <!-- 챗봇 길안내 답변의 '지도로 보기'를 누르면 뜨는 팝업 -->
  <n-modal :show="show" preset="card" :title="title" style="width: min(880px, 94vw)" :bordered="false" @update:show="(v) => emit('update:show', v)">
    <div v-if="guide?.origin?.far" class="notice warn">
      현재 위치에서 가장 가까운 정류장({{ guide.origin.stop }})까지 {{ toward(guide.origin.walk_dir) }}약 {{ (guide.origin.walk_m / 1000).toFixed(1) }}km<template v-if="guide.origin.walk_min">(걸어서 약 {{ guide.origin.walk_min }}분)</template>라 걷기에는 멉니다.
      그 정류장에서 타는 경로이고, 정류장까지 가는 시간은 아래 소요 시간에 넣지 않았습니다.
    </div>
    <!-- 현재 위치에서 가장 가까운 정류장 (타는 정류장은 경로마다 다를 수 있어 경로 줄에 따로 적음) -->
    <div v-else-if="fromHere && guide?.origin?.walk_m" class="notice">
      현재 위치에서 가장 가까운 정류장은 <b>{{ guide.origin.stop }}</b>입니다 ({{ toward(guide.origin.walk_dir) }}약 {{ guide.origin.walk_m }}m<template v-if="guide.origin.walk_min">, 걸어서 약 {{ guide.origin.walk_min }}분</template>).
    </div>

    <!-- 같은 이름의 정류장이 여러 곳일 때: 어느 곳으로 잡았는지 알림 (이슈 #22) -->
    <div v-for="note in sameNameNotes" :key="note" class="notice">{{ note }}</div>

    <!-- 한눈에 보는 요약: 걸어가기는 거리·시간, 버스는 추천 경로 -->
    <div v-if="walk" class="sum">
      <span class="tag">걸어가기</span>
      <template v-if="walk.walk_m">
        <b class="big num">{{ walk.walk_m }}m</b>
        <span class="num">약 {{ walk.walk_min }}분</span>
        <span class="sm why">{{ options.length ? '걸어갈 수 있는 거리입니다. 직선거리 기준이라 걸어서 건널 수 없는 길이면 아래 버스 경로를 이용하세요.' : '버스를 탈 필요가 없습니다. 직선거리 기준이라 다리·고가처럼 걸어서 건널 수 없는 길일 수 있습니다.' }}</span>
      </template>
      <span v-else>이미 도착 정류장에 있습니다.</span>
    </div>
    <div v-else-if="pick" class="sum">
      <span class="tag">추천 {{ pickNo }}안</span>
      <b class="big num">약 {{ pick.total_min }}분</b>
      <span>{{ pick.kind === 'direct' ? '직행' : '환승 1회' }} · {{ (pick.routes ?? []).join(' → ') }}번</span>
      <span v-if="pick.level" class="lv"><i class="chip" :class="levelClass(pick.level)"></i>{{ pick.level }}</span>
      <span class="sm why">{{ guide.date }} {{ guide.hour }}시 출발 기준<template v-if="split(pick)"> · {{ split(pick) }}</template></span>
    </div>

    <div class="mapbox">
      <MapView v-if="show" :geometries="geometries" :guide="view" />
    </div>

    <p v-if="!walk && !options.length" class="empty-note">
      두 정류장을 잇는 경로를 찾지 못했습니다 (직행·환승 한 번 기준).
      <template v-if="guide?.not_running">{{ guide.hour }}시에는 이 구간을 잇는 노선이 다니지 않습니다 (막차가 지났거나 첫차 전). 다른 시간으로 찾아보세요.</template>
    </p>

    <button v-for="(o, i) in options" :key="i" class="opt" :class="{ on: i === index }" :aria-pressed="i === index" @click="index = i">
      <span class="top">
        <b>{{ i + 1 }}안 {{ o.kind === 'direct' ? '직행' : '환승' }}</b>
        <span class="num">약 {{ o.total_min }}분</span>
        <span v-if="split(o)" class="sm">{{ split(o) }}</span>
        <!-- 걸어갈 수 있는 거리면 버스 경로 가운데 하나를 추천하지 않음 (챗봇 답변과 같게) -->
        <span v-if="o.recommended && !walk" class="act up">추천</span>
        <span v-if="o.fastest" class="act">가장 빠름</span>
        <span v-if="o.least_crowded && !o.fastest" class="act">덜 붐빔</span>
      </span>
      <template v-for="(leg, k) in o.legs ?? []" :key="k">
        <!-- 걸어서 타러 가는 구간: 어디서 어디까지, 어느 쪽으로, 몇 m, 몇 분 -->
        <span v-if="leg.walk_m" class="leg walk">
          <span class="rno">걷기</span>
          <span class="path">
            {{ k ? o.legs[k - 1].alight?.name : startName }} → {{ leg.board?.name }}
            <span class="sm">{{ toward(leg.walk_dir) }}약 {{ leg.walk_m }}m<template v-if="leg.board_walk_min"> · 걸어서 약 {{ leg.board_walk_min }}분</template></span>
          </span>
          <span></span>
        </span>
        <span class="leg">
          <span class="rno" :class="`r${leg.route}`"><BusIcon :size="13" /> {{ leg.route }}</span>
          <span class="path">
            {{ leg.board?.name }} → {{ leg.alight?.name }}
            <span class="sm">
              정류장 {{ leg.stops }}개<template v-if="leg.distance_km"> ({{ leg.distance_km }}km)</template> · 약 {{ leg.ride_min }}분 · 배차간격 약 {{ leg.interval_min }}분<template v-if="leg.first_bus_at"> · 첫차 {{ leg.first_bus_at }}쯤</template>
            </span>
          </span>
          <span class="lv"><i class="chip" :class="levelClass(leg.level)"></i>{{ leg.level || '예측 없음' }}</span>
        </span>
        <!-- 내려서 도착지까지 걷는 구간 -->
        <span v-if="leg.exit_walk_m" class="leg walk">
          <span class="rno">걷기</span>
          <span class="path">
            {{ leg.alight?.name }} → {{ guide?.destination?.stop }}
            <span class="sm">{{ toward(leg.exit_walk_dir) }}약 {{ leg.exit_walk_m }}m<template v-if="leg.exit_walk_min"> · 걸어서 약 {{ leg.exit_walk_min }}분</template></span>
          </span>
          <span></span>
        </span>
      </template>
    </button>

    <!-- 값마다의 계산 방법과 출처는 경로 목록과 따로 (예전에는 맨 아래 한 문단에 섞여 있었음) -->
    <BasisList v-if="basis.length" :rows="basis" />
    <div v-else class="sm note">{{ guide?.assumption }}</div>
  </n-modal>
</template>

<script setup>
import { computed, ref, watch } from 'vue'
import { NModal } from 'naive-ui'
import { levelClass } from '../api'
import BasisList from './BasisList.vue'
import BusIcon from './BusIcon.vue'
import MapView from './MapView.vue'

const props = defineProps({
  show: { type: Boolean, default: false },
  // 길안내 결과 (/api/bus/guide 응답과 같은 형식) + user: 현재 위치 {lat, lng} | null
  guide: { type: Object, default: null },
  geometries: { type: Object, default: () => ({}) },
})
const emit = defineEmits(['update:show'])

const index = ref(0)
const options = computed(() => props.guide?.options ?? [])
const walk = computed(() => props.guide?.walk_only ?? null)
const pickNo = computed(() => (props.guide?.recommendation?.index ?? 0) + 1)
const pick = computed(() => options.value[pickNo.value - 1] ?? null)
const basis = computed(() => props.guide?.basis ?? [])
const fromHere = computed(() => props.guide?.origin?.label === '현재 위치')
// 걷기 시작하는 곳의 이름 (현재 위치에서 출발하면 '현재 위치')
const startName = computed(() => (fromHere.value ? '현재 위치' : (props.guide?.origin?.stop ?? '')))
const toward = (dir) => (dir ? `${dir}으로 ` : '')
// 소요 시간 내역 "걷기 약 4분 + 기다림 약 2분 + 버스 약 20분" (서버가 내역을 주지 않으면 빈 글)
function split(o) {
  const parts = [['걷기', o?.walk_min], ['기다림', o?.wait_min], ['버스', o?.ride_min]].filter(([, v]) => v)
  return parts.length > 1 ? parts.map(([name, v]) => `${name} 약 ${v}분`).join(' + ') : ''
}
// 제목은 어디서 어디로만. 날짜·시간은 버스 경로일 때 요약 칸에 적음 (걸어가기에는 날짜·시간이 뜻이 없음)
const title = computed(() => {
  const from = props.guide?.origin?.label === '현재 위치' ? '현재 위치' : (props.guide?.origin?.stop ?? '')
  return `${from} → ${props.guide?.destination?.stop ?? ''}`
})
const sameNameNotes = computed(() =>
  [[props.guide?.origin, '도착지'], [props.guide?.destination, '출발지']]
    .filter(([place]) => place?.ambiguous)
    .map(([place, other]) => `'${place.stop}' 이름의 정류장이 멀리 떨어진 여러 곳에 있어, ${place.picked_by === 'location' ? '현재 위치' : other}에서 가까운 곳으로 안내했습니다. 다른 곳이면 정류장 이름을 더 자세히 알려 주세요.`))
const view = computed(() => (props.guide ? { ...props.guide, index: index.value } : null))

// 팝업을 열 때마다 추천 경로부터 보여 줌
watch(() => [props.show, props.guide], () => {
  if (props.show) index.value = props.guide?.recommendation?.index ?? 0
})
</script>

<style scoped>
.mapbox { height: 380px; display: flex; flex-direction: column; border: 1px solid var(--line); margin-bottom: 8px; }
.notice { margin-bottom: 8px; }
.sum { display: flex; align-items: baseline; gap: 6px 10px; flex-wrap: wrap; border: 1px solid var(--ink); background: var(--panel2); padding: 8px 10px; margin-bottom: 8px; font-size: 13px; }
.sum .tag { font-size: 11px; font-weight: 600; padding: 1px 6px; background: var(--ink); color: var(--panel); align-self: center; }
.sum .big { font-size: 20px; line-height: 1.1; }
.sum .lv { align-self: center; }
.sum .why { flex-basis: 100%; }
.opt { display: flex; flex-direction: column; gap: 5px; width: 100%; text-align: left; border: 1px solid var(--line); padding: 7px 8px; margin-bottom: 6px; }
.opt:hover { background: var(--panel2); }
.opt.on { border-color: var(--ink); background: var(--panel2); }
.top { display: flex; align-items: center; gap: 6px; flex-wrap: wrap; font-size: 13px; }
.leg.walk { color: var(--ink2); }
.leg.walk .rno { font-size: 11px; border: 1px dashed var(--line); padding: 0 5px; }
.leg { display: grid; grid-template-columns: auto 1fr auto; gap: 0 8px; align-items: center; font-size: 12.5px; }
.rno { display: inline-flex; align-items: center; gap: 3px; color: var(--rc, var(--ink)); }
.path { min-width: 0; overflow-wrap: anywhere; line-height: 1.45; }
.path .sm { display: block; }
.lv { display: flex; align-items: center; gap: 5px; font-size: 12px; white-space: nowrap; }
.note { line-height: 1.5; }
</style>
