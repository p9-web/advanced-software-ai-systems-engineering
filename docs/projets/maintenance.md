# P3 · Aide à la maintenance

L’atelier reçoit une proposition de modèle qui annonce « 95 % de bonnes prédictions ». La semaine dernière, 5 des 100 appareils sont tombés en panne. Ton équipe a le temps d’inspecter 6 appareils par semaine.

**Ta décision.** Si tu pouvais poser une seule question avant d’accepter un essai, demanderais-tu le taux de réussite global, le nombre de pannes dans les six premières alertes ou une autre mesure ? Écris le coût d’une inspection inutile et celui d’une panne manquée, même avec des valeurs fictives.

<details>
<summary>Vérifier ce que valent les 95 %</summary>

Une règle qui ne signale jamais de panne obtient déjà 95 % sur cette semaine. Le classement des six premières alertes tient compte de la capacité de l’atelier. Le projet ajoute un coût explicite, une référence et un test sur des semaines ultérieures pour appuyer une décision reproductible.

</details>

## Mandat

Atelier envisage d’inspecter un équipement avant une panne. Chaque semaine, un opérateur pourrait inspecter les équipements jugés à risque. Compare plusieurs politiques de sélection en séparant le développement de la mesure finale. La population cible est le parc simulé des 16 machines pendant des semaines futures. Une généralisation à des équipements jamais mesurés poserait un autre problème.

**Prérequis** — Statistiques, méthodes expérimentales, validation en ML, données temporelles. **Preuves** — Une fiche de données, un protocole versionné, un résultat reproductible et une décision motivée.

## Données et règle de décision

La fixture contient 576 observations, à raison de 16 équipements sur 36 semaines. Chaque observation décrit la température, la vibration et un indicateur de panne la semaine suivante. Le générateur Python fixe la graine à 2026. À partir de la semaine 24, une hausse simulée de trois degrés change l’entrée. Les probabilités synthétiques sont une fonction linéaire tronquée des deux mesures. L’équipement intervient dans la distribution de vibration. La température et la vibration sont connues à la date de prédiction. La panne future sert uniquement à évaluer.

| Partition | Semaines | Observations |
| --- | --- | ---: |
| Apprentissage | 0 à 16 | 272 |
| Intervalle de maturation | 17 | 16 |
| Validation | 18 à 23 | 96 |
| Intervalle de maturation | 24 | 16 |
| Test | 25 à 35 | 176 |

Dans la simulation, chaque inspection coûte 1 unité. Une inspection empêche la panne que l’équipement aurait subie et une panne non anticipée coûte 10 unités. En présence d’une probabilité calibrée $p$, inspecter coûte 1 et s’abstenir coûte $10p$. La décision change à $p=0{,}1$. Ce calcul dépend à la fois de la calibration et de l’hypothèse causale d’une inspection parfaitement efficace.

## Marche guidée

1. Crée les trois partitions temporelles. Pour chaque caractéristique ajoutée, note son horodatage de disponibilité et vérifie qu’elle n’introduit pas de l’information future. Pour une moyenne mobile, écris les indices des semaines utilisées et le traitement des semaines manquantes.
2. Établis deux politiques constantes, tout inspecter et ne jamais inspecter, puis une règle heuristique fondée sur température et vibration. Fixe à l’avance les seuils examinés et choisis sur la validation selon le coût total. La référence est une heuristique rédigée à partir de la forme du simulateur. Elle est favorisée par sa construction.
3. En plus de l’heuristique, ajuste sur le jeu d’apprentissage une régression logistique bivariée. Pour la standardisation, calcule les moyennes et écarts-types sur ce seul jeu, applique-les aux trois partitions. Si tu l’implémentes sans bibliothèque, utilise la perte logistique moyenne et les mises à jour $w\leftarrow w-\eta X^\top(p-y)/n$ et $b\leftarrow b-\eta\,\overline{(p-y)}$. Règle le seuil sur la validation selon le même coût. Conserve les paramètres et le seuil.
4. Rends le protocole auditable. Identifie avant l’ouverture du test la politique candidate, le coût primaire, les comparateurs, la période et la règle de conclusion. Sur le test, calcule la confusion, le coût par machine-semaine et un intervalle de différence de coût apparié par semaine. Avec dix ou onze blocs, borne tes prétentions. Aucune correction postérieure du seuil à partir de ce test ne peut être évaluée honnêtement sur ce même test.
5. Compare les cas historiques et les semaines de dérive. Décris comment tu mesurerais une vraie décision d’inspection. Si les équipements inspectés n’ont ensuite aucune panne, leurs résultats observés ne révèlent pas directement les pannes qui auraient eu lieu sans inspection. Distingue donc évaluation prédictive et estimation de l’effet de l’intervention.

