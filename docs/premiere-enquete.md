<script setup>
import ReservationLab from './.vitepress/theme/ReservationLab.vue'
</script>

# Deux confirmations pour un seul banc

Il est 10 h. Deux personnes arrivent à l’atelier avec un courriel de confirmation pour le même banc. Ton application affiche les deux réservations. Tu dois pouvoir dire à quel moment le système aurait encore pu en refuser une.

**Ton premier pari**. Si la première demande a déjà obtenu « libre », la seconde peut-elle obtenir la même réponse ? Avance dans la trace jusqu’à ce que tu voies ce qui se passe.

<ReservationLab />

## Change un seul paramètre

Choisis « Lecture et écriture dans la même transaction d’écriture » et relance les étapes. Avant la dernière, prédis ce que B va lire. Puis décale son créneau à 11 h. Ton correctif doit faire deux choses à la fois : refuser un conflit et laisser passer une réservation légitime.

<details>
<summary>Indice si les deux traces te semblent équivalentes</summary>

Repère à quel moment B lit le calendrier dans chaque trace. Dans la première, la décision de B survit à une écriture que B n’a jamais vue. Dans la deuxième, B attend l’écriture de A avant de prendre sa propre décision.

</details>

## Explique l’incident comme dans une revue de code

Écris un commentaire de trois phrases pour la personne qui propose de régler le bug en désactivant le bouton « Réserver » pendant l’appel réseau. Indique ce que voit chaque serveur, à quel moment l’état change et quelle propriété la correction doit garantir.

<details>
<summary>Comparer avec une explication possible</summary>

Le bouton évite une deuxième soumission dans le même onglet. Deux personnes peuvent lancer leurs appels dans deux onglets ou appareils différents, et les deux serveurs peuvent lire « libre » avant la première écriture. La décision et l’écriture doivent être protégées ensemble là où le calendrier est partagé pour que deux réservations incompatibles ne deviennent jamais durables.

</details>

Ce que tu viens de formuler est un **invariant de concurrence**. Pour le mettre en défaut, une seule séquence suffit. Pour défendre le correctif, il faut examiner les états qu’il peut produire. Cette distinction va guider le reste de ton travail.

## Mets la règle à l’épreuve

[Compare les deux créneaux sur une ligne du temps](./cours/mathematiques) en faisant varier le départ de B. À quel instant exact le conflit disparaît-il ?

## Choisis ta suite

- [Reproduire l’incident sur SQLite](./projets/reservation). Deux clients écrivent dans la même base. Ta preuve est le résultat vu depuis une troisième connexion.
- [Lire le raisonnement sur les transactions](./cours/distribution). À utiliser si tu veux savoir ce qu’une transaction d’écriture garantit et où elle cesse de suffire.
- [Voir la suite des missions](./parcours). Une fois le calendrier fiable, tu remonteras une panne, puis tu décideras si ça vaut la peine d’introduire un modèle prédictif.
