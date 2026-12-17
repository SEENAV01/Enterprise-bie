"""The frozen-checker mutation test (Navin, 17 December 2026, 12:15): BIE's film checks, frozen, meet mistakes they
were not built against.

``tools/film_mutation.py`` measured the checks on ten kinds of mistake, and ``bie.brain.sach`` was then built against
what that run missed, so its numbers on those kinds say little about mistakes nobody has thought of yet. Here:

- **Frozen checks.** The checks a film meets before Navin sees it (``film_check``, ``sach``, the exam and the text
  checks, run through ``film_mutation.findings``) are fixed by SHA-256 in ``tests/fixtures/mutation_heldout/FROZEN.json``.
  If any of them changes, the run says so and its numbers are not a frozen-checker result.
- **Held-out mistakes as data.** ``tests/fixtures/mutation_heldout/mistakes.json`` holds each mistake as a film, a line,
  the words found and the words put in their place, with its family: ``unseen`` (a kind the checks were not built
  against), ``seen`` (one of film_mutation's kinds, for comparison) or ``neutral`` (the meaning stays; any finding is a
  false alarm). Anyone can write a batch in this form without reading the checks; the batch's own SHA-256 is recorded
  before its first run.
- **Untouched originals.** Each mistake goes into an isolated copy of a locked passed film, in its words and in the
  script's line (as if the script had been written wrong, so the word-for-word check B8 does not give it away). The
  originals are never changed.

A mistake counts as caught only when a *relevant* new finding appears (Astra, 17 December 2026): a finding the original
did not have, that is not a timing or layout note, and that points at the changed line (by its shot and sentence, its
line number or its words). Other new findings are reported as incidental. A batch may also come as a bare list (the
form an outside author writes); its file's own SHA-256 is recorded. A mistake that does not apply (no such film or
line, or its words not found exactly once) is reported as invalid, apart from the scores.

    python -B tools/mutation_heldout.py [--out report.json] [--freeze]
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

import film_mutation as fm  # noqa: E402

HERE = ROOT / "tests" / "fixtures" / "mutation_heldout"
CHECKS = ("tools/film_check.py", "tools/film_mutation.py", "bie/brain/sach.py", "bie/brain/hisaab.py",
          "bie/brain/rasayan.py", "bie/brain/ank.py", "bie/brain/sawaal_banao.py",
          "bie/brain/gyaan.py")                   # gyaan joined the checks on 17 December (PR #472)
FAMILIES = ("unseen", "seen", "neutral")


class HeldoutError(Exception):
    pass


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def frozen_state(root: Path = ROOT) -> dict:
    """The checks as they are now: path → SHA-256."""
    return {p: sha(root / p) for p in CHECKS}


def check_frozen(now: dict, frozen: dict) -> list:
    """What changed since the freeze (empty when the checks are exactly the frozen ones)."""
    return [p for p in CHECKS if now.get(p) != (frozen.get("checks") or {}).get(p)]


def load_mistakes(path: Path = HERE / "mistakes.json") -> dict:
    raw = path.read_bytes()
    data = json.loads(raw.decode("utf-8"))
    if isinstance(data, list):                         # an outside author's batch: the list itself
        data = {"schema": "bie.heldout-mistakes/1", "author": f"outside batch {path.name}", "mistakes": data}
    if not isinstance(data, dict) or data.get("schema") != "bie.heldout-mistakes/1":
        raise HeldoutError("mistakes: schema must be bie.heldout-mistakes/1")
    data["file_sha256"] = hashlib.sha256(raw).hexdigest()
    ids = set()
    for x in data.get("mistakes") or []:
        need = {"id": str, "film": str, "at": str, "find": str, "replace": str, "family": str, "kind": str}
        bad = [k for k, t in need.items() if not isinstance(x.get(k), t) or not x.get(k)]
        if bad or x["family"] not in FAMILIES or x["find"] == x["replace"] or x["id"] in ids:
            raise HeldoutError(f"mistake {x.get('id')}: not whole ({', '.join(bad) or 'family, change or id'})")
        ids.add(x["id"])
    return data


def _films() -> dict:
    return {p.name.removesuffix(".json.gz"): p for p in fm.PASSED.glob("*.json.gz")}


def apply(kept: dict, ctx: dict, mistake: dict) -> tuple:
    """(film copy, context copy) with the mistake in the line's words and in the script's same line."""
    film = copy.deepcopy(kept["film"])
    i, j = (int(x) for x in mistake["at"].split("."))
    try:
        sentence = film["shots"][i]["sentences"][j]
    except (IndexError, KeyError, TypeError):
        raise HeldoutError(f"{mistake['id']}: no line {mistake['at']}") from None
    roman = str(sentence.get("roman") or "")
    if roman.count(mistake["find"]) != 1:
        raise HeldoutError(f"{mistake['id']}: the words are not found exactly once in line {mistake['at']}")
    new = roman.replace(mistake["find"], mistake["replace"])
    sentence["roman"] = new
    n = {(a, b): k for k, (a, b, _, _) in enumerate(fm._each_sentence(kept["film"]))}[(i, j)]
    return film, fm._script_words(ctx, n, new)


NOT_RELEVANT = ("film_check.notes",)                 # timing and layout advice, not a finding about the science


def relevant(finding: str, film: dict, mistake: dict, new_line: str) -> bool:
    """Does this new finding point at the changed line? (its category is a real check, and it names the line's shot
    and sentence, its line number, its text-check address, or quotes its words)"""
    if finding.split(":", 1)[0] in NOT_RELEVANT:
        return False
    i, j = (int(x) for x in mistake["at"].split("."))
    n = {(a, b): k for k, (a, b, _, _) in enumerate(fm._each_sentence(film))}[(i, j)]
    shot_id = str(film["shots"][i].get("id") or "")
    marks = (f"S{i + 1} sentence {j + 1}:", f"line {n + 1}:", f"{shot_id}.{j}:")
    if any(m in finding for m in marks):
        return True
    words = [w for w in mistake["replace"].split() if len(w) > 3]
    quoted = finding.split(":", 2)[-1]
    return any(len(frag) >= 12 and frag in quoted for frag in (new_line[k:k + 16] for k in range(0, max(1, len(new_line) - 15), 4))) \
        or (len(words) >= 2 and all(w in quoted for w in words[:2]))


def run(mistakes: dict, frozen: dict | None = None) -> dict:
    now = frozen_state()
    changed = check_frozen(now, frozen) if frozen is not None else list(CHECKS)
    films, cache = _films(), {}
    rows, invalid = [], []
    for m in mistakes["mistakes"]:                      # the clean originals first, each film once
        if m["film"] in films and m["film"] not in cache:
            kept = fm.load(films[m["film"]])
            ctx = fm.prepare(kept)
            cache[m["film"]] = (kept, ctx, fm.findings(kept["film"], ctx), copy.deepcopy(kept["film"]))
    for m in mistakes["mistakes"]:
        if m["film"] not in cache:
            invalid.append({"id": m["id"], "why": f"no locked film {m['film']}"})
            continue
        kept, ctx, base, original = cache[m["film"]]
        try:
            film, ctx2 = apply(kept, ctx, m)            # one mistake, a fresh isolated copy
        except HeldoutError as exc:
            invalid.append({"id": m["id"], "why": str(exc)})
            continue
        new = sorted(fm.findings(film, ctx2) - base)
        if kept["film"] != original:
            raise AssertionError(f"{m['film']}: the original film changed")
        i, j = (int(x) for x in m["at"].split("."))
        line = film["shots"][i]["sentences"][j]["roman"]
        good = [x for x in new if relevant(x, kept["film"], m, line)]
        rows.append({"id": m["id"], "family": m["family"], "kind": m["kind"], "flagged": bool(good),
                     "any_new": bool(new), "incidental": [x[:160] for x in new if x not in good][:2],
                     "by": sorted({x.split(":", 1)[0] for x in good}), "first": [x[:200] for x in good[:2]],
                     "wrong": m.get("wrong", "")})
    fam = {}
    for f in FAMILIES:
        got = [r for r in rows if r["family"] == f]
        fam[f] = {"made": len(got), "flagged": sum(r["flagged"] for r in got),
                  "any_new_finding": sum(r["any_new"] for r in got)}
    report = {
        "schema": "bie.heldout-mutation/2",
        "frozen": not changed, "changed_since_freeze": changed, "checks": now,
        "mistakes_sha256": batch_sha(mistakes),
        "file_sha256": mistakes.get("file_sha256"),
        "originals": {k: len(v[2]) for k, v in cache.items()},
        "families": fam, "invalid": invalid,
        "detection_unseen": _rate(fam["unseen"]), "detection_seen": _rate(fam["seen"]),
        "false_alarms_neutral": _rate(fam["neutral"]),
        "kinds": _by_kind(rows), "missed": [r for r in rows if r["family"] != "neutral" and not r["flagged"]],
        "false_alarms": [r for r in rows if r["family"] == "neutral" and r["flagged"]],
        "rows": rows,
    }
    return report


def batch_sha(mistakes: dict) -> str:
    """The batch's content, as run 1 recorded it (the file's own hash is kept apart, in file_sha256)."""
    body = {k: v for k, v in mistakes.items() if k != "file_sha256"}
    return hashlib.sha256(json.dumps(body, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def _rate(x: dict):
    return None if not x["made"] else round(x["flagged"] / x["made"], 3)


def _by_kind(rows: list) -> dict:
    out = {}
    for r in rows:
        k = out.setdefault(f"{r['family']}:{r['kind']}", {"made": 0, "flagged": 0})
        k["made"] += 1
        k["flagged"] += int(r["flagged"])
    return out


def freeze(path: Path = HERE / "FROZEN.json", reason: str = "") -> dict:
    data = {"schema": "bie.checks-frozen/1", "checks": frozen_state(), "reason": reason}
    path.write_text(json.dumps(data, indent=1) + "\n", encoding="utf-8")
    return data


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", type=Path)
    ap.add_argument("--mistakes", type=Path, default=HERE / "mistakes.json")
    ap.add_argument("--freeze", metavar="REASON", help="record the checks as they are now (a new freeze: earlier "
                                                         "numbers no longer compare)")
    args = ap.parse_args(argv)
    if args.freeze:
        print(json.dumps(freeze(reason=args.freeze), indent=1))
        return 0
    frozen = json.loads((HERE / "FROZEN.json").read_text(encoding="utf-8"))
    report = run(load_mistakes(args.mistakes), frozen)
    text = json.dumps(report, ensure_ascii=False, indent=1)
    if args.out:
        args.out.write_text(text + "\n", encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("frozen", "families", "detection_unseen", "detection_seen",
                                             "false_alarms_neutral")}, ensure_ascii=False))
    return 0 if report["frozen"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
