# SKILL.md authoring template

Use this template for every new research-round skill you publish.

```yaml
---
name: <skill-name-slug>
description: "<60 chars max, one sentence, ends with a period, no unquoted ':'>"
version: "0.1.0"
author: <human-first, then 'Hermes Agent'>
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [ai, agents, ...]
---
```

The body of the skill is Markdown. Recommended structure:

1. H1 title + one-sentence overview.
2. `## When to Use` — bullet triggers for exactly what loads this skill.
3. Sections per topic, each with a bolded heading and concise bullets.
4. `## Sources` — cited URLs and files (for verification).
5. `## How to use this skill` — cross-links and caveat notes.

Rules:

- No leading whitespace before the opening `---`; no text before byte 0.
- Description with `:` must be YAML-quoted: `description: "..."`.
- Put detail in the body or a linked reference, not in the description.
- No machine-local absolute paths; use repo-relative paths.

Example (complete):

```markdown
---
name: my-research-skill
description: "2026 AI agent ecosystem: skills, memory, frameworks, coding."
version: "0.1.0"
author: Renel (renel), Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [ai, agents, skills, memory, frameworks, coding, research]
---

# My Research Skill

## When to Use
- Tap the matching section for focused questions.
- Cross-check numbers against cited sources before deliverables.

## Sources
- Widen research 2026-12-02: Diagrid, Anthropic AAIF, agentskills.io, scoreboards.

## How to use
- Full detail is in references/8-area-research.md.
```
