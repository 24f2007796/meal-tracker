<template>
  <svg viewBox="0 0 340 380" class="thali-ring" role="img" :aria-label="ariaLabel">
    <!-- background track for main ring -->
    <circle cx="170" cy="190" r="86" fill="none" stroke="var(--border)" stroke-width="16" />
    <!-- main calorie progress ring -->
    <circle
      cx="170" cy="190" r="86" fill="none"
      stroke="var(--accent)" stroke-width="16" stroke-linecap="round"
      :stroke-dasharray="mainCircumference"
      :stroke-dashoffset="mainOffset"
      transform="rotate(-90 170 190)"
    />
    <text x="170" y="180" text-anchor="middle" class="ring-cal-num">{{ Math.round(calories) }}</text>
    <text x="170" y="202" text-anchor="middle" class="ring-cal-label">of {{ Math.round(calorieGoal) }} kcal</text>

    <!-- Protein katori (top) -->
    <g>
      <circle cx="170" cy="54" r="30" fill="none" stroke="var(--border)" stroke-width="9" />
      <circle
        cx="170" cy="54" r="30" fill="none"
        stroke="var(--protein)" stroke-width="9" stroke-linecap="round"
        :stroke-dasharray="miniCircumference"
        :stroke-dashoffset="miniOffset(protein, proteinGoal)"
        transform="rotate(-90 170 54)"
      />
      <text x="170" y="59" text-anchor="middle" class="mini-num">{{ Math.round(protein) }}g</text>
    </g>
    <text x="170" y="14" text-anchor="middle" class="mini-label">Protein</text>

    <!-- Carbs katori (bottom left) -->
    <g>
      <circle cx="72" cy="316" r="30" fill="none" stroke="var(--border)" stroke-width="9" />
      <circle
        cx="72" cy="316" r="30" fill="none"
        stroke="var(--carbs)" stroke-width="9" stroke-linecap="round"
        :stroke-dasharray="miniCircumference"
        :stroke-dashoffset="miniOffset(carbs, carbsGoal)"
        transform="rotate(-90 72 316)"
      />
      <text x="72" y="321" text-anchor="middle" class="mini-num">{{ Math.round(carbs) }}g</text>
    </g>
    <text x="72" y="365" text-anchor="middle" class="mini-label">Carbs</text>

    <!-- Fat katori (bottom right) -->
    <g>
      <circle cx="268" cy="316" r="30" fill="none" stroke="var(--border)" stroke-width="9" />
      <circle
        cx="268" cy="316" r="30" fill="none"
        stroke="var(--fat)" stroke-width="9" stroke-linecap="round"
        :stroke-dasharray="miniCircumference"
        :stroke-dashoffset="miniOffset(fat, fatGoal)"
        transform="rotate(-90 268 316)"
      />
      <text x="268" y="321" text-anchor="middle" class="mini-num">{{ Math.round(fat) }}g</text>
    </g>
    <text x="268" y="365" text-anchor="middle" class="mini-label">Fat</text>
  </svg>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  calories: { type: Number, default: 0 },
  calorieGoal: { type: Number, default: 2000 },
  protein: { type: Number, default: 0 },
  proteinGoal: { type: Number, default: 100 },
  carbs: { type: Number, default: 0 },
  carbsGoal: { type: Number, default: 250 },
  fat: { type: Number, default: 0 },
  fatGoal: { type: Number, default: 65 }
})

const mainCircumference = 2 * Math.PI * 86
const miniCircumference = 2 * Math.PI * 30

const mainOffset = computed(() => {
  const pct = Math.min(props.calories / (props.calorieGoal || 1), 1)
  return mainCircumference * (1 - pct)
})

function miniOffset(value, goal) {
  const pct = Math.min(value / (goal || 1), 1)
  return miniCircumference * (1 - pct)
}

const ariaLabel = computed(() =>
  `${Math.round(props.calories)} of ${Math.round(props.calorieGoal)} calories eaten today. ` +
  `Protein ${Math.round(props.protein)} of ${Math.round(props.proteinGoal)} grams, ` +
  `Carbs ${Math.round(props.carbs)} of ${Math.round(props.carbsGoal)} grams, ` +
  `Fat ${Math.round(props.fat)} of ${Math.round(props.fatGoal)} grams.`
)
</script>

<style scoped>
.thali-ring {
  width: 100%;
  max-width: 340px;
  height: auto;
  display: block;
  margin: 0 auto;
}
.ring-cal-num {
  font-family: var(--font-display);
  font-size: 40px;
  font-weight: 600;
  fill: var(--text-primary);
}
.ring-cal-label {
  font-family: var(--font-mono);
  font-size: 12px;
  fill: var(--text-secondary);
}
.mini-num {
  font-family: var(--font-mono);
  font-size: 13px;
  font-weight: 600;
  fill: var(--text-primary);
}
.mini-label {
  font-family: var(--font-body);
  font-size: 12px;
  fill: var(--text-secondary);
}
circle {
  transition: stroke-dashoffset 0.6s ease;
}
</style>
