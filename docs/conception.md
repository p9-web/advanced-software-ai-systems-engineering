# Diagnostic et référentiels

## Lecture du diagnostic

L’entretien de 28 questions sert d’indice de départ. Les informations disponibles sont le résumé du mandat et quelques réponses consignées, avec une couverture inégale des sujets. La maîtrise réelle peut varier selon la familiarité avec les termes, le contexte professionnel et la capacité à mobiliser une notion face à un cas inédit. Une réponse « aucune idée » signale un besoin de vérification. Elle ne mesure ni l’étendue de la lacune ni l’aptitude à progresser. Le temps écoulé depuis la formation en génie électrique justifie une reprise graduelle du formalisme.

La proposition d’un état de réservation intermédiaire montre une intuition de modélisation. Elle laisse ouvertes l’atomicité de l’acquisition et l’expiration d’une retenue. L’évocation de DNS, de certificats et de sommes de contrôle montre l’existence de repères utiles. Des tâches sur l’isolation des transactions et l’intégrité des données permettront de voir où ces repères se transfèrent.

La distinction entre apprentissage supervisé et non supervisé dépend de la présence de cibles dans le signal d’apprentissage, indépendamment du réglage humain des paramètres. La rétropropagation applique la règle de la chaîne pour calculer les gradients par rapport aux paramètres. Ces précisions sont enseignées et vérifiées dans les leçons [ML](./cours/ml) et [deep learning](./cours/deep).

## Référentiels examinés

| Référentiel | Décision pédagogique | Limite ou complément |
|---|---|---|
| [IEEE Computer Society, SWEBOK v4.0a](https://ieeecs-media.computer.org/media/education/swebok/swebok-v4.pdf) | Traiter les exigences, l’architecture, la conception, les tests et les opérations au sein de livrables du même système. Relier les attributs de qualité à des preuves. | SWEBOK décrit les connaissances du métier. Les séquences et épreuves sont conçues pour ce parcours. |
| [ACM, IEEE-CS et AAAI, CS2023](https://csed.acm.org/) | Croiser Algorithmic Foundations, Mathematical and Statistical Foundations, Operating Systems, Data Management, Parallel and Distributed Computing et Artificial Intelligence. | La couverture est ciblée sur les dépendances de la spécialisation. Les connaissances frontend et réseaux sont mobilisées dans les projets. |
| [Stanford, CS221](https://stanford-cs221.github.io/) | Donner une place propre à la recherche, aux contraintes et aux décisions séquentielles. | Le cours intègre ces méthodes à l’architecture et à l’évaluation de services. |
| [MIT, Introduction to Machine Learning](https://openlearning.mit.edu/node/5591) et [MIT, Introduction to Deep Learning](https://introtodeeplearning.com/) | Enchaîner représentation, modèles simples, optimisation et réseaux. Refaire au moins un calcul et une implémentation avant de dépendre d’une bibliothèque. | Les expériences utilisent des jeux synthétiques courts et des références supplémentaires sont données par leçon. |

## Traçabilité

| Signal ou lacune du diagnostic | Points du cours | Preuve intégratrice |
|---|---|---|
| Mathématiques, probabilités et statistiques | [Reprise mathématique](./cours/mathematiques) et [incertitude](./cours/probabilites) | Dériver une mise à jour, quantifier une fréquence rare et distinguer incertitude d’estimation et risque opérationnel. |
| Algorithmique, structures de données | [Algorithmique](./cours/algorithmes) | P1, tester l’algorithme contre un oracle et justifier le pire cas. |
| Backend, architecture et OS | [Backend et systèmes](./cours/systemes) | P1 et P2, définir les frontières, le contrat et le modèle d’exécution. |
| Concurrence, transactions et distribution | [Distribution](./cours/distribution) | P1 et P2, préserver l’unicité et l’idempotence sous concurrence et rejeu. |
| Ingénierie et qualité des données | [Données](./cours/donnees) | P3, produire les caractéristiques accessibles à la date de décision et écarter les fuites temporelles. |
| Observabilité, DevOps et SRE | [Exploitation](./cours/exploitation) | P2, simuler une panne et confronter la récupération à un objectif chiffré. |
| Méthodes formelles | [Méthodes formelles](./cours/formel) | P1, écrire l’invariant et présenter un contre-exemple d’un modèle incorrect. |
| Méthodologie expérimentale et évaluation IA | [Expérimentation](./cours/experimentation) et [évaluation](./cours/evaluation) | P3 et P4, préenregistrer une comparaison et vérifier que la décision suit le seuil annoncé. |
| ML et deep learning | [ML](./cours/ml) et [deep learning](./cours/deep) | P3 et laboratoire neuronal, justifier le choix de modèle et vérifier le gradient. |
| IA symbolique, optimisation et systèmes décisionnels | [IA symbolique](./cours/symbolique) et [optimisation](./cours/decision) | P4, comparer faisabilité et valeur de l’objectif sur des variantes dont l’optimum est vérifiable. |

Les acquis apparents en exigences, modularité, tests, intégration continue, sécurité, réseaux, intégration de modèles et ROI sont réinvestis. L’architecture, les exigences et l’exploitation introduisent des preuves techniques supplémentaires pour ces sujets. Les résultats des premières épreuves permettront de modifier l’ordre ou de sauter des activités déjà maîtrisées.
