# Contributing to BioForge

BioForge grows one well-made skill at a time.

## Anatomy of a skill
    skills/your-skill/
      SKILL.md            # instructions the agent reads (required)
      scripts/            # optional light helper scripts
      references/         # optional reference docs

SKILL.md needs YAML frontmatter (name, description, tags) and clear sections:
When to use this, What you produce, How to run it, Safety.

## Rules
- Keep it design-only and educational (see SAFETY.md).
- Standard-library Python by default; declare extra deps in requirements.txt.
- Ship narrow and finished, with a runnable example under examples/.

## Good first issues
1. circuit-designer skill - plain-language circuit to structured plan.
2. igem-drafter skill - notes to project description + safety form.
3. parts-lookup skill - query a public parts registry.
4. lab-notebook skill - link and tag lab observations.
5. Add arXiv + PubMed sources to literature-search.
6. Support .docx papers in the extractor.
7. Add unit tests for the scripts.
