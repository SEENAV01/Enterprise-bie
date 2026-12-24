"""Stage ``khel`` of the Claude maker: a heading's revision game made by BIE (part 6, step 5, part 2; Navin, 12 December
2026, 21:09: "Pehle game, phir kitabein"). The plan he passed: BIE takes the heading's script, the book's lines and the
film's picture and places, and fills the game form itself; he then plays it blind beside Claude's demo. Claude is the
brain, BIE's code the hands:

1. **Plan** (Claude, the ``bie-khel-maker`` skill): ``notes.md``, ``world-plan.json`` (bie.khel-world/1) and ``khel.json``
   (bie.khel/1) with every line in English only, until ``tools/khel_check.py --en-only`` finds nothing.
1b. **Boli** (Claude, a few calls at once, medium effort): every line's Hinglish caption and Devanagari voice text, from
   its English (the plan wrote all three before: about half of what it wrote, in one long call; job kh2's plan took
   24 of its 66 minutes). BIE merges them and checks the whole form.
2. **Build** (BIE): the moving parts cut from the film's picture (SAM + LaMa, ``tools/picture_parts_worker.py``), the
   world built on it (``bie.brain.khel_world``: places by BIE's eyes, name chips, faces, bead slots, views, spin frames),
   every line in its speaker's voice (Kokoro, free), one page (``tools/khel_build.py``).
3. **Play** (BIE): ``tools/khel_play.py`` plays every round and the challenge like a learner, each question wrong once
   first, at phone size, with a picture of every question; and at tablet size; both sizes and every round at once (job
   kh2 spent 20 of its 66 minutes playing one part after another). The pictures are laid nine to a sheet.
4. **Review** (Claude, the same session): the sheets looked at like a learner, faults fixed in the two files and
   written in ``review.md``; BIE checks, builds and plays again.
5. **Publish**: ``KHEL.html``, the two files, the built form, the world report, the play reports and the pictures.

What Claude may do is what the film stage allows, with ``tools/khel_check.py`` as its one command (it only reads;
Navin's security yes for this stage and this command, 13 December 2026, on a card):
read the repository and its work folder, write only in the work folder; this machine's sign-ins, keys, the chat copy,
``/etc`` and ``/root`` are refused, and so are Claude's demo of 11.6 and the files that hold it (``HOLD``), so the game
is made from the heading.

Inputs: ``--from-run`` (the script run: script.json; chapter_map.json from it or ``--chapter-map``), ``--videos`` (the
heading: its own lines and every sub-heading's, e.g. ``11.6``), ``--film-from`` (a film stage run: maps.json, its
pictures, lines.md), ``--course``.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for path in (str(ROOT), str(ROOT / "tools")):
    if path not in sys.path:
        sys.path.insert(0, path)

MAKER = "claude (Claude Code on Navin's Claude plan, the bie-khel-maker skill); built, voiced and played by BIE"
# Claude's demo of 11.6 and everything that holds its form: held back from the maker of any heading (a test of BIE)
HOLD = ("tests/fixtures/khel", "tests/test_khel.py", "tests/test_khel_world.py")
PLAY_SIZES = ((844, 390), (1180, 820))
PLAY_TIMEOUT = 2400
CUT_TIMEOUT = 900
BUILD_TIMEOUT = 1800
PUBLISH = ("notes.md", "world-plan.json", "khel.json", "review.md", "check.txt", "KHEL.html", "KHEL.form.json",
           "KHEL.world.json", "cut-request.json", "cut-result.json", "lines.md", "heading.json", "NAYA.md")

PLAN = """Use the bie-khel-maker skill: read .claude/skills/bie-khel-maker/SKILL.md and references/form.md first.{hold}

