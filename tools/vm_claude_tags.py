"""Stage ``tags`` of the Claude maker: BIE's writer tags every teacher line of one heading with the sawaal-suchi (design v2,
padav 2: the blind tag test, Navin's yes of 5 December 2026, 18:34, "Shuru karo").

The writer (Claude Code on this machine, a new session) gets the heading's teacher lines, the book items they teach, the
sawaal-suchi (``bie/brain/sawaal_suchi.json``) and the example tags of other headings (``bie/brain/namuna_tags/``), and
writes ``tags.json``: the heading's vastu-kosh, its picture worlds and one answer set per line. BIE checks the answers
against the lists (``bie.brain.sawaal.check``) and gives the problems back, at most ``MAX_ROUNDS`` times.

What it may do is less than the script stage: read the repository and its work folder, write only in the work folder, and
no command at all (BIE runs the check). This machine's sign-ins, keys, the chat copy, ``/etc`` and ``/root`` are refused,
and so are the golden film of the same heading with the files that describe it (its ``HOLD.json``) and example tags of
the same heading (Navin, 5 December 2026, 18:27: the golden of the heading under test is held back, a passed film of
another heading shows the level).
"""
from __future__ import annotations

import json
import shutil
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(ROOT / "tools"))

MAKER = "claude (Claude Code on Navin's Claude plan): BIE's writer tagging lines with the sawaal-suchi"
MAX_ROUNDS = 3
PUBLISH = ("tags.json", "lines.md", "check.json")

TASK = """You are BIE's writer. For heading {title} ({film}, {n} teacher lines) tag every teacher line with BIE's sawaal-suchi,
so that BIE's code, not a guess, decides what the film shows.

Read first:
- bie/brain/sawaal_suchi.json: the closed lists (kaam, shape, scale, kriya) with what BIE's code does for each name, the
  line fields, the world fields, the vastu-kosh fields, and what code works out by itself (never tag those);
- bie/brain/sawaal.py: how BIE checks your tags (``check``);
- the example tags of another heading in bie/brain/namuna_tags/ (a passed film's lines, tagged): learn the way, never copy;
- {work}/lines.md: the teacher lines, numbered, each with the script's kind and screen note; {work}/book.md: the book items.
You may read .claude/skills/bie-scene-planner/SKILL.md for BIE's way of showing.{hold}

Write {work}/tags.json (schema "bie.line-tags/1", "film": "{film}"), the same shape as the example:
1. "vastu_kosh": every thing this heading shows, once: naam, asli_shakal (its true shape), rang (one colour key for the
   heading), hilte_hisse (what moves and how: a spinning part is seen face-on), duniya, scale, asli_naap (its real size);
2. "duniya": every picture world, once: naam, scale, jagahen (the places things go between), cheezon_ki_jagah (where
   things sit), misaal_ka_mel (for a misaal world: which part stands for which thing of the science; else ""),
   peeche_chalti (what keeps moving behind every line of this world and along which path, for example H⁺ flowing
   across the membrane or the dam's water; else "");
3. "lines": for every line n = 1 .. {n}: kaam (one or two), shape, duniya, cheezein (1-4 vastu-kosh names), kriya, shabd
   (the line's own word the kriya happens on, as written in the line), raasta ("from → to", when something goes; else ""),
   badlaav (the state after, when something forms, breaks, is counted or changes shape; else ""), dekhna (one short
   sentence: what the learner must see).
Only names from the lists; answer what the line itself does, the way a teacher would show it to a learner of this course
({course}). Learned from the first blind test (tg1): a route is shown by the thing going along it; a line that says
something is made shows it being made; a question is asked by an action in the picture when it can be (a thing tries
and falls back), a card only when it cannot; "dekhna" names exactly what is seen (which experiment, which result).
When the file is written, reply DONE."""

AGAIN = """BIE checked {work}/tags.json against the sawaal-suchi and found these problems:
{problems}
Fix every one in {work}/tags.json (change only what a problem names) and reply DONE."""


def held(film_id: str) -> list:
    """The repository paths a tagger of this heading may not read: its golden film with the files that describe it, and
    example tags of the same heading."""
    import vm_claude_film
    from bie.brain import sawaal
    paths = list(vm_claude_film.held(film_id))
    name = vm_claude_film.golden_of(film_id) or (film_id[1:].replace("-", ".") if film_id.startswith("h") else film_id)
    own = sawaal.NAMUNA_TAGS / f"{name}.json"
    if own.exists():
        paths.append(own)
    return paths


def command(task: str, work: Path, *, binary: str, env: dict, session: str = "", hold=(), model: str = "",
            effort: str = "") -> list:
    """The Claude Code call: read the repository and the work folder, write and edit only in the work folder, no command;
    the machine's secrets and the held paths refused. ``model`` and ``effort`` default to the script writer's."""
    import vm_claude
    refused = vm_claude.refused(env)
    for path in hold:
        refused += [f"Read(/{path}/**)", f"Read(/{path})"]
    cmd = [binary, "-p", task, "--model", model or vm_claude.MODEL, "--effort", effort or vm_claude.EFFORT,
           "--output-format", "json",
           "--permission-mode", "dontAsk", "--add-dir", str(work),
           "--allowedTools", f"Read(/{ROOT}/**)", f"Read(/{work}/**)", "Glob", "Grep", f"Write(/{work}/**)",
           f"Edit(/{work}/**)", "--disallowedTools", *refused]
    if session:
        cmd += ["--resume", session]
    return cmd


