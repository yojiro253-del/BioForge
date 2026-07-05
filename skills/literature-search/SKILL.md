---
name: literature-search
description: Search academic literature (Semantic Scholar) for synbio/microbiology papers, returning a ranked, citable list to feed into paper-extractor.
tags: [synthetic-biology, bioinformatics, igem, research, literature]
---

# Skill: literature-search

## When to use this
When the user wants to find papers on a topic before reading them:
- "Find recent papers on dispersin B and biofilms."
- "Get me sources for my iGEM lit review on antimicrobial surfaces."

## What you produce
A ranked, citable list of papers (title, authors, year, citations, link,
abstract snippet) to cite or hand to the paper-extractor skill.

## How to run it
    python scripts/search_papers.py "<topic>" --limit 10
    python scripts/search_papers.py "<topic>" --json

No API key needed. For higher rate limits, add a free Semantic Scholar key to
~/keys.md as: S2_API_Key: <key>

## Related Skills
- Downstream: paper-extractor (feed a chosen paper in to pull organisms, genes, methods).

## Safety
Search and summarize published research only. See SAFETY.md at the repo root.
