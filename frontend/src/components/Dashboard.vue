<template>
  <div class="dashboard">
    <div class="date-row">
      <button class="nav-btn" @click="$emit('shift-date', -1)" aria-label="Previous day">‹</button>
      <h2>{{ formattedDate }}</h2>
      <button class="nav-btn" @click="$emit('shift-date', 1)" :disabled="isToday" aria-label="Next day">›</button>
    </div>

    <ThaliRing
      :calories="totals.calories"
      :calorie-goal="profile.goal_calories"
      :protein="totals.protein"
      :protein-goal="profile.goal_protein"
      :carbs="totals.carbs"
      :carbs-goal="profile.goal_carbs"
      :fat="totals.fat"
      :fat-goal="profile.goal_fat"
    />

    <div class="micro-card">
      <div class="micro-item">
        <span class="micro-label">Fiber</span>
        <span class="micro-val mono">{{ totals.fiber.toFixed(1) }}g</span>
      </div>
      <div class="micro-item">
        <span class="micro-label">Remaining</span>
        <span class="micro-val mono" :class="{ over: remaining < 0 }">
          {{ remaining >= 0 ? remaining.toFixed(0) : 'Over ' + Math.abs(remaining).toFixed(0) }} kcal
        </span>
      </div>
    </div>

    <h3 class="section-title">Today's meals</h3>
    <div v-if="entries.length === 0" class="empty-state">
      Nothing logged yet. Head to <strong>Add Food</strong> to log your first meal.
    </div>
    <div v-else class="meal-groups">
      <div v-for="meal in mealOrder" :key="meal" class="meal-group">
        <template v-if="grouped[meal] && grouped[meal].length">
          <h4 class="meal-name">{{ meal }}</h4>
          <div v-for="e in grouped[meal]" :key="e.id" class="entry-row">
            <div class="entry-main">
              <span class="entry-name">{{ e.food_name }}</span>
              <span class="entry-qty mono">
                {{ e.total_grams }}g
                <template v-if="e.component_grams">
                  ({{ e.component_grams }}g {{ e.component_name }})
                </template>
              </span>
            </div>
            <span class="entry-cal mono">{{ Math.round(e.calories) }} kcal</span>
          </div>
        </template>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import ThaliRing from './ThaliRing.vue'

const props = defineProps({
  entries: { type: Array, default: () => [] },
  profile: { type: Object, required: true },
  currentDate: { type: String, required: true },
  isToday: { type: Boolean, default: true }
})
defineEmits(['shift-date'])

const mealOrder = ['Breakfast', 'Lunch', 'Snacks', 'Dinner']

const totals = computed(() => {
  const t = { calories: 0, protein: 0, carbs: 0, fat: 0, fiber: 0 }
  for (const e of props.entries) {
    t.calories += e.calories
    t.protein += e.protein
    t.carbs += e.carbs
    t.fat += e.fat
    t.fiber += e.fiber
  }
  return t
})

const remaining = computed(() => props.profile.goal_calories - totals.value.calories)

const grouped = computed(() => {
  const g = {}
  for (const m of mealOrder) g[m] = []
  for (const e of props.entries) {
    if (!g[e.meal_type]) g[e.meal_type] = []
    g[e.meal_type].push(e)
  }
  return g
})

const formattedDate = computed(() => {
  const d = new Date(props.currentDate + 'T00:00:00')
  return d.toLocaleDateString('en-IN', { weekday: 'short', day: 'numeric', month: 'short' })
})
</script>

<style scoped>
.dashboard {
  padding: 8px 4px 24px;
}
.date-row {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 16px;
  margin-bottom: 8px;
}
.date-row h2 {
  font-size: 18px;
  font-weight: 500;
  color: var(--text-secondary);
  min-width: 160px;
  text-align: center;
}
.nav-btn {
  background: var(--surface);
  border: 1px solid var(--border);
  color: var(--text-primary);
  width: 32px;
  height: 32px;
  border-radius: 50%;
  font-size: 18px;
  line-height: 1;
  display: flex;
  align-items: center;
  justify-content: center;
}
.nav-btn:disabled {
  opacity: 0.35;
  cursor: not-allowed;
}
.micro-card {
  display: flex;
  justify-content: center;
  gap: 32px;
  margin-top: 12px;
  padding: 14px 20px;
  background: var(--surface);
  border-radius: var(--radius-md);
  border: 1px solid var(--border);
  max-width: 340px;
  margin-left: auto;
  margin-right: auto;
}
.micro-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 2px;
}
.micro-label {
  font-size: 11px;
  color: var(--text-secondary);
  text-transform: uppercase;
  letter-spacing: 0.05em;
}
.micro-val {
  font-size: 15px;
  font-weight: 600;
}
.micro-val.over {
  color: var(--protein);
}
.section-title {
  margin-top: 28px;
  margin-bottom: 12px;
  font-size: 18px;
  color: var(--text-primary);
}
.empty-state {
  color: var(--text-secondary);
  background: var(--surface);
  border: 1px dashed var(--border);
  border-radius: var(--radius-md);
  padding: 20px;
  text-align: center;
  font-size: 14px;
}
.meal-group {
  margin-bottom: 18px;
}
.meal-name {
  font-size: 13px;
  color: var(--accent);
  text-transform: uppercase;
  letter-spacing: 0.08em;
  margin-bottom: 8px;
  font-family: var(--font-body);
  font-weight: 600;
}
.entry-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px 14px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  margin-bottom: 6px;
}
.entry-main {
  display: flex;
  flex-direction: column;
  gap: 2px;
}
.entry-name {
  font-size: 14px;
}
.entry-qty {
  font-size: 12px;
  color: var(--text-secondary);
}
.entry-cal {
  font-size: 14px;
  font-weight: 600;
  color: var(--accent);
  white-space: nowrap;
}
</style>
