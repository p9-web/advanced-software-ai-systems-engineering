# Méthodes formelles et vérification

Tu peux lancer cent fois un test de réservation et obtenir cent succès, alors qu’un ordre précis des opérations suffit à créer deux propriétaires du même banc. Comment chercher cet ordre sans attendre qu’il survienne par chance ? Les méthodes formelles décrivent les états possibles et les transitions autorisées. Tu construiras un modèle assez petit pour explorer ses chemins et comprendre exactement ce que ta vérification couvre.

**Prérequis** — Quantificateurs et induction. Voir [Mathématiques](./mathematiques). Le cas d’étude prépare l’analyse des interleavings en [Concurrence et systèmes distribués](./distribution).

**Compétences** — Définir états et transitions, distinguer sécurité et progrès, produire un contre-exemple minimal, démontrer un invariant et relier une spécification au système réel.

## Spécifier une réservation exclusive

Deux clients, A et B, cherchent à confirmer le même créneau. L’état contient deux ensembles, V des clients ayant lu « libre », et C des clients confirmés. L’état initial (V=∅, C=∅) décrit l’absence de lecture et de confirmation. Une action `read(u)` est possible si C est vide et u n’est pas déjà dans V. Elle produit V′=V∪{u} et C′=C. Une action `confirm(u)` basée sur la lecture mise en cache est possible si u appartient à V et pas à C. Elle produit C′=C∪{u} et V′=V. Les primes indiquent le prochain état.

La propriété de sécurité (*safety*) est |C|≤1 dans tous les états accessibles. On peut montrer une violation par un préfixe fini. Au départ, les deux clients lisent libre, puis chacun confirme. Après ces quatre actions C={A,B}. Quatre actions constituent une trace minimale dans ce modèle parce que deux confirmations distinctes nécessitent chacune une lecture préalable. Tester deux confirmations strictement séquentielles, en alternant lecture et confirmation, laisse échapper cette trace.

La propriété de vivacité (*liveness*) concerne la progression à terme. Une exigence possible est que toute demande valide reçoive éventuellement une décision. Le modèle ci-dessus ne représente ni refus ni abandon. Si A gagne, le modèle ne peut répondre à B quand B n’a pas encore lu. Ajoute une file ou un ensemble P de demandes en attente, plus des actions d’acceptation et de refus avec un état terminal. Une exécution inerte qui conserve l’état indéfiniment après une demande réfute la vivacité si le système autorise cette exécution. La justice faible (*weak fairness*) exige qu’une action continuellement possible à partir d’un certain point se produise éventuellement. Elle ne force pas l’action si elle redevient impossible à plusieurs reprises. La justice forte traite une action possible infiniment souvent. Toute hypothèse de justice doit correspondre à un mécanisme plausible de planification.

## Réparer et démontrer

Change la confirmation pour qu’elle exige C=∅ au moment de sa transition et combine ce contrôle avec l’ajout. Par induction sur les longueurs de traces, |C|≤1. Initialement C est vide. Une lecture conserve C. Une confirmation part d’un C vide et en fait un singleton. Une transition sans changement conserve la propriété. La conséquence dépend de l’atomicité de la confirmation. Une opération qui lit C sur une réplique puis écrit ailleurs ne fournit pas cette garantie. Dans le cas d’un créneau matérialisé comme clé unique, une insertion qui échoue sur collision peut implémenter l’action atomique, avec le commit comme instant de confirmation. Un schéma avec intervalles arbitraires demande une contrainte ou un protocole de transaction qui couvre les chevauchements.

L’invariant inductif peut être plus fort que la propriété ciblée. Suppose qu’on veut prouver « tout reçu envoyé correspond à une confirmation ». Introduis `receipts` et `committed`. L’invariant `receipts ⊆ committed` est préservé si `sendReceipt` dépend d’une confirmation déjà commitée et si les identifiants ne sont pas réutilisés. Une annulation qui retire un identifiant de l’ensemble des réservations actives brise la preuve si cet ensemble est employé à la place de l’historique `committed`. Il faut distinguer actif et historiquement confirmé, ou définir un autre contrat pour les reçus.

## Vérifier un modèle borné

Un explorateur en largeur (*breadth-first search*) part de l’état initial, visite tous les successeurs possibles et mémorise les états visités. Le premier état violant l’invariant atteint a une trace de longueur minimale, puisque l’ordre de visite est celui de la longueur des chemins. Pour un graphe de N états accessibles et M transitions, le coût du graphe avec une file et des états hachables est O(N+M), en supposant un coût constant d’accès. Stocker des parents permet de reconstruire une trace sans conserver une copie entière à chaque transition. Même deux ensembles sur n clients donnent jusqu’à 4ⁿ états avant réduction par les contraintes. Les résultats sont limités au domaine exploré et à la fidélité du modèle.

