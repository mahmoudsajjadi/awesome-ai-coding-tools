# Resource-aware evaluation: analytical sensitivity and verification (v2)

This extension complements Section 4.3 (hardware and cost scenarios) and
Section 5 (prospective benchmarking protocol). It does not execute AI agents,
measure GPUs, or estimate task resolution rates.

## Reproduction

From the repository root, with Python 3 and no third-party dependencies:

```sh
python3 paper/supplementary/resource_evaluation/evaluate.py --check
```

Omit `--check` to regenerate `memory_sensitivity.csv`. The check compares the
generated CSV byte-for-byte with the included data, verifies the frozen
architecture snapshot SHA-256 against its manifest, independently recomputes and
checks all 20 KV-residency cases, and recomputes all four synthetic cached-input
cost cases (including propagation of unknown cached-token counts). The existing
input fixtures are unchanged.

## Analysis assumptions

The input models are the four frozen dense Qwen2.5-Coder presets. Each of five
existing schedules uses four logical contexts of 16,384 tokens, 4.5 effective
weight bits, FP16 KV, and idealized block-aligned shared prefixes. The script
uses a closed-form residency calculation independent of the existing replay
implementation and tests four alternative runtime overhead allowances
(10%, 20%, 30%, 40%) for each of the 20 model-schedule pairs: 80 analytical
scenarios total. The 20% setting reproduces the original memory estimates.
The usable budget is fixed at 8 GiB. These overhead settings are illustrative,
not a measured distribution, confidence interval, or hardware calibration.

`modeled_gib` is (weight GiB + cache GiB) × (1 + overhead fraction).
`headroom_gib` is budget − modeled GiB (negative means exceeded).
`max_overhead_pct` is 100 × (budget / (weight GiB + cache GiB) − 1).
Negative thresholds indicate that no nonnegative overhead can fit the budget.
Feasibility is evaluated before rounding; the CSV displays six decimals.

At 10%, 20%, 30%, and 40% overhead, 9, 8, 7, and 7 of the 20
model-schedule pairs respectively satisfy the 8 GiB model budget.
The 7B / shared-8K case has a threshold of about 29.57% overhead:
it is estimated at 7.41 GiB at 20% and 8.03 GiB at 30%.

The arithmetic checks establish internal consistency only. The cost fixture
rates are the existing pinned illustrative rates and are not independently
validated as provider bills or current prices. No real-world success, latency,
billed cost, or equipment performance is inferred from the synthetic records.

The accompanying manuscript discussion proposes a future benchmark protocol;
it does not add measurements to the frozen benchmark registry.

Drafted with AI assistance for review by Mahmoudreza Entezami. Human review
and author approval are required before submission.
