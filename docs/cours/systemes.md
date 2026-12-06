# Systèmes d’exploitation et architecture backend

Tu appuies sur « Réserver ». Le serveur passe l’essentiel de son temps à attendre la base de données. Pendant cette attente, peut-il traiter la réservation suivante ? La réponse dépend de la façon dont processus, entrées-sorties et files de travail sont organisés. Tu suivras une requête de l’interface jusqu’au stockage pour savoir quelle mesure prendre avant d’ajouter des serveurs.

**Prérequis** — lecture de code et interfaces. **Preuves de maîtrise** — expliquer le chemin d'une requête, mesurer un goulot d'étranglement et implémenter un contrat qui protège les invariants du domaine.

## De la requête au matériel

Le noyau (*kernel*) arbitre CPU, mémoire et entrées-sorties. Un processus possède un espace d'adressage virtuel et des ressources comme ses descripteurs de fichier. Les threads d'un processus partagent cet espace et possèdent leurs propres piles et registres. Un appel système traverse la frontière utilisateur–noyau pour demander une opération protégée. Un changement de contexte sauvegarde l'état d'exécution d'une tâche et reprend celui d'une autre. Le blocage sur une socket permet à l'ordonnanceur de donner du temps CPU à un thread exécutable, et un défaut de page peut être résolu par un mappage, une lecture ou un signal selon la cause.

Imagine un service qui réserve un banc par HTTP. Le noyau reçoit les octets TCP dans un tampon, un thread ou une boucle d'événements est réveillé, le serveur décode la requête, le code métier valide l'intervalle, et le stockage décide atomiquement si l'écriture peut être confirmée. Le chemin retour comprend la sérialisation, la remise des octets au noyau et leur transmission. Un appel réseau lent immobilise un thread bloquant. Une boucle asynchrone peut maintenir d'autres requêtes actives pendant une attente, à condition que la bibliothèque utilisée coopère et rende la main. Un long calcul synchrone monopolise cette boucle et augmente l'attente de toutes les requêtes en file. Pour ce calcul, mesure un pool de processus ou délègue à un composant spécialisé, avec une file bornée.

Une lecture peut toucher le cache de pages sans atteindre le disque. Une confirmation d'écriture durable dépend de la couche de stockage et de son contrat de synchronisation. Une réponse réussie après un commit et une réponse envoyée dès la mise en file donnent des promesses différentes. Avec une API qui annonce une réservation confirmée, valide la persistance avant de répondre.

## Évaluer la capacité et les files

Supposons quatre workers qui exécutent chacun une seule opération à la fois. Un traitement occupe un worker pendant 80 ms, dont 60 ms d'attente stockage. La borne idéale est $4/0{,}080=50$ opérations par seconde. Avec 40 arrivées par seconde, la charge offerte représente $40\times0{,}080=3{,}2$ workers sous ces hypothèses. Une pointe momentanée rencontre donc peu de marge. Ajouter des workers peut déplacer la file vers la base si ses connexions ou son temps de service saturent.

Sur un système stable observé assez longtemps, la loi de Little relie la population moyenne $L$, le débit moyen $\lambda$ et le temps moyen dans la frontière choisie $W$ par $L=\lambda W$. À 40 requêtes/s et 100 ms dans le service, on observe quatre requêtes en moyenne. Définis la frontière et traite les abandons de façon cohérente. Une mesure avec une file en croissance continue viole l'hypothèse de stabilité.

## Construire un contrat et placer les responsabilités

Énonce l'invariant central du cas d'étude. Pour un même équipement, deux réservations confirmées ne se chevauchent jamais. La politique de disponibilité et la transformation des créneaux appartiennent au domaine. L'interface HTTP traduit, valide la forme et traite l'identité. Un cas d'usage effectue les vérifications d'autorisation et déclenche une opération atomique sur le stockage. Donne au port de stockage un contrat tel que `reserve_if_available(equipment_id, interval, actor)`. Deux méthodes isolées `is_available` puis `insert` cachent une faille de concurrence si elles s'exécutent sans transaction ou verrou partagé.