Make the revision game of heading {heading} ({title}) of {course}. Your work folder is {work}:
- lines.md: the heading's script, every line, sub-heading by sub-heading;
- book.md: the book's own paragraphs for these lines (word for word; book.txt is the whole chapter as BIE read it);
- film/maps.json, film/pictures/, film/lines.md: the heading's film, its pictures and what is where on each;
- heading.json: the heading, its sub-headings and the film it comes with.
{model}
Write {work}/notes.md, {work}/world-plan.json and {work}/khel.json as the skill says (points in percent, "units":
"percent"; the title card's kicker begins "BIE"). Write every line's "en" (and its "who", "ask", "book") but leave out
"hi" and "dev": BIE's language step writes them after your check passes. Then run
  {python} tools/khel_check.py {work}/khel.json --book {work}/book.txt --plan {work}/world-plan.json --film {work}/film --en-only
and fix what it names until it prints 0 problem(s). Reply with one line: the picture you chose, how many questions,
and the check's last line."""

MODEL = """- model.md: the heading's one checked model (what each step takes and gives, how many and where) and the questions it
  answers itself. Take every count and direction of the game from it; the what-ifs of round 2 and at least two items of the
  challenge ask what its questions ask, in your own words, with the same right answer.
"""

FIX = """BIE's check of your files still finds these problems ({work}/check.txt):

{problems}

Fix them in {work}/khel.json and {work}/world-plan.json, and run the check again until it prints 0 problem(s)."""

REVIEW = """Step 2 of 2. BIE built your game ({work}/KHEL.html) and played it like a learner at phone size (844 x 390), each
question answered wrongly once first: {work}/play/ holds a picture of every question as it was first asked
("r<round>_<n>_<key>.png"), of each wrong try ("..._wrong.png"), of each round's end and of the challenge ("c_<n>.png"),
laid nine to a sheet in {work}/play/sheet-<n>.jpg, each picture labelled with its name: look at the sheets, and open a
single picture only where a sheet is not clear enough. {work}/play/report.json says how each question was answered and
what got stuck; {work}/play-tablet/report.json is the same played once at tablet size (1180 x 820). BIE's code chose how
each question is played in each round (a drag may be a sling or a launcher, a basket a catch, a gate a railway switch:
KHEL.form.json's "as_by_round"); judge what you see, but do not choose the mechanisms. {world}

Look at every picture as a learner would: is the thing the question is about in view, is a name, a face or a pad
hidden under a bubble or a card, does the question make sense before its answer, does each wrong answer's line teach,
does the book card say the book's sentence at the right moment, does anything on screen look broken. Fix what you see
in {work}/khel.json and {work}/world-plan.json (a view, a place's point, a line, a question; a line whose English you
change keeps its "hi" and "dev": BIE's language step writes them again), run the check again (with --en-only) until
it prints 0 problem(s), and write {work}/review.md: each fault, the picture it was in, and what you changed. Reply
with one line: how many faults you fixed."""


def heading_number(videos: str) -> str:
    """A heading as the job names it (a film id, "h11-6") or as the book does ("11.6")."""
    v = str(videos or "").strip()
    return v[1:].replace("-", ".") if v.startswith("h") else v


def heading_parts(script: dict, heading: str) -> list:
    """The script's parts of a heading and of its sub-headings, in the script's order."""
    want = heading_number(heading)
    return [p for p in script.get("parts") or [] if str(p.get("section") or "") == want
            or str(p.get("section") or "").startswith(want + ".")]


def lines_of(parts: list) -> str:
    from bie.brain import studio_script
    out = []
    for part in parts:
        out.append(f"## {part.get('section')} {part.get('title') or ''}".rstrip())
        n = 0
        for point in part.get("points") or []:
            for said in studio_script.sentences(point):
                n += 1
                out.append(f"{n}. {said}")
        out.append("")
    return "\n".join(out)


def book_of(parts: list, chapter: dict) -> tuple[str, str]:
    """The book's paragraphs these parts teach (book.md), and the whole chapter as BIE read it (book.txt)."""
    items = chapter.get("items") or {}
    taught = list(dict.fromkeys(i for part in parts for point in part.get("points") or [] for i in point.get("teaches") or []
                                if i in items))
    if not taught:
        sections = {str(p.get("section") or "") for p in parts}
        taught = [i for i, item in items.items() if str(item.get("ncert_section") or "") in sections and item.get("content")]
    book_md = "\n\n".join(f"[{i}] {items[i].get('content', '')}" for i in taught)
    book_txt = "\n\n".join(str(item.get("content") or "") for item in items.values())
    return book_md, book_txt


def film_maps(film: dict, pictures: dict, placed: dict, stems: list) -> dict:
    """A map for a film the brain made itself (no code form, so no maps.json; job kf1, 11.7.2b, 13 December 2026): one
    world per picture, named by the picture, holding what the film's own records name on it: each cut part (the middle
    of the points the placement put inside it) and each pin or label with a point. The maker names the rest by looking
    at the picture (a place with ``at``)."""
    shots = {s.get("id"): s for s in film.get("shots") or []}
    of = dict((pictures or {}).get("shots") or {})
    for sid, shot in shots.items():                       # a shot drawn on another shot's picture
        same = (shot.get("visual") or {}).get("same_as")
        if sid not in of and same in of:
            of[sid] = of[same]
    worlds = {}
    for stem in stems:
        worlds[stem] = {"picture": stem, "at": {}, "areas": {}, "from": "the film's own records (no code map)"}
    for sid, stem in of.items():
        stem = str(stem).rsplit(".", 1)[0]
        if stem not in worlds:
            continue
        at = worlds[stem]["at"]
        for name, part in ((placed.get(sid) or {}).get("parts") or {}).items():
            pts = [q for q in part.get("inside") or [] if isinstance(q, list) and len(q) == 2]
            if pts:
                at.setdefault(name, [round(sum(q[0] for q in pts) / len(pts), 1), round(sum(q[1] for q in pts) / len(pts), 1)])
        for sentence in (shots.get(sid) or {}).get("sentences") or []:
            for pin in sentence.get("pins") or []:
                name, point = pin.get("label") or pin.get("text") or pin.get("name"), pin.get("at") or pin.get("point")
                if name and isinstance(point, list) and len(point) == 2:
                    at.setdefault(str(name), list(point))
    return {"worlds": {k: v for k, v in worlds.items()}}


def film_files(source: str, folder: Path) -> dict:
    """A film stage run's maps, pictures and lines put in ``folder`` (``film/``); a film the brain made itself gets a
    map from its own records (``film_maps``)."""
    import io
    import vm_studio
    from PIL import Image
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "pictures").mkdir(exist_ok=True)
    maps = vm_studio.maybe_json(source, "maps.json")
    made = vm_studio.maybe_json(source, "made.json") or {}
    got = []
    for stem in made.get("pictures") or []:
        try:
            data = vm_studio.read_bytes(source, f"pictures/{stem}.jpg")
        except Exception:                                # a picture the run did not publish
            continue
        Image.open(io.BytesIO(data)).convert("RGB").save(folder / "pictures" / f"{stem}.jpg", quality=95)
        got.append(stem)
    for name in ("lines.md", "film.json"):
        try:
            (folder / name).write_bytes(vm_studio.read_bytes(source, name))
        except Exception:
            pass
    how = "the film's code map"
    if not (maps or {}).get("worlds"):
        maps = film_maps(vm_studio.maybe_json(source, "film.json") or {}, vm_studio.maybe_json(source, "pictures.json") or {},
                         vm_studio.maybe_json(source, "placed.json") or {}, got)
        how = "the film's own records"
    (folder / "maps.json").write_text(json.dumps(maps, ensure_ascii=False, indent=1), encoding="utf-8")
    return {"from": source, "pictures": got, "worlds": sorted(maps.get("worlds") or {}), "maps_from": how}


