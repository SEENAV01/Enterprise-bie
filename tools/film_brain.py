"""Any brain at the same level for BIE's film stage (Navin, 3 December 2026: "claude vm ko aur chatgpt vm ko bhi apne
saman barabar le aao"; 06:20: "dimaag koi bhi ho, kaam usi level par ho"). ``tools/vm_claude_film.py`` runs the film
stage's steps (plan, place, review) with Claude Code, which reads the skill and the work folder itself and runs
``tools/film_check.py``. Codex on the ChatGPT plan runs read-only with no shell and no files (``codex_client``'s lean
call), so this module gives it the same things in its message and takes its files back:

- ``context``: the ``bie-scene-planner`` skill, every reference it names, BIE's rules (NIYAM), BIE's film form (the
  schema and the director's instructions of ``bie/brain/studio_film.py``) and the golden film's form, minus whatever is
  held back from this heading (its ``HOLD.json``);
- ``step_message``: one step's task with the work files it reads, and the pictures or frames it looks at attached;
- ``take_files``: the files of the reply (``<<<FILE name>>> ... <<<END>>>``), only the names the step writes, JSON
  checked, written into the work folder;
- ``findings``: ``tools/film_check.py``'s findings on what was written, sent back until it finds nothing or the rounds
  end, as Claude runs it until it finds nothing;
- ``agent_step`` (19:04, his security yes, used without opening the machine): Codex asks to LOOK at pictures and frames,
  READ text files and CHECK, and BIE serves each, turn after turn, up to ``TURNS`` replies a step.

Two picture helpers serve both brains: ``rule`` writes a copy of each picture with a percent ruler (lines every 10 %),
so points are read off the picture rather than guessed; ``sheets`` lays a film's frames out line by line on contact
sheets, for a brain that takes a few big images better than three hundred small ones.
"""
from __future__ import annotations

import base64
import io
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / ".claude" / "skills" / "bie-scene-planner"
NAMUNA = ROOT / "bie" / "brain" / "namuna_film"
NIYAM = ROOT / "docs" / "roadmap" / "NIYAM.md"
ROUNDS = 4                    # film_check rounds of the older one-message steps (agent steps have TURNS)
MAX_FILE = 40_000             # characters of one work file put in a message; a longer one is cut with a note
MAX_FINDINGS = 60
RULE_EVERY = 10               # percent between the ruler's lines
THUMB = (320, 180)            # one frame on a contact sheet
PER_ROW = 6
ROWS = 8
STEP_FILES = {               # what each step reads from the work folder and what it may write back
    "plan": (("lines.md", "question.json", "book.md"), ("plan.md", "film.json", "pictures.json", "english.json")),
    "place": (("lines.md", "question.json", "plan.md", "film.json", "pictures.json", "pictures-report.json"),
              ("film.json", "placed.json", "flips.json", "redraw.json")),
    "place again": (("lines.md", "question.json", "plan.md", "film.json", "pictures.json", "pictures-report.json",
                     "placed.json", "flips.json", "redraw.json"), ("film.json", "placed.json", "flips.json")),
    "review": (("lines.md", "question.json", "plan.md", "film.json", "pictures.json", "placed.json", "flips.json",
                "english.json", "watch.json", "build-report.json"),
               ("review.md", "film.json", "placed.json", "flips.json", "YAADEIN_NEW.md")),
}
REPORT_KEYS = ("problems", "dream_problems", "missing", "cuts", "minutes", "parts", "pairs")
# what a step must send at least once, whatever film_check says (job cx3, 3 December 2026: Codex answered the placement
# and the review in words, "film_check awaits BIE execution", and sent no file; the film was built with no part cut and
# no review). placed.json only when the form has parts to cut.
NEEDS = {"plan": ("plan.md", "film.json", "pictures.json", "english.json"), "place": ("film.json", "placed.json"),
         "place again": ("film.json", "placed.json"), "review": ("review.md", "film.json")}
