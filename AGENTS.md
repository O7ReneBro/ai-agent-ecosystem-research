# Agent project: AI agent ecosystem research

This repo is the home of a **recurrent research skill** (`SKILL.md`) and a
**research + publish pipeline** that turns a single research round into
reusable, citable GitHub deliverables: a compact skill, a detailed reference,
structured manifests, and reusable scripts.

## Project layout

- `SKILL.md` — compact reusable research skill (frontmatter-driven).
- `references/8-area-research.md` — detailed 8-area dossier.
- `scripts/` — `harvest.py`, `synthesize.py`, `publish.py`.
- `config/`, `schemas/`, `templates/`, `docs/`, `tests/`.
- `sources/` — raw source snapshots (web search + knowledge dossier).

## Rules of the road

- **Git:** use native `C:\Users\...` paths for `git`; MSYS `/c/...` translation
  is disabled here for native tools. `gh auth status` and `gh auth setup-git`
  are the source of truth for GitHub access — do not re-run `gh auth login`.
- **Skills:** keep `SKILL.md` frontmatter valid YAML: name (≤64 chars), quoted
  description (≤60 chars, one sentence, ends with a period, no marketing words),
  version, author, license, platforms, metadata.tags.
- **Pipeline:** publish via `scripts/publish.py`; always verify with
  `gh api repos/<owner>/<repo>/contents/` before calling a push done.
- **Citations:** cross-check quantitative claims (leaderboards) against the
  cited 2026 sources before using them as facts.

## Commands

```bash
# run the whole pipeline
python scripts/publish.py --round 2026-12-02 --push

# verify the repo after publishing
gh api repos/O7ReneBro/ai-agent-ecosystem-research/contents/
```

## Skills

- `ai-agent-ecosystem-research` — 2026 AI agent ecosystem: skills, memory,
  frameworks, coding.
- `publish-skills` — publish agent research deliverables and skills to GitHub.
