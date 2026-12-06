# Évaluation scientifique des systèmes d'IA

Ton modèle déclenche moins de fausses alertes, mais il manque aussi davantage de pannes. Faut-il le mettre en service ? Pour le décider, tu vas traduire ces erreurs en coûts, comparer les politiques sur les mêmes appareils et mesurer l’incertitude du gain. Au terme du chapitre, tu devras pouvoir défendre le lancement ou le report avec une règle fixée avant de voir les résultats.

**Prérequis** — Probabilités, statistiques et [Apprentissage automatique](./ml). Apprends à préciser une affirmation, la tester avec une comparaison appariée et traduire l'incertitude en décision de mise en service. Le protocole sert aux modèles prédictifs, aux règles et aux solveurs.

## Une hypothèse réfutable

Question d'exemple. Sur les appareils observés au cours du prochain mois, une nouvelle politique réduit-elle d'au moins 5 unités le coût simulé par appareil-semaine, comparée à la politique d'entretien planifié, sous la même capacité de techniciens ?

Avant de voir le test, publie population cible, période, intention de déploiement, unité de mesure, exclusion, baseline, seuil de pertinence, métrique primaire et contraintes. Utilise précisément le même lot d'équipements pour les deux politiques. Distingue le test **hors ligne** de scores sur les événements observés et l'estimation **contre-factuelle** du coût d'une politique. Les pannes historiques après une maintenance effectuée ne révèlent pas celles qui se seraient produites sans intervention. Le simulateur peut générer les deux trajectoires avec les mêmes chocs aléatoires, en fixant ses hypothèses avant la comparaison. La validité externe reste limitée par les hypothèses du simulateur. Pour mesurer un effet terrain, un essai contrôlé avec randomisation et unité appropriées doit gérer les interactions, par exemple les techniciens partagés entre appareils.

Les sorties symboliques demandent une vérification de faisabilité et une mesure de qualité ou de couverture. Pour un solveur, indique la fraction d'instances avec une solution certifiée, son coût, le pire temps et le taux d'arrêt sur budget. Pour du texte généré, sépare fidélité aux faits, couverture et utilité. Construis une grille sur des réponses mêlées et à l'aveugle, avec deux cotations, une procédure de désaccord et une mesure d'accord accompagnée des effectifs. Pour une tâche critique, le jugement d'un modèle sur les réponses ne suffit pas à confirmer qu'elles respectent la procédure réelle.

## Métriques et coûts

Sur 100 appareils dont 10 ont une panne, une alerte détecte 7 pannes et alerte à tort sur 8 autres. On obtient $TP=7$, $FN=3$, $FP=8$ et $TN=82$. Précision $7/15\approx46,7\%$, rappel $7/10=70\%$, exactitude $89/100=89\%$. Sans alertes, l'exactitude atteint $90\%$ et le rappel zéro. Si chaque panne manquée coûte 200 unités et chaque intervention inutile 40, la règle d'alerte coûte $3\cdot200+8\cdot40=920$, contre 2000 pour l'absence d'alerte. Ce coût de classification simplifié attribue zéro unité aux vrais positifs. Pour prendre une décision opérationnelle, modélise les coûts d'intervention et les pannes résiduelles comme dans [Optimisation et décision](./decision).

Une courbe PR montre les couples précision/rappel quand le seuil varie. Avec déséquilibre, la précision dépend du taux de base, même à sensibilité et spécificité constantes. Choisis le seuil avant le test. Un score calibré de 0,2 correspond à environ 20 % d'événements sur un groupe d'observations similaires à ce score, sous la distribution considérée. Une courbe de fiabilité regroupe par intervalles de score et compare moyenne prédite et taux observé. Affiche les effectifs et l'incertitude par intervalle. Le score de Brier $n^{-1}\sum_i(p_i-y_i)^2$ mesure l'erreur de probabilité et combine des aspects de calibration et de pouvoir discriminant. Pour les couples $(p,y)$ suivants, $(0{,}8\,;\,1)$, $(0{,}3\,;\,0)$, $(0{,}6\,;\,0)$ et $(0{,}1\,;\,0)$, le Brier est la moyenne de $0{,}04$, $0{,}09$, $0{,}36$ et $0{,}01$, soit $0{,}125$. Une perte moyenne ne montre pas qu'un groupe rare échoue.

## Incertitude et protocole