WORK = """You are the planner and director of this film. BIE runs you through Codex with no shell and no files: every file
the step below names is in this message (inside <work-files>, each between <file> tags; "{work}" is this film's work
folder), the skill and BIE's form are in BIE's instructions above, and the pictures or frames the step asks you to look
at are attached in the order <bie-images> lists. Where the step says to write files, reply with each file whole as

<<<FILE name>>>
(the whole content)
<<<END>>>

and nothing else, except one short line after the last block. No ``` fences inside a block. JSON files must be valid
JSON. Where the step says to run
film_check, BIE runs it on what you send and replies with its findings; then send again only the files you change,
each whole.

"""
# Navin, 3 December 2026, 19:04: "codex Wale faisle mein security oar meri haan hai tum use usi level par leke aao". The
# brain test showed what Codex lacked against the VM Claude: eyes and checks of its own, again and again (the VM Claude
# took 65, 14 and 125 turns; Codex had one message a step and four rounds). BIE now serves them: Codex asks, BIE opens the
# picture, the frame or the file and runs film_check, as often as the step needs. Codex still runs read-only with no
# shell, so nothing on the machine (keys, sign-ins, the deploy key) is in its reach: the same eyes and checks with no new
# opening on the VM.
TURNS = 30                    # Codex's replies in one step, each with whatever it asked to see
MAX_LOOKS = 10                # pictures or frames attached in one turn
MAX_READ = 60_000             # characters of one text file served
LOOKABLE = (".png", ".jpg", ".jpeg", ".webp")
AGENT = """You also have BIE's eyes and checks, as the VM Claude has, for up to {turns} replies in this step. Ask in any
reply, alone or with files:

<<<LOOK path>>>   BIE attaches that picture or frame in its next message. Paths inside {{work}}: pictures/<id>.png,
                  pictures/ruled/<id>.jpg (with the percent ruler), frames/<line>-<second>.jpg; a folder name lists its
                  files. Up to {looks} images a reply.
<<<READ path>>>   BIE puts that text file in its next message: a file of {{work}} or of BIE's repository (for example
                  bie/brain/studio_film.py, tools/film_check.py), {read} characters at a time. A longer file says where
                  it was cut; <<<READ path @N>>> gives the next {read} characters from character N.
<<<CHECK>>>       BIE runs film_check on the files you have sent so far and shows you what it finds.

Look at as much as you need before you write, and check after you write. When the step is done and film_check finds
nothing, reply <<<DONE>>> with one short line.

"""
SEEN = "[an image BIE showed earlier; ask again with LOOK to see it again]"
LOOK = re.compile(r"<<<LOOK\s+([^<>\n]+?)\s*>>>")
READ = re.compile(r"<<<READ\s+([^<>\n]+?)\s*>>>")
AT = re.compile(r"^(.*?)\s+@\s*(\d+)$")      # READ path @N: from character N
FRAME = re.compile(r"^(\d+)-(\d+(?:\.\d+)?)\.jpe?g$", re.I)   # frames/<line>-<second>.jpg
FINDINGS = """BIE wrote your files and ran film_check (round {round} of {rounds}). It found:
{found}
Fix them in the form and send again, whole, only the files you change."""
BLOCK = re.compile(r"<<<FILE\s+([A-Za-z0-9_.-]+)\s*>>>\s*\n(.*?)\n?<<<END>>>", re.S)
FENCE = re.compile(r"```[A-Za-z]*\n(.*?)\n?```", re.S)


def file_block(path: str, text: str) -> str:
    if len(text) > MAX_FILE:
        text = text[:MAX_FILE] + f"\n[... cut by BIE: {len(text) - MAX_FILE} more characters]"
    return f'<file path="{path}">\n{text}\n</file>'


def _held(path: Path, hold) -> bool:
    path = path.resolve()
    return any(path == Path(h).resolve() or Path(h).resolve() in path.parents for h in hold)


def pruned(value):
    """A form without its empty fields (the golden form is 127 KB with them, most of it "" and [])."""
    if isinstance(value, dict):
        out = {k: pruned(v) for k, v in value.items()}
        return {k: v for k, v in out.items() if v not in ("", [], {}, None) and v != {"x": -1, "y": -1}}
    if isinstance(value, list):
        return [pruned(v) for v in value]
    return value


