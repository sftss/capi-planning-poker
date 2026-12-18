# AI_LOG.md : journal d'usage de l'IA

> À placer à la racine du dépôt. À remplir **au fil de l'eau**, pas en fin de projet. Une entrée par tâche (pas par message), en 5 lignes.
> Rappel : l'IA est autorisée pour le **code de production** et la **configuration d'outils**. Qui a fait la demande, les fichiers touchés et les commits se retrouvent dans l'historique Git : ne les recopiez pas.

## Outils utilisés (à remplir une fois)

| Outil | Modèle (si connu) | Mode (autocomplétion, chat, agent) |
|---|---|---|
| Claude (claude.ai, avec accès au dépôt) | Claude Sonnet 5.5 | agent |

Fichier d'instructions pour agent versionné (`CLAUDE.md`, `AGENTS.md`...) : non

## Entrées

### 2026-11-03 : Walking skeleton Python : saisie des joueurs, chargement du backlog, vote caché (US-01, US-06)

- **Demande (résumé fidèle)** : écrire en Python un squelette qui sépare moteur (`backlog.py`, `game.py`) et interface console (`cli.py`) : saisie du nombre de joueurs et des pseudos avec messages d'erreur (CU-01, 1a), chargement backlog JSON avec gestion des erreurs (extension 2a), vote caché puis révélation. Ajout aussi de `pyproject.toml`, `.gitignore` et du README. Contexte fourni : fiche S1, R0.md, énoncé du projet. Aucun test demandé à l'IA.
- **Résultat** : modifié.
- **Ce que nous avons vérifié** : l'IA a lancé le programme avec des entrées simulées (joueur unique, pseudo vide ou en double, fichier absent, backlog vide ou mal formé, abandon). Notre lecture ligne à ligne et notre essai manuel : OK.
- **Ce que nous avons changé ou rejeté, et pourquoi** : reformulation et simplification de certains passages

### 2026-11-11 : Workflow d'intégration continue GitHub Actions (US-02, US-03, US-04)

- **Demande (résumé fidèle)** : écrire `.github/workflows/ci.yml` qui se déclenche sur push et PR vers `main`, installe Python et le projet, lance `pytest` et échoue si un test échoue ; épingler les actions sur un SHA de commit et ajouter le badge de statut au README.
- **Résultat** : accepté
- **Ce que nous avons vérifié** : SHA des actions comparés aux tags sur GitHub, run rouge obtenu avec les tests non implémentés.
- **Ce que nous avons changé ou rejeté, et pourquoi** : commentaires du YAML réécrits

### 2026-11-23 : Export JSON, carte café (sauvegarde / reprise) et documentation dans la CI (US-05, CU-01 ext. 2b et 4a)

- **Demande (résumé fidèle)** : à partir de la fiche S3, implémenter l'export JSON final (chaque fonctionnalité, sa difficulté, la règle choisie), la sauvegarde de l'état quand tous les joueurs jouent café et la reprise depuis un menu ; ajouter à la CI une étape pdoc qui publie la documentation en artefact. Tests et docstrings du moteur de règles non demandés à l'IA.
- **Résultat** : accepté
- **Ce que nous avons vérifié** : l'IA a joué un scénario simulé
- **Ce que nous avons changé ou rejeté, et pourquoi** : N

### 2026-12-18 : finalisation du rapport, contrôle des sauvegardes et compléments du dépôt

- **Demande (résumé fidèle)** : vérifier l'état du dépôt, compléter les sections finales de documentation et empêcher qu'une sauvegarde avec une règle JSON non texte provoque une exception autre que `SaveError`.
- **Résultat** : accepté avec vérification des tests.
- **Ce que nous avons vérifié** : les tests pytest locaux ont été lancés avant puis après la correction.
- **Ce que nous avons changé ou rejeté, et pourquoi** : un fichier de sauvegarde avec une règle sous forme de liste est maintenant refusé proprement ; les durées réelles non relevées ne sont pas écrites dans la rétrospective.

## Bilan (à compléter en séance 4, 3 lignes)

- Nombre d'entrées et de propositions rejetées ou corrigées : 4 entrées ; 2 propositions corrigées (squelette reformulé et simplifié, commentaires du YAML de CI réécrits), aucune rejetée.
- Tâches où l'IA a fait gagner du temps : le squelette initial (US-01, US-06), l'export JSON et la sauvegarde / reprise (US-05), la configuration de la CI.
- Tâches où l'IA a fait perdre du temps : la relecture ligne à ligne de ses propositions et la réécriture de commentaires trop longs / peu lisibles.