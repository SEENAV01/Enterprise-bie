"""Stage ``tags`` of the Claude maker: the chhaya. BIE's writer answers the sawaal-suchi for every teacher line of a heading,
after the script and without changing it (design v2, padav 2, route B; the blind tag tests from Navin's yes of 5 December
2026, 18:34, "Shuru karo"; the chhaya of a whole heading from his words of 6 December 2026, 09:26).

``videos`` names one film (``h11-6-3a``), a heading (``h11-7-2``: all its films) or films joined by commas. The writer
(Claude Code on this machine, a new session, NIYAM TG-1: opus, effort xhigh) gets everything in one message: the
sawaal-suchi in short, an example chhaya of another heading (a passed film's lines, tagged), the book items and the
teacher lines of every film. It writes the heading's things and worlds once (``kosh.json``) and one lines file per film
(``lines-<film>.json``). BIE joins them into each film's tags (``bie.brain.chhaya``), checks them against the lists and
gives the problems back, at most ``MAX_ROUNDS`` times, and publishes each film's tags, the chhaya bundle and its rough
storyboard (``tools/chhaya_board.py``).

Navin, 6 December 2026: "Chhaya extra bojh na bane balki aage ka poora time aur tokens bachaye". So the writer reads no
file: what it needs is in the message, its tools are writing and editing in its work folder and reading back what it
wrote. This machine's sign-ins, keys, the chat copy, ``/etc`` and ``/root`` are refused, and so are the golden film of a
film of the heading with the files that describe it (its ``HOLD.json``) and the example tags of the same heading (Navin,
5 December 2026, 18:27).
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

MAKER = "claude (Claude Code on Navin's Claude plan): BIE's writer writing the chhaya with the sawaal-suchi"
MAX_ROUNDS = 3
PUBLISH = ("tags.json", "lines.md", "check.json", "chhaya.json", "board.html")
EXAMPLES = ("11.6.3a", "11.6.3c")          # the golden first; the other when the golden is the heading under test

TASK = """You are BIE's writer. Write the chhaya of heading {title} ({films_note}): for every teacher line, the answers of
BIE's sawaal-suchi, so that BIE's code, not a guess, decides what the film shows (and later finds old pictures, catches
faults before the film is made, and leaves the film maker nothing to guess).

The script is final. Never change, drop or join a line. When a line's showing fits no name of the lists, keep the nearest
names and write in "naya" what new saancha or way of showing it needs (the script never bends to the lists).
Everything you need is in this message: do not look for other files. BIE checks what you write and tells you any problem.

{lists}

Learned from the blind tests: a route is shown by the thing going along it (a line about two routes shows something
travelling them); a line that says something is made shows it being made; a question is asked by an action in the picture
when it can be (a thing tries and falls back), a card only when it cannot; every world names what keeps moving behind its
lines (peeche_chalti) when something does; "dekhna" names exactly what is seen (which experiment, which result); a thing
going round a path is aana-jaana with its raasta, ghoomna is a spin in place.

Learned from writing many films at once: a story moves through its own places and moments (the old lab, the scientist's
room, a hall that doubts him, the experiment, the prize): each is its own world, never one world for the whole story; and
a line saying that experiments proved something shows that experiment being done and what came out, even when a later
film of the heading teaches it in full. Keep every line as full as when one film is written alone.

Molecules and what breaks or joins (21 December 2026: BIE's film code draws any molecule from its structure and checks
every break and join, so no chapter needs a list made by hand; you understand the line, the code draws and checks):
- every thing of the vastu-kosh that is a real molecule gets "smiles" (the whole molecule's SMILES; for a class, one real
  member: a fatty acid as palmitic acid, a protein as a short peptide, starch as a few glucose) and "sutra" (its formula,
  C3H8O3); a particle (electron, proton), an ion of one atom, a machine or a protein complex (ATP synthase) gets neither;