def context(hold=()) -> str:
    """BIE's instructions for a film brain without files: what Claude Code reads for itself in the repository."""
    from bie.brain import studio_film
    parts = ["You are BIE's scene planner and film maker, the engine inside BIE's film stage (the same stage Claude Code "
             "runs with this skill). Below are the skill and every file it tells you to read, as files. Where a file "
             "says to read another file, it is here unless BIE holds it back from this heading."]
    files = [SKILL / "SKILL.md"] + sorted((SKILL / "references").glob("*.md"))
    for path in files:
        if not _held(path, hold):
            parts.append(file_block(str(path.relative_to(ROOT)), path.read_text(encoding="utf-8")))
    if NIYAM.exists():
        parts.append(file_block(str(NIYAM.relative_to(ROOT)), NIYAM.read_text(encoding="utf-8")))
    form = ("BIE's film form: the JSON schema of film.json, then the director's instructions it was written with (some "
            "of their wording is for the older films stage; the skill above decides where they differ).\n\n"
            + json.dumps(studio_film.SCHEMA, ensure_ascii=False) + "\n\n" + studio_film.INSTRUCTIONS)
    parts.append(f'<file path="bie/brain/studio_film.py (schema and instructions)">\n{form}\n</file>')
    for folder in sorted(p for p in NAMUNA.iterdir() if p.is_dir()) if NAMUNA.is_dir() else []:
        if _held(folder, hold):
            continue
        for name in ("README.md", "film.json"):
            path = folder / name
            if not path.exists():
                continue
            text = path.read_text(encoding="utf-8")
            if name == "film.json":
                text = json.dumps(pruned(json.loads(text)), ensure_ascii=False, separators=(",", ":"))
            parts.append(f'<file path="{path.relative_to(ROOT)}">\n{text}\n</file>')
    return "\n\n".join(parts)


def golden_pictures(hold=()) -> list:
    """The golden films' pictures (to see the look each kind of line was asked in), unless held back."""
    out = []
    for folder in sorted(p for p in NAMUNA.iterdir() if p.is_dir()) if NAMUNA.is_dir() else []:
        if not _held(folder, hold) and (folder / "pictures").is_dir():
            out += sorted((folder / "pictures").glob("*.jpg"))
    return out


def image_part(path: Path, width: int = 0) -> dict:
    from PIL import Image
    im = Image.open(path).convert("RGB")
    if width and im.width > width:
        im = im.resize((width, round(im.height * width / im.width)))
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=85)
    return {"type": "image", "media_type": "image/jpeg", "data": base64.b64encode(buf.getvalue()).decode("ascii")}


def _work_text(work: Path, name: str) -> str:
    text = (work / name).read_text(encoding="utf-8")
    if name == "build-report.json":                 # the build's checks and cuts, not every frame of every pair
        try:
            report = json.loads(text)
            text = json.dumps({k: report[k] for k in REPORT_KEYS if k in report}, ensure_ascii=False, indent=1)
        except ValueError:
            pass
    return text


def step_message(name: str, task: str, work: Path, images=(), agent: bool = False) -> dict:
    """One step's user turn: the work note, the task, the work files it reads and the pictures it looks at (``agent``:
    with BIE's eyes and checks to ask for, ``AGENT``)."""
    reads, _ = STEP_FILES[name]
    files = [file_block(f"{{work}}/{n}", _work_text(work, n)) for n in reads if (work / n).exists()]
    listing = "".join(f"\n{k}. {label}" for k, (label, _) in enumerate(images, 1))
    note = WORK + (AGENT.format(turns=TURNS, looks=MAX_LOOKS, read=MAX_READ) if agent else "")
    text = note + task + "\n\n<work-files>\n" + "\n\n".join(files) + "\n</work-files>"
    if images:
        text += "\n\nThe attached images, in order:" + listing
    return {"role": "user", "content": [{"type": "text", "text": text}] + [image_part(p, 1600) for _, p in images]}


def take_files(reply: str, work: Path, allowed) -> tuple:
    """The reply's files written into ``work``: (names written, problems). Only the step's own names; JSON must parse."""
    written, problems = [], []
    for name, body in BLOCK.findall(reply or ""):
        fenced = FENCE.fullmatch(body.strip())
        if fenced:                                  # a block wrapped in ``` fences anyway
            body = fenced.group(1)
        if name not in allowed:
            problems.append(f"{name}: this step does not write that file (it writes {', '.join(allowed)})")
            continue
        if name.endswith(".json"):
            try:
                json.loads(body)
            except ValueError as exc:
                problems.append(f"{name}: not valid JSON ({exc}); send it whole again")
                continue
        (work / name).write_text(body.strip() + "\n", encoding="utf-8")
        written.append(name)
    return written, problems


