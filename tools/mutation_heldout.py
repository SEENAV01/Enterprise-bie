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

A mistake is caught when the checks report something on the copy that they did not report on the original.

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
          "bie/brain/rasayan.py", "bie/brain/ank.py", "bie/brain/sawaal_banao.py")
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
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("schema") != "bie.heldout-mistakes/1":
        raise HeldoutError("mistakes: schema must be bie.heldout-mistakes/1")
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


def run(mistakes: dict, frozen: dict | None = None) -> dict:
    now = frozen_state()
    changed = check_frozen(now, frozen) if frozen is not None else list(CHECKS)
    films, cache = _films(), {}
    rows = []
    for m in mistakes["mistakes"]:
        if m["film"] not in films:
            raise HeldoutError(f"{m['id']}: no locked film {m['film']}")
        if m["film"] not in cache:
            kept = fm.load(films[m["film"]])
            ctx = fm.prepare(kept)
            cache[m["film"]] = (kept, ctx, fm.findings(kept["film"], ctx), copy.deepcopy(kept["film"]))
        kept, ctx, base, original = cache[m["film"]]
        film, ctx2 = apply(kept, ctx, m)
        new = sorted(fm.findings(film, ctx2) - base)
        if kept["film"] != original:
            raise AssertionError(f"{m['film']}: the original film changed")
        rows.append({"id": m["id"], "family": m["family"], "kind": m["kind"], "flagged": bool(new),
                     "by": sorted({x.split(":", 1)[0] for x in new}), "first": new[:2], "wrong": m.get("wrong", "")})
    fam = {}
    for f in FAMILIES:
        got = [r for r in rows if r["family"] == f]
        fam[f] = {"made": len(got), "flagged": sum(r["flagged"] for r in got)}
    report = {
        "schema": "bie.heldout-mutation/1",
        "frozen": not changed, "changed_since_freeze": changed,
        "mistakes_sha256": hashlib.sha256(json.dumps(mistakes, sort_keys=True, ensure_ascii=False).encode()).hexdigest(),
        "families": fam,
        "detection_unseen": _rate(fam["unseen"]), "detection_seen": _rate(fam["seen"]),
        "false_alarms_neutral": _rate(fam["neutral"]),
        "kinds": _by_kind(rows), "missed": [r for r in rows if r["family"] != "neutral" and not r["flagged"]],
        "false_alarms": [r for r in rows if r["family"] == "neutral" and r["flagged"]],
        "rows": rows,
    }
    return report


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
