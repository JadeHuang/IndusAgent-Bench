"""Offline evaluator self-test. Does not parse or execute ST."""
from pathlib import Path
import json
import platform

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "datasets/dev/plc-count-001.jsonl"
MUTANTS = {"level": "held", "reset_forgets": "reset-held",
           "cold_edge": "startup-held", "count_before_reset": "reset-wins"}

def replay(case, mode):
    previous = False
    initialized = False
    count = 0
    out = []
    for done, reset in zip(case["done"], case["reset"], strict=True):
        edge = done and not previous and (initialized or mode == "cold_edge")
        if mode == "level":
            edge = initialized and done
        if reset and not (mode == "count_before_reset" and edge):
            count = 0
        elif edge:
            count += 1
        previous = False if reset and mode == "reset_forgets" else bool(done)
        initialized = True
        out.append(count)
    return out

def main():
    cases = [json.loads(line) for line in DATA.read_text(encoding="utf-8").splitlines()]
    if not cases or len({c["id"] for c in cases}) != len(cases):
        raise ValueError("Missing or repeated fixture IDs")
    for c in cases:
        if len({len(c[k]) for k in ("done", "reset", "expected")}) != 1 or not c["done"]:
            raise ValueError(c["id"] + ": invalid lengths")
        if any(type(x) is not int or x not in (0, 1) for k in ("done", "reset") for x in c[k]):
            raise ValueError(c["id"] + ": non-binary input")
        if any(type(x) is not int or x < 0 for x in c["expected"]):
            raise ValueError(c["id"] + ": invalid expected count")
    report = {"mode":"python_trace_self_test", "python":platform.python_version(),
              "st_executed":False, "reference":[], "negative_controls":[]}
    by_id = {c["id"]:c for c in cases}
    ok = True
    for c in cases:
        actual = replay(c, "reference")
        matches = actual == c["expected"]
        report["reference"].append({"id":c["id"],"actual":actual,"expected":c["expected"],"matches":matches})
        ok = ok and matches
    for mode, intended in MUTANTS.items():
        c = by_id[intended]
        actual = replay(c, mode)
        rejected = actual != c["expected"]
        report["negative_controls"].append({"mutant":mode,"id":intended,"actual":actual,"expected":c["expected"],"rejected":rejected})
        ok = ok and rejected
    report["ok"] = ok
    print(json.dumps(report, indent=2))
    return 0 if ok else 1

if __name__ == "__main__":
    raise SystemExit(main())

