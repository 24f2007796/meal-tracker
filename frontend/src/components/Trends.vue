<template>
  <div class="trends">
    <h2 class="page-title">Trends</h2>

    <div class="range-pills">
      <button class="pill" :class="{ active: days === 7 }" @click="days = 7; load()">7 days</button>
      <button class="pill" :class="{ active: days === 30 }" @click="days = 30; load()">30 days</button>
    </div>

    <div class="chart-card">
      <h4>Calories</h4>
      <svg :viewBox="`0 0 ${chartWidth} ${chartHeight}`" class="chart">
        <line
          v-if="goal"
          :x1="padding" :x2="chartWidth - padding"
          :y1="yFor(goal)" :y2="yFor(goal)"
          stroke="var(--text-faint)" stroke-dasharray="4 4" stroke-width="1"
        />
        <g v-for="(d, i) in data" :key="d.date">
          <rect
            :x="xFor(i) - barWidth / 2"
            :y="yFor(d.calories)"
            :width="barWidth"
            :height="Math.max(0, chartHeight - padding - yFor(d.calories))"
            :fill="d.calories > goal ? 'var(--protein)' : 'var(--accent)'"
            rx="3"
          />
          <text :x="xFor(i)" :y="chartHeight - 6" text-anchor="middle" class="axis-label">
            {{ shortDate(d.date) }}
          </text>
        </g>
      </svg>
    </div>

    <div class="macro-summary">
      <div class="macro-box">
        <span class="macro-dot" style="background:var(--protein)"></span>
        Avg protein <span class="mono">{{ avg('protein') }}g</span>
      </div>
      <div class="macro-box">
        <span class="macro-dot" style="background:var(--carbs)"></span>
        Avg carbs <span class="mono">{{ avg('carbs') }}g</span>
      </div>
      <div class="macro-box">
        <span class="macro-dot" style="background:var(--fat)"></span>
        Avg fat <span class="mono">{{ avg('fat') }}g</span>
      </div>
    </div>

    <h3 class="section-title">Most logged</h3>
    <div v-if="mostLogged.length === 0" class="hint">Not enough history yet.</div>
    <div v-else class="most-logged-list">
      <div v-for="item in mostLogged" :key="item.name" class="most-logged-row">
        <span>{{ item.name }}</span>
        <span class="mono count-badge">{{ item.count }}×</span>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { api } from '../api'

const props = defineProps({
  profile: { type: Object, required: true }
})

const days = ref(7)
const data = ref([])
const mostLogged = ref([])

const goal = computed(() => props.profile.goal_calories)

async function load() {
  data.value = await api.getTrends(days.value)
  mostLogged.value = await api.getMostLogged(30)
}
onMounted(load)

const chartWidth = 340
const chartHeight = 200
const padding = 28

const maxVal = computed(() => {
  const vals = data.value.map(d => d.calories)
  return Math.max(goal.value * 1.2, ...vals, 100)
})

const barWidth = computed(() => Math.max(6, (chartWidth - padding * 2) / (data.value.length || 1) - 6))

function xFor(i) {
  const usable = chartWidth - padding * 2
  const step = usable / Math.max(1, data.value.length - 1 || 1)
  return data.value.length === 1 ? chartWidth / 2 : padding + i * step
}
function yFor(val) {
  const usable = chartHeight - padding - 14
  return 14 + usable * (1 - val / maxVal.value)
}
function shortDate(d) {
  const dt = new Date(d + 'T00:00:00')
  return dt.toLocaleDateString('en-IN', { day: 'numeric', month: 'short' })
}
function avg(key) {
  if (!data.value.length) return 0
  return Math.round(data.value.reduce((s, d) => s + d[key], 0) / data.value.length)
}
</script>

<style scoped>
.trends {
  padding: 8px 4px 40px;
}
.page-title {
  font-size: 20px;
  margin-bottom: 16px;
}
.range-pills {
  display: flex;
  gap: 8px;
  margin-bottom: 16px;
}
.pill {
  padding: 6px 14px;
  border-radius: 999px;
  border: 1px solid var(--border);
  background: transparent;
  color: var(--text-secondary);
  font-size: 13px;
}
.pill.active {
  background: var(--accent);
  color: var(--bg);
  border-color: var(--accent);
  font-weight: 600;
}
.chart-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  padding: 14px;
}
.chart-card h4 {
  font-size: 13px;
  color: var(--text-secondary);
  margin-bottom: 8px;
  font-family: var(--font-body);
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}
.chart {
  width: 100%;
  height: auto;
}
.axis-label {
  font-family: var(--font-mono);
  font-size: 9px;
  fill: var(--text-faint);
}
.macro-summary {
  display: flex;
  gap: 10px;
  margin-top: 14px;
  flex-wrap: wrap;
}
.macro-box {
  flex: 1;
  min-width: 100px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  padding: 10px 12px;
  font-size: 12px;
  color: var(--text-secondary);
  display: flex;
  align-items: center;
  gap: 6px;
}
.macro-box .mono {
  margin-left: auto;
  color: var(--text-primary);
  font-weight: 600;
}
.macro-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  display: inline-block;
}
.section-title {
  margin-top: 26px;
  margin-bottom: 10px;
  font-size: 18px;
}
.hint {
  color: var(--text-secondary);
  font-size: 14px;
}
.most-logged-list {
  display: flex;
  flex-direction: column;
  gap: 6px;
}
.most-logged-row {
  display: flex;
  justify-content: space-between;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  padding: 10px 14px;
  font-size: 14px;
}
.count-badge {
  color: var(--accent);
  font-weight: 600;
}
</style>
