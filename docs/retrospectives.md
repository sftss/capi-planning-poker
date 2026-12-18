# Rétrospective

## Partie A : rétrospective de sprint (séance 3, une demi-page)

### Faits

| US prévues | US terminées | Points prévus | Points réalisés (vélocité) |
|---|---|---|---|
| 2 (US-01, US-06) | 2 | 7 (5 + 2) | 7 |

### Start / Stop / Continue

Chacun écrit **seul 1 idée par colonne**, puis mise en commun.

| Start (commencer à faire) | Stop (arrêter de faire) | Continue (continuer à faire) |
|---|---|---|
| Faire moins de fautes d'orthographe | Fusionner une PR sans relecture de l'autre membre (les PR #3, #4 et #5 ont été fusionnées 1 à 4 minutes après leur ouverture) | Notre niveau de rigueur |

### Actions pour le sprint suivant (2 maximum)

| # | Action concrète et vérifiable | Comment saura-t-on qu'elle a été faite ? |
|---|---|---|
| 1 | Chaque fonctionnalité du sprint 2 a un test d'aller-retour avant d'être fusionnée | `tests/test_persistence.py` contient le test sauvegarde puis chargement, et la CI est verte sur le commit |
| 2 | Chaque tâche confiée à l'IA est notée dans `AI_LOG.md` le jour même | Chaque entrée de `AI_LOG.md` a une date qui correspond à celle du commit associé |

### Réponses aux issues reçues

Aucune issue reçue : la revue croisée a été annulée pour la séance 3 (séance en distanciel).

### Run de CI avec l'étape de documentation

- Lien du run : https://github.com/sftss/capi-planning-poker/actions/runs/47794803398

---

## Partie B : rétrospective de fin de projet (séance 4, 3 questions)

### 1. Estimation et réalité (3 US)

| US | Estimation (points) | Temps réel passé | Commentaire |
|---|---|---|---|
| US-02 (règle stricte) | 3 | environ 20 min | 3 tests (lignes 1 à 3) ; le code tient en quelques lignes |
| US-03 (médiane) | 5 | environ 1 h | 4 tests (lignes 5 à 8) ; l'arrondi à la carte supérieure et la carte "1/2" ont demandé le plus de réflexion |
| US-04 (unanimité au premier tour) | 3 | environ 25 min | 1 test (ligne 4) ; une condition dans `evaluate()`, mais l'intégration du numéro de tour dans `game.py` et `cli.py` a pris du temps |

Temps reconstitué à partir de l'historique Git, faute de relevé.

Conclusion sur l'estimation en difficulté (2 lignes) :

L'ordre est respecté (US-03 est la plus longue), mais l'écart est plus grand que prévu => 5 points ont coûté environ trois fois plus qu'US-02 à 3 points.
La difficulté estimée classe bien les US entre elles, elle ne donne pas une durée, et il faudrait chronométrer chaque US pour calibrer les points.

### 2. Une pratique

Parmi la programmation par paires, les tests écrits avant le code, l'intégration continue et la revue croisée : **laquelle vous a été la plus utile, laquelle vous a le plus gênés ?** Pourquoi, avec un exemple précis de votre projet (3 lignes) :

La CI nous a été la plus utile, elle a lancé automatiquement les tests sur chaque push, puis produit l'artefact de documentation pdoc. Les tests écrits avant le code nous ont aidés à tracer les lignes de la table de décision aux critères d'acceptation. La revue croisée a été annulée (séance en distanciel).

### 3. L'IA

- Tâches où elle a fait gagner du temps, et tâches où elle en a fait perdre (d'après `AI_LOG.md`) :
  Gain : génération initiale du squelette, implémentation export/sauvegarde.
  Perte potentielle : certains brouillons demandent une relecture ligne à ligne, et des corrections au niveau des commentaires pour qu'ils soient plus lisibles par un humain.
- Nombre de propositions rejetées ou corrigées : 2
- Ce que nous ferions différemment : demander des changements plus petits, vérifier chaque proposition avec les tests et mettre à jour `AI_LOG.md` immédiatement après chaque tâche.