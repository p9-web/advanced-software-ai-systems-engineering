# Méthodologie expérimentale

Après une modification du service, le délai moyen de réservation baisse. Or l’atelier a aussi reçu moins de demandes cette semaine. Quelle part de l’amélioration vient réellement de ton code ? Une expérience organise la comparaison pour distinguer ces explications. Tu choisiras ce qui varie, ce qui reste comparable et quelle observation te ferait abandonner ton hypothèse.

**Prérequis** — Probabilité conditionnelle, moyenne, variance et incertitude. Voir [Probabilités et statistique](./probabilites).

**Compétences** — Définir un effet causal, concevoir une assignation adaptée aux dépendances, analyser un effet en unités métier, et produire un dossier reproductible.

## Formuler une question qui permet de choisir

L’atelier teste une politique qui recommande de planifier une maintenance quand le risque de panne dépasse un seuil. La question porte sur l’effet de cette politique sur le coût complet à 30 jours par appareil éligible. Avant de collecter les résultats, fixe la population, les critères d’éligibilité, l’unité d’attribution, la période de suivi, la définition du coût et le gain minimum qui paie l’intégration. Par exemple, coût = interventions préventives + réparations + coût conventionnel des heures indisponibles. Évalue comme garde-fou les réservations annulées et le temps d’attente des techniciens. Enregistre le seuil, les versions de logiciel et la règle d’arrêt avant de lire les résultats.

Pour chaque appareil i, Yᵢ(0) est le coût qu’il aurait sans politique et Yᵢ(1) avec la politique. L’effet causal moyen visé est la moyenne de Yᵢ(1)−Yᵢ(0). On observe au maximum un de ces deux résultats à la fois. Sous assignation aléatoire complète, chaque appareil a la même probabilité d’être dans le groupe traité. L’espérance de la moyenne traitée est donc la moyenne des Yᵢ(1) et celle de la moyenne contrôle est la moyenne des Yᵢ(0). Soustraire les deux donne en espérance l’effet visé sous absence d’interférence et avec un résultat défini de façon cohérente sous chaque attribution.

Si une équipe de techniciens partagée entre les deux groupes traite d’abord les équipements alertés, la politique affecte aussi les délais du groupe contrôle. Cette interférence invalide l’interprétation précédente au niveau appareil. On peut randomiser des ateliers avec équipes et files distinctes si l’hypothèse devient crédible à cette échelle. S’il y a peu d’ateliers, une alternance aléatoire par fenêtres (*switchback*) est envisageable avec période de purge et sans effets durables entre fenêtres. Si les interventions modifient le risque pour plusieurs semaines, ce report est précisément une raison de rejeter ce plan pour ce résultat.

## Planifier les comparaisons

Une randomisation stratifiée assigne dans chaque groupe d’appareils comparables, par exemple par type de matériel, afin d’équilibrer des différences prévues. Un appariement peut former des paires d’ateliers selon leur taille et leur historique, puis tirer un atelier traité par paire. L’analyse respecte ensuite l’attribution.

L’analyse en intention de traiter (*intent-to-treat*) suit les groupes assignés, même si des opérateurs ignorent des recommandations. Elle mesure l’effet de la politique offerte. Comparer les seuls opérateurs qui suivent les recommandations introduit un biais possible de sélection. Définis avant l’analyse les données manquantes plausibles et teste la sensibilité aux hypothèses, par exemple en imputant un coût bas ou haut selon des bornes métier. Maintiens les effectifs par groupe depuis l’attribution jusqu’à l’analyse.

Une étude de référence compare une règle simple et un traitement, sous la même charge ou avec une attribution comparable. Une ablation modifie une seule composante à partir d’un système de référence donné. Elle décrit l’effet de cette suppression dans le contexte testé. Elle ne justifie pas l’addition des effets de plusieurs suppressions lorsque les composantes interagissent.

## Analyse chiffrée

Exemple indépendant, 400 appareils par groupe. Le coût moyen est 20 $ dans le contrôle, 17 $ avec la politique, et les écarts-types échantillonnaux sont 28 $ et 25 $. Estimation traité moins contrôle = −3 $. L’erreur-type de la différence vaut √(25²/400+28²/400)≈1,88 $. Un intervalle normal approximatif à 95 % vaut −3 ± 3,68 $, soit [−6,68 ; 0,68] $. Si le déploiement exige une économie d’au moins 2 $ par appareil, l’intervalle autorise un gain suffisant, un gain insuffisant ou une hausse du coût. Le résultat est indécis à ce niveau de précision.

Un test bilatéral calcule une probabilité de statistique au moins aussi extrême que celle observée sous H₀ et selon le plan prévu. Le seuil α borne la fréquence de rejets erronés lorsque H₀ est vraie sous les hypothèses du test. Une absence de rejet ne démontre pas l’égalité. Pour rechercher l’équivalence pratique, il faut une marge définie à l’avance et un procédé adapté, par exemple deux tests unilatéraux.

