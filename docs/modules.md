# Modules & build list

Missing runtime module and the recommended toolchain for this project.
Install with `pip install -r requirements.txt` (runtime) and
`pip install -r requirements-dev.txt` (dev + recommended tools).

## Identified missing (must-fix)

| Module | Why missing | Used by | Fix |
|---|---|---|---|
| **PyYAML** (`yaml`) | `publish.py` and `synthesize.py` parse `config/research-config.yaml` with `yaml.safe_load`. | scripts | `pip install pyyaml` or add `PyYAML>=6.0.2` to `requirements.txt` |

## Runtime (production) module list

| Module | Purpose | Install |
|---|---|---|
| `PyYAML` | Parse `config/research-config.yaml`. | `pip install PyYAML` |
| `requests` | Standalone scripts that fetch remote sources outside the Hermes web tools. Optional but recommended. | `pip install requests` |

## Development / test / quality tooling

| Module | Purpose | Install |
|---|---|---|
| `pytest` | Run `tests/`. | `pip install pytest` |
| `ruff` | Fast linter + formatter for the scripts/docs. | `pip install ruff` or `pip install ruff` (already bundled) |
| `jsonschema` | Validate `schemas/research-round.json` against runtime manifests. | `pip install jsonschema` |
| `pre-commit` | Git hook runner (format/lint before commit). | `pip install pre-commit` + `pre-commit install` |
| `requests` | Standalone fetchers (see runtime). | `pip install requests` |

## Optional documentation tooling (not required to run)

| Module | Purpose |
|---|---|
| `mkdocs` / `mkdocs-material` | Doc site generator for `docs/`. |
| `sphinx` | Alternative doc generator. |

## CI / release tooling (optional)

| Module | Purpose |
|---|---|
| `tox` / `nox` | Multi-environment test runner. |
| `build` + `twine` | Package + upload to PyPI (if you ever publish to PyPI). |
| `pre-commit` | Commit-stage hooks. |

## Install matrix

```bash
# runtime
python -m pip install -r requirements.txt

# dev (tests, lint, format, validation)
python -m pip install -r requirements-dev.txt

# or, with uv (recommended)
uv add --group dev pyyaml pytest ruff jsonschema pre-commit requests
```

## New modules added by this build list (not project code)

- `requirements.txt`
- `requirements-dev.txt`
- `pyproject.toml`
- `docs/modules.md`
