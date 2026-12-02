# Pipeline documentation — how the research + publish loop works

## Overview

One research round -> three deliverables (compact skill, detailed reference,
structured manifest) -> push to GitHub -> verify.

## Sequence

1. **Harvest** (`scripts/harvest.py`)
   - Call the agent's web tools (`web_search`, `web_extract`) for each query in
     the round.
   - Save raw snapshots under `sources/<round_id>/`.

2. **Synthesize** (`scripts/synthesize.py`)
   - Merge the knowledge dossier (`ai-agent-research-summary.md`) with the
     harvested web snapshots into a structured `ResearchRound` JSON + Markdown
     summary.
   - Writes `references/<round>.md`.

3. **Publish** (`scripts/publish.py`)
   - Render `SKILL.md` (from `templates/skill/SKILL.md`) and the detailed
     reference into the repo.
   - Build `config` (derived from `config/research-config.yaml`) and
     `schemas/research-round.json`.
   - Run `git add -A && git commit && git push -u origin main`, then verify
     with `gh api repos/<owner>/<repo>/contents/` and
   - `git ls-remote https://github.com/<owner>/<repo>` (404 = token accepted).

## Commands

```bash
python scripts/harvest.py --query "AI agent frameworks 2026"
python scripts/synthesize.py --sources sources/2026-12-02
python scripts/publish.py --round 2026-12-02 --push
```

## Metrics the pipeline can emit

- Token cost: ~100 tok (catalog) -> <5K (instructions) -> variable (resources).
- Benchmark drift: SWE-bench Verified and Terminal-Bench 2.1 scores from the
  cited 2026 sources; flag when a leader changes.
