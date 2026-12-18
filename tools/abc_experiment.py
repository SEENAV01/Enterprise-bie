"""The three-approach experiment, run 1, on public development material (Navin, 18 December 2026: A the existing
deterministic extraction, B structured claims written during production, C an independent check of the final narration,
and B with C; the same concepts and sources for all; scientific quality, coverage, false approvals, false alarms,
unresolved cases, review effort, tokens, time and cost).

    python tools/abc_experiment.py prepare --script SCRIPT.json --out DIR     # cases.json and the reviewer's variants
    python tools/abc_experiment.py score --cases DIR/cases.json [--review vN=review.json ...] [--baseline review.json]

The material: batch 1 of the frozen-checker test (`tests/fixtures/mutation_heldout/mistakes.json`, Claude's own 40
changes to two locked films, public: 24 unseen and 6 seen errors, 10 neutral rewordings), each placed in the chapter
script's line that the film speaks (heading 11.6.3 of the script run the films came from). No private batch is used.

Fixed before any result (written into cases.json, whose SHA-256 the report carries):
- A case is one changed line. Error cases should be flagged; neutral cases should not.
- The variants: at most five changes each, never two in one line, grouped by a seeded shuffle; each variant is the
  heading's script with only those lines changed. C reads one variant at a time, blind (the existing studio stage
  ``reviewer``: Codex on Navin's ChatGPT plan, ₹0, another provider than the writer).
- A flags a case when the changed line has a contradicted claim the original line did not have; approves it when the
  changed line has a supported claim and none contradicted; else unresolved (an unverified claim) or silent (no claim).
  Reported beside it (added after A's first count, so labelled): A's whole text layer as deployed (``gyaan.claims``).
- C flags a case when it lists a "wrong", "misleading" or "outside_wrong" finding on the changed line. "unclear" and
  "missing" are counted apart. A flag on a line C also flagged in the unchanged script (the baseline run) is not
  credited to the change. C approves implicitly by silence; that silence on an error is a false approval.
- Review effort: the lines a person must look at (flags and unresolved), per 100 lines read.
A's numbers on batch 1 are regression, not fresh: the claim reader was built after batches 1 and 2 were run.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

from bie.brain import gyaan, studio_student  # noqa: E402

MISTAKES = ROOT / "tests" / "fixtures" / "mutation_heldout" / "mistakes.json"
# The methods frozen before held-out testing (Navin, 18 December 2026: keep the new sample sealed until the evaluation
# method and the approaches are frozen): the scorer, each approach's code and the writer's and reviewer's instructions.
FROZEN = ROOT / "tests" / "fixtures" / "abc_experiment" / "FROZEN_RUN2.json"
METHODS = ("tools/claim_meaning.py", "tools/claim_sample.py", "tools/abc_experiment.py",       # the measuring
           "bie/brain/gyaan.py",                                                               # A
           "bie/brain/daave.py", "bie/brain/sawaal_suchi.json", "tools/vm_claude_tags.py",     # B
           "bie/brain/studio_student.py")                                                      # C (the reviewer)
HEADING = "11.6.3"
SEED, PER_VARIANT = 20261218, 5
SCIENCE_KINDS = ("wrong", "misleading", "outside_wrong")
OTHER_KINDS = ("unclear", "missing")


def _film_sentence(film: dict, at: str) -> str:
    i, j = (int(x) for x in at.split("."))
    return str(film["shots"][i]["sentences"][j].get("roman") or "")


def frozen_state(root: Path = ROOT) -> dict:
    """The methods as they are now: path → SHA-256."""
    return {p: hashlib.sha256((root / p).read_bytes()).hexdigest() for p in METHODS}


def changed_since_freeze(now: dict | None = None, frozen: dict | None = None) -> list:
    """The methods that differ from the freeze (empty when a held-out run uses exactly the frozen methods)."""
    now = frozen_state() if now is None else now
    if frozen is None:
        frozen = json.loads(FROZEN.read_text(encoding="utf-8")) if FROZEN.exists() else {}
    return [p for p in METHODS if now.get(p) != (frozen.get("methods") or {}).get(p)]


def cases(script: dict, mistakes: dict, films: dict) -> list:
    """Each mistake as a case: the script line its film speaks, the original and the changed words."""
    lines = {k: v["text"] for k, v in studio_student.line_index(script).items() if v["heading"] == HEADING}
    out = []
    for m in mistakes["mistakes"]:
        sentence = _film_sentence(films[m["film"]], m["at"]).strip()
        found = [k for k, t in lines.items() if sentence and sentence in t]
        if len(found) != 1 or lines[found[0]].count(m["find"]) != 1:
            raise ValueError(f"{m['id']}: its film line is not one script line, or the words are not there once")
        line = found[0]
        out.append({"id": m["id"], "family": m["family"], "kind": m["kind"], "film": m["film"], "line": line,
                    "original": lines[line], "changed": lines[line].replace(m["find"], m["replace"]),
                    "error": m["family"] != "neutral"})
    return out


def variants(case_list: list, seed: int = SEED, size: int = PER_VARIANT) -> list:
    """Groups of case ids: a seeded shuffle, at most ``size`` per group, never two cases in one line."""
    order = sorted(case_list, key=lambda c: c["id"])
    random.Random(seed).shuffle(order)
    groups = []
    for c in order:
        for g in groups:
            if len(g) < size and all(x["line"] != c["line"] for x in g):
                g.append(c)
                break
        else:
            groups.append([c])
    return [[c["id"] for c in g] for g in groups]


def heading_script(script: dict, changes: dict) -> dict:
    """The heading's part of the script with the given lines' words replaced ({line id: new words})."""
    out = {"chapter_title": script.get("chapter_title", ""),
           "parts": [copy.deepcopy(p) for p in script.get("parts") or [] if p.get("section") == HEADING]}
    done = set()
    for part in out["parts"]:
        for point in part.get("points") or []:
            says = point.get("says") or []
            for n in range(len(says)):
                key = f"{point.get('id')}.{n + 1}"
                if key in changes:
                    says[n] = changes[key]
                    done.add(key)
    if done != set(changes):
        raise ValueError(f"lines not found: {sorted(set(changes) - done)}")
    return out


def prepare(script: dict, out: Path) -> dict:
    import film_mutation as fm
    import mutation_heldout as mh
    mistakes = mh.load_mistakes(MISTAKES)
    films = {p.name.removesuffix(".json.gz"): fm.load(p)["film"] for p in fm.PASSED.glob("*.json.gz")}
    case_list = cases(script, mistakes, films)
    groups = variants(case_list)
    by_id = {c["id"]: c for c in case_list}
    out.mkdir(parents=True, exist_ok=True)
    (out / "v0").mkdir(exist_ok=True)
    (out / "v0" / "script.json").write_text(json.dumps(heading_script(script, {}), ensure_ascii=False), encoding="utf-8")
    for n, group in enumerate(groups, 1):
        changes = {by_id[i]["line"]: by_id[i]["changed"] for i in group}
        (out / f"v{n}").mkdir(exist_ok=True)
        (out / f"v{n}" / "script.json").write_text(json.dumps(heading_script(script, changes), ensure_ascii=False),
                                                    encoding="utf-8")
    record = {"schema": "bie.abc-experiment/1", "run": 1, "heading": HEADING, "seed": SEED,
              "mistakes_sha256": mistakes["file_sha256"],
              "script_sha256": hashlib.sha256(json.dumps(script, sort_keys=True, ensure_ascii=False).encode()).hexdigest(),
              "lines": sum(1 for v in studio_student.line_index(script).values() if v["heading"] == HEADING),
              "cases": case_list, "variants": {f"v{n}": g for n, g in enumerate(groups, 1)}}
    (out / "cases.json").write_text(json.dumps(record, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return record


# ---- scoring ---------------------------------------------------------------------------------------------------------
def a_verdict(original: str, changed: str) -> str:
    """flag, approve, unresolved or silent: the claim reader and its judging on the changed line."""
    before = {(c["relation"], json.dumps({k: v for k, v in c.items() if k != "words"}, sort_keys=True, default=str))
              for c, outcome, _ in gyaan.outcomes(original) if outcome == gyaan.CONTRADICTED}
    now = gyaan.outcomes(changed)
    new_wrong = [c for c, outcome, _ in now if outcome == gyaan.CONTRADICTED and
                 (c["relation"], json.dumps({k: v for k, v in c.items() if k != "words"}, sort_keys=True, default=str))
                 not in before]
    if new_wrong:
        return "flag"
    if any(outcome == gyaan.SUPPORTED for _, outcome, _ in now) and \
            not any(outcome == gyaan.CONTRADICTED for _, outcome, _ in now):
        return "approve"
    return "unresolved" if now else "silent"


def a_text_layer(original: str, changed: str) -> str:
    """A as deployed: every text check of gyaan (its frames and the reader's contradictions, ``gyaan.claims``); a new
    finding on the changed line flags it, else as ``a_verdict``. Built after batches 1 and 2: regression on batch 1."""
    if set(gyaan.claims(changed)) - set(gyaan.claims(original)):
        return "flag"
    v = a_verdict(original, changed)
    return "unresolved" if v == "flag" else v


def _flags(review: dict) -> dict:
    """{line id: set of kinds} from a blind review record."""
    out = {}
    for h in (review.get("headings") or {}).values():
        for f in h.get("findings") or []:
            out.setdefault(str(f.get("line")), set()).add(str(f.get("kind")))
    return out


def c_verdicts(record: dict, reviews: dict, baseline: dict | None = None) -> dict:
    """{case id: flag | other | silent} from each variant's review; a flag the baseline also had is not credited."""
    base = _flags(baseline or {})
    out = {}
    for name, ids in record["variants"].items():
        flags = _flags(reviews.get(name) or {})
        for cid in ids:
            line = next(c["line"] for c in record["cases"] if c["id"] == cid)
            kinds = flags.get(line, set())
            if name not in reviews:
                out[cid] = "not_run"
            elif kinds & set(SCIENCE_KINDS) and not base.get(line, set()) & set(SCIENCE_KINDS):
                out[cid] = "flag"
            elif kinds:
                out[cid] = "other"
            else:
                out[cid] = "silent"
    return out


def b_verdicts(record: dict, bundles: dict) -> dict:
    """{case id: flag | approve | unresolved | silent | not_run} from each variant's chhaya bundle (the tags stage's
    chhaya.json): the daave the writer wrote for the changed line, checked by code (bie.brain.daave)."""
    from bie.brain import daave
    out = {}
    for name, ids in record["variants"].items():
        bundle = bundles.get(name)
        for cid in ids:
            case = next(c for c in record["cases"] if c["id"] == cid)
            if bundle is None:
                out[cid] = "not_run"
                continue
            out[cid] = _b_case(case, bundle, daave)
    return out


def _b_case(case: dict, bundle: dict, daave) -> str:
    """The verdict on the film line or lines that carry the change. A film speaks a two-sentence script line as two
    lines, so the changed sentence is the film line inside the changed script line and not inside the original."""
    changed, original = case["changed"].strip(), case["original"].strip()
    verdicts = []
    for film in (bundle.get("films") or {}).values():
        texts = [str(t).strip() for t in film.get("lines") or []]
        rows = {r.get("n"): r for r in (film.get("tags") or {}).get("lines") or []}
        for n, text in enumerate(texts, 1):
            if text and (text == changed or (text in changed and text not in original)):
                row = rows.get(n)
                verdicts.append("silent" if row is None else daave.verdict(text, row.get("daave")))
        if verdicts:
            break
    for v in ("flag", "approve", "unresolved"):
        if v in verdicts:
            return v
    return "silent"


def combined(b: dict, c: dict) -> dict:
    """B with C, by a rule fixed before any result: flag when either flags; approve only when B approves and C is
    silent; else what B said (unresolved or silent)."""
    out = {}
    for cid in b:
        if "not_run" in (b[cid], c.get(cid)):
            out[cid] = "not_run"
        elif b[cid] == "flag" or c.get(cid) == "flag":
            out[cid] = "flag"
        elif b[cid] == "approve" and c.get(cid) == "silent":
            out[cid] = "approve"
        else:
            out[cid] = "unresolved" if b[cid] in ("approve", "unresolved") else b[cid]
    return out


def coverage(bundles: dict) -> dict:
    """Of the lines the writer tagged: how many carry a daava, and how many of those code can judge."""
    from bie.brain import daave, gyaan
    lines = with_claims = judged = other = 0
    for bundle in bundles.values():
        for film in (bundle.get("films") or {}).values():
            texts = film.get("lines") or []
            for row in (film.get("tags") or {}).get("lines") or []:
                lines += 1
                got = daave.outcomes(texts[row["n"] - 1] if 0 < row.get("n", 0) <= len(texts) else "", row.get("daave"))
                with_claims += bool(got)
                judged += any(o["truth"] != gyaan.UNVERIFIED for o in got)
                other += any(o["daava"].get("relation") == "other" for o in got)
    return {"lines_tagged": lines, "lines_with_daave": with_claims, "lines_judged_by_code": judged,
            "lines_with_other_claims": other}


def tally(record: dict, verdicts: dict, lines_read: int) -> dict:
    errors = [c for c in record["cases"] if c["error"] and verdicts.get(c["id"]) != "not_run"]
    neutral = [c for c in record["cases"] if not c["error"] and verdicts.get(c["id"]) != "not_run"]
    v = lambda c: verdicts.get(c["id"])
    flagged = sum(v(c) == "flag" for c in errors)
    return {"errors": len(errors), "detected": flagged,
            "false_approvals": sum(v(c) in ("approve", "silent", "other") for c in errors),
            "explicit_false_approvals": sum(v(c) == "approve" for c in errors),
            "unresolved_errors": sum(v(c) == "unresolved" for c in errors),
            "neutral": len(neutral), "false_alarms": sum(v(c) == "flag" for c in neutral),
            "by_family": {f: f"{sum(v(c) == 'flag' for c in errors if c['family'] == f)}/"
                             f"{sum(1 for c in errors if c['family'] == f)}" for f in ("unseen", "seen")},
            "review_items_per_100_lines": round(100 * sum(v(c) in ("flag", "unresolved") for c in errors + neutral)
                                                / lines_read, 1) if lines_read else None}


def score(record: dict, reviews: dict | None = None, baseline: dict | None = None, bundles: dict | None = None,
          b_usage: dict | None = None) -> dict:
    out = {"cases_sha256": hashlib.sha256(json.dumps(record, sort_keys=True, ensure_ascii=False).encode()).hexdigest()}
    a = {c["id"]: a_verdict(c["original"], c["changed"]) for c in record["cases"]}
    out["A"] = {"verdicts": a, **tally(record, a, len(record["cases"])),
                "note": "regression: the reader was built after batches 1 and 2", "tokens": 0, "cost_inr": 0.0}
    full = {c["id"]: a_text_layer(c["original"], c["changed"]) for c in record["cases"]}
    out["A_text_layer"] = {"verdicts": full, **tally(record, full, len(record["cases"])),
                           "note": "regression: gyaan's frames were built against what batches 1 and 2 missed"}
    if reviews:
        c = c_verdicts(record, reviews, baseline)
        ran = [n for n in record["variants"] if n in reviews]
        usage = {k: sum((reviews[n].get("usage") or {}).get(k, 0) for n in ran) for k in ("input_tokens", "output_tokens")}
        changed_lines = {cc["line"] for cc in record["cases"]}
        other_flags = sum(len([ln for ln, kinds in _flags(reviews[n]).items()
                               if ln not in changed_lines and kinds & set(SCIENCE_KINDS)]) for n in ran)
        out["C"] = {"verdicts": c, **tally(record, c, record["lines"] * len(ran)), "variants_run": len(ran),
                    "flags_on_unchanged_lines": other_flags, "tokens": usage}
    if bundles:
        b = b_verdicts(record, bundles)
        ran = [n for n in record["variants"] if n in bundles]
        out["B"] = {"verdicts": b, **tally(record, b, len(record["cases"])), "variants_run": len(ran),
                    "coverage": coverage(bundles), "tokens": b_usage or {}}
        if reviews:
            bc = combined(b, out["C"]["verdicts"])
            out["B+C"] = {"verdicts": bc, **tally(record, bc, len(record["cases"]))}
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("prepare")
    p.add_argument("--script", required=True)
    p.add_argument("--out", required=True)
    s = sub.add_parser("score")
    s.add_argument("--cases", required=True)
    s.add_argument("--review", nargs="*", default=[], help="vN=review.json")
    s.add_argument("--baseline")
    s.add_argument("--chhaya", nargs="*", default=[], help="vN=chhaya.json (the tags stage's bundle)")
    sub.add_parser("frozen", help="which methods changed since the freeze")
    a = ap.parse_args(argv)
    if a.cmd == "prepare":
        rec = prepare(json.loads(Path(a.script).read_text(encoding="utf-8")), Path(a.out))
        print(f"{len(rec['cases'])} cases, {len(rec['variants'])} variants, {rec['lines']} lines in {HEADING}")
        return 0
    if a.cmd == "frozen":
        moved = changed_since_freeze()
        print("frozen methods unchanged" if not moved else "changed since the freeze: " + ", ".join(moved))
        return 1 if moved else 0
    record = json.loads(Path(a.cases).read_text(encoding="utf-8"))
    reviews = {k: json.loads(Path(v).read_text(encoding="utf-8")) for k, v in (x.split("=", 1) for x in a.review)}
    base = json.loads(Path(a.baseline).read_text(encoding="utf-8")) if a.baseline else None
    bundles = {k: json.loads(Path(v).read_text(encoding="utf-8")) for k, v in (x.split("=", 1) for x in a.chhaya)}
    got = score(record, reviews, base, bundles)
    for k in ("A", "A_text_layer", "B", "C", "B+C"):
        if k in got:
            got[k].pop("verdicts")
    print(json.dumps(got, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
