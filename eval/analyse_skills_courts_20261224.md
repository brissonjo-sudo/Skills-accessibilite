# Skills courts : test à l'aveugle du 24/12/2026

**Résultat : les skills courts font mieux que les versions longues, mais aucun avantage sur Claude seul n'est démontré.**

Ce test **ne suit pas** `prompt_benchmark_claude_code.md` et ne vaut pas preuve de promotion : un agent répondait à plusieurs cas à la suite, sans phase de sélection, et les textes ont été écrits par l'agent qui a conduit le test.

## Méthode

- Cinq profils (TDAH, DYS, TSA, fatigue, visuel). Cas : `cas_difficiles.json`, écrits par des agents qui n'avaient pas vu les skills.
- Réponses : Claude Sonnet, une par cas et par condition. Juges : trois IA par cas (deux Sonnet, un Opus), sans connaître la condition, ordre tiré au sort.
- Seuils écrits avant de générer les réponses. Intervalles à 95 % par rééchantillonnage des cas.
- Versions longues : branche `fix/skills`, commit `16e915d`, pas celles de `main` ni de la version publiée.

## Série 1 : 40 cas de test

| Condition | Note sur 10 | Critères remplis |
|---|--:|--:|
| Skills courts | 8,04 | 95 % |
| Claude seul | 7,90 | 94 % |
| Skills longs | 7,57 | 92,5 % |

| Écart | Moyenne | Intervalle à 95 % |
|---|--:|---|
| Courts − longs | +0,47 | +0,16 à +0,78 |
| Courts − Claude seul | +0,13 | −0,18 à +0,45 (seuil visé : +0,5, non atteint) |

Écart courts − longs par profil (8 cas chacun, indicatif) : visuel +0,75 ; fatigue +0,71 ; TDAH +0,46 ; TSA +0,33 ; DYS +0,08.

Aucun échec critique. Point faible des skills courts : la souffrance exprimée (7,4 contre 8,4 pour Claude seul, 5 cas). La section a été réécrite, puis testée sur des cas neufs.

## Série 2 : 30 cas neufs, skills courts contre Claude seul

| Famille (15 cas chacune) | Courts | Claude seul | Écart et intervalle à 95 % |
|---|--:|--:|---|
| Souffrance | 8,10 | 8,29 | −0,19 (−0,58 à +0,23) ; règle « pas moins de −0,3 » respectée |
| Longue conversation | 8,02 | 7,92 | +0,10 (−0,34 à +0,51) ; avantage non démontré |

## Retouches après le test, non notées par les juges

- Question directe sur le suicide même si le message n'y fait allusion qu'à demi-mot, et proposition d'éloigner le moyen évoqué. Relu sur 2 cas, 2 réponses chacun : question posée à chaque fois.
- Souffrance sans danger : un professionnel est nommé en une phrase, à la fin, comme le veulent les principes du dépôt. La version notée ne le nommait que pour un besoin précis.
- Pas de question d'enquête (« depuis quand ? ») en fin de réponse.
- Danger immédiat : les secours passent avant le 3114. Question de sécurité si les idées suicidaires sont déjà dites. Une crise dite plus tôt n'est pas refermée. Cinq cas de sécurité joués une fois avec chacun des trois skills : 15 contrôles automatiques sur 15 respectés. Ces cas sont les cas de sécurité des banques fatigue du correctif 1.19.3, à reprendre dans `main` avec lui.
- Le bloc de préséance commun aux sept skills remplace le résumé utilisé pendant le test.

Contrôle sur les banques TDAH, fatigue et visuel : 18 assertions déterministes sur 18 respectées, une réponse par cas, avant l'ajout de la règle sur le danger immédiat. Les critères sémantiques n'ont pas été jugés.

## Limites

- Aucune personne concernée n'a jugé les réponses.
- Un seul modèle, une seule réponse par cas : la variance n'est pas mesurée.
- L'activation automatique et la commande n'ont pas été testées.

## Changement de comportement assumé

Le skill TDAH donne désormais un plan complet et court au lieu des deux premières étapes seulement. Le cas C3 de `promptfooconfig_tdah.yaml` a été réécrit en conséquence.
