<template>
  <div class="profile">
    <h2 class="page-title">Profile & goals</h2>

    <div class="form-card">
      <h4>About you</h4>
      <div class="grid-2">
        <label>Age <input type="number" v-model.number="form.age" /></label>
        <label>Gender
          <select v-model="form.gender">
            <option value="male">Male</option>
            <option value="female">Female</option>
          </select>
        </label>
        <label>Weight (kg) <input type="number" v-model.number="form.weight_kg" /></label>
        <label>Height (cm) <input type="number" v-model.number="form.height_cm" /></label>
      </div>
      <label class="full">Activity level
        <select v-model="form.activity_level">
          <option value="sedentary">Sedentary (little exercise)</option>
          <option value="light">Light (1-3 days/week)</option>
          <option value="moderate">Moderate (3-5 days/week)</option>
          <option value="active">Active (6-7 days/week)</option>
          <option value="very_active">Very active (physical job / 2x training)</option>
        </select>
      </label>
      <label class="full">Diet preference
        <select v-model="form.diet_preference">
          <option value="all">All</option>
          <option value="veg">Vegetarian</option>
          <option value="egg">Eggetarian</option>
          <option value="nonveg">Non-vegetarian</option>
        </select>
      </label>
    </div>

    <div class="form-card">
      <div class="toggle-row">
        <h4>Goals</h4>
        <label class="switch">
          <input type="checkbox" v-model="form.auto_calculate" />
          Auto-calculate
        </label>
      </div>

      <div v-if="form.auto_calculate" class="calc-preview">
        <div class="calc-row"><span>BMR</span><span class="mono">{{ Math.round(bmr) }} kcal</span></div>
        <div class="calc-row"><span>Maintenance (TDEE)</span><span class="mono">{{ Math.round(tdee) }} kcal</span></div>
        <p class="hint">Goals below are set to your maintenance calories with a balanced 30P / 40C / 30F split.</p>
      </div>

      <div class="grid-2">
        <label>Calories <input type="number" v-model.number="form.goal_calories" :disabled="form.auto_calculate" /></label>
        <label>Protein (g) <input type="number" v-model.number="form.goal_protein" :disabled="form.auto_calculate" /></label>
        <label>Carbs (g) <input type="number" v-model.number="form.goal_carbs" :disabled="form.auto_calculate" /></label>
        <label>Fat (g) <input type="number" v-model.number="form.goal_fat" :disabled="form.auto_calculate" /></label>
      </div>
    </div>

    <button class="save-btn" @click="save">{{ saved ? 'Saved ✓' : 'Save profile' }}</button>
  </div>
</template>

<script setup>
import { reactive, computed, watch, ref } from 'vue'
import { api } from '../api'

const props = defineProps({
  profile: { type: Object, required: true }
})
const emit = defineEmits(['updated'])

const form = reactive({ ...props.profile })
const saved = ref(false)

const ACTIVITY_MULT = {
  sedentary: 1.2, light: 1.375, moderate: 1.55, active: 1.725, very_active: 1.9
}

const bmr = computed(() => {
  const base = 10 * form.weight_kg + 6.25 * form.height_cm - 5 * form.age
  return form.gender === 'female' ? base - 161 : base + 5
})
const tdee = computed(() => bmr.value * (ACTIVITY_MULT[form.activity_level] || 1.2))

watch([bmr, tdee, () => form.auto_calculate], () => {
  if (form.auto_calculate) {
    form.goal_calories = Math.round(tdee.value)
    form.goal_protein = Math.round((tdee.value * 0.3) / 4)
    form.goal_carbs = Math.round((tdee.value * 0.4) / 4)
    form.goal_fat = Math.round((tdee.value * 0.3) / 9)
  }
}, { immediate: true })

async function save() {
  const updated = await api.updateProfile(form)
  emit('updated', updated)
  saved.value = true
  setTimeout(() => (saved.value = false), 1500)
}
</script>

<style scoped>
.profile {
  padding: 8px 4px 40px;
}
.page-title {
  font-size: 20px;
  margin-bottom: 16px;
}
.form-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  padding: 16px;
  margin-bottom: 14px;
}
.form-card h4 {
  font-size: 14px;
  color: var(--text-secondary);
  margin-bottom: 12px;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  font-family: var(--font-body);
  font-weight: 600;
}
.grid-2 {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 10px;
}
label {
  display: flex;
  flex-direction: column;
  gap: 4px;
  font-size: 12px;
  color: var(--text-secondary);
}
label.full {
  margin-top: 10px;
}
input, select {
  padding: 9px 10px;
  border-radius: var(--radius-sm);
  border: 1px solid var(--border);
  background: var(--surface-raised);
  color: var(--text-primary);
  font-size: 14px;
}
input:disabled {
  opacity: 0.5;
}
.toggle-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.switch {
  flex-direction: row;
  align-items: center;
  gap: 6px;
  font-size: 12px;
}
.switch input {
  width: auto;
}
.calc-preview {
  background: var(--surface-raised);
  border-radius: var(--radius-sm);
  padding: 10px 12px;
  margin-bottom: 12px;
}
.calc-row {
  display: flex;
  justify-content: space-between;
  font-size: 13px;
  padding: 2px 0;
}
.hint {
  font-size: 11px;
  color: var(--text-faint);
  margin: 6px 0 0;
}
.save-btn {
  width: 100%;
  background: var(--accent);
  color: var(--bg);
  border: none;
  padding: 12px;
  border-radius: var(--radius-md);
  font-weight: 600;
  font-size: 14px;
}
</style>
