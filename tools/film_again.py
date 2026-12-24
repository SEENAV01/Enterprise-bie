"""The checks a change of the film code touches, on films already made, by code alone and at no cost.

Navin, 23 December 2026, 23:09: "Har change par poora expensive test dobara mat chalana. Pehle affected checks chalao."
A film's form is written by BIE's code from the chhaya, the pictures' maps and the voices of its run
(``vm_claude_film.code_form``), so a change of that code can be seen on every saved film in seconds: the form is written
again, BIE's own checks read the old form and the new one, and the faults are counted by kind.

    python3 -B tools/film_again.py --runs DIR [--only h12-6b,h12-2a] [--set abhyas|regression|all] [-v KIND]
                                   [--keep DIR] [--look [--jobs 3]] [--json out.json]

``--runs`` is a folder of run folders (the ``runs/`` of the ``blindtest-results`` branch). The films are those of the
abhyas set and the regression set (``bie/brain/teen_set.json``); a heading of the unseen set is refused: it is run once,
at a stage's gate, and never looked at while a fault is being mended.

``--look`` also builds the page again from the old page's own voice and pictures (``tools/page_again.py``) and looks at it
frame by frame (``tools/film_look.py``): the faults only a screen shows. It takes about half of each film's length.
"""
from __future__ import annotations

import argparse
import collections
import concurrent.futures
import gzip
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for p in (str(ROOT), str(ROOT / "tools")):
    if p not in sys.path:
        sys.path.insert(0, p)

SETS = ROOT / "bie" / "brain" / "teen_set.json"
INPUTS = ("maps.json", "voices.json", "flips.json", "pictures.json", "fixes.json")
# (kind, the words of the check's message, the register's step). The order is the order of reading: first match wins.
KINDS = (
    ("naam nahi bola", r"meeting but the line does not name it", "F-0a"),
    ("kahan se aaya", r"never shows where it came from", "1.4"),
    ("bina bole chaal", r"rule E8", "1.5"),
    ("ek saath bahut molecule", r"different molecules on screen at once", "1.8"),
    ("kit se bahar", r"a move's what must be one of", "1.8"),
    ("screen ruki", r"stays still", "1.6"),
    ("chalti cheez chhupi", r"stays hidden under", "1.7"),
    ("shabd par shabd", r"cover each other|runs through the word", "1.7"),
    ("kam contrast", r"stand out too little", "1.10"),
    ("phone khada", r"phone held upright|breaks onto|on a phone", "1.10"),
    ("tasveer ka level", r"whole-structure view", "1.9"),
    ("bade shabd", r"big words are on", "1.9"),
    ("raasta pin par nahi", r"rule E1\b", "1.7"),
    ("khaali screen", r"empty stage", "1.6"),
    ("naam hai, hila nahi", r"rule K1|rule E2", "1.5"),
)


def kind(message: str) -> str:
    for name, rx, _ in KINDS:
        if re.search(rx, message):
            return name
    return "anya"


def sets() -> dict:
    return json.loads(SETS.read_text(encoding="utf-8"))


def unseen(film_id: str, book: dict | None = None) -> bool:
    """True for a film of a heading kept unseen (and not used yet), or of the unseen chapter."""
    m = re.fullmatch(r"h?(\d{1,2}(?:[-.]\d{1,2}){0,3})[a-z]?", film_id.strip())
    if not m:
        return False
    number = m[1].replace("-", ".")
    held = (book or sets())["unseen"]
    if any(number == h["heading"] and not h.get("used") for h in held["headings"]):
        return True
    return number.split(".")[0] == str(held["chapter"]["chapter"]) and not held["chapter"].get("used")


def abhyas(runs: Path, only=()) -> list:
    """The abhyas films: [{"id", "folder", "question", "chhaya"}]. The question is made from the script the film was made
    from, as the VM makes it."""
    from bie.brain import studio_script
    out = []
    for one in sets()["abhyas"]["films"]:
        wanted = [f for f in one["runs"] if not only or f in only]
        if not wanted:
            continue
        src = runs / one["script"]
        docs = [json.loads((src / n).read_text(encoding="utf-8")) if (src / n).exists() else None
                for n in ("script.json", "chapter_map.json", "naksha.json")]
        for f in wanted:
            folder = runs / one["runs"][f]
            if not (folder / "film.json").exists():
                print(f"{f}: no such run here ({folder.name}); left out", file=sys.stderr)
                continue
            q = studio_script.film_questions(*docs, wanted=[f])["questions"][0]
            out.append({"id": f, "folder": folder, "question": dict(q, course=""), "set": "abhyas",
                        "chhaya": json.loads((folder / "chhaya.json").read_text(encoding="utf-8")),
                        "was": json.loads((folder / "film.json").read_text(encoding="utf-8")),
                        "inputs": {n: (folder / n).read_text(encoding="utf-8") for n in INPUTS if (folder / n).exists()}})
    return out