def lines_md(question: dict) -> str:
    out = []
    for n, line in enumerate(question.get("teacher_lines") or [], 1):
        text = line if isinstance(line, str) else line.get("roman") or ""
        note = "" if isinstance(line, str) else str(line.get("note") or "")
        out.append(f"{n}. {text}" + (f"\n   ({note})" if note else ""))
    return "\n".join(out) + "\n"


def line_texts(question: dict) -> list:
    return [line if isinstance(line, str) else line.get("roman") or "" for line in question.get("teacher_lines") or []]


def read_tags(work: Path) -> tuple:
    path = work / "tags.json"
    if not path.exists():
        return None, ["tags.json was not written"]
    try:
        return json.loads(path.read_text(encoding="utf-8")), []
    except json.JSONDecodeError as exc:
        return None, [f"tags.json is not JSON: {exc}"]


def run_tags(args, *, run=None, binary: str = "") -> dict:
    import subprocess
    import vm_claude
    import vm_studio
    from bie.brain import sawaal, studio_script
    run = run or subprocess.run
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    started = time.time()
    model = getattr(args, "writer_model", "") or vm_claude.MODEL
    effort = getattr(args, "effort", "") or vm_claude.EFFORT
    summary = {"schema": "bie.studio-run/1", "section": "studio", "stage": "tags", "status": "failed", "maker": MAKER,
               "model": f"{model}, effort {effort}", "cost": {"total_inr": 0.0}, "error": None,
               "steps": [], "film": args.videos}
    work = out / "work"
    usage = {"input_tokens": 0, "output_tokens": 0}
    try:
        base = args.chapter_map or args.from_run
        chapter = vm_studio.read_json(base, "chapter_map.json")
        naksha = vm_studio.maybe_json(base, "naksha.json")
        script = vm_studio.read_json(args.from_run, "script.json")
        films = studio_script.film_questions(script, chapter, naksha, wanted=[args.videos])["questions"]
        if len(films) != 1:
            raise SystemExit(f"videos: {args.videos!r} names {len(films)} headings; one is needed")
        question = films[0]
        items = chapter.get("items") or {}
        taught = [p.get("item_id") for p in question.get("points") or [] if p.get("item_id") in items] or \
            [i for i, item in items.items() if item.get("ncert_section") == (question.get("heading") or {}).get("section")
             and item.get("content")]
        work.mkdir(exist_ok=True)
        (work / "lines.md").write_text(lines_md(question), encoding="utf-8")
        (work / "book.md").write_text("\n\n".join(f"[{i}] {items[i].get('content', '')}" for i in taught), encoding="utf-8")
        texts = line_texts(question)
        hold = held(args.videos)
        summary["held"] = [str(Path(p).relative_to(ROOT)) for p in hold]
        hold_note = ("" if not hold else "\nThe golden film of this heading and the files that describe it are held back "
                     "from you (a test): do not look for them; tag from the script.")
        fill = dict(work=work, film=args.videos, title=(question.get("heading") or {}).get("title") or args.videos,
                    n=len(texts), course=args.course or "", hold=hold_note)
        env = vm_claude.environment()
        binary = binary or shutil.which("claude") or "claude"
        session, problems = "", []
        for round_no in range(MAX_ROUNDS + 1):
            task = TASK.format(**fill) if round_no == 0 else AGAIN.format(work=work, problems="\n".join(
                f"- {p}" for p in problems[:80]))
            cmd = command(task, work, binary=binary, env=env, session=session, hold=hold, model=model, effort=effort)
            step_started = time.time()
            try:
                result = vm_claude.call_writer(cmd, env, run)
            except vm_claude.Limit as stop:
                raise SystemExit("the writer stopped at the plan's limit: " + stop.text) from None
            session = str(result.get("session_id") or session)
            got = vm_claude.usage_of(result)
            for k in usage:
                usage[k] += got[k]
            tags, problems = read_tags(work)
            if tags is not None:
                problems = sawaal.check(tags, texts)
            summary["steps"].append({"round": round_no, "turns": result.get("num_turns"), "usage": got,
                                     "minutes": round((time.time() - step_started) / 60, 1), "problems": len(problems),
                                     "reply": str(result.get("result") or "")[-300:]})
            if not problems:
                break
        (work / "check.json").write_text(json.dumps({"problems": problems}, ensure_ascii=False, indent=1),
                                         encoding="utf-8")
        summary.update(status="ok" if not problems else "needs_fix", problems=problems, rounds=len(summary["steps"]),
                       lines=len(texts))
    except SystemExit as exc:
        summary["error"] = str(exc)
    except Exception as exc:                        # the runner publishes the folder either way; the error says why
        summary["error"] = f"{type(exc).__name__}: {str(exc)[:300]}"
    for name in PUBLISH:
        if (work / name).exists():
            shutil.copy(work / name, out / name)
    summary["usage"] = usage
    shutil.rmtree(work, ignore_errors=True)
    summary["minutes"] = round((time.time() - started) / 60, 1)
    (out / "SUMMARY.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    return summary
