#!/usr/bin/env python3
"""BioForge :: search academic literature (Semantic Scholar).

Examples:
    python search_papers.py "dispersin B biofilm"
    python search_papers.py "quorum sensing E. coli" --limit 5 --json
"""

from __future__ import annotations
import argparse
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

API = "https://api.semanticscholar.org/graph/v1/paper/search"
FIELDS = "title,year,authors,abstract,citationCount,url"


def load_api_key():
    keyfile = Path.home() / "keys.md"
    if not keyfile.exists():
        return None
    for line in keyfile.read_text(errors="ignore").splitlines():
        if line.lower().startswith("s2_api_key"):
            return line.split(":", 1)[1].strip()
    return None


def search(query, limit):
    params = urllib.parse.urlencode({"query": query, "limit": limit, "fields": FIELDS})
    req = urllib.request.Request(f"{API}?{params}")
    key = load_api_key()
    if key:
        req.add_header("x-api-key", key)
    req.add_header("User-Agent", "BioForge/0.2 (educational skill pack)")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.load(resp).get("data", [])
    except urllib.error.HTTPError as e:
        if e.code == 429:
            sys.exit("Rate limited. Add a key to ~/keys.md or retry shortly.")
        sys.exit(f"Search failed: HTTP {e.code}")
    except urllib.error.URLError as e:
        sys.exit(f"Network error: {e.reason}")


def render(query, papers):
    if not papers:
        return f"# Literature: {query}\n\n- (no results)"
    out = [f"# Literature: {query}\n"]
    for i, p in enumerate(papers, 1):
        authors = ", ".join(a["name"] for a in (p.get("authors") or [])[:3])
        if p.get("authors") and len(p["authors"]) > 3:
            authors += " et al."
        out.append(f"## {i}. {p.get('title', 'Untitled')} ({p.get('year') or 'n.d.'})")
        out.append(f"- Authors: {authors or 'unknown'}")
        out.append(f"- Citations: {p.get('citationCount', 0)}")
        if p.get("url"):
            out.append(f"- Link: {p['url']}")
        abs_ = (p.get("abstract") or "").strip()
        if abs_:
            out.append(f"- Abstract: {abs_[:280]}{'...' if len(abs_) > 280 else ''}")
        out.append("")
    out.append("---\nFeed a promising paper to the paper-extractor skill.")
    return "\n".join(out)


def main():
    p = argparse.ArgumentParser(description="Search literature via Semantic Scholar.")
    p.add_argument("query", help="Search topic.")
    p.add_argument("--limit", type=int, default=10)
    p.add_argument("--json", action="store_true")
    args = p.parse_args()
    papers = search(args.query, args.limit)
    if args.json:
        print(json.dumps({"query": args.query, "papers": papers}, indent=2))
    else:
        print(render(args.query, papers))


if __name__ == "__main__":
    main()
