#!/usr/bin/env python3
"""BioForge :: extract candidate entities from a paper.

Examples:
    python extract.py paper.txt
    python extract.py paper.pdf --json
    python extract.py paper.txt --top 30

Dependencies:
    .txt papers : Python standard library only.
    .pdf papers : PyMuPDF  ->  pip install PyMuPDF
"""

import argparse
import json
import re
import sys
from pathlib import Path


def read_text(path: Path) -> str:
    if path.suffix.lower() == ".pdf":
        try:
            import fitz  # PyMuPDF
        except ImportError:
            sys.exit("This paper is a PDF. Install the reader:\n    pip install PyMuPDF")
        with fitz.open(str(path)) as doc:
            return "\n".join(page.get_text() for page in doc)
    return path.read_text(encoding="utf-8", errors="ignore")


ORGANISM_RE = re.compile(r"\b[A-Z][a-z]{3,}\s[a-z]{3,}\b")
GENE_RE = re.compile(r"\b(?:[a-z]{3}[A-Z][A-Za-z0-9]*|p[A-Z][A-Za-z0-9]{2,}|P[a-z]{2,5})\b")
METHOD_KEYWORDS = [
    "assay", "PCR", "sequencing", "cloning", "transformation", "electroporation",
    "biofilm", "zone of inhibition", "crystal violet", "fluorescence",
    "chromatography", "spectroscopy", "knockout", "CRISPR", "plasmid",
    "expression", "purification", "microscopy", "growth curve", "titration",
]
FALSE_POS = {"The results", "This study", "These results", "In this",
             "Our results", "Figure shows", "Table shows", "We engineered"}


def collect(pattern, text):
    counts = {}
    for m in pattern.findall(text):
        counts[m] = counts.get(m, 0) + 1
    return counts


def rank(counter, top):
    return [k for k, _ in sorted(counter.items(), key=lambda kv: -kv[1])][:top]


def extract(text, top):
    orgs = {k: v for k, v in collect(ORGANISM_RE, text).items() if k not in FALSE_POS}
    genes = collect(GENE_RE, text)
    methods = {kw: len(re.findall(re.escape(kw), text, re.IGNORECASE)) for kw in METHOD_KEYWORDS}
    methods = {k: v for k, v in methods.items() if v > 0}
    return {"organisms": rank(orgs, top), "genes": rank(genes, top), "methods": rank(methods, top)}


def render(name, data):
    out = [f"# Candidate entities: {name}\n", "## Organisms (verify against text)"]
    out += [f"- {o}" for o in data["organisms"]] or ["- (none found)"]
    out += ["\n## Genes / parts (verify against text)"]
    out += [f"- {g}" for g in data["genes"]] or ["- (none found)"]
    out += ["\n## Methods (keyword hits)"]
    out += [f"- {m}" for m in data["methods"]] or ["- (none found)"]
    out += ["\n---\nRaw regex candidates with false positives. Now read the full "
            "paper and write the clean four-section summary per SKILL.md."]
    return "\n".join(out)


def main():
    p = argparse.ArgumentParser(description="Extract organisms, genes, and methods from a paper.")
    p.add_argument("paper", help="Path to the paper (.txt or .pdf).")
    p.add_argument("--json", action="store_true", help="Output JSON.")
    p.add_argument("--top", type=int, default=15, help="Max candidates per category.")
    args = p.parse_args()

    path = Path(args.paper)
    if not path.exists():
        sys.exit(f"File not found: {path}")
    text = read_text(path)
    if not text.strip():
        sys.exit("Could not read any text from that file.")

    data = extract(text, args.top)
    if args.json:
        print(json.dumps({"source": path.name, **data}, indent=2))
    else:
        print(render(path.name, data))


if __name__ == "__main__":
    main()
