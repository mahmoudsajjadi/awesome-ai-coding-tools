# Denominator sensitivity and failure-handling audit

This contribution supports CodeAI Atlas sections 3.5 and 4.4, with a separate cross-review of 3.2 and 4.2.

## Reproduce

Python 3.10+ and Matplotlib (tested with Python 3.12, Matplotlib 3.10.8); no model calls, GPU, or credentials needed. The source manifest pins eleven public SWE-bench Verified per-instance result files at commit `40f164d5b8f1d249bf95a6df8b74b577fd8e519d`. The input cohort is all directory names beginning `20260217_mini-v2.0.0_` at that revision, not a selection based on observed results. Each has one record for each of the same 500 task IDs. Raw benchmark records are not redistributed in this contribution.

From the repository root:

```bash
python -m pip install matplotlib
export PYTHONDONTWRITEBYTECODE=1
python paper/supplementary/failure_bias/analyze.py --cache /tmp/atlas-swe --download
python paper/supplementary/failure_bias/audit_catalog.py
python -m unittest discover -s paper/supplementary/failure_bias -v
```

After the initial download, omit `--download` for offline reproduction with the hash-verified cache. Use `--out /tmp/reproduced` for comparison without overwriting committed outputs. Source snapshots are independently validated against SHA-256. All count/ordering calculations use exact integer ratios and decimal comparisons; no statistical inference or p-values are claimed. The PDF is produced by Matplotlib with a fixed epoch (binary identity can depend on library/font version).

## Outputs

- `budget_counts.csv`: eight fixed retrospective recorded-cost ceilings, 11 configurations each. The full roster is the denominator for `unconditional`; `conditional` excludes records above the ceiling, and is blank if there are no remaining records.
- `pairwise_reversals.csv`: all 55 unordered pairs per ceiling, disjoint categories strict reversal, same strict order, tie in either rate, or undefined conditional rate.
- `failure_masking_thresholds.csv`: exact smallest number of deliberately masked **known** failures needed to reverse each strictly ordered original success-rate comparison. This is sensitivity analysis, not a missingness audit of the source records.
- `synthetic_control.csv`: 21 hypothetical equal-ceiling scenarios; explicitly not empirical observations.
- `summary.json` and `denominator_sensitivity.pdf`: aggregate checks and manuscript figure.
- `catalog_cross_review.json`: independently re-counted frozen CodeAI Atlas metadata/evidence coverage.

## Interpretation and limits

The public SWE-bench records expose a resolved boolean, reported cost, and API call count, but no reason-coded failure status. All 5,500 costs and booleans were present. The two zero-cost non-resolutions are retained as reported; their cause is unknown. A prospective run with a stopping rule at a particular currency ceiling could behave differently. The reported cost of a completed run exceeding the ceiling does not provide the intermediate success history or spending at forced interruption. The present comparison is therefore a **retrospective denominator diagnostic**, not a new matched-compute evaluation, calibrated prediction, or accusation that any source benchmark performed selective reporting.

The analytic control distinguishes observed unsuccessful timeouts from genuinely unknown outcomes. In the latter case sharp finite-population bounds make no missing-at-random assumption; they are not confidence intervals. If a future evaluator records incomplete cost telemetry, it should retain that missingness and not compute an identified cost-per-success ratio by zero imputation.

## Cross-review (requested sections 3.2 and 4.2)

The snapshot manifest was verified independently against all five frozen hashes, and the raw catalog and compatibility records were re-counted without importing the manuscript's original summarizer. The two reported counts (5 evidence records, 112 missing entry dates) are reproduced. All five records match the exact name–URL identity; 5 of 41 direct-interface entries have affirmative local-provider evidence. These are source-record coverage counts only. All 112 client pricing and inference pricing fields are unknown despite general pricing labels. All 8 model entries have recorded model licenses, whereas 104 non-model entries carry null model-license fields; this structural non-applicability should not be counted as missing model licenses. The linked external documentation was not independently re-reviewed here, so no new claim-level verification is asserted. Suggested scope-specific language is incorporated into sections 3.2 and 4.2. The prospective review protocol references an old snapshot path; the correct current path is `paper/supplementary/snapshot`.

## Contributor

Anas Bedraoui — Human Genetics Department, College of Sciences, University of Texas Rio Grande Valley, Brownsville, TX, USA. ORCID: 0000-0003-4069-5575.

AI assistance was used for the analysis implementation and drafting; final authorship and manuscript approval remain with the human contributors. No new inference or hardware measurements were performed.
