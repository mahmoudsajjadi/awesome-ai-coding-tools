"""Independent cross-review of the frozen v1 catalog (Methods 3.2, Results 4.2)."""
import argparse
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIRECT = {"Standalone Agentic IDEs","Terminal & CLI Pair Programmers",
          "1-Click Editor Extensions","Autonomous Software Engineers (SWE-bench)"}

def unknown(v):
    return v is None or str(v).strip().lower() in {"","unknown","none","null","n/a"}

def audit(p):
    manifest=json.loads((p/"manifest.json").read_text())
    for name, rec in manifest["files"].items():
        if hashlib.sha256((p/name).read_bytes()).hexdigest()!=rec["sha256"]:
            raise ValueError("snapshot hash mismatch: "+name)
    catalog=json.loads((p/"tools.json").read_text())
    tools=catalog["tools"]; evidence=json.loads((p/"evidence.json").read_text())["tools"]
    keys={(t["name"],t["url"]) for t in tools}
    ekeys={(e["name"],e["catalog_url"]) for e in evidence}
    if len(keys)!=len(tools) or len(ekeys)!=len(evidence) or catalog["toolCount"]!=len(tools):
        raise ValueError("duplicate exact identity or count mismatch")
    direct={(t["name"],t["url"]) for t in tools if t["category"] in DIRECT}
    models=[t for t in tools if t.get("artifact_kind")=="model"]
    other=[t for t in tools if t.get("artifact_kind")!="model"]
    affirmative={(e["name"],e["catalog_url"]) for e in evidence if e.get("local_models") is True}
    return {"snapshot_commit":manifest["commit"],"hashes_checked":len(manifest["files"]),
            "catalog_rows":len(tools),"direct_interface_rows":len(direct),
            "evidence_records":len(evidence),"matched_evidence_records":len(ekeys&keys),
            "direct_interface_affirmative_local_records":len(affirmative&direct),
            "missing_verification_dates":sum(unknown(t.get("last_verified")) for t in tools),
            "unknown_client_price":sum(unknown(t.get("client_pricing")) for t in tools),
            "unknown_inference_price":sum(unknown(t.get("inference_pricing")) for t in tools),
            "model_rows":len(models),"model_rows_unknown_model_license":sum(unknown(t.get("model_license")) for t in models),
            "non_model_rows":len(other),"non_model_rows_unknown_model_license":sum(unknown(t.get("model_license")) for t in other)}

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--snapshot",type=Path,default=HERE.parent/"snapshot")
    p.add_argument("--out",type=Path,default=HERE/"catalog_cross_review.json")
    a=p.parse_args();r=audit(a.snapshot);a.out.write_text(json.dumps(r,indent=2)+"\n");print(json.dumps(r,indent=2))
