# Réseaux neuronaux et apprentissage profond

Deux capteurs binaires surveillent une machine. Chacun peut afficher 0 ou 1 en fonctionnement normal, mais leur désaccord signale un défaut. Comment un réseau peut-il apprendre cette relation ? Tu suivras une mesure depuis l’entrée jusqu’à la prédiction, puis tu remonteras le calcul pour voir quel poids modifier. Ce trajet rend possible un diagnostic concret quand un réseau s’entraîne sans jamais progresser.

**Prérequis** — [Apprentissage automatique](./ml), calcul différentiel et produit matriciel. Ce bloc traite de réseaux prédictifs sur données tabulaires ou séquentielles. Il mène à une expérience qui isole l'effet d'une architecture.

## Graphe de calcul et représentation

Pour une observation $x\in \mathbb{R}^d$, un réseau à une couche cachée calcule $a=W_1 x+b_1$, $h=\operatorname{ReLU}(a)$, $z=W_2 h+b_2$, puis $p=\sigma(z)$. Si la couche cachée contient $m$ unités, $W_1$ est de taille $m\times d$ et $W_2$ de taille $1\times m$. Empiler uniquement des transformations affines donne une autre transformation affine, puisque $W_2(W_1x+b_1)+b_2$ se réécrit $W_2W_1x+W_2 b_1+b_2$. ReLU applique l'opération $\max(0,a_i)$ à chaque coordonnée. La pente du réseau peut ainsi changer entre régions de l'espace.

Un exemple de représentation est la panne causée par un écart entre deux capteurs binaires. Pour des entrées $x_1,x_2\in \lbrace 0,1\rbrace$, les unités $\operatorname{ReLU}(x_1-x_2)$ et $\operatorname{ReLU}(x_2-x_1)$ donnent $h_1+h_2=|x_1-x_2|$. Avec $z=8(h_1+h_2)-4$, le score est $\sigma(4)$ si les capteurs divergent et $\sigma(-4)$ dans le cas contraire. L'existence de ces poids établit la capacité du modèle. Elle ne garantit pas que la procédure d'entraînement les découvre.

## Calcul du gradient par rétropropagation

À partir de la cross-entropy du bloc précédent, définis $\delta_z=p-y$. Alors $\nabla_{W_2}\ell=\delta_z h^\top$ et $\nabla_{b_2}\ell=\delta_z$. Chaque unité cachée reçoit une contribution pondérée de la couche suivante. Avec $\odot$ pour la multiplication élément par élément, $\delta_a=(W_2^\top \delta_z)\odot \mathbf{1}_{a>0}$. Il vient $\nabla_{W_1}\ell=\delta_a x^\top$ et $\nabla_{b_1}\ell=\delta_a$. Au point anguleux de ReLU, l'implémentation du laboratoire utilise la convention 0. Évite les points anguleux pour une comparaison par différences finies.

### Calcul guidé

Utilise $x=[1,2]^\top$, deux unités $W_1=I_2, b_1=[0,-3]^\top$, $W_2=[2,-1]$, $b_2=-2, y=1$. On obtient $a=[1,-1]^\top$, $h=[1,0]^\top$, $z=0$ et $p=0{,}5$. D'où $\delta_z=-0,5$, $\nabla_{W_2}=[-0{,}5\,;\,0]$, $\delta_a=[-1,0]^\top$ et $\nabla_{W_1}=[[-1,-2],[0,0]]$. La deuxième unité ne contribue pas sur cette observation. Si elle reste inactive pour tout le jeu, réexamine l'initialisation, l'échelle et les biais.

Vérifie une coordonnée par $(\ell(\theta+\epsilon)-\ell(\theta-\epsilon))/(2\epsilon)$. Ce quotient d'ordre deux converge pour une fonction assez régulière, jusqu'aux limites d'arrondi. Choisis $\epsilon=10^{-5}$ au départ et observe le comportement pour $10^{-3}$ et $10^{-7}$. Une descente de gradient réduit localement la perte pour un pas assez petit et un gradient non nul. Le paysage d'un réseau profond peut avoir plusieurs solutions et des plateaux.

## Télémétrie séquentielle

