<script setup>
import VisualExperiment from "../.vitepress/theme/VisualExperiment.vue"
</script>

# Probabilités et statistique

Le voyant d’une machine passe au rouge. Le chef d’atelier doit décider s’il interrompt une réservation pour l’inspecter. Savoir que le capteur détecte neuf pannes sur dix ne dit pas encore quelle proportion des voyants rouges annoncent une panne. Les probabilités conditionnelles permettent de changer de point de vue. Tu vas voir la réponse se déplacer sur un graphique quand les pannes deviennent plus fréquentes.

<VisualExperiment subject="bayes" />

**Prérequis** — Fractions, ensembles, fonctions et sommes. Voir [Mathématiques](./mathematiques).

**Compétences** — Définir l’espace d’échantillonnage, mettre à jour un risque avec Bayes, calculer une moyenne et sa variabilité, interpréter un intervalle de confiance et justifier une unité d’échantillonnage.

## Événements, conditionnement et taux de base

Un espace Ω contient les résultats possibles. Un événement est un sous-ensemble de Ω. Une probabilité attribue à Ω la valeur 1 et additionne les probabilités d’événements disjoints. Si P(B)>0, P(A|B)=P(A∩B)/P(B). L’indépendance signifie P(A∩B)=P(A)P(B). Pour A et B de probabilités strictement positives, deux événements disjoints ne peuvent pas être indépendants.

Le risque de panne D dans les 7 jours est de 2 %. Un signal S est émis avant 90 % des pannes et pour 5 % des appareils sans panne. Partitionnons Ω en D et son complément. Alors P(S)=0,90×0,02 + 0,05×0,98=0,067. Puis P(D|S)=0,018/0,067≈26,9 %. Sur 10 000 appareils aux mêmes taux, 180 alertes anticipent une panne et 490 sont des faux positifs. Pour une alerte absente, P(D|non S)=0,002/0,933≈0,214 %. Ce calcul suppose des taux stables dans la population ciblée. Si la prévalence change entre les ateliers, la précision peut changer malgré une sensibilité identique.

Les cotes (*odds*) d’un événement valent p/(1−p). Les cotes après observation sont les cotes avant observation multipliées par le rapport de vraisemblance du signal. Ici (0,02/0,98)×(0,90/0,05)=18/49. Convertir les cotes o en probabilité donne o/(1+o)=18/67.

## Variables aléatoires

Une variable aléatoire associe un nombre à chaque résultat. Pour un coût X, l’espérance discrète est E[X]=Σₓ xP(X=x). La variance Var(X)=E[X²]−E[X]² mesure une dispersion quadratique. Pour un appareil dont la panne coûte 1 000 $ avec probabilité 0,02, E[X]=20 $ et Var(X)=19 600 $². Un coût moyen de 20 $ ne prédit pas la facture d’un appareil individuel.

Pour un indicateur de panne B, E[B]=p et Var(B)=p(1−p). Pour n appareils indépendants ayant la même probabilité p, le total K suit une binomiale. La probabilité de k pannes vaut le nombre de groupes de k appareils multiplié par pᵏ(1−p)ⁿ⁻ᵏ. L’espérance est np et la variance np(1−p). Donc avec cinq appareils indépendants de risque 0,02, P(au moins une panne)=1−0,98⁵≈9,61 %.

L’espérance s’additionne même en présence de dépendance. La variance d’une somme satisfait Var(X+Y)=Var(X)+Var(Y)+2Cov(X,Y), où Cov(X,Y)=E[(X−E[X])(Y−E[Y])]. Deux équipements de 2 % de risque marginal qui tombent toujours en panne ensemble ont un nombre total de pannes égal à deux fois le même indicateur. La variance vaut 4×0,0196=0,0784 au lieu de 0,0392 sous indépendance. Une seule vague de froid peut créer ce type de divergence entre la variance naïve et la variance observée.

Pour une variable continue, une densité f positive s’intègre à 1. Une probabilité d’intervalle est l’aire sous f sur cet intervalle. La fonction de répartition F(t)=P(X≤t) est définie aussi pour les distributions discrètes. Un quantile à niveau q est le plus petit t tel que F(t)≥q, lorsque ce minimum existe. Le p95 empirique par rang supérieur est l’observation triée au rang plafond(0,95n). Sur 20 durées triées il s’agit de la 19ᵉ. Des outils utilisent d’autres conventions d’interpolation, à documenter lors d’une comparaison.

## Des observations à l’incertitude

Pour n observations indépendantes de même moyenne μ et de variance finie σ², la moyenne empirique a espérance μ et variance σ²/n. Sa variance décroissante implique par l’inégalité de Tchebychev que la probabilité de s’écarter de μ d’au moins ε est au plus σ²/(nε²). C’est une justification de la loi faible des grands nombres dans ce cas. Le théorème central limite décrit la distribution asymptotique de l’erreur normalisée de cette moyenne sous les hypothèses usuelles d’indépendance et de variance finie.

