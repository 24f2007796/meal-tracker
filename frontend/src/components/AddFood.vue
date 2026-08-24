<template>
  <div class="add-food">
    <h2 class="page-title">Add food</h2>

    <div class="filters">
      <input
        v-model="search"
        type="text"
        placeholder="Search e.g. chicken curry, dosa, pasta..."
        class="search-input"
        @input="runSearch"
      />
      <div class="pill-row">
        <button
          v-for="d in dietOptions" :key="d.value"
          class="pill" :class="{ active: diet === d.value }"
          @click="diet = d.value; runSearch()"
        >{{ d.label }}</button>
      </div>
    </div>

    <div class="results">
      <div v-if="loading" class="hint">Searching...</div>
      <div v-else-if="foods.length === 0" class="hint">No matches. Try another search, or add it as a custom food below.</div>

      <div v-for="food in foods" :key="food.id" class="food-card">
        <button class="food-row" @click="toggleExpand(food)">
          <div class="food-info">
            <span class="food-name">{{ food.name }}</span>
            <span class="food-meta">{{ food.category }} · {{ Math.round(food.cal_per_100g) }} kcal/100g</span>
          </div>
          <span class="expand-icon">{{ expandedId === food.id ? '−' : '+' }}</span>
        </button>

        <div v-if="expandedId === food.id" class="log-panel">
          <div class="field-row">
            <label>Meal</label>
            <select v-model="form.meal_type">
              <option v-for="m in meals" :key="m">{{ m }}</option>
            </select>
          </div>

          <div class="field-row">
            <label>Portion</label>
            <select v-model="form.unitChoice" @change="applyUnit(food)">
              <option v-for="(u, idx) in food.units" :key="idx" :value="idx">{{ u.label }}</option>
              <option value="custom">Custom grams</option>
            </select>
          </div>

          <div v-if="form.unitChoice !== 'custom'" class="field-row">
            <label>Quantity</label>
            <input type="number" min="0.25" step="0.25" v-model.number="form.quantity" @input="recalcFromUnit(food)" />
          </div>
          <div v-else class="field-row">
            <label>Total grams</label>
            <input type="number" min="1" step="1" v-model.number="form.total_grams" @input="onTotalGramsChange(food)" />
          </div>

          <div v-if="food.has_component" class="field-row component-row">
            <label>{{ food.component_name }} weight (g)</label>
            <input type="number" min="0" step="5" v-model.number="form.component_grams" />
          </div>

          <div class="preview">
            <span class="mono preview-cal">{{ Math.round(preview.calories) }} kcal</span>
            <span class="mono preview-macro" style="color:var(--protein)">P {{ preview.protein.toFixed(1) }}g</span>
            <span class="mono preview-macro" style="color:var(--carbs)">C {{ preview.carbs.toFixed(1) }}g</span>
            <span class="mono preview-macro" style="color:var(--fat)">F {{ preview.fat.toFixed(1) }}g</span>
          </div>

          <button class="log-btn" @click="logFood(food)" :disabled="logging">
            {{ logging ? 'Logging...' : 'Log this' }}
          </button>
        </div>
      </div>
    </div>

    <div class="custom-food-section">
      <button class="custom-toggle" @click="showCustomForm = !showCustomForm">
        {{ showCustomForm ? '− Hide custom food form' : '+ Add your own food' }}
      </button>
      <div v-if="showCustomForm" class="custom-form">
        <input v-model="customFood.name" placeholder="Food name" />
        <select v-model="customFood.diet_type">
          <option value="veg">Veg</option>
          <option value="egg">Egg</option>
          <option value="nonveg">Non-veg</option>
        </select>
        <div class="custom-grid">
          <label>Calories/100g <input type="number" v-model.number="customFood.cal_per_100g" /></label>
          <label>Protein/100g <input type="number" v-model.number="customFood.protein_per_100g" /></label>
          <label>Carbs/100g <input type="number" v-model.number="customFood.carbs_per_100g" /></label>
          <label>Fat/100g <input type="number" v-model.number="customFood.fat_per_100g" /></label>
          <label>Fiber/100g <input type="number" v-model.number="customFood.fiber_per_100g" /></label>
        </div>
        <button class="save-custom-btn" @click="saveCustomFood">Save food to your database</button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { reactive, ref, computed } from 'vue'
