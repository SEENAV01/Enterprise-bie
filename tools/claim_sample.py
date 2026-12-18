"""A small, seeded sample of science lines from the locked outputs for an independent annotator, so the claim
reader's recall can be measured on a denominator it did not choose (Astra, 18 December 2026: 126 of 8,171 lines with a
claim is coverage, not recall; silent lines must be in the sample).

    python tools/claim_sample.py --write          # tests/fixtures/claim_eval/recall_sample.json (lines only)
    python tools/claim_sample.py --score FILE     # recall from the annotator's filled copy

The sample shows the annotator nothing of what the reader says about a line. For each line the annotator lists the
checkable scientific claims, each with one relation from RELATIONS, writes the minutes spent, and signs. Recall is
the share of annotated claims for which the reader made a record of the same relation on that line; silent lines with
claims count as misses, and lines without a checkable claim are kept apart.
"""
from __future__ import annotations

import argparse
import gzip
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

from bie.brain import gyaan  # noqa: E402
from claim_eval import PASSED, SCIENCE, texts  # noqa: E402

SAMPLE = ROOT / "tests" / "fixtures" / "claim_eval" / "recall_sample.json"
RELATIONS = ("move", "compare", "partition", "charge", "log", "order", "site", "count", "other")
SEED, SIZE = 20261218, 60


def science_lines(folder: Path = PASSED) -> list:
    seen, out = set(), []
    for p in sorted(folder.rglob("*.json.gz")):
        for t in texts(json.load(gzip.open(p, "rt"))):
            if len(t) < 400 and SCIENCE.search(t) and t not in seen:
                seen.add(t)
                out.append({"file": p.name, "line": t})
    return out


def sample(size: int = SIZE, seed: int = SEED) -> list:
    lines = science_lines()
    picked = random.Random(seed).sample(lines, min(size, len(lines)))
    return [dict(n=i + 1, **x, claims=[], minutes=None) for i, x in enumerate(picked)]


def score(filled: list) -> dict:
    annotated = matched = with_claims = silent_with_claims = 0
    by = {r: [0, 0] for r in RELATIONS}
    minutes = 0.0
    for row in filled:
        records = {c["relation"] for c in gyaan.read(row["line"])}
        claims = row.get("claims") or []
        minutes += float(row.get("minutes") or 0)
        if claims:
            with_claims += 1
            silent_with_claims += not records
        for c in claims:
            rel = c.get("relation") if c.get("relation") in RELATIONS else "other"
            annotated += 1
            by[rel][0] += 1
            if rel in records:
                matched += 1
                by[rel][1] += 1
    return {"lines": len(filled), "lines_with_claims": with_claims, "silent_lines_with_claims": silent_with_claims,
            "claims_annotated": annotated, "claims_matched": matched,
            "recall": round(matched / annotated, 3) if annotated else None,
            "by_relation": {k: f"{v[1]}/{v[0]}" for k, v in by.items() if v[0]},
            "annotation_minutes": minutes}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--write", action="store_true")
    g.add_argument("--score")
    a = ap.parse_args(argv)
    if a.write:
        rows = sample()
        SAMPLE.write_text(json.dumps({"about": __doc__.split("\n\n")[0], "relations": RELATIONS, "seed": SEED,
                                      "annotator": "", "rows": rows}, ensure_ascii=False, indent=1) + "\n",
                          encoding="utf-8")
        print(f"{len(rows)} lines written to {SAMPLE.relative_to(ROOT)}")
        return 0
    print(json.dumps(score(json.loads(Path(a.score).read_text(encoding="utf-8"))["rows"]), indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
