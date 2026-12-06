# Mesurer, comparer, écrire une règle

Un banc est réservé de 9 h 45 à 10 h 15. Combien de temps reste-t-il occupé ? Cette question simple va nous servir à reconstruire quatre outils qui reviendront dans le cours : l’unité, la variable, la fonction et la condition logique. Prends une feuille ou ouvre la console de ton navigateur.

## Une grandeur et son unité

Partage une heure en quatre quarts. 9 h 45 se trouve au troisième quart après 9 h. En heures décimales cela donne 9 + 45/60 = 9,75. Écrire 9,45 désignerait 9 h 27, puisque 0,45 heure vaut 27 minutes. Pour éviter cette ambiguïté, mesure les deux instants en minutes depuis minuit.

| Instant | Calcul | Minutes depuis minuit |
|---|---|---|
| Arrivée | 9 × 60 + 45 | 585 |
| Départ | 10 × 60 + 15 | 615 |

La durée vaut 615 − 585 = 30 minutes. **Essaie** : que devient le calcul si l’on compte à partir de 9 h ? Les deux instants deviennent 45 et 75 minutes. Leur différence reste 30. Cette invariance explique pourquoi on peut choisir une origine pratique, à condition de garder la même pour les deux mesures.

## Du calcul particulier à la fonction

Appelle le début *s* et la fin *e*. Une variable donne un nom à une valeur. La fonction *durée(s,e) = e − s* donne maintenant la réponse pour toute paire d’instants exprimés dans la même unité. Son domaine ici est l’ensemble des paires pour lesquelles *s < e*. Un ensemble regroupe les valeurs admises. Le signe < exprime un ordre strict et refuse l’égalité.

Suppose qu’un technicien utilise le banc 15, 30 et 45 minutes. La somme vaut 90 minutes, la moyenne 90/3 = 30 minutes. La notation Σ demande simplement de répéter l’addition sur les éléments indiqués. Une proportion compare deux effectifs : si 2 réservations sur 8 sont annulées, la fraction est 2/8 = 1/4, soit 25 %. Le dénominateur indique le groupe observé.

## D’une phrase à un test

Le banc est occupé dès le début et libéré à l’instant de fin. Dessine un point plein à 585 et un point vide à 615, puis relie-les. La notation [585, 615[ représente tous les instants entre ces bornes, avec la première incluse et la seconde exclue. Pour savoir si *t* en fait partie, deux conditions doivent être vraies ensemble : *585 ≤ t* **et** *t < 615*. En JavaScript, cela s’écrit `585 <= t && t < 615`.

## Vérifie avant de poursuivre

Réserve le banc de 13 h 20 à 14 h 05. Écris la paire de bornes en minutes, la durée et les réponses du test à 13 h 20 et à 14 h 05. Explique à un collègue ce qui se passerait si la dernière comparaison acceptait l’égalité.

<details>
<summary>Vérifier le raisonnement</summary>

Les bornes sont 800 et 845. La durée est de 45 minutes. Au début le test renvoie vrai, à la fin il renvoie faux. Si la fin était incluse, deux créneaux consécutifs revendiqueraient le même instant frontière. Dans le chapitre suivant tu passeras d’un instant comparé à un créneau à deux créneaux comparés entre eux.

</details>
