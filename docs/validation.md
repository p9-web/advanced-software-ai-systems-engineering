# Journal des décisions et validation

## Version 0.1.0

| Décision | Justification |
|---|---|
| Service de réservation et de maintenance comme fil conducteur | Travailler sur des invariants, des incidents et des décisions dont les conséquences peuvent être mesurées hors ligne. |
| Enseignement en français avec terminologie anglaise | Donner accès aux ressources primaires sans imposer l’anglais dans les explications et les exercices. |
| Progression sur preuves de maîtrise | Permettre de sauter une activité après transfert réussi et de reprendre un prérequis à partir d’une erreur observable. |
| Données synthétiques, Python sans bibliothèques tierces pour les exemples | Rendre les démonstrations reproductibles sans données personnelles, abonnements, GPU ni appels à une API. |
| VitePress et site statique | Rendre le cours consultable sur mobile et le déploiement reproductible. Les évaluations se font dans des dossiers de preuves locaux. |

## Revue contradictoire

Un modèle distinct, sans contribution à la rédaction, a examiné les leçons, projets et exemples. Il a relevé une convention HTTP divergente, une ambiguïté sur l’unité d’un gain statistique, une vérification insuffisante de l’état après une course transactionnelle et une couverture partielle du projet terminal par le corrigé exécutable. Ce contrôle porte sur le matériel produit et ne constitue pas une accréditation universitaire.

## Périmètre des contrôles

Les validations reproductibles sont détaillées dans le README des sources et dans le workflow GitHub Actions. L’exécution des scripts démontre leur comportement sur les cas fournis. Les données synthétiques contrôlent les hypothèses pédagogiques et ne démontrent pas l’efficacité en production. Les contrôles automatisés d’accessibilité portent sur les règles prises en charge par axe-core et les parcours testés au clavier.

## Résultats de la vérification locale

- Compilation VitePress réussie avec le préfixe d’un dépôt GitHub Pages. Les 23 pages de contenu ont été chargées dans Chromium à 390 et 1 440 px.
- Liens internes et ancres contrôlés sur toutes ces pages. Les 37 URL de référence distinctes ont été ouvertes séparément. Le parcours mobile de l’accueil à une leçon, la recherche et l’accès clavier ont été exercés.
- Aucun échec sur les règles WCAG A et AA sélectionnées par axe-core à ces deux largeurs. Le test couvre le thème clair par défaut. Une revue manuelle avec lecteur d’écran et le thème sombre restent à vérifier.
- Les 14 scripts d’exemples et les sept tests unitaires s’exécutent. Le planificateur terminal vérifie 100 cas contre un oracle et teste le rejet atomique d’un plan obsolète et le relais de l’outbox.
- Les quatre constats de la revue contradictoire ont été traités. Le code HTTP 400 est commun à P1 et à la leçon backend. Le gain est normalisé par appareil-semaine. P1 vérifie l’écriture persistée. P4 compare deux solveurs puis vérifie l’engagement et le repli.
- Le workflow de publication est versionné. Son exécution distante et les URL GitHub Pages restent à vérifier lors de la mise en ligne.

## Révision de l’entrée du parcours

La première impression signalée après publication était celle d’une documentation aride. L’entrée est désormais un incident à reproduire et à expliquer. Le navigateur présente trois traces déterministes. Le cas défectueux permet deux confirmations, le correctif refuse un chevauchement et le contrôle laisse passer deux créneaux adjacents. Les leçons existantes servent de références accessibles depuis les missions.
