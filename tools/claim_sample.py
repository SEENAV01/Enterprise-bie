"""A small, seeded sample of science lines from the locked outputs for an independent annotator, so the claim
reader's recall can be measured on a denominator it did not choose (Astra, 18 December 2026: 126 of 8,171 lines with a
claim is coverage, not recall; silent lines must be in the sample).

    python tools/claim_sample.py --write          # tests/fixtures/claim_eval/recall_sample.json (lines only)
    python tools/claim_sample.py --score FILE     # recall from the annotator's filled copy

The sample shows the annotator nothing of what the reader says about a line. For each line the annotator lists the
checkable scientific claims, each with one relation from RELATIONS and its words, writes the minutes spent, and signs.

Two measures, kept apart (Astra, 18 December 2026: one extracted movement got credit for two distinct movements):
- relation presence (the first, weaker measure): a claim counts if the reader made any record of its relation on
  that line;
- one-to-one: a record matches a claim only if their relation agrees and every place, thing, carrier, process and
  value the record names is in the claim's words; each record matches at most one claim and each claim at most one
  record (a maximum matching). A record of the claim's relation whose slots cannot be compared is "unresolved", never
  credited. Precision is matched records over all records on the sampled lines. Claims whose relation the reader has
  no frame for ("other") are counted apart as out of scope.
Silent lines with claims count as misses; lines without a checkable claim are kept apart.
"""
from __future__ import annotations

import argparse
import gzip
import json
import random
import re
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


def sample(size: int = SIZE, seed: int = SEED, exclude: tuple = ()) -> list:
    lines = [x for x in science_lines() if x["line"] not in set(exclude)]
    picked = random.Random(seed).sample(lines, min(size, len(lines)))
    return [dict(n=i + 1, **x, claims=[], minutes=None) for i, x in enumerate(picked)]


SLOTS = ("thing", "frm", "to", "place", "other", "process", "what", "site")


def _named(record: dict) -> list:
    """The names a record commits to: places, things, carriers, the process, and a value it states."""
    out = [str(record[k]) for k in SLOTS if record.get(k) not in (None, "")]
    if record.get("value") is not None and record.get("relation") in ("count", "log"):
        out.append(str(record["value"]))
    return out


def _says(claim_text: str, name: str):
    """True if the claim's words name this, False if they plainly do not, None if it cannot be told."""
    ids = {eid for _, eid in gyaan._mentions(claim_text)}
    if name in ids:
        return True
    words = name.replace("_", " ").lower()
    if re.search(r"(?<![\w])" + re.escape(words) + r"(?![\w])", claim_text.lower()):
        return True
    known = name in gyaan.NAMES or name in gyaan.COMPARTMENT.values()
    return None if (known and not ids) else False       # a known name the claim's words may say another way


def _matches(record: dict, claim: dict):
    if record.get("relation") != claim.get("relation"):
        return False
    verdicts = [_says(str(claim.get("claim") or ""), n) for n in _named(record)]
    if not verdicts:
        return None
    if any(v is False for v in verdicts):
        return False
    return True if all(v is True for v in verdicts) else None


def _max_matching(edges: dict) -> dict:
    """{claim index: record index}: a maximum one-to-one matching (augmenting paths)."""
    owner = {}

    def take(c, seen):
        for r in edges.get(c, []):
            if r in seen:
                continue
            seen.add(r)
            if r not in owner or take(owner[r], seen):
                owner[r] = c
                return True
        return False
    for c in edges:
        take(c, set())
    return {c: r for r, c in owner.items()}


def one_to_one(filled: list) -> dict:
    annotated = matched = unresolved = out_of_scope = records = 0
    by = {r: [0, 0] for r in RELATIONS}
    for row in filled:
        recs = [dict(c) for c in gyaan.read(row["line"])]
        claims = row.get("claims") or []
        records += len(recs)
        edges, maybe = {}, set()
        for ci, c in enumerate(claims):
            for ri, r in enumerate(recs):
                m = _matches(r, c)
                if m is True:
                    edges.setdefault(ci, []).append(ri)
                elif m is None:
                    maybe.add(ci)
        got = _max_matching(edges)
        for ci, c in enumerate(claims):
            rel = c.get("relation") if c.get("relation") in RELATIONS else "other"
            annotated += 1
            by[rel][0] += 1
            out_of_scope += rel == "other"
            if ci in got:
                matched += 1
                by[rel][1] += 1
            elif ci in maybe:
                unresolved += 1
    in_scope = annotated - out_of_scope
    return {"claims_annotated": annotated, "in_scope": in_scope, "out_of_scope": out_of_scope,
            "matched": matched, "unresolved": unresolved, "missed": annotated - matched - unresolved,
            "recall_whole_sample": round(matched / annotated, 3) if annotated else None,
            "recall_in_scope": round(matched / in_scope, 3) if in_scope else None,
            "records_on_sample": records, "precision": round(matched / records, 3) if records else None,
            "by_relation": {k: f"{v[1]}/{v[0]}" for k, v in by.items() if v[0]}}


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
            "claims_annotated": annotated, "annotation_minutes": minutes,
            "relation_presence": {"claims_matched": matched,                # the first, weaker measure, kept apart
                                  "recall": round(matched / annotated, 3) if annotated else None,
                                  "by_relation": {k: f"{v[1]}/{v[0]}" for k, v in by.items() if v[0]}},
            "one_to_one": one_to_one(filled)} | _headline(one_to_one(filled))


def _headline(strict: dict) -> dict:
    """The headline numbers are the one-to-one ones (the old field names now carry the corrected measure)."""
    return {"claims_matched": strict["matched"], "recall": strict["recall_whole_sample"]}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--write", action="store_true")
    g.add_argument("--score")
    ap.add_argument("--seed", type=int, default=SEED)
    ap.add_argument("--exclude", nargs="*", default=[], help="earlier samples whose lines are never drawn again")
    ap.add_argument("--out", default=str(SAMPLE))
    a = ap.parse_args(argv)
    if a.write:
        seen = tuple(r["line"] for f in a.exclude for r in json.loads(Path(f).read_text(encoding="utf-8"))["rows"])
        rows = sample(seed=a.seed, exclude=seen)
        out = Path(a.out)
        out.write_text(json.dumps({"about": __doc__.split("\n\n")[0], "relations": RELATIONS, "seed": a.seed,
                                   "excluded_samples": [Path(f).name for f in a.exclude], "annotator": "",
                                   "rows": rows}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"{len(rows)} lines written to {out}")
        return 0
    print(json.dumps(score(json.loads(Path(a.score).read_text(encoding="utf-8"))["rows"]), indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
