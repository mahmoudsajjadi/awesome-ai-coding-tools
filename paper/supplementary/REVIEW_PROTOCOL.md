# Author-executed documentation review protocol (proposed extension)

Status: this is a prospective protocol, not a completed experiment. The current paper reports repository-level aggregate counts and arithmetic scenarios. Do not claim that a systematic source review was completed unless you actually carry it out.

## Scope
1. Freeze a Git revision before reviewing. Use every direct-interface entry (IDE, terminal/CLI, extension, autonomous SE) as the initial audit frame, including inactive tools; record if the official source is unavailable. This is approximately 41 entries in the displayed 112-entry snapshot, not all 112. Report the exact count after freezing. Do not select only known positive examples.
2. Make six claim-level decisions per entry: local provider support, source license, client pricing, inference pricing, telemetry disclosure, account requirement. Retain source identity, date, reviewed version and limitations. For claims with a non-binary value, use documented_yes to denote an explicitly documented value (e.g. MIT or paid) and record the value; do not interpret documented_yes as favorable.
3. Start with official documentation, release-specific source and license file, pricing page, privacy or telemetry page. Secondary sources may identify leads but should not establish documented claims. Record all relevant links in notes; use source_url for the strongest link. Save lawful source excerpts or hashes/archived URLs where permitted. Do not collect personal account information.

## Coding rules
- documented_yes: explicit positive support for binary claims, or explicit applicable value for non-binary claims. Record exact value and source.
- documented_no: official source explicitly states the feature is unsupported/not required (interpret according to claim). A missing mention is never documented_no.
- unknown: sources reviewed but claim could not be established; state search path and ambiguity in notes.
- not_applicable: explain why the field cannot meaningfully apply to the artifact.
- pending: not reviewed. Never group with documented_no or describe as unknown after completed review.

Local provider support: record named provider and interface; do not claim all features work offline or traffic is local. License: record exact software license and model license separately if relevant. Pricing: record client vs inference separately, including currency and unit; no price comparisons without equivalent scope. Telemetry disclosure: describe documentation rather than infer absence of collection. Account requirement: specify whether a particular use mode requires an account.

## Consistency and analysis
Pilot the codebook on five tools and revise definitions before completing the audit. Record any changes. For solo authorship, independently re-code a prespecified 10-entry subset on a different day without looking at the first decisions, then compare and document disagreements. This is intra-rater repeatability, not inter-rater agreement. Report missingness and separate coverage counts from yes/no claims. Use the full audit frame as denominator, show pending and unknown, report conditional proportions only with explicit denominators. Do not infer population statistics.

Use `review_sheet.py create --snapshot paper/data/snapshot --out paper/data/documentation-review.csv`. Review cells manually and run `review_sheet.py summary` on the completed worksheet. The script checks basic completeness, not truth. Reconcile disagreements, archive the final decisions and update the Methods/Results in the manuscript yourself. The draft does not automatically integrate these prospective audit results.

## Optional hardware validation (separate extension)
Use the existing V3 `measure_gpu.py` after confirming the exact runtime and model revision, quantization, actual context allocation, baseline memory, GPU, driver, other workloads and sampling interval. Record successful and failed/OOM attempts; repeat at least three times per configuration. Treat sampled whole-device memory as such. If fitting an overhead parameter, reserve separate held-out configurations; report MAE, bias and false-feasible rate. Do not combine theoretical scenarios and measured runs or claim validation from an empty registry. Document all exclusions and measurement limitations.
