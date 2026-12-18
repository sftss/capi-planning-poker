# ADR-02 : décisions sur les règles de validation

- **Date** : 07/12/2026
- **Statut** : acceptée
- **Auteurs** : binôme B2-11
- **Liens** : US-02, US-03, US-04, CA-02.1 à CA-04.1, table de décision de `rendus/R2.md`, PR #5

## Contexte

Le sujet laisse des cas ouverts (nombre pair, égalité, cartes non numériques). La valeur retenue doit toujours être une carte.

## Options envisagées et décisions

| Cas | Options | Décision | Conséquence |
|---|---|---|---|
| Nombre pair de votes (ligne 6) | carte inférieure, carte supérieure, revote | moyenne des deux valeurs centrales, carte supérieure | on sous-estime moins, au risque de surestimer |
| Égalité entre deux groupes (ligne 7) | carte inférieure, carte supérieure, revote | même calcul : 3, 3, 8, 8 donne 8 | pas de blocage, mais le désaccord n'est pas rediscuté |
| Carte "?" (ligne 8) | l'ignorer, revote | revote | un seul joueur peut bloquer la validation |
| Carte "1/2" | l'exclure du calcul, la compter | vaut 0,5 | seule valeur non entière de l'échelle |
| Carte "café" | traitée par les règles, traitée hors des règles | pause si tous la jouent (`game.py`) | un "café" isolé entraîne un revote |

## Conséquences

- Positives : chaque tour donne un résultat déterminé ; les lignes de la table ont chacune un test.
- **Négatives** : la médiane valide même des votes très dispersés à partir du deuxième tour.
- Ce qui nous ferait revenir sur cette décision : des estimations contestées après validation à la médiane.
