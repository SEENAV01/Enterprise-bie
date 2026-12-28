"""Stage ``saancha`` of the Claude maker: BIE writes a heading's shared model itself, from the book (register 2.9 for 2.2;
Navin, 23 December 2026, 23:09: "BIE khud banaye" is part of every capability, not a step at the end).

``videos`` names one heading (``h12-4-2``). The writer (Claude Code on this machine, a new session, NIYAM TG-1) gets the
heading's book items and one small example of another subject in one message, and writes one file, ``likha.json``, in names.
Code gives the names their ids and holds the model (``bie.brain.saancha.likho``): atoms, charge, electrons, the book's own
numbers, a book item for every step; what is wrong goes back at most ``MAX_ROUNDS`` times. Where the repository holds a
model of the same heading, the writer is refused it, and the run says how far the two agree (``mel``).

It reads no file and runs no command: writing and editing in its work folder and reading back what it wrote. This machine's
sign-ins, keys, the chat copy, ``/etc`` and ``/root`` are refused, as for every writer stage.
"""
from __future__ import annotations

import json
import re
import shutil
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for one in (str(ROOT), str(ROOT / "tools")):
    if one not in sys.path:
        sys.path.insert(0, one)

MAKER = "claude (Claude Code on Navin's Claude plan): BIE's writer writing a heading's shared model"
MAX_ROUNDS = 3
PUBLISH = ("likha.json", "saancha.json", "saancha.html", "gati.json", "gati-likha.json")

EXAMPLE = {
    "schema": "bie.saancha-likha/1", "naam": "Chune ka bhatta: limestone se bujha chuna", "srot": "Class 10 Science, Chapter 1",
    "had": "Garmi aur samay ki ginti ismein nahi hai.",
    "jagahen": {"Bhatta": {}, "Hawa": {}, "Paani ki tanki": {}},
    "cheezein": {"Limestone": {"sutra": "CaCO3", "charge": 0, "aaya": "khadaan ke patthar se"}, "Quicklime": {"sutra": "CaO", "charge": 0}, "CO₂": {"sutra": "CO2", "charge": 0},
                 "Paani": {"sutra": "H2O", "charge": 0, "aaya": "nal se bhara hua"}, "Bujha chuna": {"sutra": "CaH2O2", "charge": 0}, "Bhatte ki aag": {"machine": True}},
    "shuru": {"Limestone@Bhatta": 3, "Paani@Paani ki tanki": 5},
    "nateeja": ["CO₂@Hawa", "Bujha chuna@Paani ki tanki"],
    "kadam": [{"naam": "Limestone tootna", "kaun": "Bhatte ki aag", "kitab": "p006-i4", "leta": {"Limestone@Bhatta": 1},
               "deta": {"Quicklime@Bhatta": 1, "CO₂@Hawa": 1}, "kehna": "Aag ki garmi se limestone do hisson mein toot-ta hai: quicklime bhatte mein rehta hai, CO₂ hawa mein chali jaati hai."},
              {"naam": "Chuna bujhna", "kitab": "p006-i7", "leta": {"Quicklime@Bhatta": 1, "Paani@Paani ki tanki": 1}, "deta": {"Bujha chuna@Paani ki tanki": 1},
               "kehna": "Quicklime paani mein girte hi usse jud jaata hai aur bujha chuna banta hai."}],
    "kitab": [{"kya": "ek limestone se CO₂", "kadam": "Limestone tootna", "cheez": "CO₂@Hawa", "kitna": 1, "kahan": "p006-i4"}],
    "agar": [{"sawaal": "Aag bujh jaaye to?", "band": ["Bhatte ki aag"], "kyun": "Limestone ko todne wali garmi nahi, to quicklime hi nahi banta aur aage kuch nahi hota."},
             {"sawaal": "Paani na ho to?", "bina": ["Paani"], "kyun": "Quicklime ban jaata hai par bujhta nahi; bhatte mein jama hota rehta hai."}]}