`examples/math_models.py` compare par exploration la confirmation à partir d’une lecture périmable et la confirmation gardée. Depuis la racine du dépôt, exécute `python3 examples/math_models.py`. Change le nombre de clients et remarque que le plus court contre-exemple ne grandit pas dans le modèle défectueux dès qu’il y a au moins deux clients. Le script représente la sécurité. La vivacité demande une analyse des cycles ou un outil prenant en charge la logique temporelle.

## De la transition au contrat

Dans une notation inspirée de TLA+, `Init` fixe l’état initial, `Next` est la disjonction des transitions, et `Init ∧ □[Next]vars` exprime que chaque pas suit `Next` ou laisse les variables inchangées. `□Safe` exprime que la sécurité tient à tout instant. `□(Pending(u) ⇒ ◇Decided(u))` exige qu’une demande en attente à un instant reçoive une décision à un instant ultérieur ou courant. Donne à chaque demande un identifiant unique si un même client peut ouvrir plusieurs demandes.

Pour relier l’implémentation concrète à l’abstraction, définis la projection des lignes métier vers C, la transition de validation vers `confirm` et l’instant où cette transition prend effet. Certaines actions internes deviennent des pas inchangés dans l’abstraction. Cette correspondance (*refinement mapping*) permet de raisonner sur ce que le modèle couvre. Un test basé sur des propriétés peut générer des séquences et vérifier le contrat de l’implémentation. Un test d’intégration concurrent avec une barrière avant validation peut forcer l’interleaving critique. Chaque niveau fournit un type d’évidence différent.

## Exercices avec corrigés

1. Une confirmation écrit en base, puis publie un événement, et peut tomber en panne entre ces deux étapes. Classe les propriétés « aucun événement de confirmation sans ligne commitée » et « toute ligne commitée donne lieu à un événement ».
2. Pour une réservation à deux places, donne une trace minimale de dépassement avec trois clients et lecture préalable du nombre de places libres. Écris une garde atomique et démontre l’invariant.
3. Une action de traitement est possible uniquement quand la file réseau est vide. La file alterne vide et non vide sans que l’action n’ait lieu. La justice faible suffit-elle à exclure cette trace ?
4. Modifie la confirmation pour qu’une expiration supprime une réservation active. Explique comment empêcher un ancien message d’annulation de supprimer une nouvelle réservation réutilisant le même créneau.

<details>
<summary>Corrigé raisonné</summary>

1. Un événement sans commit fournit une preuve finie de violation de sécurité. La livraison à terme est une propriété de vivacité. Un enregistrement d’événement à publier inséré dans la transaction métier, puis envoyé par un processus qui reprend après panne, fournit une base pour traiter ce second contrat. La rediffusion reste possible, d’où le rôle de l’idempotence du consommateur.
2. Les trois lisent l’état quand le compteur vaut zéro, puis les trois confirment à partir de ces lectures. La trace compte six pas avec les règles données. La garde est `count < 2` au même pas que `count' = count+1`. L’invariant `0 ≤ count ≤ 2` est initialement vrai, la lecture conserve count et la confirmation part d’un entier 0 ou 1, produisant 1 ou 2.
3. Elle ne suffit pas. L’action est possible infiniment souvent, jamais continuellement à partir d’un point donné. La justice forte appliquée à cette action exclurait la trace.
4. Lier l’annulation à un identifiant unique de réservation ou à un couple (créneau, génération), puis vérifier l’identité au moment de l’écriture. Une annulation de l’ancienne génération laisse l’occupation courante intacte. L’unicité du couple et la vérification atomique font partie du contrat.

</details>

## Épreuve de maîtrise

Spécifie deux créneaux et trois clients, avec création, expiration et nouvelle réservation. Définis un invariant d’exclusion et un invariant qui empêche une expiration périmée de toucher une nouvelle réservation. Donne une trace qui viole chaque invariant dans un modèle défectueux. Corrige chaque transition fautive, exécute une exploration finie puis prouve les deux invariants par induction sur les transitions. Décris une propriété de progrès avec l’hypothèse d’ordonnancement nécessaire. Le passage exige deux contre-exemples rejouables, une exploration déterministe avec la borne annoncée, chaque transition couverte par les preuves et une hypothèse de progrès explicite.

## Références

- Leslie Lamport, *Specifying Systems*, chapitres sur les spécifications, la vivacité et TLC. [Livre](https://lamport.azurewebsites.net/tla/book.html?back-link=learning.html)
- Leslie Lamport, présentation des outils TLA+ et des propriétés contrôlées par TLC. [Documentation](https://lamport.org/tla/tools.html?unhideBut=hide-tlc&unhideDiv=tlc)
