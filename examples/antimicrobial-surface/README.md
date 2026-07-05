# Worked example: Antimicrobial-surface design

Shows paper-extractor turning a microbiology paper into a clean summary.

## Run it
    python ../../skills/paper-extractor/scripts/extract.py paper1.txt
    python ../../skills/paper-extractor/scripts/extract.py paper1.txt --json

## Agent-refined summary
### Organisms
- Escherichia coli (K-12 MG1655) - engineered chassis
- Staphylococcus aureus - target strain
### Genes / parts
- dspB - dispersin B (biofilm-degrading enzyme)
- pelB - secretion signal
- Plac - lac promoter
### Methods
- Electroporation, fluorescence microscopy, crystal-violet assay,
  zone-of-inhibition assay, growth curve
### One-line summary
Surface-displayed dispersin B on engineered E. coli cut S. aureus biofilm
mass ~70% on coated surfaces.

Design-and-learning artifact only. See ../../SAFETY.md.
