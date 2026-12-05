# P4 · Décision et mise en service

Deux appareils peuvent tomber en panne. A paraît prioritaire et peut être entretenu à 10 h ou 11 h. B ne peut être entretenu qu’à 10 h. Tu as un technicien et les deux interventions ont une valeur positive.

**Ta décision.** Prends un instant pour établir un horaire. Puis imagine qu’un membre réserve A à 11 h juste avant que tu enregistres le plan. Qu’est-ce qui doit encore être vrai lorsque le système confirme ce plan ?

<details>
<summary>Comparer ton plan et préparer la suite</summary>

Commencer par fixer A à 10 h élimine B. Fixer B à 10 h et A à 11 h permet les deux interventions. Une réservation confirmée dans l’intervalle rend ce plan obsolète. Le planificateur doit donc vérifier de nouveau les contraintes au moment de l’écriture et être capable de repartir de l’état courant.

</details>

## Mandat

Atelier dispose d’un technicien et de quelques créneaux. La maintenance doit avoir lieu pendant un créneau admissible afin de respecter les réservations de P1, tandis que les interventions retenues sont transmises selon P2. Le risque estimé par P3 entre dans la décision, avec une option de revue humaine quand l’estimation est fragile. Tu dois pouvoir défendre le système devant une personne responsable des opérations, reproduire son résultat et revenir à la règle existante.

**Prérequis** — P1 à P3, optimisation combinatoire, règles symboliques, invariants et observabilité. **Preuves** — Un dossier de décision avec provenance des entrées, oracle, vérification, journal d’une décision et exercice de repli.

## Modèle

Pour l’équipement $i$ et le créneau $t$, $x_{it}\in\{0,1\}$ vaut un lorsque la maintenance est décidée. La valeur $u_i=0{,}75p_iL_i-4$ représente une économie attendue selon un modèle hypothétique, avec risque $p_i$, perte $L_i$, efficacité d’intervention 75 % et coût de 4 unités. Maximise $\sum_{i,t}u_ix_{it}$ sous contraintes.

1. Chaque équipement reçoit au plus un créneau, donc $\sum_t x_{it}\le1$.
2. Chaque créneau peut recevoir au plus un équipement pour le technicien, donc $\sum_i x_{it}\le1$.
3. Un équipement réservé, indisponible ou sous le seuil de confiance reste exclu de l’attribution automatique. Le cas de confiance insuffisante apparaît dans la file de revue. La note de confiance est fournie par la fixture et distingue la fiabilité opérationnelle d’une estimation de sa valeur de risque.

| Équipement | Risque | Perte | Confiance | Créneaux possibles | Valeur |
| --- | ---: | ---: | ---: | --- | ---: |
| A | 0,6 | 40 | 0,9 | 1, 2 | 14 |
| B | 0,5 | 40 | 0,9 | 1 | 11 |
| C | 0,9 | 90 | 0,4 | 2 | 56,75 |

Le seuil de confiance est 0,6. Le choix glouton qui assigne A à son premier créneau obtient seulement 14. L’affectation de A au 2 et de B au 1 vaut 25. C retourne en revue humaine.

## Marche guidée

1. Exprime et teste les règles d’éligibilité avec des entrées déterministes. Chaque exclusion émise devrait expliquer sa cause, par exemple un calendrier occupé, une estimation incertaine ou une capacité nulle.
2. Implémente un oracle qui énumère les créneaux ou l’absence d’attribution pour chaque équipement. Si chaque équipement admet au plus $m$ créneaux, le produit des possibilités peut atteindre $(m+1)^n$ pour $n$ équipements. Garde cet oracle pour les petits cas et compare une seconde approche, par exemple un programme linéaire en nombres entiers ou un appariement pondéré dans le modèle à un technicien.
3. Ajoute un contrôle indépendant de faisabilité. Sur de petits cas aléatoires à graine fixe, compare objectif et faisabilité à l’oracle. Génère des situations sans créneau, des utilités négatives, des égalités, et des modifications de réservations entre calcul et engagement.
4. Sépare la décision candidate de la validation durable. Récupère les réservations à la version $v$, produit un plan candidat, puis vérifie atomiquement que les créneaux nécessaires sont encore disponibles avant de les engager. En cas de version obsolète, rejette avec une raison observable et régénère avec l’état actuel. L’invariant de P1 s’applique aux maintenances engagées.
5. En **shadow mode**, calcule le plan sans engager les opérations. Journalise l’identifiant de décision, la version du calendrier, des données, des règles et de la fonction objectif, la politique de départage, ainsi que les attributions et les exclusions. Compare la politique existante avec le candidat sur les mêmes entrées. Définis les conditions de désactivation immédiate, dont toute violation d’invariant, puis exerce le retour à la règle existante et confirme qu’aucun événement candidat n’est publié.

