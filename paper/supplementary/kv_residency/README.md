# Analytical KV-cache residency replay (v2)

This deterministic, synthetic schedule analysis complements the baseline memory calculator. It uses the four existing pinned Qwen2.5-Coder presets and the same 4.5-bit effective weights, FP16 KV and 20% overhead assumptions. It does not execute a model, measure a GPU, or estimate latency, task quality or billing.

Four full contexts of 16,384 tokens each arrive either serially (release each before the next arrives) or concurrently. In the concurrent cases a block-aligned prefix of 0, 4,096, 8,192 or 12,288 tokens is identical across sequences and represented by shared reference-counted 16-token blocks. All schedules allocate 65,536 logical tokens in total. We count peak unique live physical token slots; weights are counted once. This is the idealized fully resident cache, not a claim about the allocator of a particular runtime. No evictions, offloading, partial blocks or extra workspaces are modeled beyond the fixed allowance.

Run from repository root:
```sh
python paper/supplementary/kv_residency/replay.py --check
```

Omit `--check` to regenerate the 20-row JSONL from the pinned snapshot. The check validates byte identity, schedule cardinality, agreement with closed-form residency, full/no sharing extremes and the exact 7B boundary at 5,104/5,120 tokens. The preset file's SHA-256 is verified before calculation. The 5,120-token boundary is a numerical regression check, not a feasible deployment recommendation; the modeled headroom at that boundary is less than 1 MiB.

Contribution: Xiao Cui (University of Science and Technology of China, USTC). AI assistance was used for drafting the replay and manuscript text; final human review and author approval are pending.

To repeat the baseline cross-check with the existing calculator (which imports Matplotlib), from the root run:
```sh
PYTHONPATH=paper/supplementary:paper/supplementary/kv_residency python - <<'PY'
import math
import analyze
import replay
for m in replay.model_presets():
    for n in (1, 4):
        t = replay.totals(m, replay.CONTEXT * n)[2] / replay.GIB
        assert math.isclose(float(t), analyze.memory(m, c=replay.CONTEXT, seq=n)[2], rel_tol=1e-12)
print("8/8 baseline estimates agree")
PY
```
