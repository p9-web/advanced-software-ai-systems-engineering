# Intelligence artificielle symbolique

Un technicien doit rejoindre un équipement, mais certains passages sont fermés et quelques interventions exigent une habilitation. Tu connais les règles du problème. Comment en déduire un trajet ou un plan réalisable ? L’IA symbolique représente explicitement les possibilités et les contraintes, puis cherche une solution. Cette approche te permet aussi d’expliquer quelle règle a éliminé une option.

**Prérequis** — Ensembles, logique propositionnelle, graphes et structures de données. L'objectif est de construire une représentation explicite de l'état, des actions et des contraintes. Tu dois pouvoir certifier la faisabilité d'une réponse sans te fier au score du moteur qui la propose.

## Représenter un problème de recherche

Un technicien doit transporter un testeur entre ateliers, avec éventuellement une recharge. Représente l'état par $(\text{lieu},\text{batterie})$. Deux histoires menant au même état doivent permettre les mêmes décisions et coûts futurs. Si la réservation suivante expire dans 20 minutes, ajoute le temps à l'état ou modélise la limite dans la transition. Une action a des préconditions, des effets et un coût. L'état initial, les actions applicables, le successeur, le test de but et la métrique de coût définissent le problème. La recherche retrouve le chemin en mémorisant les prédécesseurs.

La recherche en largeur (*breadth-first search*) visite par nombre de transitions et trouve un chemin avec un nombre minimal de transitions lorsqu'un but est accessible. Pour des coûts non négatifs, la recherche à coût uniforme (*uniform-cost search*) extrait d'abord l'état au plus petit coût cumulé $g$, comme Dijkstra. Le but devient optimal quand il est extrait, sous les hypothèses du problème fini, car tout chemin restant passe d'abord par un état de priorité au moins égale, et les prolongements ne diminuent pas le coût. Tester le but à sa découverte peut manquer un meilleur chemin.

A* extrait une priorité $f=g+h$, avec $h$ une estimation du coût restant. Si l'on ignore la batterie pour calculer le plus court chemin, on relaxe le problème et on obtient une borne inférieure tant que les arcs conservés ont les mêmes coûts ou des coûts inférieurs. Une heuristique admissible ne surestime pas le vrai coût restant. Une heuristique cohérente satisfait $h(u)\le c(u,v)+h(v)$ et $h(\text{but})=0$. Ce triangle assure que $f$ ne baisse pas le long d'un chemin et justifie la fermeture définitive d'un état lors de son expansion. Une A* à heuristique admissible mais incohérente doit pouvoir rouvrir un état dont $g$ s'améliore.

### Trace guidée

Les arcs sont $S\to A:2$, $S\to B:1$, $A\to G:3$, $B\to G:9$, $B\to A:1$. Avec $h(S)=5$, $h(A)=3$, $h(B)=4$ et $h(G)=0$, A et B ont $f=5$. Si B est extrait en premier, G est découvert avec $g=10$. Passer par A remplace cette entrée par $g=5$. Après extraction du but, le chemin peut être $S,A,G$ ou $S,B,A,G$, selon la règle d'égalité. Une file qui garde toutes les insertions doit ignorer les anciennes entrées dont $g$ diffère du meilleur $g$ connu.

## Inférence sur des règles

Dans un sous-ensemble Horn, on écrit des règles de la forme $P_1\land \cdots \land P_k\Rightarrow Q$. À partir de faits, le *forward chaining* ajoute chaque conséquence dont les prémisses sont établies. Sur un vocabulaire fini et sans retrait, l'ensemble grandit jusqu'au point fixe. Par induction, chaque ajout est une conséquence logique. Le point fixe contient tous les atomes dérivables par des applications répétées de ces règles. Un cycle $A\Rightarrow B, B\Rightarrow A$ sans fait initial ne dérive rien. L'absence de preuve d'une inspection ne prouve pas qu'elle n'a jamais eu lieu. Pour bloquer une réservation sans preuve, écris cette politique explicitement à la frontière de décision.