def asks(reply: str) -> dict:
    """What a reply asks of BIE: pictures to look at, files to read, a check, and whether it says the step is done."""
    text = reply or ""
    return {"looks": [p.strip() for p in LOOK.findall(text)], "reads": [p.strip() for p in READ.findall(text)],
            "check": "<<<CHECK>>>" in text, "done": "<<<DONE>>>" in text}


def _inside(base: Path, rel: str) -> Path | None:
    """``rel`` under ``base``, or None when it leaves it (no absolute paths, no "..", no .git)."""
    rel = rel.strip().strip("'\"").replace("{work}/", "").replace("{work}", "")
    if not rel or rel.startswith(("/", "~")) or ".." in Path(rel).parts or ".git" in Path(rel).parts:
        return None
    path = (base / rel).resolve()
    return path if path == base.resolve() or base.resolve() in path.parents else None


def _frame_named(path: Path) -> Path | None:
    """A frame asked by its line and second in another spelling (test 2, 3 December 2026: Codex asked for
    frames/25-160.0.jpg; BIE names it frames/25-0160.0.jpg): the frame of the same line at the same second."""
    want = FRAME.match(path.name)
    if not want or not path.parent.is_dir():
        return None
    for other in sorted(path.parent.iterdir()):
        got = FRAME.match(other.name)
        if got and int(got.group(1)) == int(want.group(1)) and abs(float(got.group(2)) - float(want.group(2))) < 1e-6:
            return other
    return None


def serve(work: Path, looks=(), reads=(), hold=()) -> tuple:
    """BIE's answer to LOOK and READ: (text, [(label, image path)]). Pictures and frames only from the work folder; text
    from the work folder or the repository; nothing held back from this heading, nothing outside them."""
    lines, images = [], []
    for rel in looks:
        path = _inside(work, rel)
        if path is not None and not path.exists():
            path = _frame_named(path) or path
        if path is None or not path.exists():
            lines.append(f"LOOK {rel}: no such picture in {{work}}")
        elif path.is_dir():
            names = sorted(p.name for p in path.iterdir() if p.suffix.lower() in LOOKABLE or p.is_dir())
            lines.append(f"LOOK {rel}: a folder; its files ({len(names)}): " + ", ".join(names[:300]))
        elif path.suffix.lower() not in LOOKABLE:
            lines.append(f"LOOK {rel}: not a picture (READ it instead)")
        elif len(images) >= MAX_LOOKS:
            lines.append(f"LOOK {rel}: more than {MAX_LOOKS} images in one reply; ask again in the next")
        else:
            images.append((f"{{work}}/{path.relative_to(work.resolve())}", path))
    for rel in reads:
        at = AT.match(rel.strip())
        rel, start = (at.group(1), int(at.group(2))) if at else (rel, 0)
        path = _inside(work, rel)
        if path is None or not path.is_file():
            path = _inside(ROOT, rel)
        if path is None or not path.is_file() or _held(path, hold) or path.suffix.lower() in LOOKABLE:
            lines.append(f"READ {rel}: BIE cannot give this file (not found, a picture, or held back from this heading)")
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            lines.append(f"READ {rel}: not a text file")
            continue
        whole, start = len(text), min(start, len(text))
        text = text[start:start + MAX_READ]
        if start + MAX_READ < whole:
            text += (f"\n[... cut by BIE at character {start + MAX_READ} of {whole}: ask <<<READ {rel} @{start + MAX_READ}>>> "
                     "for the rest]")
        where = f' from="{start}"' if start else ""
        lines.append(f'<file path="{rel}"{where}>\n{text}\n</file>')
    if images:
        lines.append("The attached images, in order:" + "".join(f"\n{k}. {label}" for k, (label, _) in enumerate(images, 1)))
    return "\n\n".join(lines), images


def check_text(work: Path) -> str:
    """film_check as the VM Claude sees it from its command: the findings, then the notes it decides on."""
    import film_check
    found = findings(work)
    notes = []
    try:
        notes = film_check.repeat_notes(json.loads((work / "film.json").read_text(encoding="utf-8")))
    except (OSError, ValueError):
        pass
    text = "film_check found nothing." if not found else "film_check found:\n" + found_text(found)
    if notes:
        text += "\nNotes (yours to decide):\n" + "\n".join(f"- {n}" for n in notes[:30])
    return text


