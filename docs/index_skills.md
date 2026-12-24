# Index canonique des skills

Page de référence unique : pour chaque skill, sa version courante, son fichier source, son déclencheur, les risques qu'il couvre, ses compatibilités et son statut d'évaluation.

> Source de vérité du **comportement** : le fichier `SKILL.md` de chaque skill.
> Source de vérité de l'**historique d'itération** : `docs/bilan_ecosysteme_skills_accessibilite.md`.
> En cas de divergence, le `SKILL.md` prime sur cet index.

Dernière mise à jour : 2026-12-24. Dernière release : 1.20.0. Les versions ci-dessous sont celles de la branche `main` ; elles ne sont pas toutes publiées (voir le tableau du `README.md`).

---

## Tableau de synthèse

| Skill | Version | Fichier source | Statut | Banc d'éval |
|---|---|---|---|---|
| psychologie-rigoureuse | V6.2 | `skills/psychologie-rigoureuse/SKILL.md` | candidat — vague de validation requise | `eval/promptfooconfig_psychologie.yaml` (8 cas) |
| accessibilite-tdah | V3.0 | `skills/accessibilite-tdah/SKILL.md` | candidat — vague de validation requise | `eval/promptfooconfig_tdah.yaml` (10 cas) |
| accessibilite-dys | V3.1 | `skills/accessibilite-dys/SKILL.md` | production | `eval/promptfooconfig_dys.yaml` (8 cas) |
| accessibilite-tsa | V4.1 | `skills/accessibilite-tsa/SKILL.md` | production | `eval/promptfooconfig_tsa.yaml` (11 cas) |
| accessibilite-haute-densite-cognitive | V3.2 | `skills/accessibilite-haute-densite-cognitive/SKILL.md` | candidat — vague de validation requise | `eval/promptfooconfig.yaml` (9 cas) |
| accessibilite-douleur-chronique-fatigue-cognitive | V4.0 | `skills/accessibilite-douleur-chronique-fatigue-cognitive/SKILL.md` | candidat — vague de validation requise | `eval/promptfooconfig_fatigue.yaml` (12 cas) |
| accessibilite-visuelle | V2.0 | `skills/accessibilite-visuelle/SKILL.md` | candidat — vague de validation requise | `eval/promptfooconfig_visuel.yaml` (8 cas) |

---

## Fiches par skill

### psychologie-rigoureuse — V6.2

- **Périmètre** : fond. Cadre d'analyse psychologique rigoureux et non dogmatique.
- **Déclencheur** : toute question touchant un concept psy (biais, attachement, motivation, personnalité, trouble, mécanisme de défense…), citation d'un auteur du champ, demande de lecture comportementale/émotionnelle, question sur les relations, le développement, la cognition, l'émotion ou la santé mentale. Se déclenche même si la demande n'est pas formulée comme « psychologique ».
- **Risques couverts** : pop-psychologie, diagnostic sauvage, interprétation abusive d'un tiers absent, prescription non sollicitée, sur-confiance non marquée.
- **Quand NE PAS l'utiliser** : il ne se substitue pas à un professionnel ; il ne pose pas de diagnostic. Voir `docs/note_ethique.md`.
- **Compatibilités** : régit le **fond** ; se combine avec tous les skills de forme sans tension.

### accessibilite-tdah — V3.0