Soit les faits `sur_site`, `inspection_valide`, et les règles `sur_site AND inspection_valide -> disponible`, `disponible AND personnel_habilite -> reservable`. La première passe dérive `disponible`. L'ajout de `personnel_habilite` permet de dériver `reservable`. Quand une inspection expire, reconstruis la clôture à partir des faits présents ou retire toutes les justifications devenues invalides. Effacer directement `reservable` peut être incorrect si une autre preuve indépendante demeure valide.

## Satisfaction de contraintes

Un *constraint satisfaction problem* décrit variables, domaines et contraintes. Programme deux maintenances $A,B$ et une inspection $I$ dans trois plages numérotées 1 à 3. Les domaines sont $A\in\{1,2\}$, $B\in\{2,3\}$ et $I\in\{1,2,3\}$, avec $A<B$ et toutes les plages différentes. Sur chaque arc, la cohérence d'arc retire une valeur si l'autre variable ne propose aucune valeur compatible pour cette contrainte. Une affectation partielle utilise *backtracking* pour tester des valeurs et annuler une branche impossible. *Minimum remaining values* choisit ensuite la variable au plus petit domaine restant. Ajoute une validation indépendante qui recalcule toutes les contraintes sur l'affectation finale.

La cohérence d'arc ne suffit pas toujours. Pour trois tâches reliées deux à deux par l'inégalité et deux créneaux disponibles, chaque valeur a un support dans la variable voisine. L'instance entière reste impossible. Cet exemple motive la recherche, ou la propagation d'une contrainte globale de cardinalité.

## Laboratoire et exercices

Exécute `python3 examples/ai_symbolique.py`. Remplace le graphe par un parcours avec batterie et compare coût et nombre d'extractions entre A* et coût uniforme. Introduis une heuristique surestimant A et vérifie sur une instance précise le retour d'un trajet sous-optimal. Ajoute une instance qui ne possède aucun trajet et distingue ce cas d'une limite d'exécution.

1. Dans le graphe guidé, change $B\to G$ en coût 2. L'heuristique initiale reste-t-elle admissible et cohérente ?
2. Énumère les solutions du problème $A,B,I$, puis ajoute $I<B$.
3. Conçois un journal minimal permettant d'auditer pourquoi une réservation est proposée par le moteur de règles.

<details>
<summary>Corrigés</summary>

1. Le vrai coût restant depuis B vaut 2, donc $h(B)=4$ surestime. La cohérence échoue sur $B\to G$. De même, $h(S)=5$ surestime le coût optimal 3.
2. Les seules solutions $(A,B,I)$ sont $(1,2,3),(1,3,2),(2,3,1)$. La nouvelle contrainte rejette $(1,2,3)$.
3. Enregistre les identifiants et versions des faits, la version des règles et, pour chaque conséquence utilisée, une liste de prémisses justifiant la dérivation. Rejoue à la même date d'observation et vérifie la validité de chaque fait. Conserve l'état `information_manquante` lorsqu'aucune preuve ne suffit à autoriser.

</details>

## Épreuve de maîtrise

Ajoute des contraintes de qualification et de recharge sur une instance indépendante. Remets une preuve d'admissibilité ou un contre-exemple constructif pour ton heuristique, une comparaison A*/coût uniforme sur 20 petites instances avec même coût sur chaque instance et un test de problème insoluble. Fournis un validateur séparé qui rejette trois solutions volontairement invalides. L'atteinte des quatre critères valide le bloc.

## Références

- [Berkeley CS188, Introduction to Artificial Intelligence](https://inst.eecs.berkeley.edu/~cs188/textbook/), chapitres Search, CSPs et Logic.
- [Stanford CS221](https://stanford-cs221.github.io/), cours et exercices de recherche et raisonnement.