import { api } from '../api'

const props = defineProps({
  currentDate: { type: String, required: true }
})
const emit = defineEmits(['logged'])

const meals = ['Breakfast', 'Lunch', 'Snacks', 'Dinner']
const dietOptions = [
  { value: '', label: 'All' },
  { value: 'veg', label: 'Veg' },
  { value: 'egg', label: 'Egg' },
  { value: 'nonveg', label: 'Non-veg' }
]

const search = ref('')
const diet = ref('')
const foods = ref([])
const loading = ref(false)
const expandedId = ref(null)
const logging = ref(false)

const form = reactive({
  meal_type: 'Breakfast',
  unitChoice: 0,
  quantity: 1,
  total_grams: 100,
  component_grams: 0
})

let searchTimer = null
function runSearch() {
  clearTimeout(searchTimer)
  searchTimer = setTimeout(async () => {
    loading.value = true
    try {
      foods.value = await api.getFoods({ search: search.value, diet: diet.value })
    } finally {
      loading.value = false
    }
  }, 250)
}
runSearch()

function toggleExpand(food) {
  if (expandedId.value === food.id) {
    expandedId.value = null
    return
  }
  expandedId.value = food.id
  form.meal_type = form.meal_type || 'Breakfast'
  form.unitChoice = food.units && food.units.length ? 0 : 'custom'
  form.quantity = 1
  applyUnit(food)
}

function applyUnit(food) {
  if (form.unitChoice === 'custom') {
    form.total_grams = 100
  } else {
    const unit = food.units[form.unitChoice]
    form.total_grams = unit.grams * form.quantity
  }
  setDefaultComponent(food)
}

function recalcFromUnit(food) {
  const unit = food.units[form.unitChoice]
  form.total_grams = unit.grams * (form.quantity || 1)
  setDefaultComponent(food)
}

function onTotalGramsChange(food) {
  setDefaultComponent(food)
}

function setDefaultComponent(food) {
  if (food.has_component) {
    const ratio = form.total_grams / (food.default_total_grams || form.total_grams)
    form.component_grams = Math.round(food.default_component_grams * ratio)
  }
}

const preview = computed(() => {
  const food = foods.value.find(f => f.id === expandedId.value)
  if (!food) return { calories: 0, protein: 0, carbs: 0, fat: 0 }
  const total = form.total_grams || 0
  if (food.has_component) {
    const comp = Math.max(0, Math.min(form.component_grams || 0, total))
    const gravy = Math.max(0, total - comp)
    return {
      calories: (comp / 100) * food.component_cal_per_100g + (gravy / 100) * food.base_cal_per_100g,
      protein: (comp / 100) * food.component_protein_per_100g + (gravy / 100) * food.base_protein_per_100g,
      carbs: (comp / 100) * food.component_carbs_per_100g + (gravy / 100) * food.base_carbs_per_100g,
      fat: (comp / 100) * food.component_fat_per_100g + (gravy / 100) * food.base_fat_per_100g
    }
  }
  return {
    calories: (total / 100) * food.cal_per_100g,
    protein: (total / 100) * food.protein_per_100g,
    carbs: (total / 100) * food.carbs_per_100g,
    fat: (total / 100) * food.fat_per_100g
  }
})

async function logFood(food) {
  logging.value = true
  try {
    const unitLabel = form.unitChoice === 'custom' ? 'custom grams' : food.units[form.unitChoice].label
    await api.addDiaryEntry({
      date: props.currentDate,
      meal_type: form.meal_type,
      food_id: food.id,
      unit_label: unitLabel,
      total_grams: form.total_grams,
      component_grams: food.has_component ? form.component_grams : null
    })
    expandedId.value = null
    emit('logged')
  } finally {
    logging.value = false
  }
}

const showCustomForm = ref(false)
const customFood = reactive({
  name: '', diet_type: 'veg',
  cal_per_100g: 0, protein_per_100g: 0, carbs_per_100g: 0, fat_per_100g: 0, fiber_per_100g: 0
})