def passed(only=()) -> list:
    """The films Navin passed and BIE's code wrote, locked in ``tests/fixtures/passed_outputs/code_form``."""
    out = []
    for path in sorted((ROOT / sets()["regression"]["films"]).glob("*.json.gz")):
        name = path.name.split(".")[0]
        if only and name not in only:
            continue
        with gzip.open(path, "rt", encoding="utf-8") as f:
            kept = json.load(f)
        inputs = {f"{n}.json": json.dumps(kept[n], ensure_ascii=False)
                  for n in ("maps", "voices", "flips", "pictures", "fixes") if kept.get(n)}
        out.append({"id": name, "folder": None, "question": kept["question"], "chhaya": kept["chhaya"],
                    "was": kept["film"], "inputs": inputs, "set": "regression"})
    return out


def checked(film: dict, one: dict) -> list:
    """Every message of BIE's checks on a form (the same checks for the old form and the new one)."""
    import film_check
    from bie.brain import bola_dikha, chhaya_film, sach
    maps = chhaya_film.clean_part_ids(json.loads(one["inputs"].get("maps.json") or '{"worlds": {}}'))
    drawn = json.loads(one["inputs"]["pictures.json"]) if one["inputs"].get("pictures.json") else None
    got = [m for v in film_check.check(film, one["question"], drawn).values() if isinstance(v, list) for m in v]
    return [str(m) for m in got + sach.picture(film, maps) + bola_dikha.faults(film, maps, one.get("chhaya") or {})]


def showing(film: dict) -> dict:
    """What a form shows, counted: a mend that takes the showing out is no mend."""
    n = collections.Counter()
    for shot in film.get("shots") or []:
        for s in shot.get("sentences") or []:
            for key in ("moves", "reacts", "pins", "words", "acts", "effects", "arrows", "grows", "fills", "cycles"):
                n[key] += len(s.get(key) or []) if isinstance(s.get(key), list) else bool(s.get(key))
    return dict(n)


def again(one: dict, keep: Path | None = None) -> dict:
    """The film's form written again by today's code, and both forms read by today's checks."""
    import vm_claude_film
    work = Path(keep / one["id"]) if keep else Path(tempfile.mkdtemp(prefix="film-again-"))
    work.mkdir(parents=True, exist_ok=True)
    try:
        for name, text in one["inputs"].items():
            (work / name).write_text(text, encoding="utf-8")
        report = vm_claude_film.code_form(work, one["chhaya"], one["question"])
        new = json.loads((work / "film.json").read_text(encoding="utf-8"))
        exam = report.get("sawaal") or {}
        return {"id": one["id"], "set": one["set"], "before": checked(one["was"], one), "after": checked(new, one),
                "gaps": report.get("gaps") or [], "shown_before": showing(one["was"]), "shown_after": showing(new),
                "exam": [exam.get("passed"), exam.get("asked")], "exam_failed": exam.get("failed") or [],
                "error": exam.get("error") or "", "folder": str(one["folder"] or ""), "work": str(work) if keep else ""}
    finally:
        if not keep:
            shutil.rmtree(work, ignore_errors=True)


def look(result: dict) -> dict:
    """The page built again from the run's own page and looked at frame by frame: {"before": [...], "after": [...]} of the
    screen's faults. ``before`` is what the run itself recorded."""
    run, work = Path(result["folder"]), Path(result["work"])
    page = work / "film.html"
    subprocess.run([sys.executable, "-B", str(ROOT / "tools" / "page_again.py"), str(ROOT), str(run / "film.html"),
                    str(work / "film.json"), str(page)], check=True, capture_output=True, text=True, timeout=1800)
    for turn in (1, 2):                 # a browser can stall when several look at once: one more try, then it is said
        shutil.rmtree(work / "look", ignore_errors=True)
        done = subprocess.run([sys.executable, "-B", str(ROOT / "tools" / "film_look.py"), str(page), str(work / "look")],
                              capture_output=True, text=True, timeout=3600)
        if (work / "look" / "look.json").exists():
            break
    else:
        return {"before": [], "after": [], "error": (done.stderr or done.stdout)[-300:]}
    seen = json.loads((work / "look" / "look.json").read_text(encoding="utf-8"))
    was = json.loads((run / "watch.json").read_text(encoding="utf-8")) if (run / "watch.json").exists() else {}
    return {"before": [str(x) for x in was.get("problems") or []], "after": [str(x) for x in seen.get("problems") or []]}


