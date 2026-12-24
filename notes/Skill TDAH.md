---
tags: [skill, accessibilite, tdah, forme]
version: V3.0
statut: candidat
---

# Skill Accessibilité TDAH — V3.0

Skill de **forme** : adapte la structure et la longueur des réponses pour les profils TDAH.

## Principes clés

- Chunking d'actions (une action = un bloc)
- Action unique en sortie — jamais de liste de 8 items
- Gestion explicite des digressions
- Ancrage fréquent : rappel du contexte après chaque section longue

## Fichier source

`skills/accessibilite-tdah/SKILL.md`

## Relations

- Part du socle → [[Skill Psychologie Rigoureuse]]
- Co-activable avec → [[Skill DYS]], [[Skill TSA]]
- Préséance inter-skills → [[Ordre de préséance]]
- Projet parent → [[Projet Skills Accessibilité]]

## Historique versions

| Version | Changements principaux |
|---|---|
| V1 | Première version, structure basique |
| V2 | Ajout gestion digressions, test multi-LLM |
| V2.1 | Patch calibrage action unique en sortie |
| V2.2 | Déclencheur « TDA » / « trouble de l'attention » (sans hyperactivité) ; bloc de préséance canonique |
| V3.0 | Version courte ; active toute la conversation ; test du 24/12/2026 : `eval/analyse_skills_courts_20261224.md` |
