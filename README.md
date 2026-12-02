# AI Agent Ecosystem (2026)

A **recurrent research skill + publishing pipeline** for the 2026 AI-agent
ecosystem. One research round produces a compact reusable skill, a detailed
8-area reference, structured manifests, and reusable scripts, then publishes
them to GitHub for reuse and reuse.

## What this is

- **Recurrent skill** — `SKILL.md` the agent loads on demand via
  `skill_view(name="ai-agent-ecosystem-research")`.
- **Research pipeline** — `scripts/` (harvest / synthesize / publish) that turns
  a research round into reproducible GitHub deliverables.
- **Detailed dossier** — `references/8-area-research.md`, the eight-area summary.
- **Publishing workflow** — `references/publishing-commands.md`.
- **Structured schema** — `schemas/research-round.json`.
- **Templates** — `templates/skill/SKILL.md` for authoring new skills.

## Repository structure

```text
ai-agent-ecosystem-research/
├── README.md
├── SKILL.md                   # compact reusable research skill
├── references/
│   ├── 8-area-research.md      # detailed 8-area research dossier
│   ├── publishing-commands.md  # exact GitHub publish workflow
│   └── sources/                # raw source snapshots (web + knowledge)
├── scripts/                    # harvest / synthesize / publish pipeline
├── config/                     # research-round configuration
├── schemas/                    # structured deliverable schemas
├── templates/                  # SKILL.md + research-round authoring templates
├── docs/                       # pipeline documentation
├── tests/                      # pipeline verification
└── AGENTS.md / CONTRIBUTING.md # project rules + contribution guide
```

## Quick start

```bash
# 1. Install the skill (reload it in your session)
skill_view(name="ai-agent-ecosystem-research")

# 2. Read the detailed dossier
cat references/8-area-research.md

# 3. Run the pipeline end-to-end (see docs/pipeline.md)
python scripts/publish.py --round 2026-12-02 --push
```

## Research areas (8)

1. Agent core architecture — ReAct loop, runtimes, taxonomy.
2. Agent Skills open standard — `SKILL.md`, progressive disclosure, platforms.
3. Memory systems — hybrids (vector + graph + temporal), LoCoMo/LongMemEval.
4. Framework landscape — LangGraph, CrewAI, Mastra, Agent Framework, ADK.
5. Coding agents — SWE-bench/Terminal-Bench, CLI vs IDE, pricing.
6. Extensions / SDKs — MCP ("LSP for AI"), A2A, Pi vs MCP.
7. Multi-model routing — Seenos pattern, routing benefits.
8. Recommendations by use case.

## Expansion areas (the "every side" brief)

- Agents · Skills · Memory · Frameworks · Coding agents · Extensions ·
  Multi-model routing · Recommendations · Publishing pipeline · Schemas ·
  Templates · Docs · Tests · Sources.
Each is covered in `references/8-area-research.md`; the pipeline scripts let you
add a new research round from scratch.

## Sources

- Widen research 2026-12-02 (web + knowledge).
- Companion summary file: `ai-agent-research-summary.md`.

## Publishing

See `references/publishing-commands.md` for the exact repo + push workflow, and
`scripts/publish.py` for the automated pipeline.

## Managing the workspace

The recurrent skill is also registered in the Hermes skill store at
`~/.hermes/skills/research/ai-agent-ecosystem-research/SKILL.md`. Keep the
repo copy as the single source of truth and resync it when it changes.

