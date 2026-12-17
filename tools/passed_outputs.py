"""Export the passed work of a live run as a regression set, or check sets against today's code checks.

  python tools/passed_outputs.py export --run <run folder> --pdf <chapter PDF path or https URL> --out <set.json.gz>
         [--records <earlier run folder> ...] [--lesson <lesson run folder>]
  python tools/passed_outputs.py check <set.json.gz> [...]      (exit 1 when an earlier passed output now fails)

Seekh → BIE (CLAUDE.md): no change to BIE may fail an output that passed before; the sets in
tests/fixtures/passed_outputs/ are checked by tests/test_task045_seekh.py on every pull request.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from bie.brain import regression  # noqa: E402

# Known issues in passed outputs: a fact found wrong after Navin passed the output, kept as the benchmark by his
# decision and corrected in the output's next version. The allowance is exact (Astra, 17 December 2026): one artifact by
# its SHA-256, and only findings that quote one of the recorded lines; a new line with the same fault, any change to the
# file, or the same fault in a newer version is a new failure. (One wrong fact and every output built on it: R3.)
_AT_ONCE = ("Do paani ke molecule tootte hain, toh chaar H⁺ ek saath lumen mein aa jaate hain.",
            "do paani toote, chaar H⁺ gine jaayein aur ek saath lumen mein aayein")
_DECISION = ("Navin, 17 December 2026 (14:24, 15:36): k18 line 10.4 and its dependents corrected in their next versions "
             "(narration, picture plan, movement and counters together); the benchmarks kept. Wording for the next "
             "version (Astra): \"PS II mein do paani ke molecules se ek O₂ banti hai. Poore chakra mein kul chaar H⁺ "
             "lumen mein nikalte hain. Ye alag-alag kadamon par nikalte hain.\"")
KNOWN_ISSUES = {
    "k18-1163b.json.gz": {"sha256": "362e80b026cb355c840d81de10263823e604f2b946806fc9675d6f6401790f7c",
                          "issue": "water's H⁺ said to leave all at once", "lines": _AT_ONCE, "decision": _DECISION},
    "photosynthesis-11.7.2-fx10.json.gz": {"sha256": "7884a47ace9e0732a0160655ea63b236f0ffbd946cd4e1bde4dd9cb37f127783",
                                           "issue": "water's H⁺ said to leave all at once", "lines": _AT_ONCE[:1],
                                           "decision": _DECISION},
    "photosynthesis-11.7.2-fx2.json.gz": {"sha256": "37493462dc87c238f732d9b8250f27766bf2f085612b527e8816d044339f39b4",
                                          "issue": "water's H⁺ said to leave all at once", "lines": _AT_ONCE[:1],
                                          "decision": _DECISION},
}


def known_issue(name: str, finding: str, sha256: str) -> bool:
    """Is this finding, on the artifact with these exact bytes, one of its decided known issues?"""
    import re
    k = KNOWN_ISSUES.get(name)
    if not k or sha256 != k["sha256"] or k["issue"] not in str(finding):
        return False
    quoted = re.findall(r"\('(.+?)'\)", str(finding)) + re.findall(r'\("(.+?)"\)', str(finding))
    return bool(quoted) and all(any(q.rstrip(".…") in line for line in k["lines"]) for q in quoted)


def page_blocks(pdf_bytes: bytes) -> dict:
    from bie.brain.pages import load_pages
    _, _, pages = load_pages(pdf_bytes, with_images=False)
    return {p.number: (True, [(b.id, b.text) for b in p.blocks]) for p in pages}


def rulebook_of(folder: Path) -> str:
    """The rulebook version a run was made with (its SUMMARY.json), or "" when unknown."""
    try:
        return json.loads((folder / "SUMMARY.json").read_text(encoding="utf-8")).get("rulebook") or ""
    except (OSError, ValueError):
        return ""


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    ex = sub.add_parser("export")
    ex.add_argument("--run", type=Path, required=True)
    ex.add_argument("--pdf", required=True)
    ex.add_argument("--out", type=Path, required=True)
    ex.add_argument("--records", type=Path, nargs="*", default=[])
    ex.add_argument("--lesson", type=Path)
    ck = sub.add_parser("check")
    ck.add_argument("sets", type=Path, nargs="+")
    args = parser.parse_args(argv)
    if args.command == "export":
        from run_blind_test import read_source
        chapter = json.loads((args.run / "chapter_map.json").read_text(encoding="utf-8"))
        lesson = json.loads((args.lesson / "lesson_plan.json").read_text(encoding="utf-8")) if args.lesson else None
        made = [rulebook_of(folder) for folder in (args.run, args.lesson) if folder]
        passed = regression.export(chapter, page_blocks(read_source(args.pdf)), record_folders=[args.run, *args.records],
                                   lesson=lesson, source=args.run.name,
                                   rulebook=min((m for m in made if m), key=regression._version, default=""))
        regression.save(passed, args.out)
        print(json.dumps({"pages": len(passed["pages"]), "map": bool(passed["map"]),
                          "scripts": len((passed["lesson"] or {}).get("videos") or [])}))
        return 0
    failed = 0
    for path in args.sets:
        passed = regression.load(path)
        problems = regression.check(passed)
        failed += len(problems)
        changed = [{"problem": p, "rule": c["rule"], "upgraded_by": c["upgraded_by"]}
                   for p, c in regression.changed_rule_problems(passed)]
        print(json.dumps({"set": path.name, "problems": problems[:50], "count": len(problems), "changed_rules": changed[:20]},
                         ensure_ascii=False))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
