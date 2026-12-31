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
- one-to-one by meaning (tools/claim_meaning.py): a record matches a claim only if both state one proposition, slot by
  slot (ordered endpoints, the thing, the carrier, polarity, comparison direction and measured quantity, charge sign,
  numbers and units, 2 and 2.0 alike); each record matches at most one claim and each claim at most one record (a
  maximum matching). Where a slot one side states cannot be read on the other, the claim is "unresolved", counted
  apart and never credited. A claim may carry a structured "target" in place of being read from its words. Precision
  is matched records over all records on the sampled lines.
The annotator's relation label makes a claim a relation-labelled candidate, not a supported one; "frame_supported"
counts the claims whose predicate, object and unit the reader has a frame for (claim_meaning.supported, defined before
any held-out testing). "labelled_other" is a taxonomy count, not a count of what the reader cannot reason about.
Silent lines with claims count as misses; lines without a checkable claim are kept apart.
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
import claim_meaning  # noqa: E402
from claim_eval import PASSED, SCIENCE, texts  # noqa: E402

SAMPLE = ROOT / "tests" / "fixtures" / "claim_eval" / "recall_sample.json"
RELATIONS = ("move", "compare", "partition", "charge", "log", "order", "site", "count", "other")
SEED, SIZE = 20261218, 60
BAAD = ("photosynthesis-11.7.2-bi7i.json.gz",)       # locked after the samples were drawn (18 December 2026): a seeded sample is drawn again from the outputs there were then, or it is another sample


def science_lines(folder: Path = PASSED) -> list:
    seen, out = set(), []
    for p in sorted(q for q in folder.rglob("*.json.gz") if q.name not in BAAD):
        for t in texts(json.load(gzip.open(p, "rt"))):
            if len(t) < 400 and SCIENCE.search(t) and t not in seen:
                seen.add(t)
                out.append({"file": p.name, "line": t})
    return out


def sample(size: int = SIZE, seed: int = SEED, exclude: tuple = ()) -> list:
    lines = [x for x in science_lines() if x["line"] not in set(exclude)]
    picked = random.Random(seed).sample(lines, min(size, len(lines)))
    return [dict(n=i + 1, **x, claims=[], minutes=None) for i, x in enumerate(picked)]


def _matches(record: dict, claim: dict):
    """True, False or None (unresolved): whether a reader record states the annotated claim's proposition."""
    return claim_meaning.agree(claim_meaning.of_record(record), claim_meaning.proposition(claim))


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
    annotated = matched = unresolved = other = records = supported = matched_supported = 0
    by = {r: [0, 0] for r in RELATIONS}
    for row in filled:
        recs = [claim_meaning.of_record(dict(c)) for c in gyaan.read(row["line"])]
        claims = row.get("claims") or []
        props = [claim_meaning.proposition(c) for c in claims]
        records += len(recs)
        edges, maybe = {}, set()
        for ci, p in enumerate(props):
            for ri, r in enumerate(recs):
                m = claim_meaning.agree(r, p)
                if m is True:
                    edges.setdefault(ci, []).append(ri)
                elif m is None:
                    maybe.add(ci)
        got = _max_matching(edges)
        for ci, c in enumerate(claims):
            rel = c.get("relation") if c.get("relation") in RELATIONS else "other"
            annotated += 1
            by[rel][0] += 1
            other += rel == "other"
            sup = claim_meaning.supported(props[ci])
            supported += sup
            if ci in got:
                matched += 1
                matched_supported += sup
                by[rel][1] += 1
            elif ci in maybe:
                unresolved += 1
    labelled = annotated - other
    ratio = lambda a, b: round(a / b, 3) if b else None
    return {"claims_annotated": annotated, "relation_labelled_candidates": labelled, "labelled_other": other,
            "frame_supported": supported, "matched": matched, "unresolved": unresolved,
            "missed": annotated - matched - unresolved,
            "recall_whole_sample": ratio(matched, annotated),
            "recall_relation_labelled": ratio(matched, labelled),
            "recall_frame_supported": ratio(matched_supported, supported),
            "records_on_sample": records, "precision": ratio(matched, records),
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