## Corrigé de référence

Le module `examples/project_decision.py` propose deux algorithmes. L’oracle énumère toutes les affectations. La programmation dynamique mémorise le meilleur résultat atteignable à partir de l’équipement d’indice $i$ et de l’ensemble $S$ des créneaux déjà occupés. Elle compare l’abstention, de valeur $V(i+1,S)$, à chaque choix admissible $u_i+V(i+1,S\cup\{t\})$. Le cas terminal vaut zéro. Avec $n$ équipements et $m$ créneaux, le nombre d’états est borné par $(n+1)2^m$, et chaque état examine au plus $m$ attributions. La référence vérifie séparément l’objectif et la faisabilité sur 100 petits cas à graine fixe. Un cas avec plusieurs optima peut produire des plannings différents mais de valeur égale.

Pour l’engagement, `plan` lit les réservations et l’occupation du technicien dans un instantané. `commit` prend le verrou d’écriture de SQLite, relit cet état, valide les créneaux, puis inscrit la protection du calendrier de P1, l’intervention et son événement d’outbox de P2 dans la même transaction. La contrainte d’unicité du créneau protège aussi la capacité du technicien. Le relayeur de P2 transmet les événements déjà engagés.

Le test injecte une réservation de A au créneau 2 entre le calcul et l’engagement. Le candidat devient obsolète et la base contient zéro maintenance et zéro événement. La référence relit le calendrier puis propose sans publier un nouveau candidat, A au créneau 1 pour 14. Une validation active explicite engage ensuite ce candidat. Le test vérifie que le chemin de réservation habituel refuse désormais A au créneau 1 et que le relayeur livre exactement une intervention. Pour le repli, le mode `manual` rend les dossiers à la revue humaine sans ajouter de maintenance ni d’événement. Les interventions déjà engagées restent des obligations de l’atelier.

L’oracle calcule un optimum sous le modèle déclaré. Les coûts, risques et gains de la fixture restent des hypothèses. Un dossier prudent doit étudier la sensibilité à l’efficacité de 75 %, à la perte estimée et à la couverture des données. Explique la situation où l’optimum du modèle est inadéquat malgré un solveur correct. Par exemple, le coût d’une interruption représente mal un équipement essentiel dont la panne interrompt plusieurs opérations.

## Critères d’acceptation

| ID | Points | Preuve |
| --- | ---: | --- |
| D1 | 25 | Objectif, règles et risque distingués, oracle et contre-exemple glouton |
| D2 | 25 | Contrôles de faisabilité, comparaison indépendante sur petits cas |
| D3 | 25 | Engagement sous concurrence et absence d’événements sur décision obsolète |
| D4 | 25 | Replay, raisons d’abstention, analyse de sensibilité et exercice de repli |

D2 et D3 sont bloquants. **Transfert** — Introduis une maintenance de deux créneaux contigus et des créneaux indisponibles. Transforme les variables en choix d’un instant de début et chaque contrainte de capacité en somme des interventions couvrant effectivement le créneau. Construis un exemple où vérifier seulement les heures de début autoriserait une collision.

## Références

- [Google OR-Tools · Employee scheduling](https://developers.google.com/optimization/scheduling/employee_scheduling)
- [NIST · AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
