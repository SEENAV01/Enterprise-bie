"""Claim reading measured apart from claim judging (Navin and Astra, 18 December 2026).

Two numbers, never mixed:
- coverage: of the lines that talk about the science (they name a species, a compartment, pH or a carrier), how many
  the reader turns into at least one claim; on the locked outputs, and how their claims are judged (supported,
  contradicted, unverified). The locked outputs are approved, so a contradicted claim there is a false accusation.
- accuracy: on a labelled set (Claude's own public sentences, tests/fixtures/claim_eval/own_set.json; never a private
  batch), whether the expected claim was read at all (extraction), and of those read, whether the outcome is right
  (verification); paired right/wrong lines are also scored strictly (the wrong one contradicted, the right one not).

    python tools/claim_eval.py [--json out.json]
"""
from __future__ import annotations

import argparse
import gzip
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT)]

from bie.brain import gyaan  # noqa: E402

OWN = ROOT / "tests" / "fixtures" / "claim_eval" / "own_set.json"
PASSED = ROOT / "tests" / "fixtures" / "passed_outputs"
SCIENCE = re.compile(r"(?i)H\s*⁺|\bprotons?\b|\belectrons?\b|\bpH\b|\blumen\b|\bstroma\b|\bmatrix\b|intermembrane|"
                     r"atp\s+synthase|\bPQ\b|plastoquinone|\bNADPH?\b")


def texts(value):
    if isinstance(value, dict):
        for v in value.values():
            yield from texts(v)
    elif isinstance(value, list):
        for v in value:
            yield from texts(v)
    elif isinstance(value, str):
        yield value


def coverage(folder: Path = PASSED) -> dict:
    lines = read = 0
    outcome, relation, contradicted = Counter(), Counter(), []
    for p in sorted(folder.rglob("*.json.gz")):
        for t in texts(json.load(gzip.open(p, "rt"))):
            if len(t) >= 400 or not SCIENCE.search(t):
                continue
            lines += 1
            got = gyaan.outcomes(t)
            read += bool(got)
            for claim, o, why in got:
                outcome[o] += 1
                relation[claim["relation"]] += 1
                if o == gyaan.CONTRADICTED:
                    contradicted.append({"file": p.name, "words": t[:160], "why": why})
    return {"science_lines": lines, "lines_with_a_claim": read, "coverage": round(read / lines, 4) if lines else None,
            "outcomes": dict(outcome), "relations": dict(relation), "false_contradictions": contradicted[:20],
            "false_contradiction_count": len(contradicted)}


def accuracy(path: Path = OWN) -> dict:
    items = json.loads(path.read_text(encoding="utf-8"))["items"]
    rows, confusion = [], Counter()
    for it in items:
        got = [(c, o) for c, o, _ in gyaan.outcomes(it["text"]) if c["relation"] == it["relation"]]
        outcome = (gyaan.CONTRADICTED if any(o == gyaan.CONTRADICTED for _, o in got) else
                   gyaan.SUPPORTED if any(o == gyaan.SUPPORTED for _, o in got) else
                   gyaan.UNVERIFIED if got else None)
        rows.append({"pair": it.get("pair"), "expect": it["expect"], "read": bool(got), "outcome": outcome})
        confusion[f"{it['expect']}→{outcome or 'not read'}"] += 1
    decidable = [r for r in rows if r["expect"] != gyaan.UNVERIFIED]
    read = [r for r in decidable if r["read"]]
    pairs = {}
    for r in rows:
        if r["pair"]:
            pairs.setdefault(r["pair"], {})[r["expect"]] = r["outcome"]
    strict = sum(1 for v in pairs.values() if v.get(gyaan.CONTRADICTED) == gyaan.CONTRADICTED and
                 v.get(gyaan.SUPPORTED) != gyaan.CONTRADICTED)
    return {"items": len(rows), "extraction": f"{len(read)}/{len(decidable)}",
            "verification_when_read": f"{sum(r['outcome'] == r['expect'] for r in read)}/{len(read)}",
            "overall": f"{sum(r['outcome'] == r['expect'] for r in rows)}/{len(rows)}",
            "strict_pairs": f"{strict}/{len(pairs)}",
            "false_contradictions": sum(1 for r in rows if r["expect"] != gyaan.CONTRADICTED and
                                        r["outcome"] == gyaan.CONTRADICTED),
            "unverified_kept_apart": f"{sum(1 for r in rows if r['expect'] == gyaan.UNVERIFIED and r['outcome'] in (gyaan.UNVERIFIED, None))}"
                                     f"/{sum(1 for r in rows if r['expect'] == gyaan.UNVERIFIED)}",
            "confusion": dict(confusion)}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    report = {"schema": "bie.claim-eval/1", "coverage_on_locked_outputs": coverage(), "accuracy_on_own_set": accuracy()}
    text = json.dumps(report, ensure_ascii=False, indent=1)
    if a.json:
        Path(a.json).write_text(text, encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