def thin(messages: list) -> list:
    """The conversation with the images of every turn but the last taken out (each turn sends the whole conversation;
    images seen earlier would be sent again every time)."""
    last = max((i for i, m in enumerate(messages) if m.get("role") == "user"), default=-1)
    out = []
    for i, m in enumerate(messages):
        if i != last and isinstance(m.get("content"), list):
            parts = [p if p.get("type") != "image" else {"type": "text", "text": SEEN} for p in m["content"]]
            m = dict(m, content=parts)
        out.append(m)
    return out


def agent_step(chat, context_text: str, name: str, task: str, work: Path, images=(), hold=()) -> list:
    """One film step with a brain that has no shell (Codex): its files written back, what it asks to see (LOOK), read
    (READ) and check (CHECK) served by BIE turn after turn, until a reply asks nothing more and BIE finds nothing (the
    step's files sent, film_check clean), or the turns end. ``chat(messages)`` returns {"content", "usage"}. Returns a
    record of each turn."""
    writes = STEP_FILES[name][1]
    messages = [{"role": "system", "content": context_text}, step_message(name, task, work, images, agent=True)]
    sent, turns = set(), []
    for number in range(1, TURNS + 1):
        reply = chat(thin(messages))
        content = reply.get("content") or ""
        written, bad = take_files(content, work, writes)
        sent.update(written)
        ask = asks(content)
        served, shown = serve(work, ask["looks"], ask["reads"], hold)
        # a reply that asks nothing more (files alone, or <<<DONE>>>) ends the step unless BIE finds something
        finished = ask["done"] or not (ask["looks"] or ask["reads"] or ask["check"])
        found = bad + (missing(name, work, sent) if finished else []) + (findings(work) if finished else [])
        turns.append({"step": name, "turn": number, "written": written, "looked": len(shown), "read": len(ask["reads"]),
                      "checked": ask["check"], "done": ask["done"], "found": len(found), "reply": content[-300:],
                      "usage": reply.get("usage") or {}})
        if finished and not found:
            break
        parts = [served] if served else []
        if written:
            parts.append(f"BIE wrote {', '.join(written)}.")
        if finished:
            parts.append("Not done yet. BIE found:\n" + found_text(found))
        else:
            if bad:
                parts.append("BIE could not write:\n" + found_text(bad))
            if ask["check"]:
                parts.append(check_text(work))
        parts.append(f"(Reply {number} of {TURNS} in this step.)")
        messages += [{"role": "assistant", "content": content},
                     {"role": "user", "content": [{"type": "text", "text": "\n\n".join(parts)}]
                      + [image_part(path, 1600) for _, path in shown]}]
    return turns