Pour chaque appareil, calcule $d_i$ en soustrayant le coût candidat du coût de référence sur la fenêtre, puis en divisant par le nombre de semaines observées. Le gain est donc exprimé en unités de coût par appareil-semaine. Cette convention de gain positif inverse le signe de l’effet « traité moins contrôle » dans [Méthodologie expérimentale](./experimentation). L'estimand de cet exercice est la moyenne par appareil, avec fenêtres complètes de même taille. Des durées inégales changent le sens de la moyenne. Rééchantillonne les **appareils** avec remise et recalcule la moyenne appariée sur chaque réplication. L'intervalle percentile à 95 % utilise les quantiles empiriques 2,5 % et 97,5 %. Ce bootstrap suppose des appareils indépendants comme unités d'échantillonnage. S'ils partagent des chocs par site ou par semaine, choisis des grappes indépendantes compatibles avec l'expérience ou une méthode qui représente ces dépendances. Sur peu de grappes, des intervalles peuvent être instables. Répéter un entraînement avec plusieurs graines mesure aussi une autre source de variabilité et ne crée pas de nouveaux équipements indépendants.

Pour des écarts $[3,-1,7,5]$, la moyenne vaut 3,5. Une réplication $[3,3,7,5]$ donne 4,5. Pour une affirmation « gain supérieur à 5 », exiger une borne inférieure qui dépasse 5 donne une règle conservatrice avec un intervalle bilatéral, à condition que la méthode d'intervalle soit adéquate. Une borne inférieure sous 5 signifie que le protocole n'établit pas la supériorité d'au moins 5. Récupérer plus de données après avoir consulté le résultat exige un plan séquentiel valide ou une nouvelle étude pour préserver l'interprétation statistique.

### Défaillances et mise en service

| Observation | Vérification | Action expérimentale |
| --- | --- | --- |
| Score global stable, défauts concentrés sur un type | Métrique et effectif par type, taux d'abstention | Comparer au seuil pour ce groupe, différer si incertitude excessive |
| Distribution des entrées change | Mesurer le taux de valeurs manquantes et la distribution des scores | En mode observation, vérifier les labels arrivés à maturité avant recalibrage |
| Intervention saturée | Nombre de recommandations, capacité et rejets | Appliquer la contrainte au plan et réévaluer son coût |
| Sortie hors contrat | Vérifier schéma, domaine de valeurs et version du modèle | Déclencher la politique de repli et journaliser la cause |

Un *shadow deployment* produit des décisions sans les exécuter et permet de mesurer latence, disponibilité de variables et capacité. Il ne fournit pas les contre-factuels nécessaires aux effets métier. Pour une promotion, définis garde-fous, seuils d'arrêt et rollback versionné avant l'essai. Consigne modèle, données, politique, code, graines, environnement et horodatage. Une tierce personne doit pouvoir reproduire le calcul sans connaître tes résultats à l'avance.

## Laboratoire et exercices

Exécute `python3 examples/ai_evaluation.py`. Prépare un tableau synthétique de 50 appareils mesurés sur huit semaines. Simule un choc propre à chaque appareil et un incident commun à un site. Compare la dispersion du bootstrap naïf par ligne et celle d'un bootstrap par site. Répète l'expérience sur plusieurs simulations pour observer les limites en petit échantillon.

1. Deux modèles ont les mêmes classements. Le deuxième remplace $p$ par $p^2$. Quelles mesures restent identiques et lesquelles peuvent changer ?
2. Un test de quatre variantes retient après coup la seule qui dépasse la baseline. Décris un protocole de rattrapage qui permet une affirmation confirmatoire.
3. Une estimation donne un gain de 8 avec intervalle $[-2,18]$. Applique la règle de promotion précédente et interprète le résultat.

<details>
<summary>Corrigés</summary>

1. Les courbes ROC et PR, vues comme ensembles de points obtenus en balayant tous les seuils, sont identiques si l'ordre et les égalités sont conservés. Les mesures à seuil fixé numériquement peuvent changer, de même que calibration, Brier et cross-entropy. Un seuil $t$ sur le premier modèle correspond à $t^2$ sur le deuxième.
2. Considère ce premier test comme exploratoire. Verrouille une variante, le seuil, la population et l'analyse. Évalue-les sur une période ou un lot indépendant collecté sans regarder la performance intermédiaire. Pour comparer plusieurs hypothèses confirmatoires, prévoit le contrôle de multiplicité avant l'expérience.
3. La borne basse ne dépasse pas 5, donc pas de promotion selon cette règle. Les données soutiennent une estimation centrale positive avec une incertitude portant aussi sur des effets négatifs. Elles ne prouvent ni une absence d'effet ni un gain pratique de 5.

</details>

## Épreuve de maîtrise

Remets un protocole daté avant le test, une expérience reproductible avec baseline appariée, un bootstrap dont l'unité correspond au plan, une courbe de fiabilité avec effectifs et deux tests de défaillance exécutés. Présente le résultat selon le seuil prévu, même si la promotion échoue. Réussite si une autre exécution retrouve les mêmes effectifs, métriques et décision.

## Références

- [scikit-learn, Probability calibration](https://scikit-learn.org/stable/modules/calibration.html), courbes et calibrateurs.
- [NIST, AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework), gouvernance et mesure des risques.
