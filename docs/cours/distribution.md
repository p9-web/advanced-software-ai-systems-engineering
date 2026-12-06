# Concurrence, transactions et systèmes distribués

Deux membres voient le même banc disponible et réservent au même instant. Chaque écran affiche une confirmation. Comment deux requêtes qui fonctionnent parfaitement seules peuvent-elles produire un calendrier impossible ? La concurrence étudie ces interactions. Tu suivras les lectures, les écritures et les réponses pour trouver où protéger la décision, y compris quand une panne laisse le client dans le doute.

**Prérequis** — intervalles, états d’un modèle et processus. **Preuves de maîtrise** — lire un historique concurrent, préserver un invariant en présence de reprises, distinguer cohérence et disponibilité.

## D’une réservation à une transaction

Imagine une table dont chaque ligne contient le banc, le début et la fin d’une réservation. SQL est le langage qui permet de lire et de modifier ces lignes. Pour un premier essai sur papier, suppose que la table contient la ligne `('A', 9, 11)`. La requête suivante cherche les réservations qui entrent en conflit avec une demande pour le banc A de 10 h à midi.

```sql
SELECT * FROM reservation
WHERE equipment = 'A' AND start_at < 12 AND end_at > 10;
```

`SELECT` lit les lignes, `WHERE` garde celles qui satisfont la condition et `AND` exige que tous les tests soient vrais. Ici la ligne existante est retenue. Avec une demande de 11 h à midi, la dernière comparaison devient `end_at > 11` et la ligne est écartée. C’est le test d’intersection du chapitre de mathématiques.

Pour accepter un créneau libre, le programme doit encore ajouter une ligne avec `INSERT`. Une **transaction** regroupe des opérations : `BEGIN` ouvre la transaction, `COMMIT` valide ses effets et `ROLLBACK` les annule. Il reste une difficulté : entre la lecture et l’écriture, que peut voir une autre transaction ? C’est la question de l’isolation que tu vas examiner.

## Entrelacements et invariants

Deux demandes A et B veulent le même créneau. A lit « libre », B lit « libre », A écrit sa réservation, puis B écrit la sienne. Les deux opérations sont correctes seules et violent l'invariant ensemble. Placer un verrou dans un processus peut suffire si toutes les opérations traversent ce processus. Si un autre worker écrit directement dans la base, le verrou doit couvrir la ressource partagée à travers ces writers. Montre la cause par un test qui force les deux lectures avant la première écriture, plutôt que par une boucle aléatoire.

Les transactions regroupent les effets et leur visibilité selon des garanties précises. L'atomicité contrôle si leurs effets sont appliqués ensemble. L'isolation contrôle les observations permises en concurrence. La durabilité contrôle les effets persistants après confirmation. La cohérence ACID concerne les contraintes applicables aux états traversés et dépend des invariants correctement encodés.

Une contrainte unique sur `(equipment_id, start)` empêche deux départs identiques. Elle laisse passer `[9,11)` et `[10,12)`. Si le métier utilise des créneaux horaires discrets, modéliser chaque créneau occupé par une ligne unique convient si toutes les lignes s'écrivent atomiquement. Avec des intervalles libres, il faut une contrainte d'exclusion quand le moteur la fournit, ou une procédure qui sérialise la vérification et l'écriture par équipement. Une transaction avortée pour conflit doit recommencer depuis la lecture de ses données si on décide de la relancer.

## Raisonnement sur les historiques

Un historique est sérialisable si ses effets sont équivalents à un ordre série de transactions. Une anomalie de *write skew* survient par exemple lorsque A et B lisent chacun que deux bancs sont disponibles, puis réservent chacun un banc distinct, alors qu'au moins un doit rester libre pour une urgence. Les écritures ne se font pas sur la même ligne. En les exécutant l'une après l'autre, la seconde transaction devait voir qu'il n'en restait qu'un et refuser. Vérifie le contrat du moteur choisi, car les noms des niveaux SQL ne décrivent pas toutes les anomalies effectivement possibles.

La linéarisabilité traite de l'ordre temporel des opérations visibles. Si la réservation A se termine avant que la requête de disponibilité B commence, B doit constater A si elles observent le même objet et qu'aucune opération intermédiaire ne l'a annulée. Une réplique qui sert des lectures anciennes peut fournir des données valides selon son journal local tout en violant cette attente. Pour une confirmation immédiate, lis le serveur qui a traité le commit ou emploie un mécanisme garantissant une position minimale de réplication. Rends la sémantique explicite pour les écrans de consultation éventuellement retardés.

## Reprises, livraison et concurrence entre consommateurs

