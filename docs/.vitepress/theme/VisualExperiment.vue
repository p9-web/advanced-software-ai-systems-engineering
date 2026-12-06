<script setup>
import { ref, computed } from 'vue'
const props = defineProps({ subject: {type: String, required: true} })
const bayes = props.subject === 'bayes'
const value = ref(bayes ? 2 : 10)
const detected = computed(() => value.value * 90)
const falseAlarms = computed(() => (100 - value.value) * 5)
const share = computed(() => 100 * detected.value / (detected.value + falseAlarms.value))
const overlap = computed(() => Math.max(0, Math.min(11, value.value + 1) - Math.max(9, value.value)))
const fmt = n => n.toLocaleString('fr-CA', { maximumFractionDigits: 1 })
</script>
<template>
<figure class="experiment">
  <figcaption><strong>{{ bayes ? 'Une alerte arrive. Y aura-t-il vraiment une panne ?' : 'À quel instant le banc redevient-il disponible ?' }}</strong></figcaption>
  <p>{{ bayes ? 'Sur 10 000 appareils, le capteur détecte 90 % des pannes et alerte sur 5 % des appareils sains. Avant de déplacer le curseur, prédis si les vraies alertes seront majoritaires quand 10 % des appareils tomberont en panne.' : 'A occupe le banc de 9 h à 11 h. B en a besoin pendant une heure. Fais glisser son créneau et cherche le premier départ possible à partir de 9 h.' }}</p>
  <label>{{ bayes ? 'Appareils qui tomberont en panne' : 'Début de B (heure décimale)' }} · <b>{{ fmt(value) }} {{ bayes ? '%' : 'h' }}</b>
    <input v-model.number="value" type="range" :min="bayes ? 1 : 9" :max="bayes ? 20 : 12" :step="bayes ? 1 : 0.25">
  </label>
  <template v-if="bayes">
    <div class="caption">Composition des {{ fmt(detected + falseAlarms) }} alertes attendues</div>
    <div class="stack" aria-hidden="true"><i :style="{width:share+'%'}"></i></div>
    <div class="legend"><span>● Panne · {{ detected }}</span><span>▧ Fausse alerte · {{ falseAlarms }}</span></div>
    <p aria-live="polite">Parmi les alertes, <strong>{{ fmt(share) }} %</strong> correspondent à une panne.</p>
  </template>
  <template v-else>
    <svg viewBox="0 0 360 110" role="img" :aria-label="'A de 9 à 11 h. B de '+fmt(value)+' à '+fmt(value+1)+' h.'">
      <g v-for="n in 5" :key="n"><line :x1="40+(n-1)*73" :x2="40+(n-1)*73" y1="24" y2="99" stroke="currentColor" opacity=".23"/><text :x="40+(n-1)*73" y="18" text-anchor="middle">{{ n+8 }} h</text></g>
      <text x="9" y="53">A</text><text x="9" y="87">B</text>
      <rect x="40" y="35" width="146" height="22" rx="4" fill="#278060"/>
      <rect :x="40+(value-9)*73" y="69" width="73" height="22" rx="4" fill="#ad6028"/>
    </svg>
    <p aria-live="polite">{{ overlap ? 'Temps réservé en double : '+fmt(overlap*60)+' min.' : 'Les deux réservations peuvent être confirmées.' }}</p>
  </template>
  <details><summary>{{ bayes ? 'Expliquer le basculement' : 'Passer du dessin au test' }}</summary>
  <p>{{ bayes ? 'À 2 %, les 200 appareils qui tomberont en panne produisent 180 vraies alertes. Les 9 800 autres produisent 490 fausses alertes. À 10 %, les comptes deviennent 900 et 450. Le capteur est identique dans les deux ateliers. C’est la taille de chaque groupe qui change la composition des alertes.' : 'Deux créneaux se chevauchent si le plus tardif des deux débuts précède strictement la plus précoce des deux fins. À 10 h 45, il reste 15 minutes communes. À 11 h exactement, aucune minute n’est partagée. Un test qui utilise ≤ refuserait à tort cette réservation.' }}</p></details>
</figure>
</template>
<style scoped>
.experiment {margin:1.2rem 0 2rem;padding:clamp(1rem,4vw,2rem);border:1px solid var(--vp-c-divider);border-radius:1rem;background:var(--vp-c-bg-soft)}
figcaption {font-size:1.35rem;line-height:1.4}.experiment label {display:block;font-weight:600}.experiment input {display:block;width:100%;margin:.8rem 0 1.4rem;accent-color:var(--vp-c-brand-1)}
.caption,.legend {font-size:.9rem}.stack {height:2rem;overflow:hidden;border-radius:.4rem;background:repeating-linear-gradient(130deg,#b87442 0 6px,#e3b798 6px 10px);margin:.5rem 0}.stack i {display:block;height:100%;background:#278060}.legend {display:flex;flex-wrap:wrap;justify-content:space-between;gap:.5rem}
svg {display:block;width:100%;max-width:40rem}svg text {font:14px system-ui;fill:currentColor}.experiment summary {cursor:pointer;text-decoration:underline}
</style>