BOLI = """You are BIE's language step for a revision game. {inp} holds lines the game's characters say: each line's
speaker ("who") and its English ("en"); a line with "book": true is the book's own sentence, shown on the screen.
For every line write its Hinglish and its Devanagari, and save them as JSON in {out}, exactly this shape, every line
id of the input and nothing else: {{"<line id>": {{"hi": "...", "dev": "..."}}}}.
- "hi": the same thing in simple spoken Hinglish in Latin letters, for the captions; science words stay as written in
  the English (CO₂, RuBP, 3-PGA, ATP, NADPH, H⁺, PS II); a book line's meaning said simply, not word for word.
- "dev": that Hinglish written in Devanagari for the voice; every English science word as it is said (ATP एटीपी,
  NADPH एनएडीपीएच, CO₂ सीओटू, H⁺ एच प्लस, PS II पी एस टू, 3-PGA थ्री पी जी ए), a number as a word where it reads better.
- The three say the same thing and are about as long as the English. Never name the book (no "kitaab", "NCERT",
  "किताब"); no caution words ("maan lijiye", "illustrative", "मान लीजिए").
Write only {out}. Reply with one line: how many lines you wrote."""
BOLI_CHUNK = 40
BOLI_EFFORT = "medium"     # a helper's work, as the chat copy's question runs at "low"; the maker keeps Navin's "xhigh"
BOLI_WORKERS = 4


