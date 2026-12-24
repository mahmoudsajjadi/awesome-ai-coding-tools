"""Deterministic analytical KV-residency replay; no model execution required."""
import argparse
import hashlib
import json
from collections import Counter
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
SNAPSHOT = HERE.parent / "snapshot" / "models.json"
PIN = "ab6c7df7df6393f7b41559ae5028edcc0a3323986a59e5b749f34ff5a0499b27"
BLOCK, CONTEXT, N = 16, 16384, 4
GIB = 2**30
SCHEDULES = [("serial", 0), ("independent", 0),
             ("shared_4k", 4096), ("shared_8k", 8192), ("shared_12k", 12288)]


def model_presets():
    raw = SNAPSHOT.read_bytes()
    if hashlib.sha256(raw).hexdigest() != PIN:
        raise ValueError("Model architecture snapshot differs from the pinned fixture")
    return json.loads(raw)["models"]


def replay(serial, prefix):
    """Alloc/free idealized full-context sequences; reference-count shared blocks."""
    if not 0 <= prefix <= CONTEXT or prefix % BLOCK:
        raise ValueError("Prefix must be an aligned number of tokens")
    refs = Counter()
    live = {}
    peak = logical = 0

    def allocate(i):
        nonlocal peak, logical
        ids = [("prefix", j) if j < prefix // BLOCK else (i, j)
               for j in range(CONTEXT // BLOCK)]
        live[i] = ids
        refs.update(ids)
        logical += CONTEXT
        peak = max(peak, len(refs) * BLOCK)

    def release(i):
        for key in live.pop(i):
            refs[key] -= 1
            if not refs[key]:
                del refs[key]

    for i in range(N):
        allocate(i)
        if serial:
            release(i)
    for i in list(live):
        release(i)
    assert not refs and not live
    return logical, peak


def totals(model, peak):
    # Exact values before formatting; 4.5 bits per weight, FP16 KV, 20% allowance.
    weights = Fraction(str(model["params"])) * 10**9 * Fraction(9, 16)
    kv_per_token = 2 * model["layers"] * model["heads"] * model["dim"] * 2
    return weights, kv_per_token * peak, (weights + kv_per_token * peak) * Fraction(6, 5)


def rows():
    for model in model_presets():
        for schedule, prefix in SCHEDULES:
            logical, peak = replay(schedule == "serial", prefix)
            w, k, total = totals(model, peak)
            yield dict(model=model["id"], schedule=schedule,
                       sequences=N, context_tokens=CONTEXT, block_tokens=BLOCK,
                       shared_prefix_tokens=prefix, logical_tokens=logical,
                       peak_resident_tokens=peak, effective_weight_bits=4.5,
                       kv_bytes_per_element=2, overhead_fraction=0.2,
                       weight_gib=float(w / GIB), kv_gib=float(k / GIB),
                       estimated_gib=float(total / GIB),
                       fits_8_gib=total <= 8 * GIB)


def verify(records):
    models = model_presets()
    assert len(records) == len(models) * len(SCHEDULES) == 20
    assert len({(r["model"], r["schedule"]) for r in records}) == 20
    assert replay(False, 0) == (65536, 65536)
    assert replay(False, CONTEXT) == replay(True, 0) == (65536, 16384)
    for r in records:
        p = r["shared_prefix_tokens"]
        expected = CONTEXT if r["schedule"] == "serial" else N * CONTEXT - (N-1)*p
        assert r["logical_tokens"] == N * CONTEXT
        assert r["peak_resident_tokens"] == expected
    m = next(m for m in models if m["id"] == "qwen25-coder-7b")
    assert totals(m, replay(False, 5104)[1])[2] > 8 * GIB
    assert totals(m, replay(False, 5120)[1])[2] <= 8 * GIB


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check committed JSONL byte for byte")
    parser.add_argument("--output", type=Path, default=HERE / "kv_replay.jsonl")
    args = parser.parse_args()
    records = list(rows())
    verify(records)
    raw = "".join(json.dumps(r, sort_keys=True, separators=(",", ":"))+"\n" for r in records).encode()
    if args.check:
        if args.output.read_bytes() != raw:
            raise ValueError("Fixture mismatch")
    else:
        args.output.write_bytes(raw)
    print(f"{len(records)} exact replay cases; SHA-256 {hashlib.sha256(raw).hexdigest()}")


if __name__ == "__main__":
    main()
