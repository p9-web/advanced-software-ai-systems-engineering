# Algorithmique et structures de données

Un membre choisit une plage horaire dans ton interface. Le serveur doit retrouver les réservations qui pourraient entrer en conflit avec elle. Avec six entrées, tu peux parcourir la liste à la main. Avec plusieurs années d’historique, la façon de ranger les créneaux change le nombre de comparaisons nécessaires. Tu vas choisir une structure de données en fonction de la question à résoudre, puis vérifier que le gain de vitesse préserve la bonne réponse.

**Prérequis** — fonctions, sommes finies et ordre total. **Preuves de maîtrise** — spécifier un problème d'intervalles, prouver la correction d'un algorithme et justifier son coût à partir des opérations exécutées.

## Poser le problème avant de choisir la structure

L'atelier dispose d'un seul banc d'essai. Une demande est un intervalle entier semi-ouvert `[début, fin)` avec `début < fin`. Deux demandes sont compatibles si la première se termine au plus tard quand la seconde commence, ou inversement. La convention autorise `[9,10)` puis `[10,12)`. Écrivons la condition de conflit générale `a.start < b.end and b.start < a.end`. Les cas d'inclusion et d'égalité sont de bons tests.

Trois problèmes distincts partagent ce modèle. Pour adopter une nouvelle demande en ligne si elle est compatible avec le calendrier confirmé, on cherche un voisinage. Pour maximiser le nombre de demandes acceptées dans un lot, on cherche un ensemble compatible optimal. Pour maximiser la somme de leurs valeurs, on résout un problème d'optimisation pondéré. Une même stratégie peut résoudre un problème et échouer sur le suivant.

## Calendrier en ligne

Si les réservations confirmées sont triées par début et deux à deux compatibles, leurs fins sont aussi croissantes. Cherche le premier index dont le début est supérieur ou égal à celui du candidat. Seuls le prédécesseur et le successeur peuvent bloquer. Tous les éléments avant le prédécesseur prennent fin au plus tard au début de ce dernier. Tous ceux après le successeur commencent au plus tôt à sa fin.

Une recherche binaire maintient un intervalle d'indices `[lo, hi)` qui contient les positions encore à examiner. Si l'élément médian commence avant le candidat, les indices jusqu'au milieu inclus sont éliminés. Sinon le milieu devient la borne supérieure. À la fin, toutes les positions avant `lo` ont un début trop petit, et toutes celles à partir de `lo` satisfont le seuil. Après $k$ décisions, il reste au plus $\lceil n/2^k\rceil$ éléments. Le nombre de comparaisons est donc $O(\log n)$. Une insertion dans un tableau trié déplace ensuite jusqu'à $n$ éléments. Un arbre équilibré permet de borner la recherche et l'insertion à $O(\log n)$, au prix de pointeurs et de rééquilibrages supplémentaires.

| Besoin | Structure | Coût et limite |
| --- | --- | --- |
| Retrouver un événement par identifiant | Table de hachage | Temps attendu amorti constant sous des hypothèses sur les collisions. |
| Retirer la demande avec l'échéance minimale | Tas binaire | Minimum en temps constant, insertion et extraction en temps logarithmique. |
| Garder un calendrier petit et trié | Tableau dynamique | Mémoire compacte, décalage linéaire à l'insertion. |
| Explorer les dépendances de maintenance | Graphe avec listes d'adjacence | Stockage $O(V+E)$, parcours exhaustif au même coût. |

## Optimiser un lot

Pour maximiser le nombre de demandes, trie par fin croissante puis choisis la première compatible avec le dernier intervalle retenu. Preuve par échange. Considère un optimum dont le premier intervalle est $o$. L'intervalle $g$ sélectionné par le glouton finit au plus tard à la fin de $o$. Remplacer $o$ par $g$ conserve la compatibilité avec tout le suffixe sans diminuer la taille. On applique la même idée au sous-problème qui commence à la fin de $g$. Le tri coûte $O(n\log n)$ et le balayage $O(n)$.