TASK = """You are BIE's writer. Write the shared model (saancha) of heading {heading} ({title}): the process itself, once, as
things, places and steps, so that BIE's film, game, notes and tutor all show the same true thing and none has to work it
out again. Everything you need is in this message: do not look for other files. BIE's code checks what you write.

What a model is: things stand at places; a step takes some things and gives others. BIE runs it: from what is there at the
start, each step that can happen happens. So a step that forgets a thing it needs, or makes one from nothing, is seen.

Rules:
- Take the process from the BOOK ITEMS below, in the book's own order and depth: every step the book tells, and no step it
  does not. Where the book leaves out what a step needs to balance (water, H⁺, phosphate), add it from settled science.
- One step is one event that a learner could watch. A machine that does two separate things has two steps.
- cheezein: every thing by the book's own name. A real molecule or ion gets "sutra" (its formula with no charge sign:
  C3H4O3) and "charge" (a whole number). Choose each acid or salt so that the atoms AND the charge of every step are kept:
  the code counts both. An enzyme, a complex or a protein carrier gets no sutra; what does the work gets "machine": true. A
  carrier that is empty and then loaded is two things (its loaded form with "electron": how many it carries). What never
  runs out (sunlight, the air's CO₂ when the book says so) gets "bhandaar": true.
- jagahen: the places the book names. A wall between two places gets "beech": ["<inside>", "<outside>"].
- kadam: naam (short), kaun (the machine, when there is one), kitab (the id of the book item that tells it), leta and deta
  ("<thing>@<place>": whole number), electron ({{"se", "ko", "n"}}) when electrons go from one carrier to another, and kehna:
  one or two sentences in simple Hinglish (Roman script) that say what happens and why.
- shuru: enough at the start for every step to happen at least twice. Each thing of shuru that a step uses gets "aaya" in
  cheezein: in a few Hinglish words, where it came from (an earlier process, the air, the cell itself). A child asks that.
- nateeja: what the process has made when it ends, and where: ["<thing>@<place>", ...], everything that is more than at the
  start. Write it from the book and Figure, before the steps, and never from them: a product sent to the wrong side keeps
  every atom, and only this shows it. A solution that must stay neutral (a beaker, a half-cell) gets "neutral": true in jagahen.
- kaun is the one that does the step: a thing that is counted acts only in a step it is in, and a machine named in cheezein
  works in at least one step.
- kitab: every number the book states about the process. Either of one step ({{"kya", "kadam": "<its naam>", "cheez":
  "<thing>@<place>", "kitna", "kahan"}}) or of a whole run ({{"kya", "cheez", "har": n, "kitna", "shuru": {{...}}, "kahan"}}: how many
  of cheez the run makes for each of the n it started with). Never bend a step to reach a number: if the book's own steps
  give another number than its text, keep both and say why in "farak" (what the exam wants, what the steps give).
- agar: three to five what-ifs an exam or a curious child asks ("band": machines that stop, "bina": things that are not
  there), each with "kyun" in Hinglish. Each must really stop something.
- had: in one line, what this model does not show (speed, amounts of heat, ...).

EXAMPLE, of another subject. Learn the form, never copy:
{example}

BOOK ITEMS of this heading:
{book}

WRITE one file, {work}/likha.json, exactly in the example's form ("schema": "bie.saancha-likha/1"), and reply DONE."""

AGAIN = """BIE's code read {work}/likha.json and found these problems:
{problems}
Mend them in the file. Mend the science, never the count alone: a step whose atoms or charge are not kept has a thing
missing or a wrong formula. Then reply DONE."""


# ---- a motion (Physics; bie.brain.saancha.gati): Navin, 25 December 2026, 19:07, on 2.1's model written by Claude: BIE
# writes it itself. The writer gets the heading's book items and its passed script, and writes gati.json in BIE's own
# form; code checks it (gati.jaanch: pieces joined, no jump, every number the script and the book say agrees with the
# motion; gati.kahan_problems: each number names its real line), and compares it with the repository's model (mel).
MOTION = re.compile(r"(?i)\b(motion|gati|kinematic\w*|velocity|acceleration)\b")

