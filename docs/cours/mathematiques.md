<script setup>
import VisualExperiment from "../.vitepress/theme/VisualExperiment.vue"
</script>

# Mathématiques pour raisonner sur un système

Une réservation finit à 11 h et la suivante commence à 11 h. Si ton code les déclare incompatibles, quelqu’un perd un créneau disponible. Ici, les mathématiques servent d’abord à traduire une règle de l’atelier en une condition assez précise pour être testée. Commence par déplacer le créneau sur le dessin. L’inégalité viendra ensuite donner un sens exact à ce que tu vois.

<VisualExperiment subject="interval" />

**Prérequis** — Calcul arithmétique, compréhension d’une fonction en programmation. Les notions de calcul différentiel sont reprises depuis leur définition.

**Compétences** — Exprimer une exigence en logique, prouver un invariant par induction, interpréter un produit matriciel, dériver une fonction de coût et vérifier numériquement son gradient.

## Réactivation algébrique

Une grandeur conserve son unité lors d’une conversion. Pour une pompe de 2 kW utilisée 45 minutes, l’énergie est 2 × (45/60) = 1,5 kWh. Une fonction affine f(x) = ax + b modélise un coût unitaire a et une composante fixe b. Si un atelier paie 15 $ par intervention et 2 $ par heure d’immobilisation, une immobilisation de 12 h coûte 39 $. Résoudre 15 + 2x ≤ 40 donne x ≤ 12,5 h. Si les heures sont facturées par blocs entiers, la plus grande valeur entière admissible est 12.

Multiplier une quantité par elle-même plusieurs fois conduit aux puissances. Par exemple, trois divisions successives par deux multiplient la quantité par (1/2)³ = 1/8. Pour décrire cette évolution à des instants intermédiaires, on emploie l’exponentielle. La notation exp(x) désigne la puissance de base e (environ 2,718) et d’exposant x. Le logarithme naturel ln retrouve cet exposant : ln(exp(x)) = x.

Une fonction exponentielle f(t) = A exp(kt) multiplie la quantité par le même facteur quand t augmente d’une unité. Si un indicateur décroît de moitié en trois jours, exp(3k) = 1/2, donc k = −ln(2)/3. L’indicateur vaut A/4 après six jours. Le logarithme naturel annule l’exponentielle pour un argument positif. Dans un modèle probabiliste, on peut additionner les logarithmes de probabilités strictement positives au lieu de multiplier une longue suite de petits nombres.

## Logique, ensembles et relations

