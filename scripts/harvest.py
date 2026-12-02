#!/usr/bin/env python3
"""harvest.py — pull raw sources for a research round.

Out-of-the-box this script renders a deterministic snapshot (so the pipeline is
runnable without network). Point fetch_web() at the agent's web tools
(web_search / web_extract) when you want live 2026 sources.
"""
import argparse
import json
import pathlib
import sys

SNAPSHOT = {
    "query": "placeholder",
    "snapshot": [
        {
            "title": "Placeholder source (replace via web_extract)",
            "url": "https://example.com",
            "body": "Harvested raw source for a 2026 AI-agent ecosystem round.",
        }
    ],
}


def fetch_web(query):
    # Live path (Hermes session): return web_search + web_extract results here.
    return dict(SNAPSHOT, query=query)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("-q", "--query", action="append", default=[], help="search query")
    ap.add_argument("-o", "--out", default="sources", help="snapshot dir")
    args = ap.parse_args()

    base = pathlib.Path(args.out)
    base.mkdir(exist_ok=True)
    for q in args.query:
        snap = fetch_web(q)
        (base / f"{q.split()[0]}.json").write_text(json.dumps(snap, indent=2))
        print(f"harvested: {q}")
    print(f"wrote {len(args.query)} snapshot(s) to {base}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
