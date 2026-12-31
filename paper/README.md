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

| Order | Author | Primary Subsection | Specific Contribution & Artifacts | Cross-Review | Status | Preprint |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Dr. Seyed Mahmoud Sajjadi Mohammadabadi | Lead Author (All v1) | Conceptualization, v1 manuscript, dataset, calculators, software | Full manuscript | Completed (v1) | v1 |
| 2 | `@jiangqizheng` (MeetNewAI) | §3.4 API Cost Accounting | 4-trace cached-prefix vs. cold-trace JSONL (`cached_prefix_cost.jsonl`) | — | **Merged (v2)** (PR #132; authorship TBD) | v2 |
| 3 | Mahmoudreza Entezami (`@mentezami`) | §4.3 / §5 Resource Evaluation | 80-scenario memory sensitivity (`resource_evaluation/evaluate.py`, CSV) & protocol | §3.3 / §4.3 | **Merged (v2)** (PR #144) | v2 |
| 4 | Xiao Cui (`@2018cx`, USTC) | §3.3 / §4.3 KV-Cache Residency | Shared-prefix block replay (`kv_residency/replay.py`, 20-row JSONL) | — | **Merged (v2)** (PR #123) | v2 |
| 5 | Dr. Anas Bedraoui (`@AnasBedr`, UTRGV / UM6P) | §3.5 / §4.4 Failure & Missingness Bias | 5,500-run SWE-bench Verified denominator sensitivity, bounds & figures (`failure_bias/`) | §3.2 / §4.2 | **Merged (v2)** (PR #153) | v2 |
| 6 | Ihtisham Ahmad (`@theihtishaam`) | §3.6 / §4.5 Test-Integrity & Behavioral Correctness | Reproducible fixtures & harness separating test-pass rates from behavioral correctness (`test_integrity/`) | §3.5 / §4.4 | Invited / In Progress | v2 |
| 7+ | *Open* | §3.3 / §4.6 Hardware Lab | Reproducible GPU measurements (`measure_gpu.py`) & calibration | Assigned on join | Open | v2+ |
