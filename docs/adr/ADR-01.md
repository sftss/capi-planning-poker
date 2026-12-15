# ADR-01 : choix du langage et de l'organisation du code

- **Date** : 07/12/2026
- **Statut** : proposée
- **Auteurs** : binôme B2-11
- **Liens** : US-01, US-06, PR #3 et #4

## Contexte

L'application doit être livrée en quatre séances, se lancer après un `git clone` et avoir des règles de validation testables sans interface.

## Options

1. **Python en console, paquet séparé en logique / interface** : peu de code et aucune dépendance à l'exécution ; interface limitée au texte.
2. **Application web en JavaScript (Node.js)** : interface plus lisible ; serveur et pages à écrire en plus des règles.
3. **Un seul script Python** : démarrage rapide ; règles mêlées aux saisies, difficiles à tester.

## Décision

Option 1 : `backlog`, `game`, `rules` et `persistence` portent la logique ; `cli` gère les saisies et l'affichage, sans règle de jeu.

## Conséquences

- Positives : règles testées sans clavier ; une nouvelle règle est une sous-classe de `Rule`, inscrite dans `RULES`.
- **Négatives** : pas d'interface graphique ; les joueurs votent à tour de rôle sur le même poste ; le choix de la règle dans `cli.py` est à modifier aussi à chaque nouvelle règle.
- Ce qui nous ferait revenir sur cette décision => un besoin de vote à distance, chaque joueur sur son poste.
