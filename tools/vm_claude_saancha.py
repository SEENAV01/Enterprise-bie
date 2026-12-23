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
PUBLISH = ("likha.json", "saancha.json", "saancha.html")

EXAMPLE = {
    "schema": "bie.saancha-likha/1", "naam": "Chune ka bhatta: limestone se bujha chuna", "srot": "Class 10 Science, Chapter 1",
    "had": "Garmi aur samay ki ginti ismein nahi hai.",
    "jagahen": {"Bhatta": {}, "Hawa": {}, "Paani ki tanki": {}},
    "cheezein": {"Limestone": {"sutra": "CaCO3", "charge": 0, "aaya": "khadaan ke patthar se"}, "Quicklime": {"sutra": "CaO", "charge": 0}, "CO₂": {"sutra": "CO2", "charge": 0},
                 "Paani": {"sutra": "H2O", "charge": 0, "aaya": "nal se bhara hua"}, "Bujha chuna": {"sutra": "CaH2O2", "charge": 0}, "Bhatte ki aag": {"machine": True}},
    "shuru": {"Limestone@Bhatta": 3, "Paani@Paani ki tanki": 5},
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


def held(heading: str) -> list:
    """The repository's own models of this heading: the writer is refused them."""
    from bie.brain import saancha
    return [saancha.HERE / f"{name}.json" for name in saancha.sab() if heading in (saancha.lao(name).get("heading") or [])]


def section_of(videos: str) -> str:
    return str(videos or "").strip().removeprefix("h").replace("-", ".")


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