Une approximation de planification pour deux groupes indépendants égaux, variance commune σ², test bilatéral de seuil α et puissance 1−β à l’effet Δ, est n ≈ 2σ²(z₁₋α⸝₂+z₁₋β)²/Δ² par groupe. Avec σ=27 $, Δ=2 $, α=0,05 et puissance 80 %, cela donne environ 2 861 par groupe sous les hypothèses du calcul. Avec des ateliers de taille comparable m et corrélation intraclasse ρ, le facteur 1+(m−1)ρ approxime l’inflation de variance par rapport à une analyse indépendante. À m=20 et ρ=0,1, le facteur vaut 2,9. Si peu d’ateliers peuvent être randomisés, il faut examiner une simulation fondée sur le plan exact.

Consulter les résultats chaque jour et s’arrêter au premier p<0,05 modifie le taux d’erreur. Un plan avec horizon fixé ou une méthode séquentielle conçue avant le test traite ce problème. Pour dix tests confirmatoires, Bonferroni utilise α/10 par test pour borner la probabilité d’au moins un faux rejet par l’inégalité de l’union, même si les tests sont dépendants.

## Permutation et reproductibilité

Supposons trois paires indépendantes, un atelier traité dans chaque paire. Les écarts traité moins contrôle sont −5, −2 et −1 $. Sous l’hypothèse nulle forte selon laquelle aucun résultat individuel ne change avec l’attribution, inverser les étiquettes dans une paire inverse son écart. Les huit combinaisons de signes sont équiprobables sous ce tirage. La valeur absolue de la somme observée est 8, maximale dans exactement deux combinaisons. La valeur p bilatérale exacte est 2/8=0,25. Ce test de randomisation concerne cette hypothèse et ce mécanisme, avec une résolution imposée par la taille du plan.

Pour reproduire le calcul, livre un fichier décrivant toutes les observations avec identifiants synthétiques, un script qui reconstruit les groupes et les statistiques, la graine du générateur s’il y a simulation, la version du code et les effectifs exclus avec justification. Le rapport indique l’effet, l’incertitude, les hypothèses, la correspondance avec le seuil de décision et les écarts au plan. Une réanalyse déclarée exploratoire peut générer une hypothèse à confirmer sur de nouvelles données.

## Exercices avec corrigés

1. Le système déploie la politique lundi dans l’atelier qui vient d’avoir sa pire semaine. Les coûts baissent ensuite. Donne deux explications possibles de cette baisse sans effet causal.
2. Deux groupes indépendants donnent une différence traité moins contrôle de −5 $, des écarts-types de 15 $ et 20 $ et 100 appareils par groupe. Calcule l’intervalle approximatif à 95 %. Le gain minimal est 2 $.
3. Avec trois paires, les différences observées sont −4, −3 et +1. Calcule la valeur p bilatérale exacte du test de permutation.
4. Les ateliers sont appariés et randomisés par paire. Un collègue veut permuter toutes les lignes d’appareils sans tenir compte des ateliers. Donne la procédure adaptée.

<details>
<summary>Corrigé raisonné</summary>

1. Sélectionner une semaine exceptionnellement mauvaise rend plausible une régression vers la moyenne au prochain relevé. Une charge saisonnière qui baisse ou l’arrivée de pièces de rechange pourrait aussi expliquer la baisse.
2. Erreur-type √(225/100+400/100)=2,5. L’intervalle vaut [−9,90 ; −0,10] $. Il est compatible avec une économie positive sous les hypothèses, mais sa borne haute ne permet pas de conclure à une économie minimale de 2 $.
3. La somme observée vaut −6. Les sommes possibles sont −8, −6, −2, 0, 0, 2, 6, 8. Quatre sur huit ont une valeur absolue au moins égale à 6. p=0,5.
4. Agréger le résultat par atelier selon la définition prévue, calculer les écarts par paire, puis échanger ou non les deux attributions dans chaque paire. Calculer la statistique sur chaque attribution permise selon le plan. Des pondérations d’ateliers changent l’effet estimé et doivent être fixées avant l’observation des résultats.

</details>

## Épreuve de maîtrise

Prépare et exécute sur données synthétiques une expérience comparant deux politiques de réservation. Le seuil métier est une baisse de 1,5 point de pourcentage d’annulation. Définis l’effet, les garde-fous et l’unité de randomisation en présence de matériel partagé. Déclare les critères d’arrêt, les exclusions et un scénario d’interférence. Rends un script reproductible, une estimation accompagnée d’incertitude et une décision compatible avec la marge préspécifiée. Le passage exige les cinq décisions de conception documentées, la reproduction exacte des statistiques sous la même entrée et une interprétation cohérente avec les bornes.

## Références

- MIT OpenCourseWare, *18.05 Introduction to Probability and Statistics*, tests et règles d’arrêt. [Exercices de la classe 20](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/mit18_05_s22_class20_pset.pdf)