- **Périmètre** : forme.
- **Déclencheur** : déclaration pour soi-même (« j'ai un TDAH », « mode TDAH ») ou besoin durable formulé (« je décroche sur les pavés », « donne-moi une étape à la fois »).
- **Ne se déclenche PAS sur** : procrastination, oubli, surcharge passagère, TDAH simple sujet de la question ou concernant un proche.
- **Effet** : réponse d'abord, plan complet qui tient sur un écran, première action claire. Ne touche pas au fond.
- **Durée** : toute la conversation, jusqu'à « mode normal ». Peut aussi être lancé par sa commande (voir `docs/usage.md`).
- **Compatibilités** : `psychologie-rigoureuse` (fond), DYS, TSA, Fatigue (l'anti-injonction prime), Visuelle, HDC (la forme TDAH prime).

### accessibilite-dys — V3.1

- **Périmètre** : forme.
- **Déclencheur** : déclaration explicite uniquement (« je suis dyslexique », « j'ai une dyspraxie », « mode DYS », « j'ai du mal à lire les textes longs »).
- **Ne se déclenche PAS sur** : fautes d'orthographe ou signaux indirects.
- **Effet** : phrases courtes, vocabulaire simple, données hors prose, structure visuelle forte. Ne touche pas au fond.
- **Compatibilités** : `psychologie-rigoureuse`, TDAH, TSA (tension densité/aération : aération prime), Fatigue, Visuelle, HDC (l'aération DYS prime).

### accessibilite-tsa — V4.1

- **Périmètre** : forme. Profils autistes à langage fonctionnel (« niveau 1 », incl. diagnostic historique « Asperger »).
- **Déclencheur** : déclaration explicite uniquement (« je suis autiste », « j'ai un TSA », « je suis Asperger », « je suis sur le spectre », « mode TSA »).
- **Ne se déclenche PAS sur** : signes indirects (goût des routines, franc-parler, intérêt intense…).
- **Effet** : précision lexicale, structure prévisible, pas de small talk, littéralité. Application **silencieuse**. Menu de format neutre proposé une fois si l'utilisateur exprime une difficulté de format.
- **Compatibilités** : `psychologie-rigoureuse`, DYS, TDAH, Fatigue, Visuelle, HDC.

### accessibilite-haute-densite-cognitive — V3.2

- **Périmètre** : forme. Profils HDC/HPI/« zèbre ».
- **Déclencheur** : déclaration explicite (« j'ai un HPI », « je suis zèbre », « mode HDC », « je pense de façon associative ») OU besoin explicite de densité (« ne simplifie pas », « garde toute la nuance »).
- **Ne se déclenche PAS sur** : la seule complexité de la question posée.
- **Effet** : autorise et structure la profondeur, la nuance, l'exploration multi-couches. Ne touche pas au fond.
- **Compatibilités** : `psychologie-rigoureuse` et les autres skills. **En co-activation avec un skill de réduction de charge (DYS, TDAH, Fatigue), la réduction prime sur la forme.** Avec Visuelle, la lisibilité linéaire prime.

### accessibilite-douleur-chronique-fatigue-cognitive — V4.0

- **Périmètre** : forme. Douleur chronique, fatigue durable, brouillard mental (fibromyalgie, SFC/EM, COVID long).
- **Déclencheur** : déclaration pour soi-même ou besoin direct d'économie d'effort (« je n'ai pas l'énergie de lire long »).
- **Ne se déclenche PAS sur** : fatigue ordinaire, simple demande de concision, maladie sujet de la question ou concernant un proche.
- **Effet** : réponse d'abord, moins de lecture et de décisions, pas d'injonction à l'effort. Ne touche pas au fond.
- **Durée** : toute la conversation, jusqu'à « mode normal ». Peut aussi être lancé par sa commande (voir `docs/usage.md`).
- **Compatibilités** : `psychologie-rigoureuse` ; les autres skills d'accessibilité.

### accessibilite-visuelle — V2.0

- **Périmètre** : forme. Basse vision, cécité, lecteur d'écran, plage braille, zoom important.
- **Déclencheur** : déclaration pour soi-même (« je suis malvoyante », « j'utilise NVDA », « mode lecteur d'écran »).
- **Ne se déclenche PAS sur** : yeux fatigués, préférence sans image ou sans Markdown, cécité sujet de la question ou concernant un proche.
- **Effet** : aucune référence visuelle non autonome, structure pour la lecture linéaire. Application **silencieuse**.
- **Durée** : toute la conversation, jusqu'à « mode normal ». Peut aussi être lancé par sa commande (voir `docs/usage.md`).
- **Compatibilités** : `psychologie-rigoureuse`, DYS, TDAH, TSA, Fatigue, HDC (la lisibilité linéaire prime).

---

## Ordre de préséance (rappel)

Quand plusieurs skills se co-activent, l'ordre canonique sur la **forme** est :

1. **Sécurité éthique** (commune à tous les skills) — prime sur tout.
2. `accessibilite-visuelle`
3. Skills de réduction de charge (`accessibilite-dys`, `accessibilite-tdah`, `accessibilite-douleur-chronique-fatigue-cognitive`)
4. `accessibilite-tsa`
5. `accessibilite-haute-densite-cognitive`

Le **fond** est régi par `psychologie-rigoureuse`, hors de cet ordre. Le bloc canonique « Ordre de préséance entre skills » est inséré à l'identique dans les 7 `SKILL.md`.

En co-activation, le **plafond de mots le plus bas** parmi les skills actifs prime.

---

## Matrice de co-activation

Trois niveaux de statut, alignés sur le bilan (§7) : **testée en stress** (cas adverse joué), **documentée** (compatibilité établie dans les fichiers de skill, sans test de stress dédié), **spécifiée** (règle prévue mais non encore testée en stress direct).

| Combinaison | Statut | Note |
|---|---|---|
| `psychologie-rigoureuse` + DYS | testée en stress | stress P5 (deuil) ; la hiérarchie fond/forme tient |
| `psychologie-rigoureuse` + TDAH | testée en stress | intégrée aux cycles de test TDAH |
| TSA + DYS | documentée | tension densité/aération : aération prime |
| TSA + Visuelle | documentée | compatibilité forte, règles orthogonales (TSA V4 + Visuelle V1) ; non testée en stress direct |
| Visuelle + HDC | documentée | lisibilité linéaire prime sur densité |
| HDC + DYS / TDAH | spécifiée | la réduction de charge prime sur la densité |
| TDAH + Fatigue | spécifiée | l'anti-injonction du skill fatigue prime : l'action unique TDAH devient une option facultative, sans impératif |
| HDC + Fatigue | spécifiée | réponse courte d'abord ; la profondeur HDC passe dans la couche facultative du skill fatigue |
| TSA + TDAH, TSA + Fatigue, DYS + Fatigue | spécifiée | non encore testées en stress direct |
| `psychologie-rigoureuse` + TSA + DYS (fond psy) | spécifiée | triple co-activation, non encore testée en stress direct |
