<template>
  <!-- 돌발 종류 그림. 정의는 traffic.js INCIDENT_SHAPES 한 곳 (지도 표식과 같은 그림) -->
  <svg :width="size" :height="size" viewBox="0 0 24 24" fill="none" stroke="currentColor" :stroke-width="shape.strokeWidth" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
    <component :is="tag" v-for="([tag, attrs], i) in shape.parts" :key="i" v-bind="attrs" />
  </svg>
</template>

<script setup>
import { computed } from 'vue'
import { INCIDENT_SHAPES } from '../traffic'

const props = defineProps({
  kind: { type: String, default: 'work' },
  size: { type: Number, default: 18 },
})
const shape = computed(() => INCIDENT_SHAPES[props.kind] ?? INCIDENT_SHAPES.work)
</script>