- every line whose kriya is judna, tootna or roop badalna and whose cheezein include such a molecule gets "hisaab":
  {{"pehle": {{"<vastu-kosh name>": count}}, "baad": {{"<vastu-kosh name>": count}}}}; counts are whole numbers ("kai" only
  when the book gives none). BIE checks that carbon before equals carbon after, so name what carries carbon in or out
  (CO2, CoA) and put it in the vastu-kosh too; water and phosphate may be left out. Example: a fat's split is
  {{"pehle": {{"Fat molecule": 1}}, "baad": {{"Glycerol": 1, "Fatty acid": 3}}}}.

EXAMPLE: the chhaya of another heading ({example_name}, a passed film, tagged line by line). Learn the way, never copy:
{example}

BOOK ITEMS this heading teaches:
{book}
{model}
TEACHER LINES ({n} in all; n starts at 1 in each film):
{lines}

WRITE in {work}:
1. kosh.json: {{"schema": "bie.chhaya-kosh/1", "heading": "{heading}", "vastu_kosh": [...], "duniya": [...]}}: every
   thing and every picture world of the whole heading, once (the same thing keeps one name and one colour in every film);
2. then, film by film, one file each: {files}; each {{"schema": "bie.chhaya-lines/1", "film": "<film>", "lines": [...]}}
   with one entry per teacher line of that film: n, kaam, shape, duniya, cheezein, kriya, shabd, raasta, badlaav, hisaab
   (when it is due), dekhna, and naya only when needed.
When every file is written, reply DONE."""

MODEL = """
THE HEADING'S CHECKED MODEL (what takes part in each step, how many and where; BIE holds every hisaab to it, so take your
counts from here and never work them out again):
{model}
"""

AGAIN = """BIE checked the chhaya in {work} against the sawaal-suchi and found these problems:
{problems}
Fix every one in the file it names (kosh.json for vastu_kosh and duniya, lines-<film>.json for a film's line; change only
what a problem names) and reply DONE."""


def brief_lists(lists: dict) -> str:
    """The sawaal-suchi in short: every closed list with what each name is and what BIE's code does with it, the fields,
    and what code works out itself."""
    out = []
    for key, what, does in (("kaam", "pehchaan", "code"), ("shape", "pehchaan", "code"), ("scale", "pehchaan", "look"),
                            ("kriya", "bie", "")):
        rows = [f"  {e['naam']}: {e.get(what, '')}" + (f" | BIE: {e[does]}" if does and e.get(does) else "")
                for e in lists.get(key) or []]
        out.append(f"{key.upper()} (only these names):\n" + "\n".join(rows))
    out.append("LINE FIELDS:\n" + "\n".join(f"  {f['khana']} ({f['kab']}): {f['jawab']}" for f in lists.get("line") or []))
    out.append("WORLD FIELDS (duniya: naam, scale, jagahen, cheezon_ki_jagah, misaal_ka_mel, peeche_chalti):\n" +
               "\n".join(f"  {f['khana']}: {f['jawab']}" for f in lists.get("duniya") or []))
    out.append("VASTU-KOSH FIELDS (naam, asli_shakal, rang, hilte_hisse, duniya, scale, asli_naap; smiles and sutra for a "
               "molecule): " +
               "; ".join(lists.get("vastu_kosh") or []))
    out.append("BIE'S CODE WORKS THESE OUT ITSELF (never tag them):\n" +
               "\n".join(f"  {c['cheez']}: from {c['kahan_se']}" for c in lists.get("code_khud") or []))
    return "\n\n".join(out)


def held(film_id: str) -> list:
    """The repository paths a tagger of this film may not read: its golden film with the files that describe it, and
    example tags of the same heading."""
    import vm_claude_film
    from bie.brain import sawaal
    paths = list(vm_claude_film.held(film_id))
    name = vm_claude_film.golden_of(film_id) or (film_id[1:].replace("-", ".") if film_id.startswith("h") else film_id)
    own = sawaal.NAMUNA_TAGS / f"{name}.json"
    if own.exists() and own.resolve() not in {p.resolve() for p in paths}:   # the film stage holds it too (golden film)
        paths.append(own)
    return paths


def example_for(hold: list) -> tuple:
    """(name, text) of the example chhaya the writer learns from: the golden's, unless it is held from this heading."""
    from bie.brain import sawaal
    held_paths = {Path(p) for p in hold}
    for name in EXAMPLES:
        path = sawaal.NAMUNA_TAGS / f"{name}.json"
        if path.exists() and path not in held_paths:
            data = json.loads(path.read_text(encoding="utf-8"))
            return name, json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return "", "(none)"


