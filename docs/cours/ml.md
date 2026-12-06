# Apprentissage automatique

Chaque lundi, l’équipe choisit les appareils à inspecter. Elle possède l’historique des mesures et sait lesquels sont tombés en panne les semaines précédentes. Comment apprendre de ces exemples pour classer les appareils de cette semaine ? C’est le problème d’apprentissage supervisé que tu vas construire. Tu compareras ton modèle à une règle simple pour déterminer ce que l’entraînement apporte réellement.

**Prérequis** — Vecteurs, produit scalaire, fonctions dérivables et probabilités conditionnelles. À la fin du bloc, tu dois pouvoir entraîner un modèle simple, reconstituer son gradient et expliquer ce que ton test permet d'affirmer.

## De la demande métier à un jeu de données

À 8 h le lundi, un atelier veut estimer la probabilité de panne dans les sept jours suivants pour chaque appareil disponible. Une observation représente un couple appareil-date. Les variables $x$ décrivent l'âge, le nombre d'heures depuis la dernière maintenance ou les alertes connues **à 8 h**. La cible $y=1$ indique qu'une panne a été observée dans la fenêtre $(t,t+7\,\mathrm{j}]$. Si le suivi s'arrête avant la fin de la fenêtre, laisse la cible inconnue. Une maintenance préventive peut également interrompre ou modifier le risque observé. Consigne cette intervention et limite l'interprétation à la politique de collecte.

- En apprentissage **supervisé**, la cible sert à calculer la perte pendant l'entraînement. Le modèle doit ensuite généraliser à des observations inédites.
- En **non supervisé**, les variables observées permettent par exemple de trouver des regroupements sans étiquette de panne. Un groupe ne constitue une catégorie métier que si des preuves l'étayent.
- En **reinforcement learning**, une politique agit successivement et ses actions influencent les futurs états et récompenses. Le bloc [Optimisation et décision](./decision) précise cette distinction.

Le découpage découle de la question. Pour extrapoler aux semaines futures sur le même parc, réserve une période postérieure. Pour extrapoler à de nouveaux appareils, réserve des appareils entiers. Pour répondre aux deux questions, fais deux évaluations. Autour d'une frontière temporelle, retire les lignes du côté entraînement dont les fenêtres de cible s'étendent dans la période suivante. Ajuste imputation, normalisation, sélection de variables et paramètres sur le train.

## Dériver la régression logistique

Écris $z=w^\top x+b$ et $p=\sigma(z)=1/(1+e^{-z})$. Les log-odds de panne valent $z$. Pour $y\in \lbrace 0,1\rbrace$, la vraisemblance d'une observation vaut $p^y(1-p)^{1-y}$. En prenant le logarithme négatif, une observation contribue $\ell=-y\log p-(1-y)\log(1-p)$. La moyenne des contributions est la *binary cross-entropy*. Pour $p=0,8$, une panne coûte $-\log 0,8\approx0,223$, une absence de panne $-\log 0,2\approx1,609$.

En dérivant $p$, on obtient $dp/dz=p(1-p)$. La dérivée $d\ell/dp=-y/p+(1-y)/(1-p)$ donne par la règle de chaîne $d\ell/dz=p-y$. Comme $dz/dw=x$ et $dz/db=1$, les gradients sont $(p-y)x$ et $p-y$. L'estimation minimise la moyenne des pertes, éventuellement augmentée de $\lambda \lVert w\rVert_2^2/2$. Son gradient ajoute $\lambda w$. L'intercept reste ici libre. La régularisation pénalise les grands coefficients et son intensité se choisit sur validation. Pour une implémentation stable, calcule la perte à partir des logits avec $\max(0,z)-yz+\log(1+e^{-|z|})$.

### Calcul guidé

Prends $x=2, y=1, w=0, b=0$. Alors $z=0$, $p=0,5$, $g_w=-1$ et $g_b=-0,5$. Avec un taux de $0,1$, le pas donne $w=0,1, b=0,05$. Le nouveau logit vaut $0,25$ et la probabilité vaut environ $0,5622$. Ce calcul teste la direction du pas. Un seul appareil et un seul pas ne mesurent aucune généralisation.

## Généralisation, modèles de référence et familles