Lorsque le client voit un timeout, l'écriture a pu réussir. Il soumet à nouveau une clé d'idempotence unique au périmètre choisi, par exemple identité de l'appelant et opération. Le stockage conserve ensemble la clé, une empreinte du contenu et le résultat confirmé. Une clé déjà vue avec un contenu identique rejoue le résultat original. Une même clé avec une demande différente produit un conflit. Si l'horizon de rétention est de 24 heures, documente que la reprise après cette période dépend d'une autre stratégie de déduplication ou de rapprochement.

Le *transactional outbox* inscrit une demande de notification dans la transaction qui crée la réservation. Le processus de relayage publie l'événement puis marque son traitement. Il peut tomber après la publication et avant le marquage. Le consommateur filtre les doublons par identifiant stable et enregistre la déduplication dans la même transaction que son propre effet local. Un système externe qui ignore l'identifiant peut quand même exécuter deux fois l'effet si la réponse se perd. Fixe un contrat avec le fournisseur, vérifie l'état distant ou accepte un risque résiduel exploitable par rapprochement.

CAP concerne le choix durant une partition réseau entre la disponibilité au sens de réponses pour toutes les requêtes vers un nœud non défaillant et une cohérence de type linéarisable. Imagine deux ateliers répartis, chacun sans communication et recevant la même réservation exclusive. S'ils confirment tous les deux avec les mêmes informations locales, l'invariant global échoue. Ils peuvent autoriser une confirmation sur un seul côté choisi au préalable ou mettre les demandes en attente selon le contrat. Définir une partition des équipements par site réduit le besoin de coordination pour les ressources propres à un site.

## Atelier de panne

Instrumente les étapes commit, réponse, publication et accusé du consommateur. Arrête le processus juste après le commit avant réponse. Relance avec la même clé. Vérifie une seule réservation. Recommence après publication avant accusé et vérifie un seul effet local chez le consommateur. Ajoute un essai où la clé est réutilisée avec un autre créneau et attends un rejet. Consigne pour chaque essai l'état avant panne, la réponse observée, le nombre de lignes et les identifiants. Teste ensuite un message en retard après une annulation. Utilise soit un historique versionné, soit une reconstruction depuis un état courant avec une règle explicite pour les événements anciens.

## Exercices et corrigés

1. A veut `[7,9)`, B veut `[8,10)`. Les deux commits passent avec une contrainte unique sur le début. Quel invariant a effectivement été vérifié ?
2. Donne un ordre de pannes qui cause une perte d'événement si on marque l'outbox avant de publier.
3. Un client écrit sur le primaire et voit l'ancien état sur une réplique. Est-ce un contre-exemple de linéarisabilité pour un contrat qui promet lecture de la dernière écriture terminée ?

<details>
<summary>Afficher les corrigés</summary>

1. Aucun couple d'enregistrements ne partage le même début et le même équipement. Les intervalles sont pourtant en conflit sur `[8,9)`.
2. Le relayeur marque l'événement publié, puis tombe avant de le transmettre. À sa reprise il n'y a plus d'événement en attente.
3. Oui, si la lecture commence après la fin de l'écriture et concerne le même objet sans écriture intermédiaire. Le système peut offrir un contrat différent pour les répliques mais doit le décrire aux consommateurs.

</details>

## Évaluation de transfert

Modélise une réservation qui immobilise deux ressources à la fois. Génère six historiques distincts couvrant chevauchement, reprise, panne du relayeur, doublon, annulation en retard et indisponibilité. Pour réussir, aucun historique exécuté ne doit laisser une réservation à moitié confirmée. Démontre que l'ordre d'acquisition symétrique peut causer un interblocage et choisis un ordre global ou une primitive transactionnelle compatible. Attache les traces et explique ce que l'oracle vérifie et les historiques qu'il ne couvre pas.

[Jepsen · Consistency Models](https://jepsen.io/consistency) · [PostgreSQL · Transaction Isolation](https://www.postgresql.org/docs/current/transaction-iso.html) · [SQLite · Isolation](https://www.sqlite.org/isolation.html)

## Démonstration SQLite

Exécute `python3 examples/systems_transactions.py` depuis la racine du dépôt. `BEGIN IMMEDIATE` réserve le droit d'écriture pour la base SQLite. La deuxième connexion attend, puis vérifie le chevauchement après le commit de la première. Cette sérialisation couvre la base entière. Elle privilégie la simplicité du laboratoire et borne le débit d'écritures parallèles. Le résultat confirmé est rejoué par clé, et seule la réservation confirmée donne lieu à une ligne d'outbox. Les refus de créneau ne sont pas persistés par clé. Si le contrat exige leur rejeu à l'identique, il faut étendre la table des résultats. Ce programme exerce deux écritures concurrentes et le rejeu du gagnant. Le laboratoire de panne ci-dessus reste à réaliser pour valider le relayeur.

<<< ../../examples/systems_transactions.py
