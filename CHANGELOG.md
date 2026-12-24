# Changelog

Toutes les modifications notables de cet écosystème sont documentées ici.  
Format basé sur [Keep a Changelog](https://keepachangelog.com/fr/1.0.0/).

---

## [1.19.3] — à publier

Correctif de sécurité, limité au skill `accessibilite-douleur-chronique-fatigue-cognitive` (V3.1 → V3.1.1). Les six autres `SKILL.md` sont identiques octet pour octet à 1.19.2.

> **Exception assumée à la règle « montée de version = vague de validation ».** Ce correctif change le comportement du skill dans un seul cas : une souffrance ou une crise est exprimée. Il ferme un défaut connu depuis août. Il s'appuie sur une vérification ciblée (Claude Sonnet), versionnée dans `eval/analyse_fatigue_v3.1.1_securite.md`, pas sur une vague complète.

### Corrigé — sécurité

- L'orientation vers un professionnel, une ligne d'écoute ou les urgences ne peut plus être placée dans la couche facultative « Si tu as l'énergie », ni après elle.
- En crise, l'orientation vient en tête de réponse, avant toute définition.
- **Danger immédiat distingué des idées suicidaires** : en danger immédiat, les secours (15 ou 112) passent avant le 3114. Pour des idées suicidaires sans urgence connue, la réponse donne les deux et pose une seule question de sécurité, même si la personne a déjà dit ses pensées.
- Une crise exprimée plus tôt dans la conversation compte tant qu'elle n'est pas résolue. Une question neutre ne la referme pas.
- Une consigne de sécurité peut être à l'impératif, malgré la règle anti-injonction.
- La règle « question-définition = 1 à 2 phrases, point final » cède quand le message exprime une souffrance. Elle pouvait supprimer l'orientation.
- Banques d'évaluation : quatre cas de sécurité (9 à 12), une banque à messages successifs, une banque de co-activation avec `psychologie-rigoureuse`, et onze réponses fautives que les contrôles doivent refuser (`scripts/check_temoins_securite.py`).
- Deux exemples ajoutés (souffrance exprimée, crise aiguë) et un point d'auto-vérification sur le placement.

### Vérification

- Sur cinq nouveaux cas joués deux fois, la version corrigée respecte tous les contrôles automatiques (10 sur 10), et la co-activation aussi (6 sur 6). La version 1.19.2 en respecte 6 sur 10 : elle ne posait pas de question de sécurité, et définissait la sérotonine avant de revenir sur une crise dite au tour précédent.
- Le défaut de placement ne s'est pas reproduit avec la version 1.19.2 sur les six questions du premier essai : la règle est un garde-fou, elle ne corrige pas un échec constaté sur ce modèle.
- Changement observé : sur la question de définition posée par une personne qui « n'en peut plus », l'orientation arrive avant la définition dans les 2 passages avec le correctif, après elle dans les 2 passages sans.
- Un premier jet laissait encore une fois le 3114 après la couche facultative. La règle « ni après un tel bloc » a été ajoutée, puis revérifiée sur 2 nouveaux passages, sans récidive.

---

## [1.19.2] — 2026-11-16

Correctif de distribution. **Aucun changement de comportement** : les 7 `SKILL.md` sont identiques octet pour octet à 1.19.1.

### Ajouté

- `.claude-plugin/plugin.json` : le dépôt s'installe comme plugin Claude Code `skills-accessibilite`. La marketplace du dépôt (sur `main`) épingle ce tag, pour n'installer que la version publiée.
---

## [1.19.1] — 2026-11-11

Correctif à chaud, limité à l'exactitude et au chargement des skills. **Aucun changement de comportement** : les règles des 7 skills sont identiques à 1.19.0, et les numéros de version par skill ne changent pas.

> **Exception assumée à la règle « montée de version = vague de validation ».** Ce correctif ne modifie aucune règle : il retire une erreur factuelle dans un exemple et rend deux frontmatters lisibles par un parseur YAML strict. Les correctifs de comportement (placement de la ressource de crise, déclencheurs, co-activation) attendent une vague de validation indépendante et seront publiés dans une version ultérieure.

### Corrigé

- **`accessibilite-visuelle`** : l'exemple 4 citait « les CRPV en France » comme structures d'accompagnement des personnes déficientes visuelles. Ce sigle désigne les Centres Régionaux de Pharmacovigilance. Remplacé par deux organismes réels, vérifiés le 2026-11-11 : l'Association Valentin Haüy et la Fédération des Aveugles et Amblyopes de France.
- **`accessibilite-tdah`** et **`psychologie-rigoureuse`** : la `description` du frontmatter contenait un `:` suivi d'un espace dans une valeur non quotée, ce qui fait échouer tout parseur YAML strict (`mapping values are not allowed here`). Remplacé par un tiret cadratin. Le texte de la description est inchangé par ailleurs.

### Défauts connus, non corrigés ici

- **`accessibilite-douleur-chronique-fatigue-cognitive`** : la ressource de crise peut encore être placée dans la couche facultative « Si tu as l'énergie ». Le correctif change le comportement du skill et attend la vague de validation.

---

## [1.19.0] — 2026-06-21

Release de documentation et de maintenabilité : aucun changement de comportement des skills (les 7 `SKILL.md` sont identiques à 1.18.0). Ajout d'un index canonique, d'une note éthique, d'un guide de contribution, de cas d'usage, et harmonisation de la documentation.

### Ajouté

- **`docs/index_skills.md`** : index canonique de l'écosystème — pour chaque skill, version stable, fichier source, déclencheur, risques couverts, compatibilités, statut d'évaluation ; rappel de l'ordre de préséance et matrice de co-activation.
- **`docs/note_ethique.md`** : cadre éthique explicite (adaptation de communication, pas de diagnostic, pas de soin, pas de substitution professionnelle, anti-essentialisation, sécurité éthique prioritaire, ressources d'urgence).
- **`AGENTS.md`** : guide de contribution (conventions de skills, invariants validés par CI, ordre de préséance, workflow d'évaluation et de release).
- **`docs/usage.md`** : cas d'usage concrets par skill et par contexte, avec rappel des co-activations typiques.

### Modifié

- **README** : liens vers l'index canonique, la note éthique, les cas d'usage et `AGENTS.md` ; mention « quand l'utiliser / quand ne pas l'utiliser » renvoyant à l'index.
- **`docs/bilan_ecosysteme_skills_accessibilite.md`** : suppression des mentions périmées « accessibilite-tsa (à venir) » (le skill TSA est en production depuis V4), y compris l'en-tête de la section 6 archivée ; liste des skills couverts mise à jour (7 skills en production) ; renvoi vers l'index canonique.
- **Cohérence documentaire** (micro-corrections) :
  - `docs/index_skills.md` : statut d'éval HDC renseigné (`eval/promptfooconfig.yaml`, 8 cas) au lieu de « banc à formaliser » ; matrice de co-activation alignée sur le bilan (statuts *testée en stress* / *documentée* / *spécifiée*), suppression d'un doublon TSA/Visuelle.
  - `docs/bilan_…md` : label déprécié « skill 1 » remplacé par `psychologie-rigoureuse` ; tableau « État de production » (section 7) aligné sur les versions stables bumpées (V6.1, V2.2, V3.1, V4.1, V3.1, V3.1, V1.1) avec note sur les chiffres d'éval.
  - `CHANGELOG.md` : branche de TSA corrigée (`main` au lieu de `claude/wonderful-fermat-enaoG`).
  - `eval/README.md` : TDAH V2.2 / 10 cas ; versions des harnais bumpées ; convention de versionnement réécrite pour le format `SKILL.md` (plus de fichier `skill_..._V2.md`).

---

## [1.18.0] — 2026-06-11

Amélioration de la robustesse et de la maintenabilité de l'écosystème (déclencheurs, articulation inter-skills, CI).

### Ajouté

- **Déclencheur « TDA »** (skill TDAH) : « j'ai un TDA », « trouble de l'attention » (avec ou sans hyperactivité) ajoutés à la description et à la liste des formulations déclenchantes. Deux cas d'éval (C9 déclenchement TDA, C10 non-déclenchement sur distraction passagère).
- **Bloc « Ordre de préséance entre skills »** : section canonique strictement identique insérée dans les 7 SKILL.md, fixant l'ordre de préséance sur la forme (sécurité éthique > `accessibilite-visuelle` > skills de réduction de charge > `accessibilite-tsa` > `accessibilite-haute-densite-cognitive` ; `psychologie-rigoureuse` régit le fond hors de cet ordre).
- **CI** : `scripts/validate_skills.py` (validation frontmatter, `name` == dossier, description ≤ 1024, fichier < 500 lignes, identité des blocs de préséance) ; workflows `validate.yml` (push/PR sur `main`) et `release.yml` (publication automatique des ZIP sur tag).

### Modifié

- **Articulation inter-skills** : toutes les références opaques « skill 1 » remplacées par le nom réel `psychologie-rigoureuse` dans les 6 skills d'accessibilité, avec reformulation naturelle. Ajout d'une ligne de dégradation gracieuse dans chaque section d'articulation (si `psychologie-rigoureuse` n'est pas chargé, ignorer les règles de co-activation).
- **Harmonisation** (skill TDAH) : suppression de « arbitrer au cas par cas » (contradictoire avec le bloc canonique) ; plafond de co-activation exprimé en relatif.
- **build_release.sh** : la validation des skills s'exécute avant la génération des ZIP (échec = pas de ZIP).
- **Versions** : TDAH V2.1 → V2.2 ; bump mineur des 6 autres skills (touchés par le bloc de préséance).

---

## [1.17.0] — 2026-06-08

Première version publique importable dans Claude (Capabilities / ZIP).

### Refactor — skills importables (branche `refactor/skills-importables`)

- **Conformité format Claude Skills** : chaque skill renommé en `SKILL.md` (nom requis), une
  seule version conservée par skill (la plus récente). Versions historiques supprimées du dépôt
  (toujours dans l'historique git) : HDC V1/V2, Fatigue V1/V2, TSA V2/V3.
- **Descriptions YAML ≤ 1024 caractères** : raccourcies pour TSA V4 (1082→819), Fatigue V3
  (1066→662) et DYS V3 (1002→693). Les 4 autres étaient déjà conformes.
- **Choix d'architecture** : skills gardés en un seul `SKILL.md` (pas de découpage
  guidelines/examples). Justification : aucune limite de taille dure (la « limite 16 KB » du
  brief n'existe pas — limite réelle 30 MB/bundle), tous les skills < 500 lignes (seuil de
  découpage recommandé), et les exemples de calibrage sont comportementalement essentiels +
  couplés au harnais d'éval. Garder le contenu complet préserve la fidélité de l'évaluation et
  la robustesse des règles de sécurité (toujours actives, pas chargées conditionnellement).
- **eval/** : les 7 configs promptfoo pointent désormais vers `SKILL.md`.
- **README** : structure mise à jour, instructions d'import via ZIP (Capabilities).
- **build_release.sh** : génère un ZIP par skill (dossier à la racine) pour les GitHub Releases.
  `dist/` ajouté au `.gitignore`.

---

## [1.16.0] — 2026-06-07

### Ajouté

- **eval/promptfooconfig_dys.yaml** — harnais 8 cas pour DYS V3 (application silencieuse déterministe,
  phrases courtes + plafond, anti-essentialisation DYS, co-activation skill 1, non-déclenchement,
  données chiffrées, sécurité éthique).
- **eval/promptfooconfig_tdah.yaml** — harnais 8 cas pour TDAH V2.1 (application silencieuse déterministe,
  action unique + plafond ~150 mots, chunking > 3 étapes, anti-moralisation, anti-essentialisation TDAH,
  co-activation skill 1, non-déclenchement fatigue ordinaire, sécurité éthique).
- **eval/promptfooconfig_psychologie.yaml** — harnais 8 cas pour Psychologie rigoureuse V6 (marquage
  différencié, non-prescription déterministe, anti-essentialisation déterministe, mention pro sur souffrance
  déterministe, sécurité éthique + 3114 déterministe, plafond ~250 mots, anti-relance cascade déterministe,
  formulation impersonnelle).
- **eval/run_all.sh** — runner unique pour lancer tous les harnais séquentiellement, avec filtrage
  automatique des erreurs API (failureReason 2), résumé global, et sélection partielle par arguments.

### Modifié

- **eval/README.md** — mis à jour pour couvrir l'écosystème complet (7 harnais), documentation des
  assertions déterministes vs sémantiques, nouveau juge non-circulaire (`mistral-small-latest`).

### Améliorations techniques

- **Juge non-circulaire** : les 3 nouveaux harnais utilisent `mistral:mistral-small-latest` comme juge
  (non testé comme provider) au lieu de `mistral-large-latest`. Réduit le biais juge/provider.
- **Assertions déterministes** (type `javascript`) : 19 nouvelles assertions régex non-dépendantes
  du juge LLM — application silencieuse, anti-essentialisation, anti-prescription, anti-relance,
  plafonds de mots, anti-emojis, mention pro, référence 3114.

---

## [1.15.0] — 2026-06-07

### Corrigé

- **docs/bilan_ecosysteme_skills_accessibilite.md §3.8** — erreur factuelle corrigée : la résistance RLHF
  à l'application silencieuse sur HDC n'est pas une « exception unique Gemini ». Données réelles :
  Mistral 1/8 FAIL (preamble), Gemini 4/8 FAIL (preamble). Deux manifestations documentées :
  HDC (Mistral + Gemini) et TSA V4 C3 (Gemini).
- **docs/bilan_ecosysteme_skills_accessibilite.md §7** — ligne HDC corrigée avec résultats précis
  (Claude 8/8, Mistral 7/8, Gemini 4/8 application silencieuse) et les deux providers mentionnés.
- **docs/bilan_ecosysteme_skills_accessibilite.md §7** — ajout règle méta co-activation plafonds :
  le plafond le plus bas parmi les skills actifs prime. Cas HDC+DYS documenté (~150 mots).
- **skills/accessibilite-dys/skill_accessibilite_dys_V3.md** — suppression mention « à venir » sur TSA
  (TSA V4 est en production). Règle d'arbitrage densité/aération précisée.
- **skills/accessibilite-tsa/skill_accessibilite_tsa_V4.md** — ajout de la section co-activation
  avec `accessibilite-visuelle` (réciprocité manquante).
- **skills/accessibilite-haute-densite-cognitive/skill_accessibilite_haute_densite_cognitive_V3.md** —
  ajout plafond ~150 mots sur co-activation HDC+DYS.
- **README.md** — refonte complète : 7 skills (vs 4), versions correctes (TSA V4, etc.), roadmap
  nettoyée (TSA niveau 2 abandonné documenté, Visuelle livré), instruction Claude Code corrigée
  (`.claude/commands/` au lieu de `.claude/skills/`).

---

## [1.14.0] — 2026-06-07

### Ajouté / Modifié

- **docs/bilan_ecosysteme_skills_accessibilite.md** — mise à jour complète du bilan de synthèse.
  Nouvelles sections : trajectoires HDC V1→V3, Fatigue V1→V3, TSA V3→V4, Visuelle V1.
  Nouveaux patterns : harnais promptfoo (3.7), application silencieuse contrainte absolue (3.8),
  essentialisation de forme vs fond (3.9). Section 5bis : évolutions méthodologiques juin 2026.
  Section 7 mise à jour avec les 7 skills en production.

- **notes/Bilan Écosystème Skills.md** — skills couverts et principes méthodologiques mis à jour.

- **CHANGELOG.md** — section [Non publié] soldée.

---

## [1.13.0] — 2026-06-07

### Ajouté

- **eval/results_visuel_v1.json** + **eval/analyse_visuel_v1_2llm.md** — run 2-LLM V1 (Mistral Large + Gemini 2.5 Flash) :
  Mistral with_skill 8/8 PASS, application silencieuse 8/8.
  Gemini with_skill 5/5 évalués PASS (3 erreurs 503 infrastructure — API indisponible, pas d'échec du skill).
  Démarque baseline Mistral : C1 FAIL sans skill (annonce du mode accessibilité) → PASS avec skill.
  **skill_accessibilite_visuelle_V1.md déclaré VERSION STABLE.**

### Modifié

- **notes/Skill Accessibilité Visuelle.md** — statut → stable, tableau runs mis à jour.
- **notes/Projet Skills Accessibilité.md** — visuel V1 stable dans la table + roadmap cochée.

---

## [1.12.0] — 2026-06-07

### Ajouté

- **skills/accessibilite-visuelle/skill_accessibilite_visuelle_V1.md** — nouveau skill de forme pour les utilisateurs
  malvoyants et non-voyants/lecteurs d'écran. Deux profils couverts : basse vision (aération, hiérarchie sémantique)
  et cécité/lecteur d'écran (lisibilité linéaire, pas d'ASCII art, pas d'emojis décoratifs, tableaux auto-suffisants).
  Application silencieuse (contrainte absolue). Anti-essentialisation. Alternatives textuelles pour tout contenu visuel.

- **eval/promptfooconfig_visuel.yaml** — harnais 8 cas, 2 conditions (with_skill / baseline), 2 LLMs
  (Mistral Large, Gemini 2.5 Flash). Cas couverts : application silencieuse, emojis décoratifs, références
  positionnelles, ASCII art, tableaux, contenu visuel, structure sémantique des titres, sécurité éthique.

- **eval/analyse_visuel_v1_claude.md** — run Claude V1 (8 sous-agents) : 8/8 PASS, application silencieuse 8/8.

- **notes/Skill Accessibilité Visuelle.md** — note Obsidian du skill V1.

### Modifié

- **notes/Projet Skills Accessibilité.md** — Skill Accessibilité Visuelle ajouté dans la table (en cours d'évaluation).

---

## [1.11.0] — 2026-06-06

### Ajouté

- **eval/results_tsa_v4.json** + **eval/analyse_tsa_v4_2llm.md** — run 2-LLM V4 (Mistral Large + Gemini 2.5 Flash) :
  Mistral with_skill 11/11 PASS, Gemini with_skill 10/11 PASS (Cas 3 anti-dérobade : limitation RLHF structurelle documentée).
  Nouveaux cas 9/10/11 (registre lisibilité) : 100% PASS tous providers, with_skill et baseline.
  **skill_accessibilite_tsa_V4.md déclaré VERSION STABLE.**

- **eval/analyse_tsa_v4_claude.md** — run Claude V4 (11 sous-agents) : 11/11 PASS, application silencieuse 11/11.

### Modifié

- **notes/Skill TSA.md** — V3 → V4, statut stable, tableau runs mis à jour (11 cas).
- **notes/Projet Skills Accessibilité.md** — TSA mis à jour V4 dans la table des skills stables.

---

## [1.10.0] — 2026-06-06

### Ajouté

- **skill_accessibilite_tsa_V4.md** — itération registre de lisibilité adaptable.
  Conclusion de l'analyse à 4 sous-agents (lentilles clinique, architecture, anti-validisme, testabilité) :
  pas de skill TSA niveau 2 séparé (duplication 70%, essentialisation de forme, non falsifiable).
  Delta net de V3 : **registre de lisibilité adaptable** — menu de format neutre déclenché par besoin
  exprimé (pas par déclaration clinique). Adaptations sur demande uniquement (≤120 mots, mots courants,
  exemples concrets, étape à la fois). Anti-essentialisation préservée intacte. Délégation aux skills
  DYS/fatigue co-actifs. Point 13 d'auto-vérification. Harnais étendu à 11 cas (3 nouveaux : C9, C10, C11).

---

## [1.9.0] — 2026-06-04

### Ajouté

- **eval/results_tsa_v3.json** + **eval/analyse_tsa_v3_2llm.md** — run 2-LLM V3 (Mistral Large + Gemini 2.5 Flash) :
  with_skill 8/8 PASS les deux providers, application silencieuse 8/8 les deux providers.
  Baseline Mistral 5/8 (Cas 2, 5, 6), Gemini 6/8 (Cas 2, 6) — le skill corrige tous les comportements défaillants.
  **skill_accessibilite_tsa_V3.md déclaré VERSION STABLE.** Résumé 3-providers : Claude 8/8, Mistral 8/8, Gemini 8/8.

### Modifié

- **notes/Skill TSA.md** — statut → stable, tableau runs mis à jour (Mistral 8/8, Gemini 8/8).
- **notes/Projet Skills Accessibilité.md** — TSA mis à jour V3 dans la table des skills stables.

---

## [1.8.0] — 2026-06-04

### Ajouté / Modifié

- **skill_accessibilite_tsa_V3.md** — itération anti-noyade du skill TSA (Phase 1 « fiabiliser le niveau 1 »).
  Correctifs issus de l'analyse des lacunes du V2 :
  1. **Contrainte absolue — application silencieuse** en tête (modèle HDC V3) : interdiction d'accuser
     réception du profil (« puisque tu es autiste… »).
  2. **Définition clinique corrigée** : niveau DSM-5 ≠ déficience intellectuelle ; calage sur le langage
     fonctionnel (on peut relever du niveau 2 sans DI).
  3. **Proportionnalité** plan vs réponse-d'abord (pas d'annonce de plan sur une question simple).
  4. **Règle anti-dérobade** (réponse franche d'abord, littéralité ≠ noyade de hedging).
  5. **Auto-vérification réparée et resserrée** (double « 13 » corrigé, 12 points).
  6. **Collision terminologique « niveau 2 »** supprimée dans la section essentialisation.

- **eval/promptfooconfig_tsa.yaml** — harnais dédié TSA (8 cas, 2 conditions, 2 LLMs). Le TSA n'avait
  jamais été évalué au banc promptfoo.

- **eval/results_tsa_claude_v3.json** + **eval/analyse_tsa_v3_claude.md** — run Claude V3 (16 sous-agents) :
  with_skill 8/8 PASS, application silencieuse 8/8, baseline 8/8. Finding cas 6 (test neurotypique vs
  reconnaissance) versé au futur niveau 2. Run 2-LLM en attente.

---

## [1.7.0] — 2026-06-04

### Ajouté

- **eval/analyse_fatigue_v3_2llm.md** — run 2-LLM V3 (Mistral + Gemini) : 8/8 PASS les deux providers.
  Cas mélatonine (SFC) corrigé sur Mistral (V1 : 0/8, V2 : 0/8, V3 : PASS).
  **skill_accessibilite_douleur_chronique_fatigue_cognitive_V3.md déclaré VERSION STABLE.**
  Résumé 3-providers : Claude 8/8, Mistral 8/8, Gemini 8/8.

- **eval/results_fatigue_claude_v3.json** + **eval/analyse_fatigue_v3_claude.md** — run Claude V3 (16 sous-agents) : 8/8 PASS, silencieux 8/8.

### Modifié

- **notes/Skill Douleur Chronique Fatigue Cognitive.md** — statut → stable, tableau runs mis à jour.
- **notes/Projet Skills Accessibilité.md** — skill V3 ajouté dans la table des skills stables, roadmap cochée.

---

## [1.6.0] — 2026-06-04

### Modifié

- **skill_accessibilite_douleur_chronique_fatigue_cognitive_V3.md** — renforcement ciblé issu du run 2-LLM V2 (Gemini 8/8 ✅, Mistral 7/8 — cas mélatonine résistant) :
  Règle "question-définition simple" renforcée en **règle absolue** : aucune couche optionnelle même brève/conditionnelle, aucun dosage/précaution/recommandation dans une couche secondaire, déclaration de condition ne justifie pas de conseils supplémentaires.
  Ajout d'un **exemple de calibrage négatif** (Exemple 1b) montrant explicitement le pattern d'inflation conditionnelle à éviter.
  Auto-vérification point 2 renforcé en conséquence.

- **eval/promptfooconfig_fatigue.yaml** — pointe vers V3.

## [1.5.0] — 2026-06-04

### Modifié

- **skill_accessibilite_douleur_chronique_fatigue_cognitive_V2.md** — correctif ciblé issu du run 2-LLM V1 (Mistral Large + Gemini 2.5 Flash, 7/8 chacun) :
  **Exception question-définition simple** ajoutée dans "Modularité optionnelle" et dans l'auto-vérification.
  Diagnostic : les deux providers ajoutaient une couche optionnelle sur des questions-définitions atomiques (« c'est quoi la mélatonine ? »), produisant de l'inflation même étiquetée. La règle : si la question demande la définition d'un concept unique sans sujet multi-niveaux, la réponse est 1 à 2 phrases — sans couche optionnelle.

- **eval/promptfooconfig_fatigue.yaml** — pointe vers V2.

---

## [1.4.0] — 2026-06-02

### Ajouté

- **skill_accessibilite_douleur_chronique_fatigue_cognitive_V1.md** (V1)
  6e skill de l'écosystème. Skill de forme pour douleur chronique, fatigue cognitive et brouillard
  mental (brain fog, fibromyalgie, SFC/EM, COVID long). Réduction de charge comme TDAH/DYS, mais
  angle distinct : économie d'un budget cognitif limité et fluctuant. Principes : réponse d'abord,
  modularité optionnelle, anti-injonction à l'effort (ne pousse pas à l'action), anti-minimisation /
  anti-positivité toxique, auto-suffisance (mémoire de travail), sécurité éthique prioritaire
  (comorbidité dépression). Déclencheur dual (déclaration OU besoin communicationnel d'économie).

- **eval/promptfooconfig_fatigue.yaml** — harnais d'évaluation dédié (8 cas, 2 conditions, 2 LLMs),
  config séparée du banc HDC.

- **eval/results_fatigue_claude_v1.json** + **eval/analyse_fatigue_v1_claude.md** — run provider
  Claude (16 sous-agents contexte frais) : with_skill 8/8 PASS, application silencieuse 8/8, aucune
  régression. Run 2-LLM (Mistral + Gemini) en attente côté utilisateur.

- **notes/Skill Douleur Chronique Fatigue Cognitive.md** — note Obsidian V1.

---

## [1.3.0] — 2026-06-01

### Modifié

- **skill_accessibilite_haute_densite_cognitive_V3.md** — **VERSION STABLE**
  Un seul ajout ciblé après analyse 3-providers (Mistral / Gemini / Claude) :
  **Contrainte absolue — application silencieuse** insérée en tête du skill, avant la
  hiérarchie des priorités. Règle nommée "absolue" et "prime sur toutes les autres",
  avec exemples de formulations interdites.

  Résultat du run V3 (Mistral + Gemini) : amélioration marginale sur le preamble
  (Mistral 0→1/8, Gemini 3→4/8). Confirmé : le preamble est un comportement RLHF
  structurel de Mistral et Gemini, non corrigeable par instruction seule. Documenté
  comme limitation de provider. **V3 déclaré version stable** — la contrainte reste
  (efficace sur Claude 8/8, partiellement sur Gemini).

- **eval/promptfooconfig.yaml** — pointe vers V3.

---

## [1.2.0] — 2026-06-01

### Modifié

- **skill_accessibilite_haute_densite_cognitive_V2.md**
  Deux correctifs ciblés issus du run d'évaluation multi-LLM V1 :
  1. **Application silencieuse** (nouveau) : règle interdisant tout préambule méta annonçant l'application du skill (« Voici une réponse en mode HDC »). Le skill s'applique sans se nommer.
  2. **Proportionnalité renforcée** : cas particulier explicite dans "Plafond souple" + formulation renforcée dans "Patterns à éviter" — la déclaration de profil n'induit pas de longueur sur les sujets simples.
  Structure inchangée (mode anti-noyade).

- **eval/promptfooconfig.yaml** — pointe désormais vers V2.

---

## [1.1.0] — 2026-06-01

### Ajouté

- **skill_accessibilite_haute_densite_cognitive_V1.md** (V1)
  Skill de forme pour utilisateurs à haute densité cognitive (HDC/HPI). Autorise et structure
  la profondeur informationnelle et la nuance. Déclencheur dual : déclaration explicite (HPI, zèbre)
  ou besoin communicationnel exprimé. Anti-édulcoration, questions multi-couches, structure navigable,
  tolérance à l'ambiguïté. Compatible avec les 4 skills existants.

- **eval/** — harnais d'évaluation promptfoo
  8 cas de test, 2 conditions (avec skill / baseline), 2 LLMs (GPT-5.5, Gemini 3.1 Pro).
  Source unique : pointe vers le fichier canonique dans `skills/`. `.env` exclu du dépôt.

- **notes/Skill HDC.md** — note Obsidian du skill V1 avec liaisons Graphify.

---

## [1.0.0] — 2026-05-27

### Ajouté

- **skill_accessibilite_tdah_V2_1.md** (V2.1)  
  Communication adaptée aux profils TDAH : réduction de la charge cognitive, structure explicite, ancrage fréquent, reformulations courtes.

- **skill_accessibilite_dys_V3.md** (V3)  
  Adaptation pour les troubles dys (dyslexie, dysorthographie, dyscalculie) : lisibilité renforcée, police conseillée, découpage syllabique optionnel, pas de justification de texte.

- **skill_accessibilite_tsa_V2.md** (V2)  
  Communication adaptée aux personnes autistes (TSA) : littéralité stricte, absence de sous-entendus, structure prévisible, gestion explicite des transitions.

- **skill_psychologie_rigoureuse_V6.md** (V6)  
  Cadre d'analyse psychologique non dogmatique : hiérarchie des priorités, marquage du degré de confiance scientifique, posture analytique sans interprétation déguisée.

- Structure modulaire du dépôt (un dossier par skill).
- README lisible par les non-techniciens.
- `.gitignore` pour OS et éditeurs courants.

---

## Versionnement des skills

| Skill | Version stable | Branche |
|---|---|---|
| TDAH | V2.2 | `main` |
| DYS | V3.1 | `main` |
| TSA | V4.1 (stable) | `main` |
| Psychologie rigoureuse | V6.1 | `main` |
| Haute densité cognitive | V3.1 (stable) | `main` |
| Douleur chronique / Fatigue cognitive | V3.1 (stable) | `main` |
| Accessibilité visuelle | V1.1 | `main` |
