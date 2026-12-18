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
| Faire moins de fautes d'orthographe | Éviter toute distraction | Notre niveau de rigueur |

### Actions pour le sprint suivant (2 maximum)

| # | Action concrète et vérifiable | Comment saura-t-on qu'elle a été faite ? |
|---|---|---|
| 1 | Corriger le calcul de la médiane | Testé avec des valeurs dans une partie avec la règle médiane |
| 2 | Implémenter l'unanimité au premier tour | Testé avec des valeurs dans une partie |

### Réponses aux issues reçues

Aucune issue reçue : la revue croisée a été annulée pour la séance 3 (séance en distanciel).

### Run de CI avec l'étape de documentation

- Lien du run : https://github.com/sftss/capi-planning-poker/actions/runs/47794803398

---

## Partie B : rétrospective de fin de projet (séance 4, 3 questions)

### 1. Estimation et réalité (3 US)

| US | Estimation (points) | Temps réel passé | Commentaire |
|---|---|---|---|
| US-02 (règle stricte) | 3 | Non mesuré | L'implémentation existante est la plus petite des trois règles, mais le temps n'a pas été relevé |
| US-03 (médiane) | 5 | Non mesuré | Plusieurs cas limites ont été prévus ; le temps n'a pas été relevé séquence par séquence |
| US-04 (unanimité au premier tour) | 3 | Non mesuré | La règle a été centralisée dans `evaluate()` ; aucun relevé chronométré n'est disponible |

Conclusion sur l'estimation en difficulté (2 lignes) :

Le planning poker a produit des difficultés relatives mais pas des durées. S'ils existaient des sprints suivants, il faudrait relever le temps par US pour vérifier
si une US estimée 5 demande plus de travail qu'une US estimée 3.

### 2. Une pratique

Parmi la programmation par paires, les tests écrits avant le code, l'intégration continue et la revue croisée : **laquelle vous a été la plus utile, laquelle vous a le plus gênés ?** Pourquoi, avec un exemple précis de votre projet (3 lignes) :

La CI nous a été la plus utile, elle a lancé automatiquement les tests sur chaque push, puis produit
l'artefact de documentation pdoc. Les tests écrits avant le code nous ont aidés à tracer les lignes de la table
de décision aux critères d'acceptation. Revue croisée à distance a été annulée.

### 3. L'IA

- Tâches où elle a fait gagner du temps, et tâches où elle en a fait perdre (d'après `AI_LOG.md`) :
  Gain : génération initiale du squelette, implémentation export/sauvegarde.
  Perte potentielle : certains brouillons demandent une relecture ligne à ligne, et des corrections au niveau des commentaires pour qu'ils soient plus lisible par un humain.
- Nombre de propositions rejetées ou corrigées : **XXXX**
- Ce que nous ferions différemment : demander des changements plus petits, vérifier chaque proposition avec les tests et mettre à jour `AI_LOG.md` immédiatement après chaque tâche.