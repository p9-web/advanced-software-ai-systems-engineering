# Parcours et preuves de maîtrise

Le fil conducteur est un service de réservation et de maintenance d’équipements. Tu pars d’un invariant que le système doit préserver, puis tu ajoutes les mécanismes d’exploitation et d’IA à mesure que leur valeur devient mesurable. Le choix de ce domaine permet de mettre à profit tes acquis en développement frontend et en conception d’interactions. Une interface est facultative dans les projets. Les contrats, preuves, tests et mesures constituent les livrables centraux.

## Entre par une mission

Tu peux démarrer sans installation par [l’incident de double réservation](./premiere-enquete). Les premières questions partent d’une intuition d’interface, remontent au serveur et aboutissent à une preuve que tu peux reproduire.

| Si tu veux résoudre… | Ouvre… | Quand consulter la théorie |
|---|---|---|
| Deux confirmations pour le même équipement | [P1 · Réservation concurrente](./projets/reservation) | Quand la disponibilité affichée et la réservation confirmée se contredisent, lis [les transactions](./cours/distribution). |
| Un effet dupliqué après une panne | [P2 · Livraison et exploitation](./projets/exploitation) | Quand tu dois choisir quoi compter et quoi alerter, ouvre [l’exploitation](./cours/exploitation). |
| Des alertes de maintenance qui mobilisent une équipe | [P3 · Maintenance](./projets/maintenance) | Quand tu hésites sur la valeur d’une alerte rare, travaille [les probabilités](./cours/probabilites), puis [le premier modèle](./cours/ml). |
| Un meilleur plan sur papier qui ne tient plus au moment d’agir | [P4 · Décision](./projets/decision) | Quand il faut concilier les contraintes et la valeur, ouvre [l’optimisation](./cours/decision). |

## Retrouve les notions au moment où tu en as besoin

Le tableau ci-dessous sert de carte de référence. Tu peux attaquer une mission, te servir d’un exemple corrigé quand tu bloques, puis revenir à ton scénario. Pour les mathématiques, commence par les unités et un exemple calculé à la main.

| Bloc | Leçons et prérequis | Preuve attendue |
|---|---|---|
| Fondements | [Mathématiques](./cours/mathematiques), puis [probabilités](./cours/probabilites) et [algorithmique](./cours/algorithmes). Prérequis de départ : savoir lire et écrire une fonction. | Reconstituer un gradient, comparer deux événements conditionnels et justifier la complexité d’un algorithme par un invariant et un contre-exemple. |
| Service transactionnel | [Backend et systèmes](./cours/systemes), [distribution](./cours/distribution) et [méthodes formelles](./cours/formel). Utiliser les invariants et la logique du premier bloc. | Reproduire un entrelacement fautif, le corriger et montrer par exploration bornée et tests concurrents que la propriété tient dans le périmètre annoncé. |
| Service observable | [Données](./cours/donnees) et [SRE](./cours/exploitation). Partir du service transactionnel. | Rejouer une livraison dupliquée, inspecter les traces, calculer le budget d’erreur et démontrer la récupération. |
| Expériences et prédiction | [Expérimentation](./cours/experimentation), [ML](./cours/ml) et [deep learning](./cours/deep). Utiliser probabilités, données et gradient. | Comparer des baselines avec partition temporelle et métriques alignées sur le coût. Vérifier numériquement une dérivée avant de lancer l’entraînement. |
| Décision et évaluation | [IA symbolique](./cours/symbolique), [optimisation](./cours/decision) et [évaluation scientifique](./cours/evaluation). Utiliser algorithmique, expérimentation et ML. | Produire une décision réalisable, comparer à un oracle fini et défendre un seuil de mise en service avec incertitude et règle de repli. |

Les branches « méthodes formelles » et « algorithmique → IA symbolique » peuvent avancer parallèlement à l’apprentissage automatique. Les projets [P1 à P4](./projets/) réunissent ces branches.

## Vérifie la maîtrise

Conserve un dossier par leçon ou projet. Pour chaque épreuve, archive l’énoncé ou sa variante, la commande de reproduction, le résultat et ton explication. Pour les exercices calculés, écris le raisonnement avant d’exécuter le programme. Pour un comportement logiciel, fournis un cas normal, un cas limite et un cas falsifiant une implémentation plausible.

| Niveau | Preuve observable |
|---|---|
| 0 — À acquérir | La preuve manque ou un critère fondamental échoue. |
| 1 — Guidé | Le cas étudié fonctionne avec le corrigé à portée de main. |
| 2 — Autonome | Le cas fonctionne sans corrigé et le raisonnement explique les hypothèses et les limites. |
| 3 — Transfert | Une variante inconnue est résolue, avec une preuve, un test ou une mesure appropriée. |

Pour passer au bloc suivant, vise le niveau 2 sur tous ses critères et le niveau 3 sur l’épreuve de transfert. Les invariants critiques et les contraintes bloquantes des projets doivent tous être satisfaits. Un échec indique précisément le concept ou l’hypothèse à retravailler. Reviens ensuite avec une autre variante, sans échéance imposée.

## Matériel exécutable

Les exemples utilisent Python 3.11+ et des données synthétiques. Depuis la racine des sources, lance `python3 -m unittest discover -s examples` pour les tests de projets. Les leçons indiquent les scripts à exécuter pour reproduire leurs démonstrations. Le site fonctionne sans exécuter le code Python dans le navigateur.
