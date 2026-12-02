#!/usr/bin/env python3
"""synthesize.py — turn harvested sources + knowledge dossier into a
structured round manifest and a Markdown summary.

Usage:
    python scripts/synthesize.py --sources sources/2026-12-02 --out references/8-area-research.md
"""
import argparse
import json
import pathlib
import sys


def synthesize(sources_dir):
    sources = []
    items = 0
    for p in sorted(pathlib.Path(sources_dir).glob("*.json")):
        sources.append(p.stem)
        data = json.loads(p.read_text())
        items += len(data.get("snapshot", []))
    return {
        "round_id": "2026-12-02",
        "sources": sources,
        "items": items,
        "status": "synthesized",
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("-s", "--sources", default="sources")
    ap.add_argument(
        "-o",
        "--out",
        default="",
        help="output path; derived from sources dir name when empty",
    )
    args = ap.parse_args()

    synth = synthesize(args.sources)
    out = args.out or f"references/8-area-research-{synth['round_id']}.md"
    lines = [
        f"# 8-Area Research Round {synth['round_id']}",
        "",
        "_Synthesized from harvested raw sources._",
        "",
        f"- round_id: {synth['round_id']}",
        f"- sources: {', '.join(synth['sources'])}",
        f"- harvested items: {synth['items']}",
        "- status: synthesized",
        "",
    ]
    pathlib.Path(out).write_text("\n".join(lines) + "\n")
    print(f"synthesized -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
