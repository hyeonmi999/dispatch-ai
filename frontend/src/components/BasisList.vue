<template>
  <!-- 길안내에 나온 값마다 어떻게 계산했고 어디서 온 자료인지. 답변·경로 목록과 따로 접어 둠 -->
  <n-collapse :default-expanded-names="open ? ['basis'] : []" class="basis">
    <n-collapse-item name="basis">
      <template #header><span class="head">출처·계산 기준 {{ rows.length }}건</span></template>
      <table>
        <thead>
          <tr><th scope="col">값</th><th scope="col">계산 방법</th><th scope="col">출처</th></tr>
        </thead>
        <tbody>
          <tr v-for="row in rows" :key="row.item">
            <th scope="row">{{ row.item }}</th>
            <td>{{ row.how }}</td>
            <td>{{ row.source }}</td>
          </tr>
        </tbody>
      </table>
    </n-collapse-item>
  </n-collapse>
</template>

<script setup>
import { NCollapse, NCollapseItem } from 'naive-ui'

defineProps({
  // /api/bus/guide 응답의 basis: [{ item, how, source }]
  rows: { type: Array, default: () => [] },
  open: { type: Boolean, default: false },
})
</script>

<style scoped>
.head { font-size: 12.5px; }
table { width: 100%; border-collapse: collapse; font-size: 12px; line-height: 1.5; }
th, td { text-align: left; vertical-align: top; padding: 5px 8px; border-bottom: 1px solid var(--line); }
thead th { font-weight: 600; color: var(--ink2); background: var(--panel2); white-space: nowrap; }
tbody th { font-weight: 600; white-space: nowrap; }
td { color: var(--ink2); overflow-wrap: anywhere; }
@media (max-width: 560px) {
  thead { display: none; }
  tr { display: block; padding: 4px 0; border-bottom: 1px solid var(--line); }
  th, td { display: block; border: 0; padding: 1px 0; white-space: normal; }
}
</style>
