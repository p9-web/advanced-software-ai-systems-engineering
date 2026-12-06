# Ingénierie et qualité des données

À 8 h, le système doit décider si une machine mérite une inspection. À 10 h arrive une mesure prise à 7 h. Quand tu reconstruiras le passé pour entraîner le modèle, cette mesure devra-t-elle figurer dans les informations disponibles à 8 h ? L’ingénierie des données permet de répondre à ce genre de question. Une jointure mal datée peut faire paraître excellent un modèle qui échouera dès sa mise en service.

**Prérequis** — contrats backend, transactions et statistiques descriptives. **Preuves de maîtrise** — définir le grain d'une table, construire une transformation rejouable et éviter la fuite temporelle.

## Du journal d'événements aux faits

Le journal de maintenance représente les événements reçus, avec un identifiant, un équipement, un horodatage métier (`occurred_at`), un horodatage de réception (`ingested_at`), une version de schéma et des mesures. Un dispositif hors ligne peut produire une mesure le lundi et la transmettre le mercredi. Les deux temps répondent à des questions différentes. Normalise les dates en UTC avec une convention sur les intervalles et conserve la zone d'origine lorsqu'elle sert à la présentation métier.

Fixer le grain signifie écrire la phrase « une ligne représente… » avant le schéma. Une ligne du journal représente une soumission, potentiellement en double. Une ligne canonique représente un événement unique. Une ligne du tableau d'apprentissage ci-dessous représente un équipement à une heure de décision. Si on joint d'abord deux événements de température à trois événements de vibration sur l'équipement sans fenêtre ni agrégation, la jointure produit six lignes. Une moyenne sur ces lignes peut répliquer certaines observations, et un décompte multiplie le volume. Agrège par équipement et fenêtre ou utilise une jointure temporelle justifiée.

## Contrats et décisions de qualité

Soit un lot de 200 lignes. Quinze sont des doublons exacts. Sur les 185 événements uniques, 5 ont une unité inconnue et 10 autres manquent de température. Le taux de doublons sur les lignes reçues vaut $15/200=7{,}5\%$. Le taux d'événements uniques exploitables pour la température selon ce contrat vaut $170/185\approx91{,}9\%$. Publie les dénominateurs et l'ordre des filtres. Si deux messages sous le même identifiant diffèrent, mets les deux versions en quarantaine ou utilise une hiérarchie de révisions documentée. Choisir arbitrairement le dernier arrivé peut effacer une correction plus récente au sens métier.

| Dimension | Exemple de règle | Réaction de l'exemple |
| --- | --- | --- |
| Validité | `version` supportée, unité Celsius ou Fahrenheit | Quarantaine avec motif et conservation du contenu brut |
| Complétude | Identifiant et horodatages présents | Bloquer la canonicalisation pour cette ligne |
| Unicité | Un seul contenu canonique par identifiant stable | Dédupliquer les copies et remonter les conflits |
| Fraîcheur | Retard de réception au 95e percentile inférieur ou égal à 30 min | Alerter et étiqueter les agrégats provisoires |
| Cohérence | Chaque mesure réfère à un équipement connu | Reporter jusqu'à réconciliation du référentiel |

Pour ajouter un champ facultatif, lis l'ancienne version en donnant une représentation explicite de l'absence. Pour changer la signification d'une unité, introduis une nouvelle version et une conversion testée. Transforme $F$ en $C$ via $(F-32)\times5/9$. Une valeur Fahrenheit de 68 donne 20 Celsius. Les agrégats de mesures manquantes exigent un choix. Une moyenne de valeurs observées et une moyenne qui remplace les absences par zéro estiment deux quantités différentes. Publie les deux comptages, mesures valides et mesures attendues.

## Préparation temporelle d'un entraînement

