"""Reproduce the manuscript's denominator sensitivity audit; no inference calls."""
from __future__ import annotations

import argparse
import csv
from decimal import Decimal
from fractions import Fraction
import hashlib
import itertools
import json
import math
import os
from pathlib import Path
import urllib.request

HERE = Path(__file__).resolve().parent
BUDGETS = tuple(map(Decimal, ("0.025", "0.05", "0.10", "0.25", "0.50", "1", "2", "5")))
EXPECTED_N = 500
EXPECTED_CONFIGS = (
    "claude-4-5-haiku-high", "claude-4-5-opus-high", "claude-4-5-sonnet-high",
    "claude-4-6-opus", "deepseek-3-2-high", "gemini-3-flash-high", "glm-5-high",
    "gpt-5-2-high", "gpt-5-mini", "kimi-k2-5-high", "minimax-2-5-high",
)


def bounds(s: int, f: int, m: int) -> tuple[Fraction, Fraction]:
    """Sharp finite-set success bounds when m outcomes are unknown."""
    if any(type(x) is not int or x < 0 for x in (s, f, m)) or s + f + m == 0:
        raise ValueError("invalid counts")
    n = s + f + m
    return Fraction(s, n), Fraction(s + m, n)


def interval_difference(a, b):
    return a[0] - b[1], a[1] - b[0]


def conditional(s, v):
    return Fraction(s, v) if v else None


def minimal_hidden_failures(s, n, comparator):
    """First integer count of masked known failures giving strict reversal."""
    if not 0 <= s <= n or n <= 0 or not 0 < comparator <= 1:
        raise ValueError("invalid fraction or counts")
    if Fraction(s, n) >= comparator or not s:
        return None
    h = math.floor(n - Fraction(s, 1) / comparator) + 1
    return h if h <= n - s else None


def load_logs(manifest, cache, download=False):
    m = json.loads(manifest.read_text())
    if tuple(x["id"] for x in m["files"]) != EXPECTED_CONFIGS:
        raise ValueError("unexpected manifest cohort")
    logs = {}
    common = None
    for item in m["files"]:
        p = cache / (item["id"] + ".json")
        if not p.exists():
            if not download:
                raise FileNotFoundError(f"{p.name}; use --download once")
            cache.mkdir(parents=True, exist_ok=True)
            with urllib.request.urlopen(item["url"], timeout=60) as response:
                data = response.read()
            if hashlib.sha256(data).hexdigest() != item["sha256"]:
                raise ValueError("download hash mismatch: " + item["id"])
            p.write_bytes(data)
        data = p.read_bytes()
        if hashlib.sha256(data).hexdigest() != item["sha256"]:
            raise ValueError("cached hash mismatch: " + item["id"])
        def unique_object(pairs):
            d = {}
            for key, value in pairs:
                if key in d:
                    raise ValueError("duplicate JSON key: " + key)
                d[key] = value
            return d
        rows = json.loads(data, parse_float=Decimal, object_pairs_hook=unique_object)
        if len(rows) != EXPECTED_N:
            raise ValueError("unexpected task count")
        if common is None:
            common = set(rows)
        if set(rows) != common:
            raise ValueError("inconsistent task roster")
        for row in rows.values():
            c = row.get("cost")
            if type(row.get("resolved")) is not bool:
                raise ValueError("unexpected unresolved outcome")
            if not isinstance(c, (Decimal, int)) or isinstance(c, bool) or not Decimal(c).is_finite() or c < 0:
                raise ValueError("unknown/invalid cost; do not impute zero")
        logs[item["id"]] = rows
    return logs


def budget_counts(logs):
    rows = []
    for cap in BUDGETS:
        for config, per_task in logs.items():
            n = len(per_task)
            v = sum(Decimal(r["cost"]) <= cap for r in per_task.values())
            s = sum(r["resolved"] and Decimal(r["cost"]) <= cap for r in per_task.values())
            rows.append({"budget_usd": str(cap), "configuration": config, "scheduled": n,
                         "within_cap": v, "success_within_cap": s,
                         "above_cap": n-v, "unconditional": float(Fraction(s,n)),
                         "conditional": float(Fraction(s,v)) if v else None})
    return rows


