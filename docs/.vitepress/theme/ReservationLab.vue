<script setup>
import { computed, ref } from 'vue'

const mode = ref('separate')
const schedule = ref('overlap')
const step = ref(0)
const separate = [
  'A demande le banc. Le serveur lit « libre ».',
  'B demande le même banc. Le serveur lit encore « libre ».',
  'A enregistre sa réservation et reçoit une confirmation.',
  'B enregistre aussi sa réservation en se fiant à sa lecture précédente.'
]
const atomic = [
  'A acquiert le droit de modifier le calendrier et lit « libre ».',
  'B demande le même droit d’écriture. Sa demande attend.',
  'A enregistre sa réservation, puis libère le verrou.',
  'B acquiert le verrou et relit le calendrier. Le banc est occupé sur le créneau demandé. B reçoit un refus.'
]
const adjacent = [
  'A commence sa transaction pour le créneau de 10 h à 11 h.',
  'B demande le créneau de 11 h à midi. Sa transaction attend.',
  'A enregistre son créneau et libère le verrou.',
  'B compare les deux créneaux. Ils se touchent à 11 h sans se chevaucher. B reçoit une confirmation.'
]
const trace = computed(() => {
  if (mode.value === 'separate') return separate
  return schedule.value === 'adjacent' ? adjacent : atomic
})
const result = computed(() => {
  if (step.value === 0) return 'Calendrier vide.'
  if (step.value < 3) return 'Aucune réservation enregistrée.'
  if (step.value === 3) return 'A a une réservation confirmée.'
  if (mode.value === 'separate') return 'Incident reproduit. Deux confirmations pour le même banc à la même heure.'
  if (schedule.value === 'adjacent') return 'Deux confirmations sur des créneaux qui se suivent.'
  return 'Une confirmation et un refus. Le banc est réservé une seule fois.'
})

function restart() {
  step.value = 0
}
</script>

<template>
  <section class="reservation-lab" aria-labelledby="lab-title">
    <h2 id="lab-title">Le calendrier à l’instant de l’incident</h2>
    <label for="implementation">Implémentation</label>
    <select id="implementation" v-model="mode" @change="restart">
      <option value="separate">Lecture puis écriture séparées</option>
      <option value="atomic">Lecture et écriture dans la même transaction d’écriture</option>
    </select>
    <template v-if="mode === 'atomic'">
      <label for="interval-choice">Créneau de B</label>
      <select id="interval-choice" v-model="schedule" @change="restart">
        <option value="overlap">10 h à 11 h, comme A</option>
        <option value="adjacent">11 h à midi</option>
      </select>
    </template>
    <div class="lab-controls">
      <button type="button" :disabled="step === trace.length" @click="step++">Exécuter l’étape suivante</button>
      <button type="button" class="secondary" @click="restart">Remettre à zéro</button>
    </div>
    <ol v-if="step" class="lab-trace">
      <li v-for="event in trace.slice(0, step)" :key="event">{{ event }}</li>
    </ol>
    <p role="status" class="lab-result">{{ result }}</p>
  </section>
</template>

<style scoped>
.reservation-lab {
  margin-block: 1.5rem;
  padding: clamp(1rem, 4vw, 2rem);
  border: 1px solid var(--vp-c-divider);
  border-radius: 1rem;
  background: var(--vp-c-bg-soft);
}
.reservation-lab h2 {
  margin-block: 0 1rem;
  padding: 0;
  border: 0;
}
.reservation-lab label {
  display: block;
  font-weight: 600;
  margin-block: .7rem .25rem;
}
.reservation-lab select, .lab-controls button {
  font: inherit;
  border: 1px solid var(--vp-c-text-2);
  border-radius: .5rem;
  padding: .55rem .7rem;
  color: var(--vp-c-text-1);
  background: var(--vp-c-bg);
}
.reservation-lab select {
  max-width: 100%;
  width: 100%;
}
.lab-controls {
  display: flex;
  flex-wrap: wrap;
  gap: .7rem;
  margin-top: 1rem;
}
.lab-controls button:first-child {
  background: var(--vp-button-brand-bg);
  color: var(--vp-button-brand-text);
}
.lab-controls button:disabled {
  opacity: .7;
  cursor: default;
}
.lab-result {
  font-weight: 650;
}
.reservation-lab :focus-visible {
  outline: 2px solid var(--vp-c-brand-1);
  outline-offset: 3px;
}
</style>