def command(task: str, work: Path, *, binary: str, python: str, env: dict, session: str = "", effort: str = "") -> list:
    """The Claude Code call for one step: the film stage's tools with khel_check in place of film_check, the demo held."""
    import vm_claude
    refused = vm_claude.refused(env)
    for rel in HOLD:
        path = ROOT / rel
        refused += [f"Read(/{path}/**)", f"Read(/{path})"]
    # stream-json: the step's turns come back with its result as a turn log (no words), to see where a game's share goes
    cmd = [binary, "-p", task, "--model", vm_claude.MODEL, "--effort", effort or vm_claude.EFFORT,
           "--output-format", "stream-json", "--verbose", "--permission-mode", "dontAsk", "--add-dir", str(work),
           "--allowedTools", f"Read(/{ROOT}/**)", f"Read(/{work}/**)", "Glob", "Grep", f"Write(/{work}/**)",
           f"Edit(/{work}/**)", f"Bash({python} tools/khel_check.py *)",
           "--disallowedTools", *refused]
    if session:
        cmd += ["--resume", session]
    return cmd


def check(work: Path, run=subprocess.run, en_only: bool = False) -> list:
    """BIE's own run of the maker's check; its problems (empty when clean), written to check.txt."""
    if not (work / "khel.json").exists() or not (work / "world-plan.json").exists():
        problems = ["khel.json or world-plan.json was not written"]
    else:
        done = run([sys.executable, "-B", str(ROOT / "tools" / "khel_check.py"), str(work / "khel.json"), "--book",
                    str(work / "book.txt"), "--plan", str(work / "world-plan.json"), "--film", str(work / "film"),
                    *(["--en-only"] if en_only else [])],
                   capture_output=True, text=True, timeout=600, cwd=str(ROOT))
        lines = [x for x in (done.stdout or "").splitlines() if x.strip()]
        problems = [x for x in lines if not x.endswith("problem(s)") and "problem(s) (" not in x]
        if done.returncode != 0 and not problems:
            problems = [(done.stderr or "the check failed").strip().splitlines()[-1][:300]]
    (work / "check.txt").write_text("\n".join(problems) + ("\n" if problems else "0 problem(s)\n"), encoding="utf-8")
    return problems


def boli(work: Path, call) -> dict:
    """Every line's Hinglish and Devanagari written from its English, a few calls at once (``call(task)`` runs one Claude
    call and returns its result); a line whose English changed since it was last written is written again. Merged into
    khel.json; ``boli/said.json`` keeps the English each line's words were written for."""
    from concurrent.futures import ThreadPoolExecutor
    form = json.loads((work / "khel.json").read_text(encoding="utf-8"))
    folder = work / "boli"
    folder.mkdir(exist_ok=True)
    said_path = folder / "said.json"
    said = json.loads(said_path.read_text(encoding="utf-8")) if said_path.exists() else {}
    cast, lines = form.get("cast") or {}, form.get("lines") or {}
    todo = [lid for lid, L in lines.items() if not str(L.get("hi") or "").strip() or not str(L.get("dev") or "").strip()
            or (lid in said and said[lid] != L.get("en"))]
    if not todo:
        return {"lines": 0}
    chunks = [todo[i:i + BOLI_CHUNK] for i in range(0, len(todo), BOLI_CHUNK)]

    def one(n: int, ids: list):
        inp, out = folder / f"in-{n}.json", folder / f"out-{n}.json"
        out.unlink(missing_ok=True)
        inp.write_text(json.dumps({lid: {"who": (cast.get(lines[lid].get("who")) or {}).get("name") or lines[lid].get("who"),
                                         "en": lines[lid].get("en"), **({"book": True} if lines[lid].get("book") else {})}
                                   for lid in ids}, ensure_ascii=False, indent=1), encoding="utf-8")
        try:
            return call(BOLI.format(inp=inp, out=out))
        except SystemExit as exc:                        # a call that failed: its lines stay empty, the check names them
            return {"error": str(exc)[:200]}

    with ThreadPoolExecutor(min(BOLI_WORKERS, len(chunks))) as pool:
        results = list(pool.map(lambda a: one(*a), enumerate(chunks, 1)))
    written = 0
    for n, ids in enumerate(chunks, 1):
        out = folder / f"out-{n}.json"
        try:
            got = json.loads(out.read_text(encoding="utf-8")) if out.exists() else {}
        except ValueError:
            got = {}
        for lid in ids:
            w = got.get(lid) if isinstance(got, dict) else None
            if isinstance(w, dict) and str(w.get("hi") or "").strip() and str(w.get("dev") or "").strip():
                lines[lid]["hi"], lines[lid]["dev"] = w["hi"], w["dev"]
                said[lid] = lines[lid].get("en")
                written += 1
    (work / "khel.json").write_text(json.dumps(form, ensure_ascii=False, indent=1), encoding="utf-8")
    said_path.write_text(json.dumps(said, ensure_ascii=False, indent=1), encoding="utf-8")
    return {"lines": len(todo), "written": written, "calls": len(chunks),
            "errors": [r["error"] for r in results if isinstance(r, dict) and r.get("error")]}