def command(task: str, work: Path, *, binary: str, env: dict, session: str = "", hold=(), model: str = "",
            effort: str = "") -> list:
    """The Claude Code call: write, edit and read back only in the work folder, no command and no other file; the
    machine's secrets and the held paths refused. ``model`` and ``effort`` default to the script writer's (TG-1)."""
    import vm_claude
    refused = vm_claude.refused(env)
    for path in hold:
        refused += [f"Read(/{path}/**)", f"Read(/{path})"]
    cmd = [binary, "-p", task, "--model", model or vm_claude.MODEL, "--effort", effort or vm_claude.EFFORT,
           "--output-format", "json",
           "--permission-mode", "dontAsk", "--add-dir", str(work),
           "--allowedTools", f"Read(/{work}/**)", f"Write(/{work}/**)", f"Edit(/{work}/**)",
           "--disallowedTools", *refused]
    if session:
        cmd += ["--resume", session]
    return cmd


def line_texts(question: dict) -> list:
    return [line if isinstance(line, str) else line.get("roman") or "" for line in question.get("teacher_lines") or []]


def lines_md(question: dict) -> str:
    out = []
    for n, line in enumerate(question.get("teacher_lines") or [], 1):
        text = line if isinstance(line, str) else line.get("roman") or ""
        note = "" if isinstance(line, str) else str(line.get("note") or "")
        out.append(f"{n}. {text}" + (f"\n   ({note})" if note else ""))
    return "\n".join(out) + "\n"


def film_id_of(question: dict) -> str:
    return str(question.get("film_id") or question.get("id") or "")


def heading_lines(questions: list) -> str:
    """Every film's teacher lines with its screen notes, film by film."""
    return "\n".join(f"== {film_id_of(q)}: {(q.get('heading') or {}).get('title') or ''} ({len(line_texts(q))} lines) ==\n"
                     + lines_md(q) for q in questions)


def read_json(path: Path, label: str) -> tuple:
    if not path.exists():
        return None, [f"{label} was not written"]
    try:
        return json.loads(path.read_text(encoding="utf-8")), []
    except json.JSONDecodeError as exc:
        return None, [f"{label} is not JSON: {exc}"]


def read_chhaya(work: Path, films: list) -> tuple:
    """(kosh, {film: lines file}, problems reading them)."""
    kosh, problems = read_json(work / "kosh.json", "kosh.json")
    parts = {}
    for film in films:
        part, more = read_json(work / f"lines-{film}.json", f"lines-{film}.json")
        problems += more
        if part is not None:
            parts[film] = part
    return kosh, parts, problems


