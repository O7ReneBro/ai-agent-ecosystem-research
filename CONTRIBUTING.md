# Contributing to the AI Agent Ecosystem research project

This project aggregates a single research round into a reusable, published skill
and reference set, then pushes it to GitHub.

## Before you contribute

1. Verify GitHub access: `gh auth status` (active, repo/workflow/gist/read:org).
2. Read `AGENTS.md` and `docs/pipeline.md`.
3. Do not re-run `gh auth login` — it can hang on the keyring.

## Development workflow

1. Start a research round: `python scripts/harvest.py --query "<topic>"`.
2. Synthesize: `python scripts/synthesize.py --sources <dir>`.
3. Publish: `python scripts/publish.py --round 2026-12-02 --push`.
4. Verify: `gh api repos/O7ReneBro/ai-agent-ecosystem-research/contents/`.

## Skill authoring standards (HARDLINE)

- `SKILL.md` frontmatter must start at byte 0 (`---`), close with `\n---\n`.
- `name` ≤ 64 chars, `description` ≤ 60 chars (one sentence, ends with a
  period, no marketing words, no `:` unquoted), `version`, `author`, `license`,
  `platforms`, `metadata.hermes.tags`.
- Keep `description` trigger self-contained in the first 57 chars.
- Do not duplicate a peer skill; extend rather than create a narrow sibling.

## Publishing

Follow `references/publishing-commands.md`:
`gh repo create <name> --public` → `git remote add origin ...` → `git add -A` →
`git commit` → `git push -u origin main` → verify with `gh api`.

## Tests

Pipeline verification is by `gh api` content listing and `git ls-remote`
(404 = token accepted). Run new tests under `tests/` using stdlib + pytest only.
