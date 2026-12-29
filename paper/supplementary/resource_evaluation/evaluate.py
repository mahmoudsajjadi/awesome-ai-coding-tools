#!/usr/bin/env python3
"""Reproduce analytical memory sensitivity and check existing synthetic fixtures.

No model/API execution, GPU measurement, or external dependencies are required.
"""
import argparse
import csv
import hashlib
import io
import json
import math
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
SUPPLEMENTARY = HERE.parent
SNAPSHOT = SUPPLEMENTARY / "snapshot"
OUTPUT = HERE / "memory_sensitivity.csv"
BUDGET = Fraction(8)
OVERHEADS = (10, 20, 30, 40)
SCHEDULES = {
    "serial": 0,
    "independent": 0,
    "shared_4k": 4096,
    "shared_8k": 8192,
    "shared_12k": 12288,
}
GIB = 2**30


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def fraction(value):
    return Fraction(str(value))


def rounded(value):
    return f"{float(value):.6f}"


def close(actual, expected):
    return math.isclose(float(actual), float(expected), rel_tol=1e-12, abs_tol=1e-12)


def memory_components(model, resident_tokens):
    """Use the frozen architecture and the manuscript's 4.5-bit/FP16 assumptions."""
    weight = fraction(model["params"]) * 10**9 * Fraction(9, 16) / GIB
    kv = (2 * model["layers"] * model["heads"] * model["dim"] *
          resident_tokens * 2) / Fraction(GIB)
    return weight, kv


def memory_rows():
    manifest = json.loads((SNAPSHOT / "manifest.json").read_text())
    raw_models = (SNAPSHOT / "models.json").read_bytes()
    require(hashlib.sha256(raw_models).hexdigest() ==
            manifest["files"]["models.json"]["sha256"], "Model snapshot hash mismatch")
    models = {m["id"]: m for m in json.loads(raw_models)["models"]}
    require(len(models) == 4, "Expected four frozen architecture presets")
    fixture = read_jsonl(SUPPLEMENTARY / "kv_residency" / "kv_replay.jsonl")
    seen = set()
    rows = []
    for entry in fixture:
        model_id, schedule = entry["model"], entry["schedule"]
        key = model_id, schedule
        require(model_id in models and schedule in SCHEDULES and key not in seen,
                f"Unexpected/duplicate fixture entry: {key}")
        seen.add(key)
        require(entry["context_tokens"] == 16384 and entry["sequences"] == 4 and
                entry["block_tokens"] == 16 and
                entry["shared_prefix_tokens"] == SCHEDULES[schedule] and
                entry["effective_weight_bits"] == 4.5 and
                entry["kv_bytes_per_element"] == 2 and
                entry["overhead_fraction"] == 0.2,
                f"Unexpected fixture assumptions: {key}")
        context, sequences = entry["context_tokens"], entry["sequences"]
        resident = (context if schedule == "serial" else
                    sequences * context - (sequences - 1) * SCHEDULES[schedule])
        require(entry["logical_tokens"] == sequences * context and
                entry["peak_resident_tokens"] == resident, f"Residency mismatch: {key}")
        weight, kv = memory_components(models[model_id], resident)
        base = weight + kv
        reference = base * Fraction(6, 5)
        require(close(weight, entry["weight_gib"]) and close(kv, entry["kv_gib"]) and
                close(reference, entry["estimated_gib"]) and
                (reference <= BUDGET) == entry["fits_8_gib"],
                f"Baseline memory or feasibility mismatch: {key}")

        # Negative maximum overhead means even zero overhead exceeds the budget.
        maximum = 100 * (BUDGET / base - 1)
        for overhead in OVERHEADS:
            total = base * (1 + Fraction(overhead, 100))
            rows.append({
                "model": model_id,
                "schedule": schedule,
                "budget_gib": int(BUDGET),
                "overhead_pct": overhead,
                "modeled_gib": rounded(total),
                "headroom_gib": rounded(BUDGET - total),
                "fits_budget": str(total <= BUDGET).lower(),
                "max_overhead_pct": rounded(maximum),
            })
    require(seen == {(m, s) for m in models for s in SCHEDULES},
            "Missing memory fixture case")
    require(len(rows) == 80, "Expected 80 overhead sensitivity scenarios")
    return rows, len(seen)


def check_cost_fixture():
    """Independently recalculate all four cached-input cost fixture expectations."""
    records = read_jsonl(SUPPLEMENTARY / "cached_prefix_cost.jsonl")
    observed = set()
    for record in records:
        case = record["case"]
        require(case not in observed and record["synthetic"] is True and
                record["cost_usd"] is None, f"Unexpected cost fixture: {case}")
        observed.add(case)
        calls, price = record["calls"], record["usd_per_million"]
        total_input = sum(c["prompt_tokens"] for c in calls)
        total_output = sum(c["completion_tokens"] for c in calls)
        require(total_input == 12288 and total_output == 2048 and
                total_input + total_output == record["expected"]["total_tokens"],
                f"Token budget mismatch: {case}")
        estimate = None
        for call in calls:
            h = call["cached_prompt_tokens"]
            require(h is None or 0 <= h <= call["prompt_tokens"],
                    f"Invalid cached count: {case}")
        if all(c["cached_prompt_tokens"] is not None for c in calls):
            cached = sum(c["cached_prompt_tokens"] for c in calls)
            estimate = ((total_input - cached) * fraction(price["input"]) +
                        cached * fraction(price["cached"]) +
                        total_output * fraction(price["output"])) / 10**6
        expected = record["expected"]
        if estimate is None:
            require(expected["estimated_usd"] is None and
                    expected["whole_attempts_under_one_usd"] is None,
                    f"Missing cached count must propagate: {case}")
        else:
            require(estimate > 0 and estimate == fraction(expected["estimated_usd"]) and
                    int(1 / estimate) == expected["whole_attempts_under_one_usd"],
                    f"Cost or budget mismatch: {case}")
    require(observed == {"single_cold", "three_cold", "three_warm", "cache_unreported"},
            "Missing or unexpected cost fixture")
    return len(observed)


def csv_bytes(rows):
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buffer.getvalue().encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true",
                        help="Check the committed sensitivity CSV byte for byte")
    args = parser.parse_args()
    rows, memory_count = memory_rows()
    cost_count = check_cost_fixture()
    data = csv_bytes(rows)
    if args.check:
        require(OUTPUT.read_bytes() == data, "Sensitivity CSV does not match reproduction")
    else:
        OUTPUT.write_bytes(data)
    print(f"{memory_count}/{memory_count} memory fixture cases checked")
    print(f"{cost_count}/{cost_count} cost fixture cases checked")
    print(f"{len(rows)} analytical sensitivity scenarios; "
          f"SHA-256 {hashlib.sha256(data).hexdigest()}")
    for overhead in OVERHEADS:
        fits = sum(row["fits_budget"] == "true" for row in rows
                   if row["overhead_pct"] == overhead)
        print(f"Overhead {overhead}%: {fits}/{memory_count} modeled cases fit 8 GiB")


if __name__ == "__main__":
    main()