Une fenêtre de taille fixe peut être résumée par moyenne, variance et pente, puis donnée à une régression logistique. La baseline coûte peu et possède des variables auditables. Une convolution 1D réutilise les mêmes poids à différentes positions. Avec la convention de corrélation croisée courante, le noyau $[-1,1]$ sur les vibrations $[2,2,5,5]$ donne $[0,3,0]$. Il réagit à une hausse locale. Avec un pas de 1 et aucun padding, une fenêtre longue de $T$ et un noyau de largeur $k$ produisent $T-k+1$ sorties. Si tu attribues la sortie de chaque paire à sa deuxième mesure, l'opérateur utilise seulement le présent et le passé. Une fenêtre centrée peut utiliser des mesures futures et fausser l'évaluation en temps réel.

Pour des séquences de longueur variable, un état récurrent $h_t=f(W_xx_t+W_hh_{t-1}+b)$ résume l'historique. En rétropropagation dans le temps, les produits répétés de Jacobiennes peuvent atténuer ou amplifier le gradient. L'attention met en relation les positions par scores $QK^\top/\sqrt{d_k}$, puis applique softmax par ligne et combine les valeurs $V$. Un masque causal interdit les colonnes futures. Pour une séquence de longueur $T$, l'attention dense matérialise $T^2$ scores. Compare ces architectures sur la qualité, la mémoire, la latence et l'accessibilité de leurs données. Un modèle d'attention peut servir à classer une séquence sans générer de texte.

## Laboratoire

Exécute `python3 examples/ai_deep.py`. Compare la dérivée à la main, la vérification de toutes les coordonnées et l'entraînement sur XOR. Puis crée un signal synthétique de vibration qui contient des hausses locales de forme identique à des positions différentes. Compare un détecteur de hausse fixe, une régression sur résumés et un MLP sur la séquence brute. Fixe les partitions avant d'essayer des architectures. Choisis l'arrêt et les dimensions sur la validation. Conserve les graines, les courbes de train/validation et le coût d'inférence.

### Exercices

1. Pour le calcul guidé, change $b_1$ en $[0,-1]^\top$ et garde les autres valeurs. Recalcule $p$, $\nabla_{W_2}$ et $\nabla_{W_1}$.
2. Avec $T=12$, un noyau de largeur 4, un pas de 1 et aucun padding, calcule le nombre de sorties. Explique comment attribuer la première sortie à un instant.
3. Le réseau obtient une perte train de $0,10$ et la validation $0,70$, après avoir atteint $0,42$ sur la validation au milieu de l'entraînement. Définis une expérience comparant arrêt précoce et pénalisation L2.

<details>
<summary>Corrigés</summary>

1. $a=h=[1,1]^\top$, $z=2-1-2=-1$ et $p\approx0{,}26894$, donc $\delta_z\approx-0,73106$. Le gradient de $W_2$ vaut $[-0{,}73106\,;\,-0{,}73106]$. Celui de $W_1$ est approximativement $\begin{bmatrix} -1{,}46212 & -2{,}92424 \\ 0{,}73106 & 1{,}46212\end{bmatrix}$.
2. Neuf sorties. Pour l'usage causal, associe la première sortie à l'instant 4 puisque ses données sont les mesures 1 à 4.
3. Écris un plan à deux facteurs, arrêt précoce oui/non et L2 oui/non. Utilise partitions, graines et budget comparables. Ajuste $\lambda$ et le critère d'arrêt sur validation uniquement. Verrouille chaque procédure avant de mesurer la perte et l'incertitude sur le test. La courbe initiale suggère une dégradation durable de la généralisation, mais un seul essai ne départage pas les interventions.

</details>

## Épreuve de maîtrise

Présente le gradient complet d'un nouveau réseau de deux unités, une vérification sur toutes les coordonnées à $10^{-5}$ près, une ablation de l'information temporelle et une comparaison avec une baseline. Identifie le nombre de paramètres et mesure le temps médian d'inférence sur ton matériel avec tailles de lot, échauffement et protocole publiés. Ta conclusion doit suivre les écarts observés et leurs limites.

## Références

- [Stanford CS229, notes Deep Learning](https://cs229.stanford.edu/notes2020spring/cs229-notes-deep_learning.pdf), vectorisation et backpropagation.
- [Berkeley CS188, Introduction to Artificial Intelligence](https://inst.eecs.berkeley.edu/~cs188/textbook/), introduction aux familles de modèles.