def cut(work: Path, python: str, run=subprocess.run) -> dict:
    """The plan's moving parts cut from the film's picture by the studio's cutter; its result written as cut-result.json."""
    import vm_studio
    from bie.brain import khel_world
    sys.path.insert(0, str(ROOT / "tools"))
    import khel_check
    plan = json.loads((work / "world-plan.json").read_text(encoding="utf-8"))
    if not plan.get("parts"):
        return {"wanted": 0}
    worlds = json.loads((work / "film" / "maps.json").read_text(encoding="utf-8")).get("worlds") or {}
    fw = worlds.get(plan.get("film_world")) or {}
    picture = khel_check.film_picture(work / "film", str(fw.get("picture") or ""))
    folder = work / "cut"
    folder.mkdir(exist_ok=True)
    request = khel_world.cut_request(plan, picture, fw, folder)
    (work / "cut-request.json").write_text(json.dumps(request, indent=1), encoding="utf-8")
    report = {"wanted": len(plan["parts"])}
    if not python:
        report["error"] = "no cutting environment on this machine: the parts play as stand-in cuts"
        return report
    try:
        run([python, "-B", str(ROOT / "tools" / "picture_parts_worker.py"), "--request", str(work / "cut-request.json"),
             "--result", str(work / "cut-result.json")], env=vm_studio.parts_env(), timeout=CUT_TIMEOUT, check=False,
            capture_output=True, text=True)
    except subprocess.TimeoutExpired:
        report["error"] = "the cutter timed out"
    if (work / "cut-result.json").exists():
        got, problems = khel_world.cut_from_result(json.loads((work / "cut-result.json").read_text(encoding="utf-8")))
        report.update(cut=len(got["parts"]), problems=problems, plate=bool(got.get("plate")))
    return report


def build(work: Path, python: str, run=subprocess.run) -> dict:
    """The world on the film's picture (in the cutting environment, where SAM gives the places' areas), then the page with
    every voice (in BIE's own environment, where Kokoro speaks)."""
    out = work / "KHEL.html"
    common = ["--assets", str(work / "assets"), "--out", str(out), "--book", str(work / "book.txt")]
    world = [python or sys.executable, "-B", str(ROOT / "tools" / "khel_build.py"), str(work / "khel.json"), *common,
             "--plan", str(work / "world-plan.json"), "--film", str(work / "film"), "--world-only"]
    if (work / "cut-result.json").exists():
        world += ["--cut", str(work / "cut-result.json")]
    import vm_studio
    done = run(world, capture_output=True, text=True, timeout=BUILD_TIMEOUT, cwd=str(ROOT),
               env=vm_studio.parts_env() if python else None)
    if done.returncode != 0 or not (work / "KHEL.form.json").exists():
        return {"ok": False, "error": ((done.stdout or "") + (done.stderr or "")).strip()[-600:]}
    page = [sys.executable, "-B", str(ROOT / "tools" / "khel_build.py"), str(work / "KHEL.form.json"), *common,
            "--voice", "--voice-dir", str(work / "voice")]
    done = run(page, capture_output=True, text=True, timeout=BUILD_TIMEOUT, cwd=str(ROOT))
    if done.returncode != 0 or not out.exists():
        return {"ok": False, "error": ((done.stdout or "") + (done.stderr or "")).strip()[-600:]}
    try:
        report = json.loads((done.stdout or "").strip().splitlines()[-1])
    except (ValueError, IndexError):
        report = {}
    return {"ok": True, **report}