async function saveCustomFood() {
  if (!customFood.name.trim()) return
  const created = await api.createFood({
    ...customFood,
    category: 'Custom',
    units: [{ label: 'grams', grams: 1 }]
  })
  showCustomForm.value = false
  search.value = customFood.name
  Object.assign(customFood, { name: '', diet_type: 'veg', cal_per_100g: 0, protein_per_100g: 0, carbs_per_100g: 0, fat_per_100g: 0, fiber_per_100g: 0 })
  runSearch()
}
</script>

<style scoped>
.add-food {
  padding: 8px 4px 40px;
}
.page-title {
  font-size: 20px;
  margin-bottom: 16px;
}
.search-input {
  width: 100%;
  padding: 12px 14px;
  border-radius: var(--radius-md);
  border: 1px solid var(--border);
  background: var(--surface);
  color: var(--text-primary);
  font-size: 14px;
}
.pill-row {
  display: flex;
  gap: 8px;
  margin-top: 10px;
  flex-wrap: wrap;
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
.results {
  margin-top: 18px;
}
.hint {
  color: var(--text-secondary);
  font-size: 14px;
  padding: 16px 4px;
}
.food-card {
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  margin-bottom: 8px;
  overflow: hidden;
  background: var(--surface);
}
.food-row {
  width: 100%;
  display: flex;
  justify-content: space-between;
  align-items: center;
  background: none;
  border: none;
  color: var(--text-primary);
  padding: 12px 14px;
  text-align: left;
}
.food-info {
  display: flex;
  flex-direction: column;
  gap: 2px;
}
.food-name {
  font-size: 14px;
}
.food-meta {
  font-size: 12px;
  color: var(--text-secondary);
}
.expand-icon {
  font-size: 20px;
  color: var(--accent);
  width: 24px;
  text-align: center;
}
.log-panel {
  padding: 4px 14px 16px;
  border-top: 1px solid var(--border);
  display: flex;
  flex-direction: column;
  gap: 10px;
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
  flex-shrink: 0;
}
.field-row select, .field-row input {
  flex: 1;
  max-width: 180px;
  padding: 8px 10px;
  border-radius: var(--radius-sm);
  border: 1px solid var(--border);
  background: var(--surface-raised);
  color: var(--text-primary);
  font-size: 13px;
}
.component-row label {
  color: var(--text-primary);
}
.preview {
  display: flex;
  gap: 14px;
  align-items: center;
  padding: 10px 12px;
  background: var(--surface-raised);
  border-radius: var(--radius-sm);
  flex-wrap: wrap;
}
.preview-cal {
  font-weight: 700;
  color: var(--accent);
  font-size: 15px;
}
.preview-macro {
  font-size: 12px;
}
.log-btn {
  background: var(--accent);
  color: var(--bg);
  border: none;
  padding: 10px;
  border-radius: var(--radius-sm);
  font-weight: 600;
  font-size: 14px;
}
.log-btn:disabled {
  opacity: 0.6;
}
.custom-food-section {
  margin-top: 24px;
}
.custom-toggle {
  background: none;
  border: 1px dashed var(--border);
  color: var(--text-secondary);
  padding: 10px 14px;
  border-radius: var(--radius-sm);
  width: 100%;
  font-size: 13px;
}
.custom-form {
  margin-top: 12px;
  display: flex;
  flex-direction: column;
  gap: 10px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  padding: 14px;
}
.custom-form input, .custom-form select {
  padding: 9px 10px;
  border-radius: var(--radius-sm);
  border: 1px solid var(--border);
  background: var(--surface-raised);
  color: var(--text-primary);
  font-size: 13px;
}
.custom-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 8px;
}
.custom-grid label {
  display: flex;
  flex-direction: column;
  gap: 4px;
  font-size: 12px;
  color: var(--text-secondary);
}
.save-custom-btn {
  background: var(--surface-raised);
  border: 1px solid var(--border);
  color: var(--text-primary);
  padding: 10px;
  border-radius: var(--radius-sm);
  font-size: 13px;
}
</style>
