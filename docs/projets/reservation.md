# P1 · Réservation concurrente

## Mandat

Une coopérative prête des outils à plusieurs membres. Un appel de réservation reçoit une clé d’idempotence, un identifiant d’équipement et deux instants entiers. Le serveur conserve les rendez-vous à la minute. Deux personnes peuvent soumettre simultanément des demandes compatibles ou concurrentes. L’appelant peut rejouer après un délai dépassé, lorsque le résultat du premier appel est inconnu.

**Prérequis** — Intervalles et logique, bases de SQL, tests, transactions. **Preuves** — Une fonction de réservation, un test reproductible de l’anomalie et de son correctif, une décision d’architecture datée.

## Contrat

Le système associe à chaque succès une réservation durable. Le temps est représenté par des intervalles semi-ouverts $[s,e)$, avec $s<e$. Une borne finale partagée avec le début de la réservation suivante est valide. La clé d’idempotence concerne les requêtes qui ont créé une réservation. Réutiliser une clé déjà acceptée avec une charge différente constitue un conflit. Une clé de requête refusée peut être réutilisée.

| Élément de la fixture, soumis dans l’ordre | Résultat attendu |
| --- | --- |
| A, [0,10), k1 | Création de R1 |
| A, [10,20), k2 | Création de R2 |
| A, [9,11), k3 | Refus de chevauchement |
| A, [0,10), k1 | Réponse rejouée avec l’identifiant R1 |
| B, [0,10), k1 | Conflit de clé |
| B, [0,10), k4 | Création de R3 |
| A, [20,20), k5 | Entrée invalide |

L’invariant porte sur chaque paire de réservations persistées distinctes pour le même équipement. Il impose $e_1\le s_2$ ou $e_2\le s_1$. Par négation, tu obtiens la condition de conflit $s_1<e_2$ et $s_2<e_1$. Vérifie le cas d’un intervalle complètement inclus et celui de deux bornes adjacentes.

## Marche guidée

1. Dessine une séquence où deux clients appellent une implémentation qui lit, ferme sa transaction, puis écrit. Fais lire aux deux clients avant la première écriture au moyen d’une barrière dans le test. Observe que chaque lecture autorise la création.
2. Mets validation, recherche de clé, recherche de chevauchement et insertion à leurs bonnes frontières. La validation syntaxique se fait avant l’accès à la base. Les deux lectures de décision et l’insertion partagent une transaction d’écriture.
3. Dans SQLite, ouvre avec `BEGIN IMMEDIATE` avant les lectures de décision. Le second écrivain acquiert le droit d’écrire après le premier ou reçoit une erreur de verrouillage à la fin du délai. Traite le verrouillage par une erreur transitoire documentée dans l’adaptateur. Un conflit d’horaire ne se réessaie pas automatiquement.
4. Ajoute un index sur `(equipment, start_at)`. Explique que l’index réduit les candidats sur l’équipement et le début de l’intervalle. La seconde inégalité peut encore filtrer des candidats lus. Compare la requête avec et sans l’index sur au moins 5 000 créneaux déterministes, par exemple des fenêtres de cinq minutes espacées de dix. Remets le plan `EXPLAIN QUERY PLAN`, la taille du jeu et les limites de ta mesure.
5. Exécute deux clients sur la même base fichier avec deux connexions distinctes. Refais le test en inversant arbitrairement leur ordre, en changeant d’équipement et en rejouant la clé qui a réussi. Mesure les effets persistés depuis une connexion ouverte après les deux réponses.

## Corrigé de référence

Le résultat pour les deux demandes concurrentes sur A est exactement un `created` et un `overlap`, quel que soit le gagnant, si la deuxième requête acquiert le verrou avant le délai. Un résultat transitoire dû au délai nécessite un test distinct. L’argument de sûreté se fait par induction sur les transactions validées. La base vide vérifie l’invariant. Le prochain écrivain lit l’état validé après avoir obtenu le verrou. Il rejette tout chevauchement, puis insère au plus une réservation. La contrainte d’unicité rend distinctes les clés acceptées. Une chute avant `COMMIT` ne laisse aucune réservation validée. Une chute après `COMMIT` peut laisser l’appelant dans l’incertitude, résolue par le rejeu avec la même charge.

Cette preuve suppose que toutes les écritures empruntent le chemin contrôlé et que chaque connexion vise le même fichier SQLite. Le verrou concerne la base et limite aussi les écritures indépendantes entre équipements. Un remplacement par un verrou de processus serait insuffisant dans un déploiement à plusieurs processus. L'adaptateur HTTP peut mapper création à 201, rejeu à 200, conflit à 409, entrée invalide à 400 et contention transitoire à 503.

Le scénario de concurrence ouvre une troisième connexion après les deux réponses et vérifie une unique ligne persistée pour B sur [0,10). Fichier de référence et scénario à deux connexions dans les sources, respectivement `examples/project_reservation.py` et `examples/test_project_references.py`.

## Critères d’acceptation

| ID | Points | Preuve |
| --- | ---: | --- |
| R1 | 25 | Fixture complète avec bornes adjacentes, intervalle invalide et conflit de clé |
| R2 | 30 | Invariant formulé et préservé par une transaction, test avec deux connexions |
| R3 | 25 | Rejeu d’un succès renvoyant le même identifiant et une seule ligne persistée |
| R4 | 20 | Plan de requête, décision d’architecture et limite du verrouillage |

R2 et R3 sont bloquants. **Transfert** — Ajoute une maintenance planifiée qui rend l’équipement indisponible. Provoque une course entre une création de réservation et une insertion de maintenance. Produis une implémentation où l’ordre des transactions détermine laquelle gagne et où aucune combinaison interdite ne persiste. Précise si tes nouvelles écritures passent par la même table ou si la transaction doit inspecter deux tables.

## Références

- [SQLite · Transactions](https://www.sqlite.org/lang_transaction.html)
- [SQLite · Query Planning](https://www.sqlite.org/queryplanner.html)
