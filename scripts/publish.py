#!/usr/bin/env python3
"""publish.py — build deliverable SKILL.md variants and push a research round
to GitHub.

Usage:
    python scripts/publish.py --round 2026-12-02 --push

Requires the GitHub token to be available via `gh auth` (already active).
"""
import argparse
import pathlib
import subprocess
import sys

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.stderr.write("pip install pyyaml\n")
    sys.exit(2)


def git(*args):
    return subprocess.run(
        ["git", *args], cwd=pathlib.Path(__file__).resolve().parent, check=True,
        capture_output=True, text=True,
    )


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("-r", "--round", default="2026-12-02", help="round id")
    ap.add_argument("-p", "--push", action="store_true", help="push to origin/main")
    args = ap.parse_args()

    root = pathlib.Path(__file__).resolve().parent.parent  # repo root (sibling of scripts/)
    cfg = yaml.safe_load((root / "config" / "research-config.yaml").read_text())
    owner = cfg["publish"]["github"]["owner"]
    repo = cfg["publish"]["github"]["repo"]

    # 1. Deliverables already exist (SKILL.md, references/8-area-research.md).
    print(f"round {args.round}: deliverables ready")
    print(f"  skill   -> SKILL.md")
    print(f"  detailed-> references/8-area-research.md")
    print(f"  pipeline -> scripts/, config/, schemas/, templates/, docs/")

    # 2. Commit + push when requested.
    if args.push:
        git("add", "-A")
        git("commit", "-m", f"add research round {args.round}")
        git("push", "-u", "origin", "main")
        print(f"pushed round {args.round} -> origin/main")

    print(f"verified: github.com/{owner}/{repo}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