| Situation rencontrée | Réponse de l'exemple | Responsabilité |
| --- | --- | --- |
| JSON mal formé | HTTP 400 | Adaptateur HTTP |
| Intervalle vide | HTTP 400 | Domaine et traduction HTTP |
| Opérateur sans autorisation | HTTP 403 | Cas d'usage et contrôle d'accès |
| Créneau déjà pris | HTTP 409 | Transaction et traduction HTTP |
| Réservation persistée | HTTP 201 avec identifiant | Stockage et adaptateur HTTP |
| Demande admise dans une file durable | HTTP 202 avec suivi d'état | Orchestration et adaptateur HTTP |

Un timeout peut arriver après le commit et avant la livraison de la réponse. Attribue une clé de requête au client et reporte-toi au chapitre sur la distribution pour la sémantique des reprises. Entre une transaction de réservation et une notification par courriel, garde le premier résultat durable et publie la seconde hors du chemin critique avec une garantie documentée.

## Laboratoire de mesure

Implémente deux routes de simulation locale. La première attend par temporisation asynchrone avant de retourner. La seconde effectue un calcul déterministe, calibré sur ta machine. Envoie 1, 4 puis 16 requêtes concurrentes à chaque route. Journalise les temps d'attente et d'exécution avec une horloge monotone, la charge CPU et la profondeur de file. Formule l'hypothèse avant l'expérience. L'attente asynchrone doit se chevaucher jusqu'à ce qu'une ressource sature. Le calcul synchrone doit retarder les autres traitements d'un même thread. Répète avec une limite de concurrence et enregistre la manière dont le service répond à la surcharge. Le but est de localiser les files, donc rapporte leur position dans le chemin requête–réponse.

## Exercices et corrigés

1. On visite deux équipements à chaque demande avec deux appels indépendants de 50 ms. Compare le chemin critique séquentiel et concurrent. Nomme une cause d'augmentation de la latence sous charge.
2. Deux services utilisent des espaces d'adressage isolés. Pourquoi une fuite mémoire dans l'un peut-elle ralentir l'autre malgré cette isolation ?
3. Explique le défaut de ce contrat. `POST /reservations` retourne 201 immédiatement, puis le worker perd sa mémoire avant d'écrire en base.

<details>
<summary>Afficher les corrigés</summary>

1. Les attentes sont de 100 ms en série et environ 50 ms en parallèle hors surcoûts. Le changement double les opérations simultanées vers le stockage par requête et peut remplir le pool de connexions.
2. L'isolation des adresses protège l'accès par défaut. Les deux services partagent les ressources physiques. Une pression mémoire peut évincer les caches, causer du swap ou déclencher un arrêt par le système. Des limites par processus ou groupe isolent une partie des effets.
3. Le contrat HTTP affirme qu'une ressource a été créée. Ici, elle disparaît avant d'exister durablement. On peut garantir la persistance avant d'émettre 201 ou persister une tâche et répondre 202 avec un moyen de consulter son état.

</details>

## Évaluation de transfert

Conçois le backend d'un espace comportant plusieurs équipements et fuseaux horaires. Présente une seule architecture et un ADR qui indique à quel seuil observé tu la réviserais. La maîtrise exige une démonstration du contrat HTTP, trois tests de frontière sur les intervalles, une trace de persistance, un test concurrent prouvant le maintien de l'invariant dans le scénario testé et des mesures avec charge croissante. Explique la portée et les limites de chaque preuve.

[Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/) · [RFC 9110 · HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html)

## Démonstration du chevauchement

Exécute `python3 examples/systems_backend.py`. Les deux modes représentent la même attente nominale de 25 ms. Le premier rend la main à la boucle, le second immobilise son thread. L'observation porte sur l'ordre des débuts et fins. Elle évite de dépendre d'un seuil de performance précis. Ce laboratoire simule une bibliothèque bloquante sans ajouter de bruit CPU. Pour explorer une saturation CPU, remplace cette attente synchrone par un calcul et conserve les rangs et la dispersion des observations.

<<< ../../examples/systems_backend.py