Exemple synthétique, 40 incidents sur 500 unités indépendantes donnent p̂=0,08. L’erreur-type binomiale estimée vaut √(0,08×0,92/500)≈0,01213. Un intervalle normal approximatif à 95 % vaut 0,08 ± 1,96×0,01213, soit [0,0562 ; 0,1038]. Le « 95 % » décrit la fréquence de couverture du procédé à long terme sous ses hypothèses. Observer 0 incident sur 20 unités donne un intervalle normal dégénéré, signalant une mauvaise approximation. L’intervalle de Wilson se construit en résolvant (p̂−p)² ≤ z²p(1−p)/n pour p. Pour 0/20 et z=1,96, la borne supérieure vaut z²/(20+z²)≈16,1 %.

Le bootstrap (*rééchantillonnage*) tire avec remise des unités dans l’échantillon et recalcule une statistique pour chaque tirage. Il approxime la variation du calcul quand l’échantillon représente la population et que le mécanisme de rééchantillonnage respecte la dépendance. Avec plusieurs mesures par appareil, on peut tirer des appareils entiers et garder toutes leurs mesures. Avec une longue série dépendante, on peut envisager des blocs temporels dont la taille est examinée par analyse de sensibilité. Un bootstrap ne répare pas un échantillon biaisé.

## Estimation bayésienne d’une fréquence inconnue

Pour un taux de panne inconnu p, une loi a priori bêta de paramètres a,b>0 a une densité proportionnelle à pᵃ⁻¹(1−p)ᵇ⁻¹ sur [0,1]. Observer k pannes en n essais de Bernoulli indépendants conditionnellement à p donne une vraisemblance proportionnelle à pᵏ(1−p)ⁿ⁻ᵏ. Le produit des deux expressions additionne les exposants. La loi a posteriori est donc bêta(a+k,b+n−k). Sa moyenne est (a+k)/(a+b+n). Elle donne aussi la probabilité prédictive d’une panne au prochain essai, sous le modèle, par moyenne du risque p sur la distribution a posteriori.

Une bêta(1,1), uniforme, suivie de 0 panne sur 20 appareils donne bêta(1,21) de moyenne 1/22≈4,55 %. Une bêta(2,38), centrée à 5 % avec davantage de poids a priori, produit bêta(2,58) de moyenne 2/60≈3,33 %. C’est une analyse de sensibilité aux hypothèses sur le parc. Un intervalle crédible à 95 % contient 95 % de probabilité a posteriori sous le modèle et l’a priori. L’intervalle de confiance de Wilson a une interprétation en fréquence de couverture sur des échantillons répétés.

## Exercices avec corrigés

1. Reprends les taux du signal, mais ramène P(D) à 1 %. Calcule la précision et les cotes après une alerte.
2. Une garde préventive coûte 8 $ et évite une panne d’un coût de 400 $ dans 80 % des cas où la panne se serait produite. Trouve le risque minimal au-dessus duquel cette garde réduit l’espérance de coût.
3. Deux appareils ont chacun une probabilité marginale de panne de 0,1 et une probabilité de panne conjointe de 0,04. Calcule la probabilité d’au moins une panne, puis la covariance des indicateurs.
4. On observe 50 heures de charge pour chacun de 12 appareils. Explique pourquoi 600 lignes ne garantissent pas 600 observations indépendantes et détaille une stratégie de rééchantillonnage.

<details>
<summary>Corrigé raisonné</summary>

1. P(D|S)=0,009/(0,009+0,0495)=2/13≈15,38 %. Les cotes valent 2/11, ou (1/99)×18.
2. La garde évite en moyenne p×0,8×400 $. Elle est préférable si p×320 > 8, donc p>2,5 %. À égalité, les espérances sont identiques. On suppose ici que la garde ne crée aucun autre effet.
3. P(A∪B)=0,1+0,1−0,04=0,16. La covariance vaut 0,04−0,1×0,1=0,03.
4. Les mesures d’un même appareil partagent son état, ses réglages et potentiellement une forte autocorrélation. Tirer avec remise 12 appareils complets puis recalculer la statistique préserve cette structure interne si les appareils constituent des unités indépendantes. Avec seulement 12 appareils, l’incertitude de l’estimation bootstrap elle-même reste importante. Un effet commun à tout un site demanderait une unité encore plus large ou un autre plan de collecte.

</details>

## Épreuve de maîtrise

Sur un parc nouveau, le risque de panne est 4 %, la sensibilité 75 % et le taux de faux positifs 8 %. Présente une table attendue sur 10 000 observations, calcule le risque après alerte et décide si une intervention à 40 $ qui évite une perte de 300 $ avec probabilité 0,7 vaut son coût. Ajoute une stratégie d’incertitude si les 10 000 observations proviennent de 200 appareils répétés. Le passage exige quatre cases cohérentes, une probabilité après alerte correcte à 0,1 point près, un seuil dérivé et l’identification de l’unité statistique.

## Références

- Harvard University, Joe Blitzstein et Jessica Hwang, *Statistics 110*, conditionnement, distributions et théorèmes limites. [Cours](https://stat110.hsites.harvard.edu/)
- MIT OpenCourseWare, *18.05 Introduction to Probability and Statistics*. [Cours](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/)