def play(work: Path, python: str, run=subprocess.run) -> dict:
    """The game played like a learner at phone size (wrong first, pictures of everything) and at tablet size, both at
    once and every round at once; then the phone's pictures laid nine to a sheet for the review."""
    from concurrent.futures import ThreadPoolExecutor

    def one(size, folder, extra):
        shutil.rmtree(work / folder, ignore_errors=True)
        try:
            run([python or sys.executable, "-B", str(ROOT / "tools" / "khel_play.py"), str(work / "KHEL.html"), "--form",
                 str(work / "KHEL.form.json"), "--out", str(work / folder), "--size", f"{size[0]}x{size[1]}", "--parallel",
                 *extra], capture_output=True, text=True, timeout=PLAY_TIMEOUT, cwd=str(ROOT))
        except subprocess.TimeoutExpired:
            return folder, {"ok": False, "stuck": ["the play-tester timed out"]}
        rep = work / folder / "report.json"
        return folder, json.loads(rep.read_text(encoding="utf-8")) if rep.exists() else {"ok": False, "stuck": ["no report"]}

    with ThreadPoolExecutor(2) as pool:
        got = dict(pool.map(lambda a: one(*a), ((PLAY_SIZES[0], "play", ["--wrong", "--shots"]),
                                                (PLAY_SIZES[1], "play-tablet", []))))
    sheets(work / "play")
    return {k: {x: v.get(x) for x in ("ok", "stuck", "missing", "errors", "seconds")} for k, v in got.items()}


