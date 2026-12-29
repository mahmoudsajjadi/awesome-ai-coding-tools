# CodeAI Atlas — Collaborative LaTeX Manuscript

This directory holds the modular LaTeX source for **CodeAI Atlas: An Open Dataset and Framework for AI Coding Agents** (initialized from [Preprints.org v1](https://www.preprints.org/manuscript/202612.1778)).

- **[Read Latest Compiled Draft PDF (`paper/main.pdf`)](https://github.com/mahmoudsajjadi/awesome-ai-coding-tools/blob/main/paper/main.pdf)** · **[Archived Preprint v1 PDF](https://github.com/mahmoudsajjadi/awesome-ai-coding-tools/blob/main/paper/releases/v1/CodeAI_Atlas_v1_preprints202612.1778.v1.pdf)**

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

## Authors & Section Tracker
Co-authors are added in order of joining and substantive contribution (see [AUTHORSHIP.md](../AUTHORSHIP.md)).

| Order | Author | Assigned Section / Role | Contribution | Status | Preprint |
| --- | --- | --- | --- | --- | --- |
| 1 | Seyed Mahmoud Sajjadi Mohammadabadi | Lead Author — Full v1 Draft, Dataset & Framework | Conceptualization, v1 manuscript, dataset, calculators, software | Completed (v1) | v1 |
| 2 | `@jiangqizheng` (MeetNewAI) | §3.4 API Cost Accounting | 4-case cached-prefix vs. cold-trace JSONL fixture & cost note | **Merged (v2)** (PR #132; authorship TBD) | v2 |
| 3 | Mahmoudreza Entezami (`@mentezami`) | §4.3 / §5 Benchmarking & Resource Evaluation | 80-scenario memory sensitivity analysis & evaluation protocol | **Merged (v2)** (PR #144) | v2 |
| 4 | Xiao Cui (`@2018cx`, USTC) | §3.3 KV-Cache Residency & Peak Memory | Replay script, 20-row JSONL fixture & shared-prefix memory analysis | **Merged (v2)** (PR #123) | v2 |
| 5+ | *Open* | §3.3 Hardware Lab / GPU Measurements | Reproducible GPU measurements (`measure_gpu.py`) & calibration | Open | v2+ |