Calcule une baseline constante en utilisant la fréquence des pannes dans le train. Ajoute une règle d'exploitation fixe fondée sur le délai depuis le dernier entretien et documente son seuil. Compare aussi un arbre peu profond. Un arbre choisit par exemple une coupure réduisant l'impureté de Gini $1-\sum_k p_k^2$, pondérée par la taille des feuilles. Quatre pannes sur huit donnent une impureté de $0,5$. Si une coupure isole trois pannes et aucune absence dans une feuille et laisse une panne sur cinq dans l'autre, l'impureté pondérée est $3/8\cdot0+5/8\cdot0,32=0,2$. Une coupure peut paraître utile sur le train par hasard. Règle la profondeur sur validation et mesure sur le test gelé.

En non supervisé, *k-means* minimise $\sum_i\lVert x_i-\mu_{c_i}\rVert^2$. À centres fixes, choisir le centre le plus proche minimise chaque terme. À affectations fixes, dériver la somme des distances quadratiques par rapport au centre donne la moyenne des points du groupe. Les mises à jour diminuent l'objectif ou le laissent identique. L'initialisation peut mener à différents minima locaux. Sur $[0,2,8,10]$, centres $0$ et $8$, un tour produit les groupes $[0,2]$ et $[8,10]$, puis centres $1$ et $9$ et une somme des carrés de 4. Une variable mesurée en secondes peut dominer une variable mesurée en heures si l'échelle détermine artificiellement les distances.

## Laboratoire

Exécute `python3 examples/ai_ml.py` depuis la racine. Le script génère chronologiquement un parc synthétique dont le risque dépend des vibrations et du temps depuis la maintenance. Chaque ligne est une observation indépendante et une graine fixe rend l'expérience reproductible. Vérifie la dérivée numérique, puis compare sur les mêmes semaines baselines et régression. Dans ton projet, ajoute un découpage temporel avec embargo de sept jours, des identifiants d'appareil, un éventuel changement de distribution et une validation dédiée au choix de $\lambda$.

### Exercices

1. Sur $x=-1,y=0$, initialise $w=b=0$. Calcule le gradient, un pas de taux $0,2$ et le nouveau logit.
2. Le parc possède une colonne `last_repair_cost` calculée après clôture de chaque dossier. Écris un contrat qui distingue une variable admissible de cette colonne et précise un test automatisé.
3. Modifie le jeu synthétique pour accroître seulement la fréquence des pannes après la période d'entraînement. Donne une hypothèse falsifiable sur Brier et la calibration, puis indique où ajuster un calibrateur.

<details>
<summary>Corrigés</summary>

1. $p=0,5$, $g_w=-0,5$, $g_b=0,5$. Donc $w=0,1$, $b=-0,1$ et $z=-0,2$. La nouvelle probabilité $0,4502$ diminue pour la classe observée $0$.
2. Une variable calculée à partir de réparations clôturées avant la prédiction peut être disponible si elle respecte aussi le temps d'ingestion. Associe un champ `available_at` à chaque événement et exige `available_at <= prediction_at`. Insère un événement dont l'heure métier est passée mais dont l'arrivée est future, puis vérifie qu'il ne modifie aucune variable à cette date.
3. Avec une hausse uniforme des probabilités conditionnelles, on s'attend à sous-estimer les pannes à score donné. Les courbes de fiabilité doivent le montrer avec un support suffisant. Brier dépend également du taux de base, donc sa variation doit être mesurée face à une baseline fixée et son interprétation détaillée. Ajuste le calibrateur sur une période post-changement distincte du nouveau test et compare les probabilités avant/après sur ce test.

</details>

## Épreuve de maîtrise

Prédis le retard de retour d'un équipement avec un autre générateur. Remets un gradient dérivé à la main et une vérification numérique avec erreur absolue $<10^{-5}$, un contrat temporel testé contre un événement futur, deux baselines sur exactement le même test et un tableau d'erreurs sur deux sous-groupes avec effectifs. Compare les résultats à ton scénario initial et explique une différence à l'aide des données. L'épreuve est réussie lorsque les quatre preuves sont reproductibles, indépendamment du gain du modèle.

## Références

- [Stanford CS229, Machine Learning](https://see.stanford.edu/Course/CS229/), notes sur la régression, la régularisation et le clustering.
- [scikit-learn, Common pitfalls](https://scikit-learn.org/stable/common_pitfalls.html), procédures contre les fuites de données.
