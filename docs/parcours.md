# Parcours et preuves de maîtrise

Le fil conducteur est un service de réservation et de maintenance d’équipements. Tu pars d’un invariant que le système doit préserver, puis tu ajoutes les mécanismes d’exploitation et d’IA à mesure que leur valeur devient mesurable. Le choix de ce domaine permet de mettre à profit tes acquis en développement frontend et en conception d’interactions. Une interface est facultative dans les projets. Les contrats, preuves, tests et mesures constituent les livrables centraux.

## Du premier calcul au projet terminal

[Commence par mesurer une réservation](./cours/bases). Les boutons **Suivant** et le menu latéral suivent ensuite le même chemin. Si tu maîtrises déjà une étape, vérifie-le avec son exercice de sortie et passe à la suivante.

| Étape | Ordre de travail | Pourquoi cet ordre |
|---|---|---|
| Fondements | [Mesurer et comparer](./cours/bases) → [Mathématiques](./cours/mathematiques) → [Probabilités et statistiques](./cours/probabilites) → [Algorithmique](./cours/algorithmes) | Les unités, fonctions et conditions donnent un sens aux formules. Les sommes et les preuves servent ensuite à raisonner sur les algorithmes. |
| Construire un service fiable | [Backend et systèmes](./cours/systemes) → [Méthodes formelles](./cours/formel) → [Concurrence et distribution](./cours/distribution) → [Rejouer l’incident](./premiere-enquete) → [P1 · Réservation](./projets/reservation) | Un processus exécute une requête. Un modèle décrit ses états autorisés. Tu peux alors analyser deux requêtes simultanées et tester leur implémentation. |
| Faire fonctionner le service | [Ingénierie des données](./cours/donnees) → [Observabilité et SRE](./cours/exploitation) → [P2 · Exploitation](./projets/exploitation) | Tu apprends d’abord ce qu’un événement représente, puis tu utilises ces événements pour mesurer le comportement du service. |
| Apprendre à partir des données | [Méthodologie expérimentale](./cours/experimentation) → [Apprentissage automatique](./cours/ml) → [Apprentissage profond](./cours/deep) → [Évaluation scientifique de l’IA](./cours/evaluation) → [P3 · Maintenance](./projets/maintenance) | Avant d’entraîner un modèle, tu poses la comparaison. Avant de le recommander, tu vérifies sur des données réservées ce qu’il apporte. |
| Passer de la prédiction à la décision | [IA symbolique](./cours/symbolique) → [Optimisation et décision](./cours/decision) → [P4 · Décision](./projets/decision) | Tu représentes les actions possibles, puis tu optimises leur choix sous contrainte. Le dernier projet réunit prédiction, planification et transaction. |

## Vérifie la maîtrise

Conserve un dossier par leçon ou projet. Pour chaque épreuve, archive l’énoncé ou sa variante, la commande de reproduction, le résultat et ton explication. Pour les exercices calculés, écris le raisonnement avant d’exécuter le programme. Pour un comportement logiciel, fournis un cas normal, un cas limite et un cas falsifiant une implémentation plausible.

| Niveau | Preuve observable |
|---|---|
| 0 — À acquérir | La preuve manque ou un critère fondamental échoue. |
| 1 — Guidé | Le cas étudié fonctionne avec le corrigé à portée de main. |
| 2 — Autonome | Le cas fonctionne sans corrigé et le raisonnement explique les hypothèses et les limites. |
| 3 — Transfert | Une variante inconnue est résolue, avec une preuve, un test ou une mesure appropriée. |

Pour passer au bloc suivant, vise le niveau 2 sur tous ses critères et le niveau 3 sur l’épreuve de transfert. Les invariants critiques et les contraintes bloquantes des projets doivent tous être satisfaits. Un échec indique précisément le concept ou l’hypothèse à retravailler. Reviens ensuite avec une autre variante, sans échéance imposée.

## Matériel exécutable

Les exemples utilisent Python 3.11+ et des données synthétiques. Depuis la racine des sources, lance `python3 -m unittest discover -s examples` pour les tests de projets. Les leçons indiquent les scripts à exécuter pour reproduire leurs démonstrations. Le site fonctionne sans exécuter le code Python dans le navigateur.

## Quel niveau vise ce parcours ?