GATI_EXAMPLE = {
    "schema": "bie.gati/1", "id": "udaharan-bus", "naam": "Bus stop se chali, cycle wala saath (another chapter's example)",
    "heading": ["9.9"], "srot": {"kitab": "Class 9, an example", "likha": "the heading's script, points 9.9-k3 and 9.9-k4"},
    "had": "Seedhi sadak; x bus ke aage ke sire ki jagah, stop se, metre mein; aage ki disha plus.",
    "ikai": {"x": "m", "t": "s", "v": "m/s", "a": "m/s²"},
    "cheezein": {"bus": {"naam": "Bus (12 metre lambi), stop se 1 m/s² se chali", "lambai": "12", "chhota": "bus"},
                 "cycle": {"naam": "Cycle wala, 18 km per ghanta (5 m/s)", "chhota": "cycle wala"}},
    "gati": {"bus": [{"t": [0, 10], "x0": "0", "v0": "0", "a": "1"}, {"t": [10, 30], "a": "0"}],
             "cycle": [{"t": [0, 30], "x0": "0", "v0": "5", "a": "0"}]},
    "kitab": [],
    "likha": [{"kya": "10 second par bus ki velocity", "kitna": "10", "ikai": "m/s", "kahan": "9.9-k3 line 2",
               "nikalo": {"v": "bus", "t": 10}},
              {"kya": "bus cycle ke barabar pahunchti hai (dono 50 m par)", "kitna": "10", "ikai": "s", "kahan": "9.9-k3 line 4",
               "nikalo": {"kab": "bus", "x": 50}},
              {"kya": "cycle wale se dekhne par bus ki velocity, 20 second par", "kitna": "5", "ikai": "m/s",
               "kahan": "9.9-k4 line 1", "nikalo": {"sapeksh_v": ["bus", "cycle"], "t": 20}},
              {"kya": "pehle 10 second mein bus ki doori, lagbhag 50 metre", "kitna": "50", "ikai": "m", "chhoot": "0.05",
               "kahan": "9.9-k4 line 3", "nikalo": {"doori": "bus", "t": [0, 10]}}],
    "drishya": [{"naam": "Bus aur cycle ek hi sadak par", "cheez": ["cycle", "bus"], "jagah": "sadak",
                 "kahan": ["9.9-k3 lines 1-4", "9.9-k4 lines 1-3"]}]}

GATI_TASK = """You are BIE's writer. Write the motion model (gati) of heading {heading} ({title}): every motion this heading's
script and book tell with numbers, held once as data, so that BIE's film, graphs, game, notes and tutor all show the
same true motion and every number the teacher says comes out of it. Everything you need is in this message: do not look
for other files. BIE's code checks what you write.

The form (schema "bie.gati/1"):
- cheezein: each thing that moves, by an id you choose (short, Roman, no spaces) with "naam" (who it is, in Hinglish, with
  its numbers as the script says them) and "lambai" (its length in metres) when its length matters in the script (a long
  train on a bridge); a point object has no lambai.
- gati: for each thing, its motion in pieces in time order. A piece: "t": [start, end] in seconds, and either "x0", "v0",
  "a" (at the piece's own start; leave x0 or v0 out to carry it from the piece before) or "x": a polynomial in t, lowest
  power first. Numbers are text, exact: "250/9" for 100 km per ghanta in m/s, "-200/9" when it goes the other way.
  Pieces join; x never jumps; v jumps only where the book's own graph is idealised ("jhatka": true on that piece).
- ikai: {{"x": "m", "t": "s", "v": "m/s", "a": "m/s²"}}. had: one line in Hinglish: the frame (where x = 0, which way is
  plus, what x measures: a long thing's front end) and what the model does not show.
- likha: EVERY number the script says about these motions, each as a fact: "kya" (what, in Hinglish, with the script's
  own working; it becomes a card on the screen, so at most 60 letters, the working in brackets: "doosri train ki
  velocity (80 − 100 = −20 km per ghanta)"; a note about the script or a wrong guess is never a fact's kya), "kitna" (the number in the model's units: a speed said in km per ghanta becomes m/s here, its km per
  ghanta stays in kya), "ikai", "kahan" ("<point id> line <n>": the point and its line counted from 1, as listed below),
  and "nikalo": how code works it out of the motion, one of:
  {{"x": c, "t": T}}, {{"v": c, "t": T}}, {{"a": c, "t": T}}, {{"chaal": c, "t": T}}, {{"ausat_v": c, "t": [t1, t2]}},
  {{"ausat_chaal": c, "t": [t1, t2]}}, {{"doori": c, "t": [t1, t2]}} (path length), {{"visthapan": c, "t": [t1, t2]}},
  {{"ausat_a": c, "t": [t1, t2]}} (average acceleration, Δv/Δt), {{"secant": c, "t": T, "dt": d}}, {{"kab": c, "x": X}} (first time its x is X), {{"rukna": c}}, {{"ucchtam": c}},
  {{"sapeksh_v": [b, a], "t": T}} (b's velocity as seen from a), {{"pichhla_sira": c, "t": T}} (where a long thing's back
  end is). Where the script rounds ("lagbhag"), give "chhoot" (the share it may differ by, "0.05").
- kitab: each number the BOOK ITEMS state about a motion, the same way, with "kahan" the book item's id.
- chhota: in each thing, a short name for its arrow on the screen ("aapki train", "doosri train", "bus").
- anumaan: a motion the script SHOWS without giving numbers (a train starting from the platform, a train going round a
  bend's straight part, a person walking to a shop) may be in the model too, so the film can show it moving: give it
  plain true numbers of your choice (a train starting at 0.5 m/s²) and mark the thing "anumaan": true; BIE then shows
  it moving but never writes its numbers on the screen, and no fact (likha) may be about it.
- drishya: the scenes BIE's film shows on its photo-look stage, where these things are SEEN moving: for each stretch of
  the script that shows some of them moving together, one scene with "naam" (Hinglish), "cheez" (the ids that move in it,
  at most two, the one the learner rides or follows first), "jagah" (the place: "rail2" a straight double railway through
  fields, "pul" the same railway with a bridge, "sadak" a straight road through fields, "imarat" a building beside open
  ground where x is the height above the ground, plus upward (a ball thrown up from its roof, a stone dropped); only
  these), "kahan" (the lines
  it covers: ["<point id> lines <a>-<b>"]), and when the script ties a moment of the motion to a line (an engine reaching
  the bridge when the clock reads 0), "t_par": {{"kahan": "<point id> line <n>", "t": "<the model's time then>"}}; a
  thing that stands still in the scene (a bridge, a building's roof, and every named place the lines measure from or
  stop at: a station, a pole, a farmer standing by the track) as "sthir": [{{"naam": "pul", "x": ["<from>", "<to>"]}}],
  [{{"naam": "Kota station", "x": ["<from>", "<to>"]}}] or [{{"naam": "imarat", "x": ["0", "<its height>"]}}]. Leave out a stretch that happens nowhere among these
  places (a ball rolling inside a coach).
Choose x = 0 and the start times so that the script's own story reads true (a train that reaches a bridge after some
seconds starts that far back). Never bend a motion to reach a number: if the script's number cannot come out of a true
motion, keep the motion and say so in kya ("script kehti hai …, gati se …").

EXAMPLE, of another chapter. Learn the form, never copy:
{example}

BOOK ITEMS of this heading:
{book}

SCRIPT of this heading (point id, then its lines numbered):
{script}

WRITE one file, {work}/gati.json, in the example's form, and reply DONE."""