def rank_pairs(rows):
    summary = []
    for cap in BUDGETS:
        subset = [r for r in rows if r["budget_usd"] == str(cap)]
        strict, agrees, ties, undefined = 0, 0, 0, 0
        for a,b in itertools.combinations(subset,2):
            if not a["within_cap"] or not b["within_cap"]:
                undefined += 1
                continue
            da = Fraction(a["success_within_cap"],a["scheduled"]) - Fraction(b["success_within_cap"],b["scheduled"])
            db = Fraction(a["success_within_cap"],a["within_cap"]) - Fraction(b["success_within_cap"],b["within_cap"])
            if da * db < 0:
                strict += 1
            elif da * db > 0:
                agrees += 1
            else:
                ties += 1
        summary.append({"budget_usd": str(cap), "strict_reversals": strict,
                        "same_strict_order": agrees, "tie_in_either": ties,
                        "undefined_conditional": undefined,
                        "all_pairs": len(subset)*(len(subset)-1)//2})
    return summary


def masking_thresholds(logs):
    """Sensitivity only: remove known failures from the lower-success arm."""
    counts = {k: (sum(r["resolved"] for r in v.values()),len(v)) for k,v in logs.items()}
    result = []
    for a,b in itertools.permutations(counts,2):
        sa,n = counts[a]; sb,nb = counts[b]
        if Fraction(sa,n) >= Fraction(sb,nb):
            continue
        h = minimal_hidden_failures(sa,n,Fraction(sb,nb))
        result.append({"lower_original": a, "higher_original": b,
                       "lower_successes": sa, "higher_successes": sb, "scheduled_lower":n,
                       "minimum_failures_hidden": h, "available_failures": n-sa,
                       "fraction_failures_hidden": (h/(n-sa)) if h is not None and n>sa else None})
    return result


def synthetic_grid():
    """Explicitly hypothetical equal-ceiling count/cost control."""
    # Every scheduled trial uses at most $1; all costs known in this control.
    b = {"success":55, "failure":25, "timeout":20}
    costs_a = Decimal("0.80")*60+Decimal("0.70")*25+Decimal("1.00")*15
    costs_b = Decimal("0.65")*55+Decimal("0.60")*25+Decimal("1.00")*20
    return [{"masked_B_known_timeouts":h, "A_all":.60, "B_all":.55,
             "B_selective":float(Fraction(55,100-h)),
             "B_hypothetical_unknown_lower":.55, "B_hypothetical_unknown_upper":(55+h)/100,
             "A_cost_per_success_all":float(costs_a/60),
             "B_cost_per_success_all":float(costs_b/55),
             "B_cost_per_success_selective":float((costs_b-h)/55),
             "strict_reversal":Fraction(55,100-h)>Fraction(60,100)}
            for h in range(b["timeout"]+1)]


def csv_write(path, rows):
    with path.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        w.writeheader(); w.writerows(rows)


def plots(out, budgets, reversal, mask):
    os.environ.setdefault("SOURCE_DATE_EPOCH","1798588800")
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.size":9,"pdf.fonttype":42,"axes.spines.top":False,"axes.spines.right":False})
    fig, (a,b) = plt.subplots(1,2,figsize=(9,3.5),layout="constrained")
    x=list(range(len(BUDGETS)))
    bottom=[0]*len(x)
    for key,label,color in [
        ("strict_reversals","Reversed","#c44e52"),
        ("same_strict_order","Same order","#4c72b0"),
        ("tie_in_either","Tied","#b7b7b7"),
        ("undefined_conditional","Undefined","#e9e9e9")]:
        ys=[r[key] for r in reversal]
        a.bar(x,ys,bottom=bottom,label=label,color=color,width=.83)
        bottom=[v+w for v,w in zip(bottom,ys)]
    a.set_xticks(x,[str(k) for k in BUDGETS],rotation=45,ha="right")
    a.set(xlabel="Retrospective cost ceiling (USD)",ylabel="Configuration pairs (55 per ceiling)",title="A. Published coding-task records")
    a.legend(frameon=False,fontsize=8,loc="upper center",ncol=2,bbox_to_anchor=(.5,-.26))
    h=[r["masked_B_known_timeouts"] for r in mask]
    b.plot(h,[100*r["B_selective"] for r in mask],color="#c44e52",label="B: omit recorded timeouts")
    b.axhline(60,color="#4c72b0",label="A: all attempts")
    b.axhline(55,color="#c44e52",ls="--",label="B: all attempts")
    b.fill_between(h,55,[100*r["B_hypothetical_unknown_upper"] for r in mask],color="#c44e52",alpha=.12,label="B: if outcomes truly unknown")
    b.axvline(9,color="gray",ls=":",lw=1)
    b.set(xlabel="B timeouts hidden / hypothetically unknown",ylabel="Success (%)",title="B. Equal-ceiling analytic control",ylim=(50,77))
    b.legend(frameon=False,fontsize=8,loc="upper center",bbox_to_anchor=(.5,-.26),ncol=2)
    fig.savefig(out/"denominator_sensitivity.pdf",metadata={"Title":"Denominator sensitivity","Creator":"CodeAI Atlas reproducible analysis"})
    plt.close(fig)


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cache",type=Path,required=True); p.add_argument("--download",action="store_true")
    p.add_argument("--out",type=Path,default=HERE)
    a=p.parse_args(argv)
    logs=load_logs(HERE/"sources.json",a.cache,a.download)
    rows=budget_counts(logs); rev=rank_pairs(rows); mask=synthetic_grid(); masked=masking_thresholds(logs)
    a.out.mkdir(parents=True,exist_ok=True)
    for name, data in [("budget_counts",rows),("pairwise_reversals",rev),("failure_masking_thresholds",masked),("synthetic_control",mask)]:
        csv_write(a.out/(name+".csv"),data)
    plots(a.out,rows,rev,mask)
    summary={"configuration_count":len(logs),"tasks_each":EXPECTED_N,
             "total_task_runs":sum(map(len,logs.values())),
             "zero_cost_records":sum(r["cost"]==0 for d in logs.values() for r in d.values()),
             "all_pairs_per_budget":55,"pairwise_reversals":rev,
             "first_synthetic_reversal_hidden_timeouts":next(r["masked_B_known_timeouts"] for r in mask if r["strict_reversal"]),
             "notes":"Retrospective recorded cost, not prospective resource-matched experiment. No failure reason is inferred."}
    (a.out/"summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    print(json.dumps(summary,indent=2))


if __name__ == "__main__":
    main()