## Corrigé et lecture critique

Avec l’heuristique de référence et les seuils $0{,}08$, $0{,}12$, $0{,}16$ et $0{,}22$, la validation sélectionne $0{,}16$. Le test observe 15 vrais positifs, 46 faux positifs, 106 vrais négatifs et 9 faux négatifs. Le coût total de l’heuristique est $61+9\times10=151$. Il est de 240 pour « jamais inspecter » et de 176 pour « tout inspecter ». La précision positive vaut $15/61\approx24{,}6\,\%$, le rappel $15/24=62{,}5\,\%$. Même avec une précision positive faible, la politique réduit le coût simulé.

Le coût différentiel moyen face à « jamais inspecter » vaut $(151-240)/176\approx-0{,}506$ unité par observation. L’intervalle percentile du script vaut approximativement $[-0{,}949,-0{,}080]$. Il est obtenu en rééchantillonnant des semaines, puis en recalculant la différence des deux politiques sur le même échantillon. L’intervalle est descriptif pour cet exercice. Il repose sur une approximation par blocs hebdomadaires, ignorant notamment des corrélations entre semaines pour la même machine.

Exécute `python3 examples/project_maintenance.py` pour reproduire les deux comparaisons. La régression de référence sélectionne le seuil de 0,12 et obtient 17 vrais positifs, 52 faux positifs, 100 vrais négatifs et 7 faux négatifs, pour un coût de 139. Ce second résultat est exploratoire. L’intervalle rapporté plus haut concerne seulement l’heuristique. Pour la régression logistique, vérifie d’abord deux propriétés du correctif. Avec des coefficients initialement à zéro, toutes les probabilités valent 0,5. Si la proportion de pannes d’apprentissage est inférieure à 0,5, une première mise à jour de l’ordonnée à l’origine doit la rendre négative. Une comparaison finale de ta régression et de l’heuristique exige d’enregistrer séparément l’incertitude et l’intérêt pratique des deux politiques.

## Critères d’acceptation

| ID | Points | Preuve |
| --- | ---: | --- |
| M1 | 25 | Jeu reproductible, temps de disponibilité, découpage et contrôle de fuite |
| M2 | 25 | Comparateurs, coût prédéfini et sélection basée uniquement sur la validation |
| M3 | 30 | Résultat de test avec confusion, coût par unité et procédure d’incertitude justifiée |
| M4 | 20 | Limites de généralisation, dérive et différence entre prédiction et intervention |

M1 et M2 sont bloquants. **Transfert** — Le coût d’inspection passe à 3 et une inspection évite la panne dans seulement la moitié des cas. Dérive le seuil théorique, puis mesure la politique qui en résulte sur une nouvelle simulation préétablie. Le coût attendu d’inspecter devient $3+5p$, celui de ne pas inspecter reste $10p$, donc le seuil théorique vaut 0,6.

## Références

- [scikit-learn · Common pitfalls and recommended practices](https://scikit-learn.org/stable/common_pitfalls.html)
- [Hernán et Robins · Causal Inference: What If](https://miguelhernan.org/whatifbook)