La cible est une maîtrise comparable, dans les disciplines étudiées, à celle attendue à la sortie d’un baccalauréat en génie logiciel. La spécialisation en systèmes d’IA s’ajoute à ce socle. La version actuelle offre une leçon de remise à niveau et quatorze introductions appliquées et quatre projets. Leur réussite laisse ouvertes plusieurs compétences du premier cycle. Ton expérience frontend peut fournir des preuves pour certains acquis, sans présumer de tes connaissances en systèmes, en mathématiques ou en pratique professionnelle.

Deux points de comparaison guident cette appréciation. Le référentiel ACM/IEEE SE2014 détaille les acquis par domaine et par niveau cognitif. Le programme de l’Université Laval donne un repère québécois concret, avec notamment des mathématiques pour l’ingénierie, des circuits logiques, une méthodologie de conception et un stage. [SE2014, chapitre 4](https://www.acm.org/binaries/content/assets/education/se2014.pdf) · [Baccalauréat en génie logiciel de l’Université Laval](https://www.fsg.ulaval.ca/etudes/programmes-detudes/baccalaureat-en-genie-logiciel)

| Domaine | Ce que le parcours fait déjà travailler | Écart à combler avant de conclure à la maîtrise |
|---|---|---|
| Mathématiques | Intervalles, induction, gradients, conditionnement et estimation. | Enchaîner des problèmes inédits de mathématiques discrètes, d’algèbre linéaire, de calcul et de statistique. Choisir soi-même la méthode et en justifier les hypothèses. |
| Algorithmique et systèmes | Ordonnancement, transactions, reprise et mesures de service. | Comparer plusieurs familles d’algorithmes et leurs bornes. Relier un programme à la représentation mémoire, aux caches, aux entrées-sorties et au comportement mesuré du système. Les circuits logiques demandent un enseignement dédié si l’on vise aussi la composante matérielle. |
| Ingénierie du logiciel | Contrats, décisions d’architecture, tests et scénarios de panne dans un domaine guidé. | Résoudre des exigences contradictoires, comparer des architectures, modifier un système existant et vérifier la traçabilité des besoins jusqu’aux tests après modification. |
| Qualité, sécurité et pratique professionnelle | Invariants de sûreté et quelques critères bloquants dans les projets. | Construire une analyse de risques défensive, arbitrer coût, confidentialité et fiabilité, puis défendre le choix devant une personne capable de le contester. Une expérience individuelle ne mesure pas la collaboration en équipe. |
| Spécialisation IA | Prédiction, recherche symbolique, optimisation et évaluation sur données synthétiques. | Choisir entre plusieurs approches sur un nouveau domaine, contrôler les biais de sélection et de mesure, reproduire les résultats et établir dans quelles conditions la conclusion change. |

### Exemple de preuve de profondeur — passer d’une image à une démonstration

Le dessin de deux réservations rend visible leur chevauchement. Pour montrer que tu sais raisonner au-delà du dessin, prends deux créneaux non vides quelconques, A = [a,b[ et B = [c,d[. Sans regarder le corrigé, dérive une expression de la durée commune. Explique pourquoi elle reste correcte quand un créneau est entièrement contenu dans l’autre. Trouve ensuite une entrée qui ferait échouer un test naïf vérifiant seulement si le début de B appartient à A.

<details>
<summary>Comparer la démonstration, puis tenter la variante</summary>

Pour appartenir aux deux créneaux, un instant doit être au moins égal au plus tardif des deux débuts et strictement inférieur à la plus précoce des deux fins. La durée vaut donc max(0, min(b,d) − max(a,c)). Si B contient A, les bornes retenues sont a et b, ce qui redonne toute la durée de A. Par exemple, avec A = [10,11[ et B = [9,12[, le début de B tombe hors de A et le test naïf manque une heure commune. Si b = c, la durée commune vaut zéro.

**Épreuve de transfert.** Le service accepte désormais deux réservations simultanées par équipement. Explique pourquoi compter les autres créneaux qui chevauchent la nouvelle demande peut refuser un calendrier réalisable. Construis un tel calendrier, propose une vérification correcte, puis donne sa complexité. Conserve ta démonstration et un test qui échoue avec la stratégie naïve.

</details>

La conclusion sur ton niveau dépendra de travaux autonomes dans plusieurs domaines, avec des variantes inédites et des corrections argumentées. Cette comparaison initiale oriente le développement du cours. Elle ne mesure pas encore tes compétences et ne constitue pas une équivalence universitaire.
