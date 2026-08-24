<template>
  <div class="app-shell">
    <header class="app-header">
      <h1 class="app-title">Thali Tracker</h1>
      <p class="app-subtitle">Home food, tracked properly</p>
    </header>

    <main class="app-main">
      <Dashboard
        v-if="tab === 'dashboard'"
        :entries="entries"
        :profile="profile"
        :current-date="currentDate"
        :is-today="isToday"
        @shift-date="shiftDate"
      />
      <AddFood
        v-else-if="tab === 'add'"
        :current-date="currentDate"
        @logged="loadDiary"
      />
      <Diary
        v-else-if="tab === 'diary'"
        :entries="entries"
        :current-date="currentDate"
        @changed="loadDiary"
      />
      <Trends
        v-else-if="tab === 'trends'"
        :profile="profile"
      />
      <Profile
        v-else-if="tab === 'profile'"
        :profile="profile"
        @updated="p => profile = p"
      />
    </main>

    <nav class="tab-bar">
      <button v-for="t in tabs" :key="t.id" class="tab-btn" :class="{ active: tab === t.id }" @click="tab = t.id">
        <span class="tab-icon">{{ t.icon }}</span>
        <span class="tab-label">{{ t.label }}</span>
      </button>
    </nav>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { api, todayStr } from './api'
import Dashboard from './components/Dashboard.vue'
import AddFood from './components/AddFood.vue'
import Diary from './components/Diary.vue'
import Trends from './components/Trends.vue'
import Profile from './components/Profile.vue'

const tabs = [
  { id: 'dashboard', label: 'Today', icon: '◎' },
  { id: 'add', label: 'Add', icon: '+' },
  { id: 'diary', label: 'Diary', icon: '≡' },
  { id: 'trends', label: 'Trends', icon: '↗' },
  { id: 'profile', label: 'Profile', icon: '☺' }
]

const tab = ref('dashboard')
const currentDate = ref(todayStr())
const entries = ref([])
const profile = ref({
  goal_calories: 2000, goal_protein: 100, goal_carbs: 250, goal_fat: 65,
  age: 25, weight_kg: 65, height_cm: 170, gender: 'male', activity_level: 'moderate',
  diet_preference: 'all', auto_calculate: true
})

const isToday = computed(() => currentDate.value === todayStr())

async function loadDiary() {
  entries.value = await api.getDiary(currentDate.value)
}

function shiftDate(delta) {
  const d = new Date(currentDate.value + 'T00:00:00')
  d.setDate(d.getDate() + delta)
  const newDate = d.toISOString().slice(0, 10)
  if (newDate > todayStr()) return
  currentDate.value = newDate
  loadDiary()
}

onMounted(async () => {
  profile.value = await api.getProfile()
  await loadDiary()
})
</script>

<style scoped>
.app-shell {
  max-width: 480px;
  margin: 0 auto;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  padding-bottom: 70px;
}
.app-header {
  padding: 24px 20px 12px;
  text-align: center;
}
.app-title {
  font-size: 26px;
  color: var(--text-primary);
}
.app-subtitle {
  font-size: 12px;
  color: var(--text-secondary);
  margin-top: 4px;
  font-family: var(--font-mono);
  letter-spacing: 0.03em;
}
.app-main {
  flex: 1;
  padding: 0 16px;
}
.tab-bar {
  position: fixed;
  bottom: 0;
  left: 50%;
  transform: translateX(-50%);
  width: 100%;
  max-width: 480px;
  display: flex;
  background: var(--surface);
  border-top: 1px solid var(--border);
  padding: 8px 4px calc(8px + env(safe-area-inset-bottom));
}
.tab-btn {
  flex: 1;
  background: none;
  border: none;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 2px;
  color: var(--text-faint);
  padding: 6px 2px;
  border-radius: var(--radius-sm);
}
.tab-btn.active {
  color: var(--accent);
}
.tab-icon {
  font-size: 18px;
  line-height: 1;
}
.tab-label {
  font-size: 10px;
  letter-spacing: 0.02em;
}
</style>
