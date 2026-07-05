#!/usr/bin/env python3
import re, sys
from pathlib import Path
text = Path(sys.argv[1]).read_text(errors="ignore")
orgs = sorted(set(re.findall(r"\b[A-Z][a-z]{3,}\s[a-z]{3,}\b", text)))
genes = sorted(set(re.findall(r"\b[a-z]{3}[A-Z][A-Za-z0-9]*\b", text)))
print("Organisms:", ", ".join(orgs[:10]) or "(none)")
print("Genes:", ", ".join(genes[:10]) or "(none)")
