# Accessibility & Psychology Skills

A collection of Markdown skills for LLMs (large language models). Each skill programs the model's behavior to respond appropriately to users with specific cognitive, sensory, or neurobiological needs.

---

## Available skills

| Skill | Version on `main` | Status | Released (1.20.0) | Description |
|---|---|---|---|---|
| `psychologie-rigoureuse` | V6.2 | candidate | V6.2 | Rigorous psychology: epistemic framework, confidence markers, non-dogmatic |
| `accessibilite-tdah` | V3.0 | candidate | V3.0 | ADHD-adapted communication: structure, anchoring, reduced cognitive load |
| `accessibilite-dys` | V3.1 | production | V3.1 | Dyslexia/dyscalculia/dyspraxia: readability, reformulation, visual structure |
| `accessibilite-tsa` | V4.1 | production | V4.1 | Autism-adapted: literality, predictability, no implied meaning |
| `accessibilite-haute-densite-cognitive` | V3.2 | candidate | V3.2 | High-density cognitive profiles: depth, nuance, no oversimplification |
| `accessibilite-douleur-chronique-fatigue-cognitive` | V4.0 | candidate | V4.0 | Chronic pain/fatigue (fibromyalgia, ME/CFS, long COVID): low-effort, no action injunctions |
| `accessibilite-visuelle` | V2.0 | candidate | V2.0 | Low vision and blindness: linear structure, text alternatives, screen-reader compatibility |

"Released" is the version shipped in the ZIPs of the latest release: that is what you install. "Version on `main`" is the state of the repository, which may be ahead. A "candidate" skill has changed since its last independent validation wave. Release 1.20.0 ships candidate skills, by the maintainer's decision: they have not had an independent validation wave.

The skills are written in French and target French-speaking users. This page is a summary; the reference documentation is in French:

- [`README.md`](README.md) — full documentation
- [`docs/index_skills.md`](docs/index_skills.md) — canonical index: versions, triggers, statuses
- [`docs/note_ethique.md`](docs/note_ethique.md) — ethical limits: these skills adapt communication; they do not diagnose, treat, or replace a professional
- [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`AGENTS.md`](AGENTS.md) — contribution rules

---

## How to use

### Claude Code (plugin)

Installs the 7 skills of the **released version** (the one in the latest release):

```
/plugin marketplace add brissonjo-sudo/Skills-accessibilite
/plugin install skills-accessibilite@skills-accessibilite
```

Check with `/plugin`; skills appear as `skills-accessibilite:<name>`. Update with `/plugin marketplace update skills-accessibilite`; remove with `/plugin uninstall skills-accessibilite@skills-accessibilite`.

### In Claude (recommended)

1. Go to **Settings → Capabilities → "+" → Create skill → Upload ZIP**
2. Download the ZIP for your skill from the [latest release](https://github.com/brissonjo-sudo/skills-accessibilite/releases/latest)
3. The skill activates automatically when conditions are met

### Via system prompt

Copy the content of `skills/<name>/SKILL.md` into the system prompt field of any LLM interface.

---

## What is and is not demonstrated

In a blind test (2026-12-24, 40 hard cases, three AI judges), short versions of the skills scored higher than the long ones (8.0 vs 7.6 out of 10). **No advantage over Claude alone (7.9) is demonstrated** once the person has stated their need. No person concerned has rated these answers yet. Details, in French: [`eval/analyse_skills_courts_20261224.md`](eval/analyse_skills_courts_20261224.md).

---

## Evaluation

Each skill is validated in **waves**: every test case is answered twice — with and without the skill, same question, isolated contexts — then the pairs are graded blind by three independent judges. See [`eval/`](eval/) for the case bank, the protocol and archived analyses.

---

## License

MIT — see [LICENSE](LICENSE)