GATI_AGAIN = """BIE's code read {work}/gati.json and found these problems:
{problems}
Mend them in the file. Mend the motion, never a number alone: if a number the script says does not come out of the
motion, the motion or the fact's nikalo is wrong. Then reply DONE."""

GATI_CHHOOTE = """{work}/gati.json holds and is true. These lines of the script say a length, a time or a speed that nothing in it gives:
{left}
Where the number is one of a motion the script tells (its own car, a second run at another speed, a stop later in the story), add that
motion or that fact. Leave the ones that are nobody's motion: a planet's radius, a day of 24 hours, a hill, a wrong guess the script
goes on to break. Change nothing else, and reply DONE."""


def is_motion(course: str, title: str) -> bool:
    """A Physics heading about motion gets a gati model, every other heading the process model."""
    return "physics" in str(course or "").lower() and bool(MOTION.search(f"{course} {title}"))


def held_gati(heading: str) -> list:
    from bie.brain.saancha import gati
    return [gati.HERE / f"{name}.json" for name in gati.sab() if heading in (gati.lao(name).get("heading") or [])]


def script_points(script: dict, heading: str) -> dict:
    """The heading's script points, id → its lines (the sentences the film says, in order)."""
    from bie.brain import studio_script
    return {str(p.get("id")): studio_script.sentences(p) for part in script.get("parts") or []
            if str(part.get("section") or "") == heading for p in part.get("points") or [] if p.get("id")}


def gati_problems(draft: dict, heading: str, points: dict, items) -> list:
    from bie.brain.saancha import gati
    out = []
    if heading not in [str(h) for h in draft.get("heading") or []]:
        out.append(f"heading: write [\"{heading}\"]")
    if not draft.get("cheezein"):
        out.append("cheezein: no thing that moves")
    if not draft.get("likha"):
        out.append("likha: the script's numbers are not there; every number the script says about a motion is a fact")
    try:
        out += gati.jaanch(draft)
    except Exception as exc:                        # a form no check expected: said back, never a crash
        out.append(f"the file cannot be read as a motion model: {type(exc).__name__}: {str(exc)[:200]}")
    return out + gati.kahan_problems(draft, points, items)