def keep_first_eye(work: Path) -> dict | None:
    """The first play's new eye on the game's things (``tools/khel_play.py`` report["eye"]["things"], 18 December) set
    aside before the review: written beside the work folder (``eye-first.json``, published with the run) and taken out
    of the reports the review reads, so the review sees what it saw on every earlier game and the eye's findings can be
    set beside the review's own (review.md) without one having copied the other. Returns its counts for the summary."""
    kept = {}
    for folder in ("play", "play-tablet"):
        rep = work / folder / "report.json"
        try:
            report = json.loads(rep.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        eye = report.get("eye")
        if not isinstance(eye, dict):
            continue
        kept[folder] = eye
        if "things" in eye:
            report["eye"] = {k: v for k, v in eye.items() if k != "things"}
            rep.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    if not kept:
        return None
    (work.parent / "eye-first.json").write_text(json.dumps(kept, ensure_ascii=False, indent=1), encoding="utf-8")
    things = (kept.get("play") or {}).get("things") or []
    return {"things": len(things), "by_rule": {r: sum(1 for t in things if t and t[0] == r)
                                               for r in sorted({t[0] for t in things if t})},
            "tablet_things": len((kept.get("play-tablet") or {}).get("things") or [])}


def sheets(folder: Path, per: int = 9, cols: int = 3, width: int = 560) -> list:
    """The play's pictures nine to a sheet, each labelled with its file name (the review read 60 to 80 pictures one by
    one before: job kh2's review took 109 turns)."""
    from PIL import Image, ImageDraw
    if not folder.is_dir():
        return []
    for old in folder.glob("sheet-*.jpg"):
        old.unlink()
    shots = sorted(p for p in folder.glob("*.png"))
    made = []
    for n in range(0, len(shots), per):
        group = [Image.open(p).convert("RGB") for p in shots[n:n + per]]
        h = max(round(im.height * width / im.width) for im in group) + 26
        rows = (len(group) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * (width + 8) + 8, rows * (h + 8) + 8), "#202a30")
        draw = ImageDraw.Draw(sheet)
        for i, (im, path) in enumerate(zip(group, shots[n:n + per])):
            x, y = 8 + (i % cols) * (width + 8), 8 + (i // cols) * (h + 8)
            sheet.paste(im.resize((width, round(im.height * width / im.width))), (x, y + 26))
            draw.text((x + 4, y + 6), path.name, fill="#ffe066")
        out = folder / f"sheet-{n // per + 1:02d}.jpg"
        sheet.save(out, quality=86)
        made.append(out)
    return made


def publish(work: Path, out: Path) -> list:
    from PIL import Image
    from bie.brain import khel
    form = work / "KHEL.form.json"
    if form.exists():                     # the game's own facts, for the heading's script record and its notes
        try:
            got = json.loads(form.read_text(encoding="utf-8"))
            (work / "NAYA.md").write_text(khel.naya_record(got, (got.get("title_card") or {}).get("title", "")),
                                          encoding="utf-8")
        except (OSError, ValueError):
            pass
    done = []
    for name in PUBLISH:
        if (work / name).exists():
            shutil.copy(work / name, out / name)
            done.append(name)
    for folder in ("play", "play-tablet"):
        if not (work / folder).is_dir():
            continue
        (out / folder).mkdir(exist_ok=True)
        for f in sorted((work / folder).iterdir()):
            if f.suffix == ".png":
                Image.open(f).convert("RGB").save(out / folder / (f.stem + ".jpg"), quality=80)
            elif f.suffix == ".json":
                shutil.copy(f, out / folder / f.name)
        done.append(folder + "/")
    return done


def run_khel(args, *, run=subprocess.run, binary: str = "", python: str | None = None) -> dict:
    import vm_claude
    import vm_studio
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    started = time.time()
    summary = {"schema": "bie.studio-run/1", "section": "studio", "stage": "khel", "status": "failed", "maker": MAKER,
               "model": f"{vm_claude.MODEL}, effort {vm_claude.EFFORT}", "cost": {"total_inr": 0.0}, "error": None,
               "steps": [], "times": {}}
    work = out / "work"
    work.mkdir(exist_ok=True)
    usage = {"input_tokens": 0, "output_tokens": 0}

    def timed(name: str, t0: float):
        summary["times"][name] = round((time.time() - t0) / 60, 2)

    try:
        if not args.from_run or not args.videos or not getattr(args, "film_from", ""):
            raise SystemExit("studio khel: from_run (the script run), one heading in videos and film_from (its film run)")
        chapter = vm_studio.read_json(args.chapter_map or args.from_run, "chapter_map.json")
        script = vm_studio.read_json(args.from_run, "script.json")
        parts = heading_parts(script, args.videos)
        if not parts:
            raise SystemExit(f"videos: the script has no heading {args.videos!r} (nor sub-headings of it)")
        book_md, book_txt = book_of(parts, chapter)
        (work / "lines.md").write_text(lines_of(parts), encoding="utf-8")
        (work / "book.md").write_text(book_md, encoding="utf-8")
        (work / "book.txt").write_text(book_txt, encoding="utf-8")
        summary["film"] = film_files(args.film_from, work / "film")
        heading = {"heading": heading_number(args.videos), "title": parts[0].get("title") or "", "course": args.course or "",
                   "sub_headings": [{"section": p.get("section"), "title": p.get("title")} for p in parts],
                   "film": args.film_from, "film_worlds": summary["film"]["worlds"]}
        (work / "heading.json").write_text(json.dumps(heading, ensure_ascii=False, indent=1), encoding="utf-8")
        summary["heading"] = {"number": heading_number(args.videos), "parts": len(parts),
                              "book_paragraphs": book_md.count("\n\n") + 1 if book_md else 0}
        python = python if python is not None else (vm_studio.parts_python() or "")
        if python:
            import vm_claude_film
            summary["tools"] = vm_claude_film.ensure_tools(python, run)
        env = vm_claude.environment()
        binary = binary or shutil.which("claude") or "claude"
        session = ""
        from bie.brain import saancha                 # the heading's one checked model and its questions, where it has one
        from bie.brain.saancha import sawaal
        known = saancha.for_heading(heading_number(args.videos))
        if known:
            (work / "model.md").write_text(f"# The process, step by step\n\n{saancha.brief(known)}\n\n# Questions it answers itself\n\n"
                                           f"{sawaal.likha(known)}\n", encoding="utf-8")
        summary["saancha"] = known["id"] if known else ""
        fill = dict(work=work, heading=heading_number(args.videos), title=heading["title"], course=args.course or "the course",
                    model=MODEL if known else "",
                    python=sys.executable, hold=" Claude's demo of 11.6 and the files that hold it are held back from you "
                    "(a test): make the game from the heading.")

        import threading
        lock = threading.Lock()

        def account(name: str, result: dict, t0: float):
            got = vm_claude.usage_of(result)
            with lock:
                for k in usage:
                    usage[k] += got[k]
                notional = result.get("total_cost_usd")
                if isinstance(notional, (int, float)):
                    summary["notional_usd"] = round(float(summary.get("notional_usd") or 0) + float(notional), 4)
                summary["steps"].append({"step": name, "reply": str(result.get("result") or "")[-600:],
                                         "turns": result.get("num_turns"), "usage": got,
                                         "turn_log": result.get("turn_log") or {},
                                         "minutes": round((time.time() - t0) / 60, 2)})

        def step(name: str, task: str):
            nonlocal session
            cmd = command(task, work, binary=binary, python=sys.executable, env=env, session=session)
            t0 = time.time()
            try:
                result = vm_claude.call_writer(cmd, env, run)
            except vm_claude.Limit as stop:
                raise SystemExit(f"the maker stopped at the plan's limit in step {name}: " + stop.text) from None
            timed(f"claude: {name}", t0)
            session = str(result.get("session_id") or session)
            account(name, result, t0)

        def language(name: str):
            def call(task: str) -> dict:                 # a fresh call each, in parallel, at the helper's effort
                t0 = time.time()
                try:
                    result = vm_claude.call_writer(command(task, work, binary=binary, python=sys.executable, env=env,
                                                           effort=BOLI_EFFORT), env, run)
                except vm_claude.Limit as stop:
                    raise SystemExit("the plan's limit: " + stop.text) from None
                account(name, result, t0)
                return result
            t0 = time.time()
            summary[name] = boli(work, call)
            timed(name, t0)

        def full_check(after: str) -> list:
            problems = check(work, run)
            if problems:
                step(f"fix after {after}", FIX.format(work=work, problems="\n".join(problems[:60])))
                problems = check(work, run)
            return problems

        step("plan", PLAN.format(**fill))
        problems = check(work, run, en_only=True)
        if problems:
            step("fix", FIX.format(work=work, problems="\n".join(problems[:60])))
            problems = check(work, run, en_only=True)
        if not problems:
            language("boli")
            problems = full_check("boli")
        summary["check"] = {"after_plan": len(problems), "problems": problems[:40]}
        if problems:
            summary["status"] = "needs_fix"
            raise SystemExit(f"the maker's files still have {len(problems)} problem(s) (check.txt)")
        t0 = time.time()
        summary["cut"] = cut(work, python, run)
        timed("cut", t0)

        def make(rounds: str) -> dict:
            t1 = time.time()
            built = build(work, python, run)
            timed(f"build {rounds}", t1)
            summary[f"build {rounds}"] = built
            if not built.get("ok"):
                return {"ok": False}
            t1 = time.time()
            played = play(work, python, run)
            timed(f"play {rounds}", t1)
            summary[f"play {rounds}"] = played
            return {"ok": all(v.get("ok") for v in played.values())}

        first = make("1")
        # the eye's findings on the first play, kept apart from the review (19 December 2026): measured beside the
        # review's fixes on a real game before anything about the picture review changes
        first_eye = keep_first_eye(work)
        if first_eye is not None:
            summary["eye 1"] = first_eye
        world_notes = ""
        if (work / "KHEL.world.json").exists():
            found = json.loads((work / "KHEL.world.json").read_text(encoding="utf-8"))
            notes = (found.get("cutter") or []) + (found.get("builder") or [])
            world_notes = ("What BIE's world builder said: " + "; ".join(notes)) if notes else ""
        if (work / "KHEL.html").exists():
            step("review", REVIEW.format(work=work, world=world_notes))
            problems = check(work, run, en_only=True)
            if problems:
                step("fix after review", FIX.format(work=work, problems="\n".join(problems[:60])))
                problems = check(work, run, en_only=True)
            if not problems:
                language("boli 2")                         # the lines the review rewrote
                problems = full_check("boli 2")
            summary["check"]["after_review"] = len(problems)
            last = make("2") if not problems else {"ok": False}
        else:
            last = first
        summary["status"] = "ok" if last.get("ok") and not problems else "needs_fix"
    except SystemExit as exc:
        summary["error"] = str(exc)
        if summary["status"] != "needs_fix":
            summary["status"] = "failed"
    except Exception as exc:                             # the run's own fault: said, never hidden
        summary["error"] = f"{type(exc).__name__}: {str(exc)[:300]}"
        summary["status"] = "failed"
    finally:
        summary["usage"] = usage
        summary["published"] = publish(work, out)
        summary["minutes"] = round((time.time() - started) / 60, 1)
        (out / "SUMMARY.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    return summary