Pour la variante pondérée, prends `[0,2), valeur 3`, `[2,4), valeur 3` et `[0,4), valeur 10`. Le glouton obtient une valeur de 6 et l'optimum une valeur de 10. Trie par fin et numérote à partir de 1. Pour chaque demande $i$, cherche par dichotomie $p(i)$, le plus grand indice antérieur compatible. Si le meilleur ensemble sur les $i$ premières demandes contient $i$, il ajoute sa valeur au meilleur préfixe compatible. Sinon il utilise le meilleur ensemble sur les $i-1$ premières. En posant $F(0)=0$, on obtient

$$
F(i)=\max\{F(i-1), w_i+F(p(i))\}.
$$

Sur l'exemple, en plaçant `[2,4)` avant `[0,4)` à égalité de fin, les valeurs de $F$ sont $0,3,6,10$. Conserve le choix de chaque étape pour reconstruire le calendrier en remontant de $i=n$, via $p(i)$ si l'intervalle est choisi et via $i-1$ autrement. Le tri et les recherches coûtent $O(n\log n)$, le tableau $O(n)$ d'espace et de temps hors recherches.

## Dépendances et ordonnancement

Un graphe orienté décrit les prérequis entre tâches. Dans l'algorithme de Kahn, chaque nœud porte son degré entrant restant. Chaque retrait d'un nœud éligible décrémente exactement une fois les arêtes qui en sortent. L'invariant est que chaque nœud émis a tous ses ancêtres émis. Si des nœuds restent sans sommet de degré entrant nul, en suivant les prédécesseurs on revisite un nœud, donc il existe un cycle. Utiliser une file donne $O(V+E)$. Utiliser un tas pour départager par priorité ajoute un coût logarithmique par insertion ou extraction de nœud. L'ordre topologique indique une séquence admissible. La disponibilité des techniciens ou le chemin critique exigent des données et des objectifs supplémentaires.

## Exercices et corrigés

1. Dans un calendrier `[1,4), [5,8), [10,11)`, teste `[4,5)`, `[3,6)` et `[8,10)`. Donne les deux comparaisons locales pertinentes.
2. Sur `[1,3) → 5`, `[2,5) → 11`, `[4,6) → 7`, `[6,7) → 2`, calcule $p$ et $F$, puis reconstruis l'optimum.
3. Décris un cas où une insertion apparemment logarithmique tend vers un coût linéaire dans une expérience. Choisis un indicateur indépendant du matériel.

<details>
<summary>Afficher les corrigés</summary>

1. `[4,5)` suit la fin 4 et touche le début 5. `[3,6)` commence avant la fin 4 et finit après le début 5. `[8,10)` touche la fin 8 et le début 10. Seule la deuxième est rejetée.
2. $p=(0,0,1,3)$ et $F=(0,5,11,12,14)$. On prend le quatrième, le troisième puis le premier. Le choix du deuxième donnerait au plus $11+2=13$.
3. Insère des demandes de plus en plus anciennes dans un tableau trié. La recherche effectue un nombre logarithmique de comparaisons, et l'index est toujours zéro. Compte séparément les comparaisons et les éléments déplacés. Après $n$ insertions, le total déplacé est $0+1+\dots+(n-1)=n(n-1)/2$.

</details>

## Évaluation de transfert

Ajoute une durée de remise en état différente pour chaque équipement. Implémente le calendrier et le planificateur pondéré, justifie la transformation des intervalles et compare tes résultats à une recherche exhaustive sur au moins 100 petits jeux générés avec une graine enregistrée. Pour réussir, les valeurs doivent coïncider sur tous les jeux et la preuve doit couvrir les égalités de fin, le lot vide et les changements du domaine. Publie les compteurs de déplacement et de comparaisons pour des tailles doublées, avec une interprétation écrite.

[MIT 6.006 · Introduction to Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/) · [Open Data Structures](https://opendatastructures.org/)

## Implémentation et oracle

Le programme de référence expose `schedule()` et un oracle qui essaie tous les sous-ensembles. Il compare la valeur de la solution, la somme de ses éléments et leur compatibilité. Exécute `python3 examples/systems_algorithms.py` depuis la racine du dépôt. Le cas de poids négatifs autorise le choix vide selon $F(0)=0$.

<<< ../../examples/systems_algorithms.py