Soit R l’ensemble des réservations et E l’ensemble des appareils. Une réservation r est un tuple (appareil, début, fin, statut). La projection appareil(r) appartient à E. Les créneaux sont des intervalles semi-ouverts [début, fin[. Deux intervalles se chevauchent exactement si début(r) < fin(s) et début(s) < fin(r), sous réserve que chaque début précède sa fin. Les intervalles [9,10[ et [10,11[ sont compatibles.

La règle d’exclusion se formule ainsi. Pour tous r et s dans R, si r et s sont distinctes, confirmées et concernent le même appareil, alors leurs intervalles sont disjoints. Sa négation exhibe deux réservations distinctes qui partagent un appareil et se recoupent. Une recherche de contre-exemple peut donc porter sur des paires.

La relation « chevauche » est symétrique. Elle n’est pas transitive. [0,2[ chevauche [1,3[, et [1,3[ chevauche [2,4[, mais [0,2[ et [2,4[ sont disjoints. Une relation d’ordre partiel est réflexive, antisymétrique et transitive. Les dépendances de travaux se prêtent à un ordre partiel via l’accessibilité dans un graphe orienté acyclique, avec chaque tâche accessible depuis elle-même.

## Démonstration par induction

L’invariant I(R) affirme qu’aucune paire confirmée ne se chevauche sur un appareil. Au départ R est vide, donc la proposition universelle est vraie. Supposons I(R) et considérons une transition. Une annulation retire une réservation confirmée. Toute paire des réservations restantes existait déjà, donc l’invariant est préservé. Une confirmation de r est autorisée seulement si r n’intersecte aucune réservation confirmée pour son appareil. Après ajout, une paire soit existait déjà, soit contient r. Dans le premier cas l’hypothèse d’induction s’applique. Dans le second cas la garde de confirmation s’applique. Par induction sur le nombre de transitions, tout état accessible respecte I.

L’atomicité de la garde et de l’écriture est une hypothèse de cette preuve. Si deux requêtes lisent R avant l’une ou l’autre écriture, elles peuvent toutes deux accepter. Il faut alors changer le modèle de transition ou garantir l’atomicité en implémentation.

## Vecteurs, matrices et projection

Un vecteur regroupe des coordonnées. Une matrice applique une transformation linéaire par produits scalaires ligne-colonne. Pour deux observations et deux attributs, posons X = [[2, 1], [1, 3]] et w = [4, 2]. Le produit Xw vaut [10, 10]. X est de taille 2 × 2 et w de taille 2 × 1. On peut ajouter une colonne de 1 à X pour apprendre une constante (intercept). Avec des unités très différentes, il faut interpréter les poids à l’échelle de leurs variables. Si on normalise les entrées, les paramètres de normalisation doivent être estimés sur l’ensemble d’apprentissage.

Le produit scalaire de u et v est la somme des produits de coordonnées. La norme euclidienne satisfait ‖u‖² = u·u. Pour x = [1,2] et y = [2,1], la projection de y sur la droite engendrée par x vaut (x·y)/(x·x) × x = 4/5 × [1,2]. Le résidu y − (4/5)x vaut [6/5, −3/5] et son produit scalaire avec x vaut zéro. La perpendicularité explique la solution aux moindres carrés en dimension un.

Une dépendance linéaire existe si une combinaison non triviale de colonnes vaut zéro. Deux colonnes « heures » et « minutes » pour la même durée sont proportionnelles. Des coefficients différents peuvent produire les mêmes prédictions. Le rang de la matrice est alors inférieur au nombre de colonnes et les coefficients de régression ordinaire ne sont pas identifiables séparément.

## Dérivée, gradient et minimisation

La dérivée f′(w) est la limite, quand h tend vers zéro, du quotient [f(w+h) − f(w)]/h. Pour f(w) = w², le quotient vaut 2w+h, donc f′(w)=2w. Pour une fonction composée f(g(w)), la règle de chaîne donne f′(g(w)) × g′(w), où f′ désigne la dérivée de la fonction extérieure. Par exemple, pour (3w−2)², la dérivée vaut 6(3w−2).

Pour prédire la durée de maintenance y à partir d’un attribut x, minimisons la demi-somme des carrés L(w) = [(w−2)² + (2w−5)²]/2. La dérivée vaut (w−2) + 2(2w−5) = 5w−12. Elle s’annule en w=12/5. La seconde dérivée positive, 5, établit un minimum global unique ici. Une itération de descente de gradient w ← w − ηL′(w) depuis 0 avec η=0,1 donne 1,2. L’écart au minimum est multiplié par 1−5η. Convergence pour 0 < η < 0,4, divergence pour η > 0,4 depuis un point différent du minimum.

Pour plusieurs poids, L(w)=‖Xw−y‖²/2. Développer en somme de carrés et dériver par rapport à la coordonnée j donne Σᵢ Xᵢⱼ(Xw−y)ᵢ, donc le gradient est Xᵀ(Xw−y). La différence centrée [L(w+heⱼ) − L(w−heⱼ)]/(2h) vérifie une coordonnée numériquement. À h trop petit, les divisions amplifient les erreurs d’arrondi.

## De la dérivée à l’intégrale

Si P(t) est la puissance instantanée en kilowatts à t heures, l’énergie sur une durée T est l’intégrale de P entre 0 et T. Une somme de Riemann multiplie la puissance sur chaque petit intervalle par la durée de l’intervalle, puis additionne ces contributions. Dans la limite où les intervalles deviennent fins, on obtient l’aire signée sous P. Pour P(t)=1+t sur [0,2], une primitive est F(t)=t+t²/2, puisque F′=P. Le théorème fondamental du calcul donne F(2)−F(0)=4 kWh. Avec deux rectangles prenant les valeurs à gauche, l’estimation vaut 1×1+2×1=3 kWh. À droite elle vaut 2×1+3×1=5 kWh. La fonction croissante explique cet encadrement. Une densité continue s’intègre de la même manière, avec une probabilité pour unité de résultat.

## Exercices avec corrigés

1. Écris la négation de « tout équipement indisponible a au moins une intervention ouverte ».
2. Pour un seul appareil, prouve que réduire un créneau à un sous-intervalle non vide conserve l’exclusion mutuelle. Puis montre qu’allonger le créneau peut briser l’invariant.
3. Calcule Xw pour X = [[1,2],[1,4],[1,6]] et w = [3, 1/2]. Que représente le premier poids ?
4. Pour L(w) = [(2w−4)² + (w−1)²]/2, trouve la dérivée et le minimum. Calcule la première itération depuis w=0 avec η=0,1.

<details>
<summary>Corrigé raisonné</summary>

1. Il existe un équipement indisponible pour lequel aucune intervention n’est ouverte. L’objet existe, puis l’absence est universelle sur les interventions.
2. Si un sous-intervalle chevauche une autre réservation, un point appartient aux deux. Comme il appartient aussi au créneau d’origine, cela contredit l’invariant. En revanche [0,1[ et [1,2[ sont compatibles, puis [0 ; 1,5[ intersecte [1,2[ si l’extrémité droite devient 1,5.
3. Le résultat est [4, 5, 6]. Le poids 3 multiplie la colonne constante. Il donne la prédiction quand le deuxième attribut vaut zéro.
4. L′(w) = 2(2w−4)+(w−1)=5w−9, donc minimum unique en 9/5 puisque L″=5. Au premier pas w=0−0,1×(−9)=0,9.

</details>

## Épreuve de maîtrise

Sur un nouveau jeu de trois créneaux et deux appareils, formule une règle d’exclusion, démontre l’effet de la création, de l’annulation et du déplacement, puis donne une trace qui viole la règle si le déplacement s’effectue sans contrôle. Sur une matrice de trois observations à deux attributs, calcule deux coordonnées du gradient à la main et confirme-les à 10⁻⁵ près par différence centrée. Le passage exige la formule quantifiée correcte, les trois cas de preuve justifiés, un contre-exemple reproductible et l’accord numérique sur les deux coordonnées.

## Références

- MIT, *Mathematics for Computer Science*, preuves, induction et machines d’états. [Notes de cours](https://web.mit.edu/broder/Public/6.042-lecture-notes/lecture-notes.pdf)
- MIT OpenCourseWare, Gilbert Strang, *18.06SC Linear Algebra*, projections et moindres carrés. [Programme](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/pages/syllabus/)
- OpenStax, *Calculus Volume 1*, approximation locale. [Section 4.2](https://openstax.org/books/calculus-volume-1/pages/4-2-linear-approximations-and-differentials)