Pour prédire à l'instant $t$ une panne dans les 24 heures suivantes, construis les caractéristiques sur une fenêtre $[t-24h,t)$ avec uniquement les informations dont la réception précède ou égale $t$. Définis l'étiquette sur $(t,t+24h]$ et attends que l'horizon soit observable. Ce choix exclut une panne qui se produit exactement à $t$. Si une réparation du lundi, connue le mercredi, est utilisée par le modèle le mardi lors d'une simulation historique, le modèle dispose d'une information indisponible dans le scénario qu'il prétend reproduire. Un autre piège consiste à donner à l'entraînement les statistiques normalisées à partir des données de validation ou de production. Estime et versionne ces paramètres à partir du seul entraînement.

Sépare chronologiquement les données. Pour mesurer le transfert à des machines inconnues, ajoute un test qui isole des équipements entiers. Une séparation chronologique et une séparation par équipement mesurent des capacités différentes. Lorsque les fenêtres d'étiquetage s'étendent au-delà de la frontière suivante, purge les lignes dont les étiquettes traversent cette frontière.

## Laboratoire de reprise

Écris un pipeline local qui append les soumissions brutes puis produit la table canonique. Saisis deux copies d'un même événement, un conflit de contenu, une unité mal formée et une arrivée en retard. Rejoue le lot dans un ordre différent puis compare les tables canoniques, compteurs de rejet et provenance. Si ton choix utilise l'ordre de réception, teste explicitement la stabilité pour un même historique plutôt que pour toutes les permutations. Pour un agrégat par jour, compare un recalcul depuis les événements bruts avec la mise à jour incrémentale des jours touchés. Conserve la version de transformation, le manifeste des entrées et les résultats du contrôle.

## Exercices et corrigés

1. Un événement s'est produit à 8 h, a été reçu à 12 h et sert à reconstruire la prédiction de 10 h. À quelle condition pourrait-il apparaître comme information disponible à 10 h ?
2. Trois valeurs Celsius sont 20, 22 et manquante. Calcule la moyenne observée, la moyenne imputée à zéro et le taux de complétude.
3. Une décision du dimanche 23 h doit prédire les 24 heures suivantes. Le lundi 0 h marque la frontière d'évaluation. Pourquoi retirer cette ligne d'entraînement ?

<details>
<summary>Afficher les corrigés</summary>

1. Il faut démontrer une réception antérieure à 10 h par une autre source dont la provenance indique le même événement et une vraie disponibilité pour le système décisionnel. La seule version reçue à 12 h ne remplit pas la condition.
2. Les deux valeurs observées donnent 21. L'imputation donne 14 sur trois. La complétude vaut $2/3$.
3. La construction de l'étiquette consulte le lundi jusqu'à 23 h, après le début de la fenêtre d'évaluation. Cette ligne d'entraînement utilise donc déjà une partie du futur réservé à l'évaluation.

</details>

## Évaluation de transfert

Fournis une table de caractéristiques et sa documentation de provenance, le journal brut, les données de quarantaine et un export montrant la répartition par lot. Les tests doivent couvrir une mise à jour de schéma, un doublon, un conflit, une arrivée tardive et chaque borne de la fenêtre d'apprentissage. Sur un jeu synthétique que tu composes, exige une identité du résultat après reprise du même historique et une absence de caractéristiques postérieures à la décision. Explique comment tu corriges un agrégat déjà publié après arrivée tardive.

[Apache Beam · Programming Guide, windowing and watermarks](https://beam.apache.org/documentation/programming-guide/) · [Google · Rules of Machine Learning](https://developers.google.com/machine-learning/guides/rules-of-ml)

## Vérifier les bornes en code

Dans `examples/systems_signals.py`, `features_at` utilise des heures entières et reçoit les mesures d'un seul équipement déjà dédupliquées. À l'heure 24, une mesure à l'heure zéro est incluse, une saisie à l'heure 23 qui arrive à l'heure 25 est exclue et une mesure à l'heure 24 appartient à la fenêtre suivante. Exécute `python3 examples/systems_signals.py`. La moyenne est absente si aucun événement ne remplit le contrat.

<<< ../../examples/systems_signals.py