def run_tags(args, *, run=None, binary: str = "") -> dict:
    import subprocess
    import vm_claude
    import vm_studio
    import chhaya_board
    from bie.brain import chhaya, pehchaan, saancha, sawaal, studio_script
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
        wanted = [w.strip() for w in str(args.videos or "").split(",") if w.strip()]
        questions = studio_script.film_questions(script, chapter, naksha, wanted=wanted)["questions"]
        if not questions:
            raise SystemExit(f"videos: {args.videos!r} names no film of this script")
        films = [film_id_of(q) for q in questions]
        texts = {film_id_of(q): line_texts(q) for q in questions}
        items = chapter.get("items") or {}
        taught = []
        for q in questions:
            ids = [p.get("item_id") for p in q.get("points") or [] if p.get("item_id") in items] or \
                [i for i, item in items.items() if item.get("ncert_section") == (q.get("heading") or {}).get("section")
                 and item.get("content")]
            taught += [i for i in ids if i not in taught]
        heading = (questions[0].get("heading") or {})
        work.mkdir(exist_ok=True)
        (work / "lines.md").write_text(heading_lines(questions), encoding="utf-8")
        hold = []
        for film in films:
            hold += [p for p in held(film) if p not in hold]
        summary["held"] = [str(Path(p).relative_to(ROOT)) for p in hold]
        example_name, example = example_for(hold)
        summary["example"] = example_name
        n_all = sum(len(t) for t in texts.values())
        known = saancha.for_heading(heading.get("section") or "")     # the heading's one checked model, where it has one
        fill = dict(work=work, title=heading.get("title") or args.videos, heading=heading.get("section") or args.videos,
                    films_note=", ".join(f"{f} ({len(texts[f])} lines)" for f in films), n=n_all,
                    lists=brief_lists(sawaal.load()), example_name=example_name, example=example,
                    book="\n\n".join(f"[{i}] {items[i].get('content', '')}" for i in taught) or "(none)",
                    model=MODEL.format(model=saancha.brief(known)) if known else "",
                    lines=heading_lines(questions), files=", ".join(f"lines-{f}.json" for f in films))
        env = vm_claude.environment()
        binary = binary or shutil.which("claude") or "claude"
        session, problems = "", []
        kosh, parts = None, {}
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
            kosh, parts, problems = read_chhaya(work, films)
            if kosh is not None:
                problems += chhaya.check_heading(kosh, parts, texts)
                if known:
                    problems += [f"lines-{f}.json {m}" for f, part in parts.items() for m in saancha.film_jaanch(part, fill["heading"])]
            summary["steps"].append({"round": round_no, "turns": result.get("num_turns"), "usage": got,
                                     "minutes": round((time.time() - step_started) / 60, 1), "problems": len(problems),
                                     "reply": str(result.get("result") or "")[-300:]})
            if not problems:
                break
        (work / "check.json").write_text(json.dumps({"problems": problems}, ensure_ascii=False, indent=1),
                                         encoding="utf-8")
        if kosh is not None:
            tags_by_film = chhaya.films(kosh, parts)
            for film, tags in tags_by_film.items():
                (out / f"tags-{film}.json").write_text(json.dumps(tags, ensure_ascii=False, indent=1), encoding="utf-8")
            if len(films) == 1 and films[0] in tags_by_film:
                (work / "tags.json").write_text(json.dumps(tags_by_film[films[0]], ensure_ascii=False, indent=1),
                                                encoding="utf-8")
            bundle = {"schema": "bie.chhaya/1", "heading": fill["heading"], "title": fill["title"],
                      "films": {f: {"title": (q.get("heading") or {}).get("title") or "", "lines": texts[f],
                                    "tags": tags_by_film[f]} for f, q in zip(films, questions) if f in tags_by_film},
                      "problems": problems, "jaan": chhaya.jaan(list(tags_by_film.values())),
                      "almaari": chhaya.almaari(kosh), "naye": chhaya.naye(tags_by_film),
                      "pehchaan": pehchaan.clashes(kosh)}         # one thing under two names, or a wrong structure: said
            (work / "chhaya.json").write_text(json.dumps(bundle, ensure_ascii=False, indent=1), encoding="utf-8")
            summary["jaan"] = bundle["jaan"]
        summary.update(status="ok" if not problems else "needs_fix", problems=problems, rounds=len(summary["steps"]),
                       lines=n_all, films=films)
    except SystemExit as exc:
        summary["error"] = str(exc)
    except Exception as exc:                        # the runner publishes the folder either way; the error says why
        summary["error"] = f"{type(exc).__name__}: {str(exc)[:300]}"
    summary["usage"] = usage
    summary["minutes"] = round((time.time() - started) / 60, 1)
    try:
        if (work / "chhaya.json").exists():
            bundle = json.loads((work / "chhaya.json").read_text(encoding="utf-8"))
            (work / "board.html").write_text(chhaya_board.page(bundle, summary), encoding="utf-8")
    except Exception as exc:                        # the storyboard is a view; its failure is reported, not fatal
        summary["board_error"] = f"{type(exc).__name__}: {str(exc)[:300]}"
    for name in PUBLISH:
        if (work / name).exists():
            shutil.copy(work / name, out / name)
    shutil.rmtree(work, ignore_errors=True)
    (out / "SUMMARY.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    return summary
