# Community hardware lab

The lab records sampled whole-GPU memory, not a process-specific allocation or coding accuracy benchmark. No synthetic values belong in the published dataset.

## Collect

From the repository root, check `nvidia-smi`, the exact model revision, quantization and runtime version. Configure the context limit in the runtime itself; the collector does not set it. Isolate other workloads, record warm/cold state, and run at least three repeats with distinct output directories.

```bash
python scripts/growth/measure_gpu.py --gpu 0 --model YOUR_MODEL --quantization YOUR_QUANT --runtime ollama --runtime-version YOUR_VERSION --context 4096 --state cold --output ../gpu-runs/run-01 -- ollama run YOUR_MODEL "Explain binary search in 150 words."
python scripts/growth/report_gpu.py ../gpu-runs --output ../gpu-review.csv
```

Review the raw `samples.csv` and `result.json`. Sampling may miss short peaks; server processes may retain memory after inference; idle and workload must be comparable. A configured context limit is not a measured token count.

## Submit and publish

Open a Hardware measurement issue. Include exact model revision, non-sensitive reproducible workload, operating system, runtime configuration, evidence links and limitations. Keep raw private files outside this repository. Only after human review, copy the successful result fields into `docs/growth/benchmarks.json` under `measurements`, adding a unique `id`, `model_revision`, `workload`, `reviewed_by`, `reviewed_on` (YYYY-MM-DD) and HTTPS `evidence_url`. Do not publish failures as completed results. Review evidence manually; the validator cannot determine truth or independent replication.

Run `python scripts/growth/v3_data.py`. Commit the reviewed data via a PR. The lab page reads the JSON directly, so no separate rebuild is needed for measurements.
