# CodeAI Atlas data dictionary and datasheet

## Composition and sampling
The inventory is a convenience sample drawn from the existing repository, not a census, representative sample or independently gathered systematic review. One row is an exact name–URL pair, not necessarily a unique commercial product or an autonomous agent. The catalog also includes models, MCP servers, runtimes and orchestration tools. Retain original categories; use the four direct-interface categories for a separate restricted analysis. A category count is not a market share or usage statistic.

## Source files (commit-pinned on freeze)
- `tools.json`: original catalog, retained without modification.
- `evidence.json`: documentation registry, separate from general catalog labels.
- `models.json`: reviewed architecture presets; the initial four are one Qwen model family.
- `benchmarks.json`: repository measurement registry. Empty in the web preview. No performance validation is implied.
- `LICENSE.txt`: repository license at the same revision.
- `manifest.json`: Git commit, acquisition timestamp, source paths and SHA-256 hashes.

| Field | Interpretation and values |
|---|---|
| name, url | Exact source identity; join both. Renames can create unmatched records. |
| category | Original category, categorical, mutually exclusive as a stored field only. |
| description | Catalog text; not a tested claim; source raw JSON only. |
| open_source | Original true/false/null label, not independent license verification. |
| license | Original license label, not legal advice. Unknown is retained. |
| pricing | Original broad label; free/freemium/paid/unknown as recorded. Not all-in cost. |
| client_pricing, inference_pricing | Distinct fields; unknown is not free. |
| maintenance_status | Recorded state, not a measured maintenance metric. |
| last_verified | Recorded entry date or null. Absence does not imply no review ever occurred. Presence does not prove all claims reviewed. |
| metadata_origin | Explicit metadata vs unknown as recorded; not a quality score. |
| artifact_kind, model_license | Distinction between tool/model and separate model license field; null may be non-applicable. |
| source | Catalog source URL. A link alone is not claim verification. |
| local_models (evidence) | Registry assertion for a documented provider; not guarantee of offline/privacy behavior. |
| catalog_url, interface, provider | Evidence identity and scope of a particular documented integration. |
| reviewed_on, source, note (evidence) | Review date, primary URL and qualification; review source independently before publication. |
| params, layers, heads, dim | Architecture parameters: billions of parameters, layer count, KV head count, head dimension. |
| context_limit | Registry's conservative configured maximum, not necessarily theoretical model maximum. |
| model_card, config | Primary architecture sources. Preserve exact links and ideally pin upstream revision. |
| measurements | Real reviewed observations if present; the current manuscript does not analyze them. |

Analysis normalization: null/empty/unknown/none/n/a become Unknown in summary outputs; preserve raw file for precise semantics. A missing model license for a tool may be structurally non-applicable, not an information gap. Do not aggregate those labels as equivalent to missing relevant data without a scope-specific denominator.

## Generated outputs
`category_counts.csv` counts and within-catalog percentages; `catalog_analysis.csv` normalized row-level labels plus exact-join evidence; `labels_*.csv` counts of original labels; `compatibility_registry.csv` evidence records; `memory_scenarios.csv` computed weight, cache, total, and binary feasibility for 8–32 GiB budgets; `cost_scenarios.csv` hypothetical arithmetic costs; `summary.json` analysis provenance and counts. PDF/PNG figures and TeX fragments are produced from these inputs. No stochastic statistical inference is used. Values are calculated in GiB (2^30 bytes), not decimal GB.

## Reuse and limitations
Use the dataset for candidate sampling, tool discovery, metadata audit and reproducible scenario calculations. Do not use it to infer adoption, quality, privacy, guaranteed model fit, or actual spending. Inspect official sources for licensing and terms. The repository declares CC0 for curated data/documentation and MIT for code; third-party rights are not transferred. Verify any contributed content's redistribution terms. Date and archive each new release. Report corrections without silently replacing an already cited snapshot.