def needs(name: str, work: Path) -> tuple:
    """The files step ``name`` must send: placed.json only when film.json lists parts to cut."""
    want = NEEDS.get(name, ())
    if "placed.json" in want:
        try:
            film = json.loads((work / "film.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            film = {}
        if not any((sh.get("visual") or {}).get("parts") for sh in film.get("shots") or []):
            want = tuple(w for w in want if w != "placed.json")
    return want


def missing(name: str, work: Path, sent) -> list:
    """Findings for the files this step has not sent yet."""
    out = [f"{f}: not sent; this step must send it whole in a <<<FILE {f}>>> block. BIE writes only what is inside "
           "such blocks, and runs film_check and the build itself after your reply; points or fixes written as prose "
           "are lost" for f in needs(name, work) if f not in sent]
    return out


def findings(work: Path) -> list:
    """film_check's findings on the work folder, as Claude would read them from its command."""
    import film_check
    if not (work / "film.json").exists():
        return ["film.json: not sent yet"]
    try:
        film = json.loads((work / "film.json").read_text(encoding="utf-8"))
        question = json.loads((work / "question.json").read_text(encoding="utf-8"))
        pictures = json.loads((work / "pictures.json").read_text(encoding="utf-8")) if (work / "pictures.json").exists() \
            else None
        result = film_check.check(film, question, pictures)
    except Exception as exc:                        # a form the check cannot read is itself a finding
        return [f"film_check could not read the form: {type(exc).__name__}: {str(exc)[:200]}"]
    out = []
    for key, value in result.items():
        if isinstance(value, list) and key != "notes":      # notes are the maker's to decide, not findings to clear
            out += [f"{key}: {v}" for v in value]
    return out


def found_text(found: list) -> str:
    shown = found[:MAX_FINDINGS]
    more = f"\n- ... and {len(found) - MAX_FINDINGS} more" if len(found) > MAX_FINDINGS else ""
    return "\n".join(f"- {f}" for f in shown) + more


def _font(size: int):
    from PIL import ImageFont
    try:
        return ImageFont.load_default(size=size)
    except TypeError:                               # Pillow before 10.1
        return ImageFont.load_default()


def rule(folder: Path) -> list:
    """A copy of every picture in ``folder`` with a percent ruler, in ``folder/ruled/<stem>.jpg``."""
    from PIL import Image, ImageDraw
    out_dir = folder / "ruled"
    out_dir.mkdir(exist_ok=True)
    made = []
    for path in sorted(folder.glob("*.png")):
        im = Image.open(path).convert("RGB")
        w, h = im.size
        layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        font = _font(max(12, h // 45))
        for p in range(RULE_EVERY, 100, RULE_EVERY):
            x, y = round(w * p / 100), round(h * p / 100)
            strong = p == 50
            colour = (255, 255, 255, 200 if strong else 120)
            d.line([(x, 0), (x, h)], fill=(0, 0, 0, 90), width=3)
            d.line([(x, 0), (x, h)], fill=colour, width=1)
            d.line([(0, y), (w, y)], fill=(0, 0, 0, 90), width=3)
            d.line([(0, y), (w, y)], fill=colour, width=1)
            for xy in ((x + 3, 2), (2, y + 2)):
                d.text(xy, str(p), fill=(255, 255, 0, 255), font=font, stroke_width=2, stroke_fill=(0, 0, 0, 255))
        target = out_dir / (path.stem + ".jpg")
        Image.alpha_composite(im.convert("RGBA"), layer).convert("RGB").save(target, quality=88)
        made.append(target)
    return made


def ruled_images(work: Path, pictures: dict) -> list:
    """(label, ruled file) for each drawn picture, in the order of pictures.json (a grid as its four frames)."""
    folder = work / "pictures" / "ruled"
    out = []
    for p in pictures.get("pictures") or []:
        stems = [f"{p['id']}-{k}" for k in (1, 2, 3, 4)] if p.get("grid") else [p["id"]]
        for stem in stems:
            if (folder / f"{stem}.jpg").exists():
                out.append((f"{stem} (with a percent ruler: lines every {RULE_EVERY} %)", folder / f"{stem}.jpg"))
    return out


def sheets(frames: Path, out_dir: Path) -> list:
    """The frames of ``frames`` ("<line>-<second>.jpg") on contact sheets, one row per line (wrapping after
    ``PER_ROW``), each frame labelled with its line and second."""
    from PIL import Image, ImageDraw
    by_line = {}
    for path in sorted(frames.glob("*.jpg")):
        line, _, second = path.stem.partition("-")
        by_line.setdefault(line, []).append((second, path))
    rows = []
    for line, items in sorted(by_line.items()):
        for k in range(0, len(items), PER_ROW):
            rows.append([(line, s, p) for s, p in items[k:k + PER_ROW]])
    out_dir.mkdir(parents=True, exist_ok=True)
    font = _font(14)
    made = []
    for n in range(0, len(rows), ROWS):
        chunk = rows[n:n + ROWS]
        sheet = Image.new("RGB", (THUMB[0] * PER_ROW, (THUMB[1] + 18) * len(chunk)), "white")
        d = ImageDraw.Draw(sheet)
        for r, row in enumerate(chunk):
            for c, (line, second, path) in enumerate(row):
                x, y = c * THUMB[0], r * (THUMB[1] + 18)
                im = Image.open(path).convert("RGB").resize(THUMB)
                sheet.paste(im, (x, y + 18))
                d.text((x + 4, y + 2), f"line {int(line)} · {float(second):.1f} s", fill="black", font=font)
        target = out_dir / f"sheet-{n // ROWS + 1:02d}.jpg"
        sheet.save(target, quality=85)
        made.append(target)
    return made
