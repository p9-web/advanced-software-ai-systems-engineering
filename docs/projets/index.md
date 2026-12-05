# Laboratoire intégrateur

Tu développes **Atelier**, un petit système fictif de réservation et de maintenance de matériel partagé. Les quatre projets ajoutent successivement une contrainte métier, une frontière entre composants, un problème prédictif, puis une décision sous contraintes. Tu peux reprendre ton propre code ou démarrer un dossier distinct pour chaque projet. Les jeux de données sont synthétiques.

| Projet | Point de départ | Preuve à remettre |
| --- | --- | --- |
| [P1 · Réservation concurrente](./reservation) | Intervalles, SQL, transactions, tests | Invariant, contre-exemple, transaction et test à deux clients |
| [P2 · Exploitation et livraison d’événements](./exploitation) | P1, persistance et observation | Trace de panne et de reprise, budget d’erreur, runbook |
| [P3 · Aide à la maintenance](./maintenance) | Probabilités, données, expérimentation, ML | Protocole préétabli, rapport de test, conclusion conditionnelle |
| [P4 · Décision et mise en service](./decision) | P2, P3, optimisation, IA symbolique et méthodes formelles | Dossier de décision, planificateur, vérification et exercice de retour arrière |

### Faire évaluer ton travail

Chaque projet est coté sur 100. Il est maîtrisé à partir de **80**, quand tous ses critères bloquants sont satisfaits et que tu réussis la variante de transfert sans recopier la référence. Une variante réussie comprend le cas qui échouait, le résultat après modification et l’explication de l’invariant ou de l’hypothèse en jeu. Tes preuves peuvent être des tests, un calcul reproductible, un schéma annoté ou un extrait de journal. Relie chaque preuve à un identifiant de critère dans ton rapport.

Pour te corriger, respecte cet ordre. Écris une prédiction sur le résultat, lance tes contrôles, puis compare avec la référence. Si les résultats diffèrent, cherche la première transition, ligne de données ou décision qui diverge. Révise uniquement le bloc qui explique l’écart, puis tente la variante avec d’autres valeurs.

Dans les sources de la formation, les références sont sous `examples/project_*.py`. Python 3.11 ou plus récent suffit et le laboratoire n’utilise que sa bibliothèque standard.

```sh
python3 -m unittest discover -s examples -p 'test_project*.py' -v
python3 examples/project_maintenance.py
python3 examples/project_decision.py
```
