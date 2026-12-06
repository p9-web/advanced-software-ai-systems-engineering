# Optimisation et systèmes décisionnels

Un technicien peut faire une seule visite avant midi. Une machine a une forte probabilité de panne, une autre est moins fragile mais son arrêt immobiliserait tout l’atelier. Laquelle inspecter en premier ? L’optimisation te permet de traduire les conséquences et les contraintes en une décision vérifiable. Ici, tu construiras un petit calendrier dont tu pourras contrôler l’optimalité à la main avant de faire confiance au solveur.

**Prérequis** — [Apprentissage automatique](./ml), [IA symbolique](./symbolique), probabilités conditionnelles et récurrences. Ce bloc sépare trois objets que tu dois pouvoir relier dans ton projet. Le modèle prédit une distribution. La fonction d'utilité mesure les conséquences. La politique choisit une action faisable.

## Décider sous incertitude

Si une panne en l'absence d'intervention coûte $C_F$, une intervention immédiate coûte $C_I$ et prévient la panne avec une probabilité conditionnelle $e$, les coûts attendus sont $pC_F$ pour l'attente et $C_I+(1-e)pC_F$ pour l'intervention. L'intervention économise en moyenne $epC_F-C_I$. Elle est rentable dans ce modèle quand $p>C_I/(eC_F)$, pour $eC_F>0$. Les deux actions sont à égalité au seuil. Si $C_I=30, C_F=200, e=0,75$, le seuil est $0,2$. Ce modèle suppose un coût de panne identique quel que soit l'appareil et une efficacité définie relativement à l'absence d'intervention. Un classifieur appris sur les interventions historiques ne donne généralement pas $e$. Pour estimer un effet causal, il faut une stratégie d'identification distincte, par exemple une randomisation admissible au niveau de l'appareil.

L'incertitude peut changer la décision. Pour $p\in[0{,}12\,;\,0{,}27]$ et les coûts ci-dessus, le gain varie entre $-12$ et $10,50$. Si le protocole prévoit l'abstention dans les cas indéterminés, apporte des données supplémentaires ou dirige le dossier vers une personne habilitée. Une règle peut imposer une maintenance sans modèle lorsque le fabricant ou le contrat exige une date limite.

## Optimiser avec une capacité fixe

Chaque action a une valeur incrémentale $v_i$ et une durée entière $d_i$. Pour une seule journée de capacité $B$, maximise $\sum_i v_i x_i$ sous $\sum_i d_i x_i\le B, x_i\in \{0,1\}$. Le modèle suppose ici des travaux indivisibles et indépendants. Si $A$ demande 3 h et vaut 9, et que $B,C$ demandent 2 h et valent 6 chacun, une capacité de 4 h permet $B+C=12$. Avec une règle gloutonne choisissant d'abord A à rapport valeur/durée égal, la valeur tombe à 9. On peut aussi construire un échec sans égalité en donnant à A une valeur de 10.

La programmation dynamique définit $V(i,b)$ comme la valeur optimale avec les $i$ premières tâches et au plus $b$ unités. Pour $d_i\le b$, l’optimum $V(i,b)$ est le maximum de $V(i-1,b)$ et $v_i+V(i-1,b-d_i)$. Sinon seule la première branche est admissible. Initialise $V(0,b)=0$. La preuve par induction découle du choix binaire d'inclure ou exclure la tâche $i$. Le coût temps est $O(nB)$, pseudo-polynomial puisque $B$ peut être exponentiel en sa longueur binaire. En conservant uniquement une ligne et en parcourant les capacités en ordre décroissant, on maintient la sémantique 0–1. Une reconstruction demande des décisions stockées ou des recalculs.

Pour assigner les tâches à plusieurs techniciens et plages, ajoute des variables binaires $x_{i,j,t}$. Indique séparément formation minimale, exclusivité de chaque technicien à une plage, échéances et précédences. Compromis possibles entre délai et coût, par exemple utiliser le délai maximum comme contrainte et minimiser les heures. Pour un solveur à limite de temps, publie la meilleure solution réalisable, sa borne et l'écart. Un arrêt avec solution réalisable seule établit la faisabilité. Vérifie systématiquement les contraintes sur le résultat brut.

