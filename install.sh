#!/usr/bin/env bash
# BioForge installer — checks dependencies and verifies skill scripts.
set -euo pipefail

echo "BioForge :: install check"
echo "-------------------------"

if command -v python3 >/dev/null 2>&1; then
  echo "[ok] python3 found: $(python3 --version)"
else
  echo "[!!] python3 not found. Install it and re-run."
  exit 1
fi

if python3 -c "import fitz" >/dev/null 2>&1; then
  echo "[ok] PyMuPDF found (PDF reading enabled)"
else
  echo "[--] PyMuPDF not installed. Text papers work now; for PDFs run:"
  echo "        pip install PyMuPDF"
fi

echo "Verifying skill scripts..."
fail=0
while IFS= read -r script; do
  if python3 -m py_compile "$script" >/dev/null 2>&1; then
    echo "  [ok] $script"
  else
    echo "  [!!] syntax error in $script"
    fail=1
  fi
done < <(find skills -name '*.py')

if [ "$fail" -eq 0 ]; then
  echo "-------------------------"
  echo "BioForge is ready. Point your agent at ./skills and try:"
  echo '  "Use the paper-extractor skill on examples/antimicrobial-surface/paper1.txt"'
else
  echo "Some scripts failed to compile. See errors above."
  exit 1
fi
