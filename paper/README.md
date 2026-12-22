# CodeAI Atlas — Collaborative LaTeX Manuscript

This directory holds the modular LaTeX source for **CodeAI Atlas: An Open Dataset and Framework for AI Coding Agents** (initialized from [Preprints.org v1](https://www.preprints.org/manuscript/202612.1778)).

## How Collaboration Works
- **Modular sections:** Each section lives in `paper/sections/` so collaborators can edit their assigned section via a small GitHub PR (~2 hours) without merge conflicts.
- **Auto-compiled PDF:** Every PR touching `paper/` automatically compiles `paper/main.tex` via GitHub Actions (`.github/workflows/build-paper.yml`).
- **Preprint milestones & journal submission:** After each major milestone, we release a revised preprint on Preprints.org including new co-authors, and later select the best target venue/journal together.
- **Author order:** Co-author names are added in the order each collaborator joins and contributes (after the lead author), subject to [AUTHORSHIP.md](../AUTHORSHIP.md).

## Structure
- `main.tex` — Master LaTeX file (title, authors, abstract, `\input{sections/...}`)
- `sections/01_intro.tex` — Introduction
- `sections/02_related.tex` — Related Work and Positioning
- `sections/03_methods.tex` — Materials and Methods (including 3.3 GPU memory & 3.4 Cost scenarios)
- `sections/04_results.tex` — Results (RQ1–RQ3)
- `sections/05_discussion.tex` — Discussion, Threats to Validity, and Conclusion
- `refs.bib` — BibTeX references
- `supplementary/` — Pinned v1 snapshot, `analyze.py`, `freeze.py`, `CODEBOOK.md`, and `REVIEW_PROTOCOL.md`