def table(results: list, before: str = "before", after: str = "after") -> list:
    """[(kind, before, after)] over the films, the largest first."""
    b = collections.Counter(kind(m) for r in results for m in r[before])
    a = collections.Counter(kind(m) for r in results for m in r[after])
    return [(k, b[k], a[k]) for k in sorted(set(b) | set(a), key=lambda k: (-b[k], k))]


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--runs", default="", help="the folder of run folders (needed for the abhyas set)")
    parser.add_argument("--only", default="", help="film ids, as h12-6b,h12-2a")
    parser.add_argument("--set", default="all", choices=("abhyas", "regression", "all"))
    parser.add_argument("-v", dest="show", default="", help="print the messages of this kind that are left")
    parser.add_argument("--keep", default="", help="keep the forms written again in this folder")
    parser.add_argument("--look", action="store_true", help="build the pages again and look at them")
    parser.add_argument("--jobs", type=int, default=2)
    parser.add_argument("--json", default="")
    args = parser.parse_args(argv)
    only = tuple(x.strip() for x in args.only.split(",") if x.strip())
    held = [f for f in only if unseen(f)]
    if held:
        raise SystemExit(f"{', '.join(held)}: kept unseen (bie/brain/teen_set.json); it is run once, at a stage's gate")
    films = []
    if args.set in ("abhyas", "all") and args.runs:
        films += abhyas(Path(args.runs), only)
    if args.set in ("regression", "all"):
        films += passed(only)
    if not films:
        raise SystemExit("no film to form again (give --runs for the abhyas set)")
    keep = Path(args.keep) if args.keep else Path(tempfile.mkdtemp(prefix="film-again-look-")) if args.look else None
    results = [again(one, keep) for one in films]
    for name in ("abhyas", "regression"):
        part = [r for r in results if r["set"] == name]
        if not part:
            continue
        rows = table(part)
        print(f"\n{name}: {len(part)} films; faults {sum(b for _, b, _ in rows)} -> {sum(a for _, _, a in rows)}; exam "
              f"{sum(r['exam'][0] or 0 for r in part)}/{sum(r['exam'][1] or 0 for r in part)}; gaps "
              f"{sum(len(r['gaps']) for r in part)}")
        for k, b, a in rows:
            print(f"  {k:26s} {b:4d} -> {a:4d}")
        shown = collections.Counter(), collections.Counter()
        for r in part:
            shown[0].update(r["shown_before"])
            shown[1].update(r["shown_after"])
        print("  shown: " + ", ".join(f"{k} {shown[0][k]}->{shown[1][k]}" for k in shown[0] | shown[1]))
        for r in part:
            if r["error"]:
                print(f"  {r['id']}: exam error {r['error']}")
        if args.show:
            for r in part:
                for m in r["after"]:
                    if kind(m) == args.show:
                        print(f"    {r['id']} {m[:220]}")
    if args.look:
        can = [r for r in results if r["folder"]]
        with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.jobs)) as pool:
            for r, seen in zip(can, pool.map(look, can)):
                r["look_before"], r["look_after"] = seen["before"], seen["after"]
                if seen.get("error"):
                    print(f"  {r['id']}: could not be looked at here: {seen['error']}")
        rows = table(can, "look_before", "look_after")
        print(f"\non the screen: {len(can)} films; faults {sum(b for _, b, _ in rows)} -> {sum(a for _, _, a in rows)}")
        for k, b, a in rows:
            print(f"  {k:26s} {b:4d} -> {a:4d}")
        if args.show:
            for r in can:
                for m in r["look_after"]:
                    if kind(m) == args.show:
                        print(f"    {r['id']} {m[:220]}")
    if args.json:
        Path(args.json).write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
