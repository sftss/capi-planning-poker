# capi-planning-poker

[![CI](https://github.com/sftss/capi-planning-poker/actions/workflows/ci.yml/badge.svg)](https://github.com/sftss/capi-planning-poker/actions/workflows/ci.yml)

CAPI : application de planning poker en console (projet de Conception agile, binôme B2-11).

État actuel (sprint 2) : saisie des joueurs, chargement d'un backlog JSON, vote caché puis révélation des cartes, validation selon la règle choisie (stricte ou médiane, premier tour toujours à l'unanimité), export JSON des estimations, pause café avec sauvegarde et reprise.

## Prérequis

- Python 3.10 ou plus récent
- Git

## Installation et lancement

Depuis la racine du dépôt, après un `git clone` :

```bash
python -m venv .venv
.venv\Scripts\activate      # Linux/macOS : source .venv/bin/activate
pip install -e ".[dev]"
python -m capi exemples/backlog.json
```

Sans argument (`python -m capi`), un menu propose une nouvelle partie (`n`), la reprise d'une partie sauvegardée (`r`) ou de quitter (`q`). Si un fichier (backlog ou sauvegarde) est absent, mal formé ou vide, un message d'erreur s'affiche et le chemin est redemandé (`q` pour abandonner).

Pendant le vote, la carte tapée par chaque joueur n'est pas affichée. Toutes les cartes sont révélées ensemble une fois que tous les joueurs ont voté.

- **Fin du backlog** : les estimations sont exportées dans `estimations.json` (chaque fonctionnalité avec sa difficulté, et la règle choisie) ;
- **Carte café** : si tous les joueurs jouent `café`, la partie est sauvegardée dans `sauvegarde.json` puis l'application s'arrête. Pour reprendre : `python -m capi`, puis `r` ;
- Les deux chemins se changent avec `--export FICHIER` et `--sauvegarde FICHIER`.

## Tests

```bash
pytest
```

La CI (GitHub Actions) lance les tests à chaque push et PR vers `main`, puis génère la documentation du code avec pdoc.

## Documentation générée

La documentation n'est pas commitée, elle est produite par la CI à chaque run.

- **Sur GitHub** : onglet [Actions](https://github.com/sftss/capi-planning-poker/actions/workflows/ci.yml), ouvrir le dernier run vert, puis télécharger l'artefact `documentation` (archive zip, ouvrir `index.html`) ;
- **En local** : `pip install pdoc && pdoc capi -o site`, puis ouvrir `site/index.html`.

## Règles de validation

La règle est choisie au lancement d'une nouvelle partie, à la question `Règle de validation (strict / mediane)` ; elle est enregistrée dans l'export et dans la sauvegarde.

- **Premier tour, toutes règles** : la valeur n'est validée qu'à l'unanimité ; sinon, revote ;
- **`strict`** : l'unanimité est exigée à chaque tour ;
- **`mediane`** : à partir du deuxième tour, la médiane des cartes est retenue. Avec un nombre pair de votes, la moyenne des deux valeurs centrales est arrondie à la carte supérieure (3, 5 donne 5 ; 3, 3, 8, 8 donne 8). « 1/2 » vaut 0,5 ;
- **Carte `?`** : un seul « ? » force un revote, quelle que soit la règle ;
- **Carte `café`** : si tous les joueurs la jouent, la partie est sauvegardée ; un « café » isolé entraîne un revote.

Les décisions et les options écartées sont détaillées dans `docs/adr/ADR-02.md` ; la table de décision est dans `rendus/R2.md`.

## Format du backlog JSON

Structure imposée par le sujet :

```json
{
  "projet": "Bibliothèque en ligne",
  "fonctionnalites": [
    { "id": "F1", "titre": "Rechercher un livre par titre" },
    { "id": "F2", "titre": "Emprunter un livre disponible" }
  ]
}
```

- `projet` : texte non vide ;
- `fonctionnalites` : liste non vide ; chaque élément a un `id` unique et un `titre`, tous deux non vides ;
- Exemple complet dans `exemples/backlog.json` ;
- Export final : `exemples/estimations.json` ; sauvegarde café : `exemples/sauvegarde.json` (produits en jouant une partie).

## Organisation du code

- `src/capi/backlog.py`, `src/capi/game.py` et `src/capi/rules.py` : logique (backlog, joueurs, votes, règles), sans entrée/sortie ;
- `src/capi/persistence.py` : export des estimations, sauvegarde et reprise d'une partie (conversion JSON) ;
- `src/capi/cli.py` : interface console, sans règle de jeu ;
- `tests/` : tests pytest.

## Choix et limites

- Python a été choisi pour obtenir rapidement une application console testable, sans dépendance d'exécution supplémentaire.
- La logique des règles est séparée de l'interface ; le revers est qu'un changement de règle reste visible dans la configuration de `cli.py`.
- Les joueurs votent sur un même poste et les saisies sont cachées dans le terminal avec `getpass`, pas avec un mécanisme réseau ou une interface graphique.
- Les fichiers JSON doivent suivre les formats décrits ci-dessus ; une sauvegarde avec une version ou une règle inconnue est refusée.
- Au premier tour, toutes les règles exigent l'unanimité ; à partir du deuxième tour, la règle choisie s'applique.
- La carte café suspend seulement une partie où tous les joueurs l'ont choisie ; elle n'est pas une difficulté estimée.
- Le numéro du tour n'est pas sauvegardé : une pause café au deuxième tour ou au-delà reprend au premier tour, où l'unanimité est de nouveau exigée.
