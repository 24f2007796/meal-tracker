<template>
  <div class="diary">
    <h2 class="page-title">Diary — {{ formattedDate }}</h2>

    <div v-if="entries.length === 0" class="empty-state">No entries logged for this day.</div>

    <div v-for="meal in mealOrder" :key="meal" class="meal-group">
      <template v-if="grouped[meal] && grouped[meal].length">
        <h4 class="meal-name">{{ meal }} · {{ Math.round(mealTotal(meal)) }} kcal</h4>
        <div v-for="e in grouped[meal]" :key="e.id" class="entry-card">
          <div v-if="editingId !== e.id" class="entry-view">
            <div class="entry-main">
              <span class="entry-name">{{ e.food_name }}</span>
              <span class="entry-qty mono">
                {{ e.total_grams }}g
                <template v-if="e.component_grams">
                  ({{ e.component_grams }}g {{ e.component_name }})
                </template>
                · {{ e.unit_label }}
              </span>
            </div>
            <div class="entry-actions">
              <span class="entry-cal mono">{{ Math.round(e.calories) }} kcal</span>
              <button class="icon-btn" @click="startEdit(e)" aria-label="Edit">✎</button>
              <button class="icon-btn danger" @click="remove(e)" aria-label="Delete">✕</button>
            </div>
          </div>

          <div v-else class="entry-edit">
            <div class="field-row">
              <label>Meal</label>
              <select v-model="editForm.meal_type">
                <option v-for="m in mealOrder" :key="m">{{ m }}</option>
              </select>
            </div>
            <div class="field-row">
              <label>Total grams</label>
              <input type="number" v-model.number="editForm.total_grams" />
            </div>
            <div v-if="e.component_name" class="field-row">
              <label>{{ e.component_name }} (g)</label>
              <input type="number" v-model.number="editForm.component_grams" />
            </div>
            <div class="edit-actions">
              <button class="save-btn" @click="saveEdit(e)">Save</button>
              <button class="cancel-btn" @click="editingId = null">Cancel</button>
            </div>
          </div>
        </div>
      </template>
    </div>
  </div>
</template>

<script setup>
import { reactive, ref, computed } from 'vue'
import { api } from '../api'

const props = defineProps({
  entries: { type: Array, default: () => [] },
  currentDate: { type: String, required: true }
})
const emit = defineEmits(['changed'])

const mealOrder = ['Breakfast', 'Lunch', 'Snacks', 'Dinner']

const grouped = computed(() => {
  const g = {}
  for (const m of mealOrder) g[m] = []
  for (const e of props.entries) {
    if (!g[e.meal_type]) g[e.meal_type] = []
    g[e.meal_type].push(e)
  }
  return g
})

function mealTotal(meal) {
  return (grouped.value[meal] || []).reduce((s, e) => s + e.calories, 0)
}

const editingId = ref(null)
const editForm = reactive({ meal_type: 'Breakfast', total_grams: 0, component_grams: 0 })

function startEdit(e) {
  editingId.value = e.id
  editForm.meal_type = e.meal_type
  editForm.total_grams = e.total_grams
  editForm.component_grams = e.component_grams || 0
}

async function saveEdit(e) {
  await api.updateDiaryEntry(e.id, {
    meal_type: editForm.meal_type,
    total_grams: editForm.total_grams,
    component_grams: e.component_name ? editForm.component_grams : null
  })
  editingId.value = null
  emit('changed')
}

async function remove(e) {
  await api.deleteDiaryEntry(e.id)
  emit('changed')
}

const formattedDate = computed(() => {
  const d = new Date(props.currentDate + 'T00:00:00')
  return d.toLocaleDateString('en-IN', { weekday: 'long', day: 'numeric', month: 'short', year: 'numeric' })
})
</script>

<style scoped>
.diary {
  padding: 8px 4px 40px;
}
.page-title {
  font-size: 20px;
  margin-bottom: 16px;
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
  margin-bottom: 20px;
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
.entry-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  margin-bottom: 6px;
  padding: 10px 14px;
}
.entry-view {
  display: flex;
  justify-content: space-between;
  align-items: center;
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
.entry-actions {
  display: flex;
  align-items: center;
  gap: 8px;
}
.entry-cal {
  font-size: 14px;
  font-weight: 600;
  color: var(--accent);
  white-space: nowrap;
}
.icon-btn {
  background: none;
  border: 1px solid var(--border);
  color: var(--text-secondary);
  width: 26px;
  height: 26px;
  border-radius: 50%;
  font-size: 12px;
}
.icon-btn.danger:hover {
  border-color: var(--danger);
  color: var(--danger);
}
.entry-edit {
  display: flex;
  flex-direction: column;
  gap: 8px;
}
.field-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}
.field-row label {
  font-size: 13px;
  color: var(--text-secondary);
}
.field-row select, .field-row input {
  flex: 1;
  max-width: 160px;
  padding: 7px 9px;
  border-radius: var(--radius-sm);
  border: 1px solid var(--border);
  background: var(--surface-raised);
  color: var(--text-primary);
  font-size: 13px;
}
.edit-actions {
  display: flex;
  gap: 8px;
  justify-content: flex-end;
  margin-top: 4px;
}
.save-btn {
  background: var(--accent);
  color: var(--bg);
  border: none;
  padding: 8px 14px;
  border-radius: var(--radius-sm);
  font-weight: 600;
  font-size: 13px;
}
.cancel-btn {
  background: none;
  border: 1px solid var(--border);
  color: var(--text-secondary);
  padding: 8px 14px;
  border-radius: var(--radius-sm);
  font-size: 13px;
}
</style>