def held(heading: str) -> list:
    """The repository's own models of this heading: the writer is refused them."""
    from bie.brain import saancha
    return [saancha.HERE / f"{name}.json" for name in saancha.sab() if heading in (saancha.lao(name).get("heading") or [])]


def section_of(videos: str) -> str:
    return str(videos or "").strip().removeprefix("h").replace("-", ".")


def _run_gati(args, summary, out, work, items, title, heading, started, usage, run, binary, model_name, effort) -> dict:
    import vm_claude
    import vm_claude_tags
    import vm_studio
    from bie.brain.saancha import gati
    summary.update(kind="gati")
    try:
        script = vm_studio.read_json(args.from_run, "script.json")
        points = script_points(script, heading)
        if not points:
            raise SystemExit(f"from_run: its script has no point of heading {heading}")
        hold = held_gati(heading)
        summary["held"] = [str(p.relative_to(ROOT)) for p in hold]
        env = vm_claude.environment()
        binary = binary or shutil.which("claude") or "claude"
        session, problems, draft, left, told = "", [], None, {}, False
        said = "\n".join(f"{pid}\n" + "\n".join(f"  line {n}: {s}" for n, s in enumerate(lines, 1)) for pid, lines in points.items())
        for round_no in range(MAX_ROUNDS + 1):
            task = GATI_TASK.format(heading=heading, title=title, work=work,
                                    example=json.dumps(GATI_EXAMPLE, ensure_ascii=False, separators=(",", ":")),
                                    book="\n\n".join(f"[{i}] {x['content']}" for i, x in items.items()), script=said) \
                if round_no == 0 else GATI_AGAIN.format(work=work, problems="\n".join(f"- {p}" for p in problems[:60])) if problems else \
                GATI_CHHOOTE.format(work=work, left="\n".join(f"- {where}: {', '.join(what)}" for where, what in list(left.items())[:80]))
            cmd = vm_claude_tags.command(task, work, binary=binary, env=env, session=session, hold=hold, model=model_name, effort=effort)
            step_started = time.time()
            try:
                result = vm_claude.call_writer(cmd, env, run)
            except vm_claude.Limit as stop:
                raise SystemExit("the writer stopped at the plan's limit: " + stop.text) from None
            session = str(result.get("session_id") or session)
            got = vm_claude.usage_of(result)
            for k in usage:
                usage[k] += got[k]
            draft, problems = vm_claude_tags.read_json(work / "gati.json", "gati.json")
            if draft is not None:
                problems = gati_problems(draft, heading, points, items)
                left = {} if problems else gati.chhoote(draft, points)
            summary["steps"].append({"round": round_no, "turns": result.get("num_turns"), "usage": got, "problems": len(problems),
                                     "minutes": round((time.time() - step_started) / 60, 1), "chhoote": len(left)})
            if not problems:
                if told or not left:                    # a true model that knows nothing of the script's own car is asked about once
                    break
                told = True
        if draft:
            summary["chhoote"] = left
            summary.update(cheezein=len(draft.get("cheezein") or {}), likha=len(draft.get("likha") or []),
                           kitab=len(draft.get("kitab") or []))
            if hold:
                summary["mel"] = {p.stem: gati.mel(gati.lao(p.stem), draft) for p in hold}
                if not problems:                        # what the held model knew and this one leaves out comes back in
                    (work / "gati-likha.json").write_text(json.dumps(draft, ensure_ascii=False, indent=1), encoding="utf-8")
                    whole = draft
                    for p in hold:
                        whole = gati.milao(whole, gati.lao(p.stem))
                    (work / "gati.json").write_text(json.dumps(whole, ensure_ascii=False, indent=1), encoding="utf-8")
                    summary["milao"] = {p.stem: gati.mel(gati.lao(p.stem), whole)["facts"] for p in hold}
        summary.update(status="ok" if not problems else "needs_fix", problems=problems, rounds=len(summary["steps"]))
    except SystemExit as exc:
        summary["error"] = str(exc)
    except Exception as exc:                        # the runner publishes the folder either way; the error says why
        summary["error"] = f"{type(exc).__name__}: {str(exc)[:300]}"
    summary["usage"] = usage
    summary["minutes"] = round((time.time() - started) / 60, 1)
    for name in PUBLISH:
        if (work / name).exists():
            shutil.copy(work / name, out / name)
    shutil.rmtree(work, ignore_errors=True)
    (out / "SUMMARY.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    return summary


def run_saancha(args, *, run=None, binary: str = "") -> dict:
    import subprocess

    import saancha_page
    import vm_claude
    import vm_claude_tags
    import vm_studio
    from bie.brain import saancha
    from bie.brain.saancha import likho
    run = run or subprocess.run
    out, started = Path(args.out), time.time()
    out.mkdir(parents=True, exist_ok=True)
    model_name = getattr(args, "writer_model", "") or vm_claude.MODEL
    effort = getattr(args, "effort", "") or vm_claude.EFFORT
    heading = section_of(args.videos)
    summary = {"schema": "bie.studio-run/1", "section": "studio", "stage": "saancha", "status": "failed", "maker": MAKER,
               "model": f"{model_name}, effort {effort}", "cost": {"total_inr": 0.0}, "error": None, "steps": [],
               "film": args.videos, "heading": heading}
    work, usage = out / "work", {"input_tokens": 0, "output_tokens": 0}
    try:
        chapter = vm_studio.read_json(args.chapter_map or args.from_run, "chapter_map.json")
        items = {i: x for i, x in (chapter.get("items") or {}).items() if x.get("ncert_section") == heading and x.get("content")}
        if not items:
            raise SystemExit(f"videos: the book has no item of heading {heading}")
        work.mkdir(exist_ok=True)
        hold = held(heading)
        summary["held"] = [str(p.relative_to(ROOT)) for p in hold]
        title = next((str(x.get("ncert_title") or "") for x in items.values()), "")
        if is_motion(getattr(args, "course", ""), title):
            return _run_gati(args, summary, out, work, items, title, heading, started, usage, run, binary,
                             model_name, effort)
        env = vm_claude.environment()
        binary = binary or shutil.which("claude") or "claude"
        session, problems, model = "", [], {}
        for round_no in range(MAX_ROUNDS + 1):
            task = TASK.format(heading=heading, title=title, work=work, example=json.dumps(EXAMPLE, ensure_ascii=False, separators=(",", ":")),
                               book="\n\n".join(f"[{i}] {x['content']}" for i, x in items.items())) if round_no == 0 else \
                AGAIN.format(work=work, problems="\n".join(f"- {p}" for p in problems[:60]))
            cmd = vm_claude_tags.command(task, work, binary=binary, env=env, session=session, hold=hold, model=model_name, effort=effort)
            step_started = time.time()
            try:
                result = vm_claude.call_writer(cmd, env, run)
            except vm_claude.Limit as stop:
                raise SystemExit("the writer stopped at the plan's limit: " + stop.text) from None
            session = str(result.get("session_id") or session)
            got = vm_claude.usage_of(result)
            for k in usage:
                usage[k] += got[k]
            draft, problems = vm_claude_tags.read_json(work / "likha.json", "likha.json")
            if draft is not None:
                try:
                    model, problems = likho.bano(draft, heading, items)
                except Exception as exc:              # a form no check expected: said back, never a crash
                    model, problems = {}, [f"the file cannot be read as a model: {type(exc).__name__}: {str(exc)[:200]}"]
            summary["steps"].append({"round": round_no, "turns": result.get("num_turns"), "usage": got, "problems": len(problems),
                                     "minutes": round((time.time() - step_started) / 60, 1)})
            if not problems:
                break
        if model:
            (work / "saancha.json").write_text(json.dumps(model, ensure_ascii=False, indent=1), encoding="utf-8")
            summary.update(kadam=len(model.get("kadam") or []), cheezein=len(model.get("cheezein") or {}), agar=len(model.get("agar") or []))
            if not problems:
                (work / "saancha.html").write_text(saancha_page.page(model), encoding="utf-8")
            if hold:
                summary["mel"] = {p.stem: likho.mel(saancha.lao(p.stem), model) for p in hold}
        summary.update(status="ok" if not problems else "needs_fix", problems=problems, rounds=len(summary["steps"]))
    except SystemExit as exc:
        summary["error"] = str(exc)
    except Exception as exc:                        # the runner publishes the folder either way; the error says why
        summary["error"] = f"{type(exc).__name__}: {str(exc)[:300]}"
    summary["usage"] = usage
    summary["minutes"] = round((time.time() - started) / 60, 1)
    for name in PUBLISH:
        if (work / name).exists():
            shutil.copy(work / name, out / name)
    shutil.rmtree(work, ignore_errors=True)
    (out / "SUMMARY.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    return summary