## Décision séquentielle et apprentissage par renforcement

Un *Markov decision process* (MDP) précise états, actions, noyau de transition et récompenses. Un état doit contenir assez d'information pour déterminer la distribution du futur conditionnellement à l'action. L'état `usure élevée` peut être insuffisant si le temps écoulé depuis la dernière opération change le risque. Le retour actualisé vaut $G_t=\sum_{k=0}^{\infty}\gamma^k r_{t+k+1}$. Avec modèle connu, la programmation dynamique applique $V_{k+1}(s)$ en maximisant $\mathbb{E}[r+\gamma V_k(s')\mid s,a]$ sur les actions, en initialisant $V_0=0$ pour un horizon fini. La règle de Bellman résulte du meilleur choix immédiat suivi d'une politique optimale pour le reste de l'horizon.

À partir d'un état usé, attends et reçois immédiatement $-4$ en restant usé, ou entretiens pour $-6$ puis passe à l'état sain de récompense future 0. À horizon 1, attends puisque $-4>-6$. À horizon 2 et $\gamma=0,9$, attendre donne $-4+0,9(-4)=-7,6$, entretenir donne $-6$. Avec transition inconnue, des méthodes RL estiment une politique ou une valeur à partir d'interactions. En Q-learning tabulaire, l'erreur de différence temporelle vaut $r+\gamma \max_{a'}Q(s',a')-Q(s,a)$. En état terminal, remplace le terme futur par 0. Un *contextual bandit* se limite à la récompense immédiate conditionnelle au contexte d'une action. La maintenance et son effet différé motivent une évaluation séquentielle en simulateur avant toute action réelle.

## Laboratoire et exercices

Exécute `python3 examples/ai_decision.py`. Ajoute un cas où le coût change selon l'appareil et vérifie chaque petit problème par énumération. Documente d'où viennent les coûts, puis double la durée d'une tâche pour tester si ton plan demeure stable.

1. Calcule le seuil si $C_F=500, C_I=100, e=0,4$. Quelle décision prends-tu pour $p=0,45$ ?
2. Calcule $V(3,b)$ pour $b=0,\ldots,5$ avec $(d,v)$ de $(3,10),(2,6),(2,7)$.
3. Commence avec $Q(s,a)=2$, $\max_{a'} Q(s',a')=4$, $\gamma=0{,}5$, $r=-1$ et $\alpha=0{,}25$. Calcule la mise à jour.

<details>
<summary>Corrigés</summary>

1. Seuil $100/(0,4\cdot500)=0,5$. Le gain à $p=0,45$ est $-10$, donc attente parmi ces deux actions.
2. Valeurs $[0,0,7,10,13,17]$. À 5, combine première et troisième tâches.
3. La cible est $-1+0,5\cdot4=1$, l'erreur $-1$, et la nouvelle valeur $2+0,25(-1)=1,75$.

</details>

## Épreuve de maîtrise

Livre un plan hebdomadaire à partir de scores gelés. Fais vérifier ses contraintes par un deuxième programme, compare ton solveur à l'énumération sur 20 instances, puis publie une sensibilité avec trois scénarios de coûts et d'efficacité. Pour la décision séquentielle, construis deux horizons pour lesquels l'action optimale change et vérifie chaque valeur de Bellman à la main sur au moins un état. Réussite si chaque résultat est reproductible et si une solution infaisable est refusée avant exécution.

## Références

- [Berkeley CS188, Introduction to Artificial Intelligence](https://inst.eecs.berkeley.edu/~cs188/textbook/), chapitres MDPs et Reinforcement Learning.
- [OR-Tools, The Knapsack Problem](https://developers.google.com/optimization/pack/knapsack), mise en œuvre d'un solveur de sac à dos.
