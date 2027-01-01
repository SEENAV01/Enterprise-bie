"""BIE's script stage with Claude as the writer (Navin, 26 November 2026: "tumhe hi script writing ke kaam mein baitha
deta hun vm ke raaste se"; "mujhe hubahu tumhare jaisi script chahiye"). Everything before and after stays BIE's: the
chapter map and plan come from earlier runs, the script goes in BIE's format into ``script.json``, BIE's own checks
(`studio_script.problems`) decide the status, and the films stage reads the run folder as it reads a Codex script run.

The writer is Claude Code on this machine, signed in with Navin's Claude plan (``sudo bie-claude-setup``; never an
Anthropic API key: any ``ANTHROPIC_API_KEY`` is removed from its environment). It runs in the repository checkout, so
``CLAUDE.md`` and the ``bie-script-writer`` skill load, and it works like the Claude Navin passed: it writes each heading
as a teacher speaks it, runs ``tools/script_writer_check.py`` itself and weighs the findings. It may write only inside
the run's work folder. When ``$BIE_HOME/claude/BASE_SESSION`` holds a session id (the chat Navin taught, brought to this
machine), each job forks that session (``--resume <id> --fork-session``), so the writer starts with that chat's memory.
Without it a job stops (Navin, 26 November 2026: "tumhe yaani isi chat session ke llm ai ko baithane ki baat huyi thi vm
par ... to vm par dusra naya session kaise ho gaya"); only a job that says ``"fresh": true`` (a test of the skill alone)
starts a new session. The taught chat's task opens by saying its own memory of Navin's words comes first and the skill
is only a reminder (Navin, 26 November 2026, "haan likh do").

The taught chat reaches this machine as a locked copy of its own file (Navin, 27 November 2026, "Raasta 1": teleport
cannot bring a chat started in the Claude app; "Couldn't load the history of cloud session", the server answering "not
found"). Stage ``copy`` installs a newer copy: it downloads the locked file from this repository, checks its sha256,
unlocks it with the key kept only here (``$BIE_HOME/claude/chat.key``), keeps the copy in use in
``$BIE_HOME/claude/archive/`` (never deleted: "purani copy mitayenge nahi"), installs the new one as ``BASE_SESSION``
and asks it three questions. Only a copy that answers from the chat's memory, with that memory whole (its tokens near
the size the job states), stays in use; otherwise the copy in use before comes back. The answers stay on this machine
(``copy-test.txt``); the run folder holds only the checks and numbers, never the chat's words.

A slim copy for a test (Navin, 19 December 2026, cards "Haan, test karo" and his security yes "Haan, karo"): stage
``copy`` with ``--slim`` makes, beside the copy in use, a second copy of the taught chat in which every word of Navin's
and every reply of the chat stays as it is and only the long outputs of the tools it used (files it read, commands it
ran; they can be read again) are cut to their first ``SLIM_KEEP`` characters. It gets a session id of its own
(``SLIM_SESSION``); the copy in use, ``BASE_SESSION`` and its file are never touched, so every job runs as before. Only a
script job that asks for it (``--memory slim``) forks the slim copy instead, to be judged blind beside the whole one
(NIYAM S-18: the production writer keeps its whole memory until his verdict). The slim copy never leaves this machine;
the run folder holds only its numbers.

What the writer may read (Navin, 27 November 2026, plan point 5): the repository and its work folder only; this
machine's Claude and Codex sign-ins, the copy and its key, the deploy key and ``/etc`` are refused, so no text in a book
can make it copy a secret into a script that is published. Each job's own copy of the chat is deleted after the job
except the last five (plan point 4); the copies in use and kept are never deleted.

Stage ``chapter`` (Navin, 28 November 2026: "Option 1 chapter job ka code banaunga") writes a chapter's headings one after
another in the chapter's order, each by its own fork of the taught chat with the script so far, the headings this job
wrote before it included, so every heading is written the way c3 was. The headings Navin chose (``--keep``, taken from
``--keep-from`` where that run holds them) are never changed: a fork that touches any heading but its own has that
heading put back. One call writes one heading and ends ``paused`` with the time to go on, so the machine runs other jobs
between headings; after ``--per-window`` headings in one of the plan's five-hour windows (room for Navin's own chats on
the same plan), or when the plan's limit stops the writer, the job waits for the window to open again and the stopped
fork goes on where it stopped. Its state lives beside the run folder (``<out>.work``), is never published, and goes when
the chapter is done.

    python tools/vm_claude.py script --from-run <script run> --chapter-map <naksha run> --videos h11-6-3 --out <folder>
    python tools/vm_claude.py chapter --from-run <script run> --chapter-map <naksha run> --keep h11-6-2,h11-7-2 --out <folder>
    python tools/vm_claude.py copy --url <locked copy> --sha256 <hex> --tokens <its size> --out <folder>
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

CLAUDE_VERSION = "2.1.331"         # pinned in deployment/codex-vm/bie-claude-setup; Anthropic's Claude Code, run unmodified
MODEL = "opus"                      # Navin, 26 November 2026: "yhi same model opus ... extra effort ke sath"
EFFORT = "xhigh"
MODELS = ("opus", "opus[1m]")        # the copy's test tries these in order; the first that holds the whole memory stays
TIMEOUT = 6 * 3600
KEEP_FORKS = 5                      # job copies of the chat kept for a look at how a script was thought (plan point 4)
COPY_SOURCE = "https://raw.githubusercontent.com/SEENAV01/Enterprise-bie/"
COPY_QUESTION = ("Teen chhote jawab do: (1) gold script kis heading ki hai aur Navin ne use pass karte waqt kya kaha? "
                 "(2) niyam B8 kya kehta hai? (3) script likhte waqt sabse pehle kiski baat maanoge?")
COPY_WARN_TOKENS = 750_000          # beyond this a job's reading and writing may not fit beside the memory (plan point 3)
SLIM_KEEP = 2000                    # characters of one tool output the slim copy keeps (19 December 2026)
MEMORIES = ("whole", "slim")        # which copy a script job forks: the whole one in use, or the slim one for a test
MAKER = "claude (Claude Code on Navin's Claude plan, the bie-script-writer skill)"
# The first words a job gives the taught chat (Navin, 26 November 2026, "haan likh do"): that chat already knows his
# words and how the gold standard was made, so the skill must not pull it away from what he told it.
TAUGHT = """You are the chat Navin taught: you wrote the gold standard with him and you remember his words and verdicts.
Your own memory of what he told you comes first; the skill is only a reminder of it. Where the skill and what he told
you differ, follow his latest word, and write in YAADEIN_NEW.md where they differed. What you write here is published:
put nothing of the chat itself into the work files beyond what the script needs (no private messages, keys or paths).

"""

WRITE = """Write the script of heading(s) {headings} of the chapter in {work}/chapter_map.json, in BIE's script format (the same
JSON as the other headings of {work}/script.json), and put each one into {work}/script.json in place of the heading with
that number, keeping every other heading exactly as it is. The script so far is in {work}/script.json; the teaching
plan's ideas are in {work}/naksha.json when that file exists.
"""

# A verdict on a heading the writer wrote in an earlier run (Navin, 27 November 2026: "C3 is our golden benchmark after
# rectifying recap ke sath yaad rakhein ant mein shuru ka sawal aur khula chhodo"): the writer applies it to that heading
# and keeps every other line, so what he chose stays what he chose.
VERDICT = """Navin gave his verdict on heading {headings} as it stands in {work}/script.json (you wrote it in an earlier job,
and he chose it):

{verdict}

Apply the verdict to that heading in {work}/script.json and to nothing else: change only the lines and fields the verdict
is about, and keep every other point, line and field of the heading word for word as it is; every other heading stays
exactly as it is. The chapter is in {work}/chapter_map.json; the teaching plan's ideas are in {work}/naksha.json when
that file exists.
"""

# Navin's verdicts on several headings after a review of the whole chapter (4 December 2026, the 10th-pass review of
# chapter 11): one job applies them all, and BIE's line guard (rule S-12, "yaad rahe pdhaane ka andaaj bahut badhiya hai
# wo na badal jaaye khi") puts back any heading where a line the verdict did not name changed.
VERDICTS = """Navin gave his verdicts on these headings as they stand in {work}/script.json (you wrote them in an earlier job, and
he chose them after a review of the whole chapter). He likes how they teach: "yaad rahe pdhaane ka andaaj bahut badhiya
hai wo na badal jaaye khi". For each heading: its verdict, then the exact lines it is about.

{items}

Apply each verdict to its heading in {work}/script.json and to nothing else: replace, reword or remove only the lines
listed for it, in the same place and the same voice (a listed line may become up to {grow} lines when the fix needs it;
the facts, uses and screen of a point whose lines change may follow its new lines). Keep every other line, point and
field word for word; every other heading stays exactly as it is. BIE checks this line by line after you: a heading where
any line that is not listed changed is put back as it was, unfixed. The chapter is in {work}/chapter_map.json; the
teaching plan's ideas are in {work}/naksha.json when that file exists.
"""
GROW = 3                            # lines a named line may become when its fix needs them (S-12)
# An independent science check's findings on headings the writer wrote in an earlier run (Navin, 20 December 2026, in
# the six-heading writer test: "Independent science verification for every heading", the total counted "including
# science verification and repairs"): the same line-by-line fix and line guard as his verdicts (S-12), said as what they
# are, a checker's findings and not his words, and the writer may keep a line it is sure is right.
FIXES = """An independent check of the science in these headings, as they stand in {work}/script.json (you wrote them in an
earlier job), found the lines below wrong, half-true or said more surely than the science allows. Navin asked that every
heading's science be checked by someone other than its writer and fixed before he judges it; these are the checker's
findings, not Navin's words. Fix the science and keep the teaching: the same voice, misaal, questions and flow. For each
heading: the findings, then the exact lines they are about.

{items}

Fix each finding in its heading in {work}/script.json and nothing else: replace, reword or remove only the lines listed
for it, in the same place and the same voice (a listed line may become up to {grow} lines when the fix needs it; the
facts, uses and screen of a point whose lines change may follow its new lines). Where you are sure a finding is itself
wrong, keep that line as it is and say why in your reply. Keep every other line, point and field word for word; every
other heading stays exactly as it is. BIE checks this line by line after you: a heading where any line that is not
listed changed is put back as it was, unfixed. The chapter is in {work}/chapter_map.json; the teaching plan's ideas are
in {work}/naksha.json when that file exists.
"""
# One more turn of the same writer when the guard finds lines it was not asked to change: it puts them back and keeps
# its fixes; a heading that still fails is put back whole.
RESTORE = """BIE's line guard found lines you were not asked to change in {work}/script.json. Put each one back word for word, in
its place, and keep your fixes of the listed lines:

{items}

Change nothing else. Reply with one line per heading."""

TASK = """Use the bie-script-writer skill: read .claude/skills/bie-script-writer/SKILL.md and the files it names before you
write. Course: {course}. Language: {language}.

{job}
{work}/jaanch.json, when it is there, is what BIE's reading of the whole book found in this chapter, section by section:
the book's errors and dated figures (checked on the page image), its traps, its qualifiers, and what BIE's code found in
the chapter's own text (by_code: misprints, facts, references to cut figures, Summary and exercise words the chapter never
teaches). Before you write a heading, read its section's items; BIE's check below lists them again. Teach an error right and keep the book's own word for the
exam (S-14), meet a trap head on, keep a qualifier, give a dated figure today's value with its year; never tell the
learner the book is wrong.
For each heading, before you hand it over, run:
{python} tools/script_writer_check.py --script {work}/script.json --chapter {work}/chapter_map.json --heading <number>
and weigh its findings as the skill says. Then add a few lines to {work}/YAADEIN_NEW.md: the heading and what you
learned.

Write only inside {work}. When you are done, reply with one line per heading: its number, its sentences and the
problems left."""

# The per-heading way of a script job (Navin's goal of 18 December 2026: the whole biology book in three days on about
# 30 % of the week's limit; NIYAM S-18: the writer keeps its session, memory, model and reasoning, and only how its work
# is run changes, tried on an isolated copy and judged blind on whole headings). A heading of Chapter 11 took about 100
# turns of a 300-400 thousand token context (job k2: 628 M input tokens for 17 headings), most of them spent paging the
# 1 MB chapter_map.json and script.json, editing script.json in place and reading the project's log. Here the same
# material is laid out per heading, the writer writes its heading into a file of its own, and BIE puts it in its place.
LAYOUTS = ("file", "per_heading")
PER_HEADING = """How the material is laid out for this job. It is the same material as {work}/chapter_map.json and
{work}/script.json, which are still there: read them too whenever you need something these files do not show.
- {work}/book/INDEX.md: the chapter's headings in the book's order with the file of each. {work}/book/<name>.md is one
  heading of BIE's chapter file (every item with its words, terms, why steps, what it leads to, what the screen should
  show, what must come first, a figure's labels); {work}/book/CHAPTER.md is the whole chapter file, with the summary,
  the exercises, the concepts, their links, the prerequisites and the exam focus.
- {work}/headings/<name>.json: the script so far, one heading per file, in BIE's script format.
- Write each heading you write whole into {work}/new/<name>.json: one part, the same JSON object as a file in
  {work}/headings/. BIE puts it into {work}/script.json in its place after you; leave script.json as it is. Your
  self-check is the same, with --part {work}/new/<name>.json added.
- docs/roadmap/STATUS.md is the project's log of work: nothing in it is for the script, so leave it unread here.
<name> is the heading's number (11.7.1), "opening" for the chapter's opening and "recap" for the summary's recap.
"""

# The lean way of the new-session writer. Navin, 20 December 2026: "innovation laao aur kharcha aur bhi kam karo ... bina quality se samjhota kiye"; 25 December: "Lean naye writer jitna achha lage ... lean writer naye writer ki
# quality par bhi aaye aur cost 2.1 ki tarah dramatically bahut kam kare to fayda hai". Until 1 January 2027 it was the plain writer told to take few turns (jobs v1c, v2c, ph3c, ph6c: a fifth to nine tenths of the tokens, one step
# below in teaching). Now it is two sittings with two cold readers between them (``bie/brain/do_baithak.py``): the writer is given everything in one message, writes the heading once, and mends it once.

# The teacher brief (20 December 2026, Navin: make the new writer and the lean way strong "jitne bhi reviews huye hai ...
# chapter 11 aur chapter 12 ke chatgpt gemini ke and including your understanding un sbke adhaar par"): what both outside
# reviewers kept finding, matched to each heading by BIE's code (bie.brain.studio_script.teacher_brief). A writer from a
# new session has none of the taught chat's memory of those reviews; the brief is that memory, per heading.
BRIEF = """Before writing a heading, read its teacher brief: {briefs}. BIE's code wrote it from what Gemini's and ChatGPT's
blind reviews of Chapters 11 and 12 kept finding, matched to the heading by its book text. It adds nothing to the book and
asks for nothing beyond the skill; it tells you what to watch while you write (a misaal's own physics, sure words against
the heading's own count, the book's form against the science said the S-14 way, a figure's arrows, the exam's names,
answers that repeat their questions).
"""


def write_briefs(work: Path, chapter: dict, wanted: list) -> list:
    """Each wanted heading's teacher brief written to ``brief/<name>.md``; the paths written."""
    from bie.brain import studio_script
    folder, paths = work / "brief", []
    folder.mkdir(exist_ok=True)
    for heading in studio_script.headings(chapter):
        if heading["number"] in wanted:
            path = folder / f"{file_name(heading['number'])}.md"
            path.write_text(studio_script.teacher_brief(heading, chapter), encoding="utf-8")
            paths.append(str(path))
    return paths


def file_name(number: str) -> str:
    """A heading's file name in the per-heading layout: its number, "opening" for the chapter's opening."""
    return number or "opening"


def lay_out(work: Path, chapter: dict, script: dict) -> dict:
    """The per-heading layout of a script job's material (``PER_HEADING``): {name: book file} for the headings."""
    from bie.brain import chapter_file, studio_script
    book, mine, new = work / "book", work / "headings", work / "new"
    for folder in (book, mine, new):
        folder.mkdir(exist_ok=True)
    whole = chapter_file.markdown(chapter)
    (book / "CHAPTER.md").write_text(whole, encoding="utf-8")
    blocks = {}
    for block in re.split(r"(?m)^(?=## )", whole):
        if block.startswith("## "):
            blocks[block.splitlines()[0][3:].strip()] = block
    names, index = {}, ["# The chapter's headings, in the book's order", ""]
    for heading in studio_script.headings(chapter):
        number = heading["number"]
        title = "Summary" if number == studio_script.RECAP else (" ".join(x for x in (number, heading["title"]) if x) or "Opening")
        text = blocks.get(title)
        name = file_name(number)
        if text:
            (book / f"{name}.md").write_text(text, encoding="utf-8")
            names[name] = f"book/{name}.md"
        index.append(f"- {name}: {heading['title']} ({len(heading['items'])} items)"
                     + (f", book/{name}.md" if text else "") + (f", headings/{name}.json" if any(
                         p.get("section") == number for p in script.get("parts") or []) else ""))
    if blocks.get("Exercises"):
        (book / "exercises.md").write_text(blocks["Exercises"], encoding="utf-8")
        index.append("- exercises: the chapter's exercises, book/exercises.md (the script holds what they need)")
    (book / "INDEX.md").write_text("\n".join(index) + "\n", encoding="utf-8")
    for part in script.get("parts") or []:
        (mine / f"{file_name(part.get('section') or '')}.json").write_text(
            json.dumps(part, ensure_ascii=False), encoding="utf-8")
    return names


def take_new(work: Path, chapter: dict, wanted: list) -> list:
    """The headings the writer wrote into ``new/`` put into script.json in their places; the names it wrote."""
    from bie.brain import studio_script
    written = json.loads((work / "script.json").read_text(encoding="utf-8"))
    parts, taken = list(written.get("parts") or []), []
    for number in wanted:
        path = work / "new" / f"{file_name(number)}.json"
        if not path.exists():
            continue
        try:
            part = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise SystemExit(f"new/{path.name}: not JSON ({exc})") from None
        if not isinstance(part, dict) or part.get("section") != number:
            raise SystemExit(f"new/{path.name}: one part of heading {name_of(number)}")
        parts = [p for p in parts if p.get("section") != number] + [part]
        taken.append(number)
    if taken:
        (work / "script.json").write_text(studio_script.dump(dict(written, parts=in_order(parts, chapter))), encoding="utf-8")
    return taken


# A chapter job's heading (stage chapter): the WRITE task as c3 had it, and what this copy must know of the others.
CHAPTER = """This is a chapter job: BIE has the chapter's headings written one after another in the chapter's order, each by a
new copy of you, and this copy writes heading {heading} only. Its self-check is:
{check}
In {work}/script.json:
{lines}{work}/YAADEIN_NEW.md holds what the earlier copies of this job learned; read it, and add yours at its bottom.
"""
CHAPTER_WRITTEN = """- heading(s) {names} were written earlier in this job by copies of you: build on them as on your own script.
"""
CHAPTER_KEPT = """- heading(s) {names} are the ones Navin chose: never change them.
"""
# The neighbours, whoever wrote them (this job or a heading Navin chose): the B3 joins at both ends of this heading.
CHAPTER_BEFORE = """- this heading's opening recap recalls heading {prev}, just before it, as it is written there, and its question
  takes up the question {prev} left open.
"""
CHAPTER_AFTER = """- heading {nxt}, just after this one, is one Navin chose: end on its opening question left open, and teach in this
  heading what its opening recap recalls.
"""
CHAPTER_OLD = """- the other headings are BIE's older script and are written again after you: never take your way of saying things
  from them.
"""
# The same fork, when the plan's limit stopped it part-way (the task again, so nothing depends on what the fork kept).
CONTINUE = """The plan's usage limit stopped you part-way through this task; it has opened again. Go on from where you stopped:
what you already wrote in {work} stays, so read it there first. The task, as it was:

"""
WINDOW = 5 * 3600                  # the plan's session window
PER_WINDOW = 4                     # headings a chapter job writes in one window (about 14 % of a window each, c3)
RETRIES = 2                        # a heading that stopped for another reason is tried again this many times
RETRY_WAIT = 15 * 60
# The plan's limit, as Claude Code says it ("Claude AI usage limit reached|<time>", "5-hour limit reached ∙ resets 3pm",
# "You've hit your session limit · resets 3:00pm (Asia/Kolkata)"); never a long prompt ("Prompt is too long").
LIMIT = re.compile(r"usage limit|limit reached|hit your (?:\w+ )?limit|\b(?:session|weekly|5-hour|opus) limit|"
                   r"out of (?:extra )?usage", re.IGNORECASE)
RESETS = re.compile(r"resets?\s+(?:at\s+|on\s+)?(?:(?P<mon>[A-Z][a-z]{2})[a-z]*\s+(?P<day>\d{1,2}),?\s+(?:at\s+)?)?"
                    r"(?P<h>\d{1,2})(?::(?P<m>\d{2}))?\s*(?P<ap>[ap]\.?m\.?)?(?:\s*\((?P<tz>[A-Za-z_]+(?:/[A-Za-z_]+)*)\))?",
                    re.IGNORECASE)
MONTHS = ("jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec")


def write_jaanch(work: Path, chapter: dict) -> bool:
    """The chapter's register (``bie.brain.kitab_jaanch``) into the writer's work folder as jaanch.json: the reading of
    the whole book when the book has a khaka (errors checked on the page image, traps, qualifiers, by section), and what
    BIE's code finds in the chapter's own text (``by_code``, part 4: misprints, facts, references to cut items), for any
    chapter that has items."""
    from bie.brain import kitab_jaanch
    code = kitab_jaanch.code_of(chapter)
    if not code and not chapter.get("items"):
        return False
    (Path(work) / "jaanch.json").write_text(json.dumps(kitab_jaanch.register(code, chapter if chapter.get("items") else None),
                                                       ensure_ascii=False, indent=1), encoding="utf-8")
    return True


def headings_of(videos: str, chapter: dict) -> list:
    """Film ids or heading numbers ("h11-6-3", "11.6.3") as the chapter's heading numbers, in the chapter's order."""
    from bie.brain import studio_script
    wanted = {v.strip() for v in (videos or "").split(",") if v.strip()}
    out = []
    for h in studio_script.headings(chapter):
        if not wanted or h["number"] in wanted or studio_script.film_id(h["number"]) in wanted:
            out.append(h["number"])
    return out


def refused(env: dict) -> list:
    """Folders the writer may never read (plan point 5): this machine's sign-ins, the chat's copy and key, the deploy
    key, /etc, the data bank's private copy and its backups' keys. A permission rule's "//" is the filesystem root."""
    home = Path(env.get("BIE_HOME") or "/var/lib/bie")
    places = [Path(env["CLAUDE_CONFIG_DIR"]), home / "codex", home / "claude", home / "deploy_key", Path("/etc"),
              Path("/root"), home / "data_bank",      # the data bank's private copy (17 December 2026): the runner's only
              home / "backup", Path("/var/lib/bie-vault")]   # the vault user's folder (17 December 2026)
    out = []
    for place in dict.fromkeys(str(p) for p in places):
        out += [f"Read(/{place}/**)", f"Read(/{place})"]
    return out


def command(task: str, work: Path, *, binary: str, base: str = "", python: str = sys.executable, model: str = MODEL,
            env: dict | None = None, fork: bool = True) -> list:
    """The Claude Code call: print mode, JSON result, the model and effort Navin chose, and only the tools the writer
    needs: read the repository and the work folder, write and edit only in the work folder, run the self-check; the
    sign-ins, keys and the chat's copy are refused. ``fork=False`` goes on in ``base`` itself (a chapter job's fork that
    the plan's limit stopped)."""
    env = env if env is not None else environment()
    cmd = [binary, "-p", task, "--model", model, "--effort", EFFORT, "--output-format", "stream-json", "--verbose",
           "--permission-mode", "dontAsk", "--add-dir", str(work),
           "--allowedTools", f"Read(/{ROOT}/**)", f"Read(/{work}/**)", "Glob", "Grep", f"Write(/{work}/**)",
           f"Edit(/{work}/**)", f"Bash({python} tools/script_writer_check.py *)",
           "--disallowedTools", *refused(env)]
    if base:
        cmd += ["--resume", base] + (["--fork-session"] if fork else [])
    return cmd


def conf_dir(env: dict) -> Path:
    return Path(env["CLAUDE_CONFIG_DIR"])


def project_dir(env: dict) -> Path:
    """Where Claude Code keeps the chats of jobs run in the repository (its folder name: the path, "-" for the rest)."""
    return conf_dir(env) / "projects" / re.sub(r"[^A-Za-z0-9]", "-", str(ROOT))


def model_of(env: dict) -> str:
    """The model setting the copy's test found to hold the whole memory (``MODEL`` until a copy has been tested)."""
    path = conf_dir(env) / "MODEL"
    value = path.read_text(encoding="utf-8").strip() if path.exists() else ""
    return value if value in MODELS else MODEL


def prune_forks(env: dict, keep: int = KEEP_FORKS) -> list:
    """Delete the job copies of the chat beyond the newest ``keep`` (plan point 4); the copy in use and the slim copy are
    never touched."""
    folder = project_dir(env)
    if not folder.is_dir():
        return []
    keep_ids = {base_session(env), slim_session(env)} - {""}
    forks = sorted((p for p in folder.glob("*.jsonl") if p.stem not in keep_ids), key=lambda p: p.stat().st_mtime,
                   reverse=True)
    gone = []
    for path in forks[keep:]:
        path.unlink(missing_ok=True)
        shutil.rmtree(folder / path.stem, ignore_errors=True)                 # a job's own helpers, when it had any
        gone.append(path.stem)
    return gone


def environment() -> dict:
    env = {k: v for k, v in os.environ.items() if k not in ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN")}
    env.setdefault("CLAUDE_CONFIG_DIR", str(Path(os.environ.get("BIE_HOME") or "/var/lib/bie") / "claude"))
    return env


def login_status(*, run=subprocess.run, binary: str = "") -> dict:
    """Whether Claude Code is installed and signed in here, and how (``claude auth status``); never an account detail."""
    env = environment()
    binary = binary or shutil.which("claude") or ""
    if not binary:
        return {"installed": False, "logged_in": False, "fix": "sudo bie-claude-setup"}
    try:
        done = run([binary, "auth", "status"], env=env, capture_output=True, text=True, timeout=60)
        info = json.loads(done.stdout or "{}")
    except Exception:                                      # an old binary or a broken config: say so, nothing more
        return {"installed": True, "logged_in": False, "fix": "sudo bie-claude-setup"}
    method = str(info.get("authMethod") or "none")
    return {"installed": True, "logged_in": done.returncode == 0 and method not in ("none", "api_key"),
            "method": method, "base_session": bool(base_session(env))}


def base_session(env: dict) -> str:
    path = Path(env["CLAUDE_CONFIG_DIR"]) / "BASE_SESSION"
    return path.read_text(encoding="utf-8").strip() if path.exists() else ""


def slim_session(env: dict) -> str:
    """The slim copy's session id, when a copy job with ``--slim`` made one (never the copy in use)."""
    path = Path(env["CLAUDE_CONFIG_DIR"]) / "SLIM_SESSION"
    return path.read_text(encoding="utf-8").strip() if path.exists() else ""


def changes(before: dict, after: dict) -> dict:
    """What a verdict job changed in one heading, point by point and line by line, so the review shows that every line
    outside the verdict stayed as Navin chose it."""
    old = {p.get("id"): p for p in before.get("points") or []}
    new = {p.get("id"): p for p in after.get("points") or []}
    points = []
    for pid in list(dict.fromkeys(list(old) + list(new))):
        a, b = old.get(pid) or {}, new.get(pid) or {}
        if a == b:
            continue
        says_a, says_b = list(a.get("says") or []), list(b.get("says") or [])
        points.append({"id": pid, "added": not a, "removed": not b,
                       "lines_removed": [s for s in says_a if s not in says_b],
                       "lines_added": [s for s in says_b if s not in says_a],
                       "fields": sorted(k for k in set(a) | set(b) if k != "says" and a.get(k) != b.get(k))})
    fields = sorted(k for k in set(before) | set(after) if k != "points" and before.get(k) != after.get(k))
    return {"points_changed": points, "points_same": sum(1 for pid in old if old[pid] == new.get(pid)),
            "fields_changed": fields}


def said(part: dict) -> list:
    """A heading's spoken lines, in order."""
    return [str(line) for p in (part or {}).get("points") or [] if isinstance(p, dict) for line in p.get("says") or []]


def guard(before: dict, after: dict, named: list, grow: int = GROW) -> dict:
    """Rule S-12 (Navin, 4 December 2026): a review fix changes only the lines it names. Every other spoken line of the
    heading must still be there, word for word and in its order, and the fix may add at most ``grow`` lines for each named
    line. ``strayed``: lines not named that changed or went; ``moved``: kept lines out of their order; ``added``: new
    lines; ``outside``: new lines put where no named line is; ``unfixed``: named lines still there word for word (the
    writer left them; reported, not put back).

    Lines are told apart by occurrence, not only by words (Astra, 18 December 2026): a sentence said twice and named once
    lets one of its two places change, not both; and a new line counts only where a named line was, in its place or right
    beside it, the old and new lines aligned in order."""
    from collections import Counter
    from difflib import SequenceMatcher
    names = Counter(str(x).strip() for x in named if str(x).strip())
    old, new = said(before), said(after)
    o, n = [x.strip() for x in old], [x.strip() for x in new]
    have, now = Counter(o), Counter(n)
    strayed = []
    for text in have:                                      # each place of a line: only as many may go as were named
        lost = have[text] - now[text] - names.get(text, 0)
        if lost > 0:
            strayed += [line for line in old if line.strip() == text][:lost]
    added = list((Counter(new) - Counter(old)).elements())
    keep = [line for line in o if line not in names]
    rest = iter(n)
    in_order = all(any(line == other for other in rest) for line in keep if line not in {s.strip() for s in strayed})
    outside = []
    for tag, i1, i2, j1, j2 in SequenceMatcher(None, o, n, autojunk=False).get_opcodes():
        if tag in ("equal", "delete"):
            continue
        near = o[max(0, i1 - 1):i2 + 1] if i1 == i2 else o[i1:i2]
        if not any(x in names for x in near):
            outside += [new[j] for j in range(j1, j2) if n[j] not in have]
    unfixed = [line for line in names if any(line == other for other in n)]
    too_many = len(added) > grow * max(1, sum(names.values()))
    return {"ok": not strayed and in_order and not too_many and not outside, "strayed": strayed, "moved": not in_order,
            "added": added, "outside": outside, "too_many_added": too_many, "unfixed": unfixed,
            "lines_same": len(keep) - len(strayed)}


class Limit(Exception):
    """The plan's session or weekly limit stopped the writer; ``reset`` is when it opens again (epoch seconds) and
    ``session`` the chat that stopped, to go on in it."""

    def __init__(self, text: str, reset: float, session: str = ""):
        super().__init__(text)
        self.text, self.reset, self.session = text, reset, session


def reset_at(text: str, now: float | None = None) -> float:
    """When the plan opens again, from Claude Code's words (an epoch after "|", or "resets 3pm", "resets 3:00pm
    (Asia/Kolkata)", "resets Dec 2, 5am"), a few minutes late to be safe; an hour from now when it names no time."""
    from zoneinfo import ZoneInfo
    now = time.time() if now is None else now
    found = re.search(r"\|(\d{10})\b", text)
    if found:
        return max(float(found.group(1)), now) + 180
    found = RESETS.search(text)
    if not found:
        return now + 3600
    try:
        zone = ZoneInfo(found["tz"]) if found["tz"] else datetime.now().astimezone().tzinfo
    except Exception:                                       # a zone this machine does not know: its own clock
        zone = datetime.now().astimezone().tzinfo
    hour, minute = int(found["h"]), int(found["m"] or 0)
    noon = (found["ap"] or "").lower().replace(".", "")
    if noon == "pm" and hour < 12:
        hour += 12
    if noon == "am" and hour == 12:
        hour = 0
    if hour > 23 or minute > 59:
        return now + 3600
    here = datetime.fromtimestamp(now, zone)
    when = here.replace(hour=hour, minute=minute, second=0, microsecond=0)
    if found["mon"] and found["mon"][:3].lower() in MONTHS:
        when = when.replace(month=MONTHS.index(found["mon"][:3].lower()) + 1, day=int(found["day"]))
        if when <= here:
            when = when.replace(year=when.year + 1)
    elif when <= here:
        when += timedelta(days=1)
    return min(when.timestamp(), now + 8 * 86400) + 180


# Linux takes one word of a command up to 131,072 bytes; heading 2.4's form (463 lines) was longer and never began (job
# ph31-a, 28 December 2026: "Argument list too long")
LONG_TASK = 100_000


def call_writer(cmd: list, env: dict, run=subprocess.run, timeout: int = TIMEOUT) -> dict:
    """One Claude Code call; its JSON result, or Limit when the plan's limit stopped it, or SystemExit saying why."""
    given = {}
    if len(cmd) > 2 and cmd[1] == "-p" and len(cmd[2].encode("utf-8")) > LONG_TASK:      # the same words, by the door that has no size
        given, cmd = {"input": cmd[2]}, [*cmd[:2], *cmd[3:]]
    try:
        done = run(cmd, cwd=str(ROOT), env=env, capture_output=True, text=True, timeout=timeout, **given)
    except FileNotFoundError:
        raise SystemExit("Claude Code is not installed on this machine: sudo bie-claude-setup") from None
    except subprocess.TimeoutExpired:
        raise SystemExit(f"the writer did not finish within {timeout // 3600} hours") from None
    result = read_result(done.stdout or "")
    if done.returncode != 0 or result.get("is_error"):
        text = str(result.get("result") or done.stderr or done.stdout)[-400:]
        if LIMIT.search(text):
            raise Limit(text, reset_at(text), str(result.get("session_id") or ""))
        raise SystemExit("the writer stopped: " + text + ("" if "login" not in text.lower() else
                                                         " (sign in once: sudo bie-claude-setup)"))
    return result


def read_result(stdout: str) -> dict:
    """Claude Code's result from its output: one JSON object (``--output-format json``) or JSON lines
    (``stream-json``), whose last "result" line is that same object. From JSON lines the result also gets
    ``turn_log``: how the turns went, so the work can be made cheaper where it is spent."""
    text = stdout.strip()
    try:
        whole = json.loads(text or "{}")
        return whole if isinstance(whole, dict) else {"result": str(whole)[-2000:]}
    except json.JSONDecodeError:
        pass
    events = []
    for line in text.splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(event, dict):
            events.append(event)
    results = [e for e in events if e.get("type") == "result"]
    if not results:
        return {"result": text[-2000:]}
    result = dict(results[-1])
    if len(results) > 1:                                 # a call that went on after a first end (something it had left running came back) says each part's tokens apart: the last alone said 668 of a sitting of 15 minutes (ph32-a, 28 December 2026)
        usage: dict = {}
        for one in results:
            for key, value in (one.get("usage") or {}).items():
                if isinstance(value, int) and not isinstance(value, bool):
                    usage[key] = usage.get(key, 0) + value
        result.update(usage={**(result.get("usage") or {}), **usage}, num_turns=sum(int(e.get("num_turns") or 0) for e in results), sittings=len(results))
    result["turn_log"] = turn_log(events)
    return result


TOOL_TARGETS = ("file_path", "pattern", "path", "command")
CHECKS = ("script_writer_check", "film_check", "khel_check")     # the stages' own self-checks, as the log counts them


def turn_log(events: list) -> dict:
    """What the turns of one Claude Code call did, from its stream-json events, without any of their words: the calls
    of each tool, the files read (and how many reads each took, and how many of them in pieces), what was searched for
    and where, the edits and writes by file, the self-check runs, and the context each turn carried (input, cache read and cache creation tokens of each model call, in order)."""
    import collections
    tools, reads, writes, contexts, seen = collections.Counter(), collections.Counter(), collections.Counter(), [], set()
    searches, parts = collections.Counter(), collections.Counter()
    checks = 0
    for event in events:
        if event.get("type") != "assistant":
            continue
        message = event.get("message") or {}
        key = message.get("id") or id(message)
        usage = message.get("usage") or {}
        if key not in seen:
            seen.add(key)
            contexts.append(int(usage.get("input_tokens") or 0) + int(usage.get("cache_read_input_tokens") or 0)
                            + int(usage.get("cache_creation_input_tokens") or 0))
        for block in message.get("content") or []:
            if not isinstance(block, dict) or block.get("type") != "tool_use":
                continue
            name = str(block.get("name") or "?")
            tools[name] += 1
            given = block.get("input") or {}
            target = next((str(given[k]) for k in TOOL_TARGETS if given.get(k)), "")
            if name == "Read":
                reads[_short(target)] += 1
                if given.get("offset") or given.get("limit"):            # a file read in pieces
                    parts[_short(target)] += 1
            elif name == "Grep":                                         # what was hunted for, and where (19 Dec)
                searches[f"{str(given.get('pattern') or '')[:60]} @ {_short(str(given.get('path') or '.'))}"] += 1
            elif name in ("Edit", "Write", "MultiEdit"):
                writes[f"{name} {_short(target)}"] += 1
            elif name == "Bash" and any(check in target for check in CHECKS):
                checks += 1
    return {"calls": len(contexts), "tools": dict(tools.most_common()), "reads": dict(reads.most_common(25)),
            "writes": dict(writes.most_common(15)), "checks": checks,
            "searches": dict(searches.most_common(25)), "read_in_pieces": dict(parts.most_common(15)),
            "context": {"first": contexts[0] if contexts else 0, "last": contexts[-1] if contexts else 0,
                        "max": max(contexts, default=0), "per_call": contexts}}


def _short(path: str) -> str:
    """A path as the log keeps it: inside the repository from its root, inside a work folder from "work/"."""
    text = str(path)
    root = str(ROOT) + "/"
    if text.startswith(root):
        return text[len(root):]
    at = text.find("/work/")
    return text[at + 1:] if at >= 0 else text[-120:]


def usage_of(result: dict) -> dict:
    usage = result.get("usage") or {}
    return {"input_tokens": int(usage.get("input_tokens") or 0) + int(usage.get("cache_read_input_tokens") or 0)
            + int(usage.get("cache_creation_input_tokens") or 0), "output_tokens": int(usage.get("output_tokens") or 0)}


def bie_checks(parts: list, chapter: dict, wanted: list) -> tuple:
    """BIE's own checks (``studio_script.problems``) on the headings written, with the earlier headings of the same
    script as what was taught before: (rounds, problems)."""
    from bie.brain import studio_script
    heads = {h["number"]: h for h in studio_script.headings(chapter)}
    order = list(heads)
    problems, rounds = {}, []
    for number in wanted:
        part = next((p for p in parts if p.get("section") == number), None)
        if part is None:
            problems[number] = ["the writer did not write this heading"]
            continue
        n = order.index(number)
        earlier = [p for p in parts if p.get("section") in order[:n]]
        later = studio_script.later_terms(list(heads.values()), n)
        found = studio_script.problems(part, heads[number], chapter, earlier, later)
        rounds.append({"section": number, "rounds": [{"round": 1, "problems": found, "writer": "claude"}]})
        if found:
            problems[number] = found
    return rounds, problems


def write_outputs(out: Path, work: Path, chapter: dict, title: str, parts: list, rounds: list, problems: dict,
                  usage: dict) -> list:
    """The run folder as the films stage reads it: script.json, record.json, SCRIPT.md and .html, the chapter map and
    plan, and what the writer learned (YAADEIN_NEW.md, folded into the skill by a reviewed PR)."""
    from bie.brain import studio_script
    record = {"parts": parts, "rounds": rounds, "problems": problems, "usage": usage}
    (out / "script.json").write_text(studio_script.dump({"chapter_title": title, "parts": parts}), encoding="utf-8")
    (out / "record.json").write_text(studio_script.dump({"rounds": rounds, "problems": problems, "usage": usage}),
                                     encoding="utf-8")
    (out / "SCRIPT.md").write_text(studio_script.markdown(chapter, record), encoding="utf-8")
    (out / "SCRIPT.html").write_text(studio_script.html(chapter, record), encoding="utf-8")
    shutil.copy(work / "chapter_map.json", out / "chapter_map.json")              # for the films stage
    for name in ("naksha.json", "YAADEIN_NEW.md"):
        if (work / name).exists():
            shutil.copy(work / name, out / name)
    return parts


def in_order(parts: list, chapter: dict) -> list:
    """The parts in the chapter's heading order (a part of no heading keeps its place at the end)."""
    from bie.brain import studio_script
    order = [h["number"] for h in studio_script.headings(chapter)]
    rank = {number: n for n, number in enumerate(order)}
    return sorted(parts, key=lambda p: rank.get(p.get("section"), len(order)))


def name_of(number: str) -> str:
    return number if number else '"" (the opening)'


def script(args, *, run=subprocess.run, binary: str = "", client=None) -> dict:
    import vm_studio
    from bie.brain import studio_script
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    started = time.time()
    summary = {"schema": "bie.studio-run/1", "section": "studio", "stage": "script", "status": "failed", "maker": MAKER,
               "model": f"{MODEL}, effort {EFFORT}", "cost": {"total_inr": 0.0}, "error": None}
    try:
        base = args.chapter_map or args.from_run
        chapter = vm_studio.read_json(base, "chapter_map.json")
        plans = vm_studio.maybe_json(base, "naksha.json")
        old = vm_studio.maybe_json(args.from_run, "script.json") if args.from_run else None
        wanted = headings_of(args.videos, chapter)
        if not wanted:
            raise SystemExit(f"videos: no heading of the chapter matches {args.videos!r}")
        work = out / "work"
        work.mkdir(exist_ok=True)
        (work / "chapter_map.json").write_text(json.dumps(chapter, ensure_ascii=False), encoding="utf-8")
        write_jaanch(work, chapter)
        if isinstance(plans, dict):
            (work / "naksha.json").write_text(json.dumps(plans, ensure_ascii=False), encoding="utf-8")
        title = (chapter.get("map") or {}).get("chapter_title", "")
        so_far = old if isinstance(old, dict) and old.get("parts") else {"chapter_title": title, "parts": []}
        (work / "script.json").write_text(studio_script.dump(so_far), encoding="utf-8")
        env = environment()
        binary = binary or shutil.which("claude") or "claude"
        memory = getattr(args, "memory", "") or "whole"
        if memory not in MEMORIES:
            raise SystemExit("memory: one of " + ", ".join(MEMORIES))
        base = base_session(env) if memory == "whole" else slim_session(env)
        if getattr(args, "fresh", False):
            if memory == "slim":
                raise SystemExit("fresh: a new session, not with memory slim")
            base = ""                        # a new session from the skill alone, even where the taught chat is (job n1,
                                             # 19 December 2026: "fresh" had still forked the copy in use)
        if memory == "slim" and not base:
            raise SystemExit("memory slim: no slim copy on this machine yet (a studio copy job with \"slim\": true)")
        if not base and not getattr(args, "fresh", False):
            raise SystemExit("the chat Navin taught is not on this machine yet (sudo bie-claude-setup, step 3); "
                             "a job without it needs \"fresh\": true")
        summary["memory"] = memory
        verdict = (getattr(args, "verdict", "") or "").strip()
        if verdict and (len(wanted) != 1 or not any(p.get("section") == wanted[0] for p in so_far.get("parts") or [])):
            raise SystemExit("verdict: one heading, written in the run it judges (from_run)")
        verdicts = read_verdicts(getattr(args, "verdicts", "") or "", chapter, so_far)
        fixes = read_fixes(getattr(args, "fixes", "") or "", chapter, so_far)
        if fixes:
            if verdict or verdicts:
                raise SystemExit("fixes: not together with verdict or verdicts")
            verdicts = fixes                 # the same line guard as his verdicts (S-12)
        if verdicts:
            if verdict:
                raise SystemExit("verdicts: not together with verdict")
            wanted = [h["number"] for h in studio_script.headings(chapter) if h["number"] in verdicts]
            label = "Findings" if fixes else "Verdict"
            items = "\n\n".join(f"### Heading {name_of(number)}\n{label}: {verdicts[number]['verdict'].strip()}\nLines:\n"
                                 + "\n".join("- " + line for line in verdicts[number]["lines"]) for number in wanted)
            job = (FIXES if fixes else VERDICTS).format(work=work, items=items, grow=GROW)
        else:
            job = (VERDICT if verdict else WRITE).format(headings=", ".join(wanted), work=work, verdict=verdict)
        layout = getattr(args, "layout", "") or "file"
        if layout not in LAYOUTS:
            raise SystemExit("layout: one of " + ", ".join(LAYOUTS))
        if layout == "per_heading":
            if verdict or verdicts:
                raise SystemExit("layout per_heading: only for writing headings (a verdict job keeps the script's lines)")
            lay_out(work, chapter, so_far)
            job += "\n" + PER_HEADING.format(work=work)
        summary["layout"] = layout
        if getattr(args, "lean", False):
            if not getattr(args, "fresh", False):
                raise SystemExit("lean: only with fresh (a test of the new-session writer's way of working)")
            if verdict or verdicts or layout != "file":
                raise SystemExit("lean: only for writing headings in the file layout")
            summary["lean"] = "do baithak"
        if getattr(args, "fresh", False) and not (verdict or verdicts) and not summary.get("lean"):
            briefs = write_briefs(work, chapter, wanted)
            if briefs:
                job += "\n" + BRIEF.format(briefs=", ".join(briefs))
                summary["briefs"] = len(briefs)
        task = (TAUGHT if base else "") + TASK.format(course=args.course or "", language=args.language or "Hinglish",
                                                      job=job, work=work, python=sys.executable)
        model = model_of(env)
        cmd = command(task, work, binary=binary, base=base, model=model, env=env)
        summary["base_session"] = bool(cmd.count("--fork-session"))
        summary["model"] = f"{model}, effort {EFFORT}"
        try:
            result = (two_sittings(args, work, chapter, wanted, so_far, plans if isinstance(plans, dict) else None, binary=binary, model=model, env=env, run=run, client=client, out=out) if summary.get("lean")
                      else call_writer(cmd, env, run))
        except Limit as stop:
            raise SystemExit("the writer stopped at the plan's limit: " + stop.text) from None
        summary.update(usage=usage_of(result), turns=result.get("num_turns"),
                       writer_reply=str(result.get("result") or "")[-1500:], notional_usd=result.get("total_cost_usd"))
        if result.get("turn_log"):
            summary["turn_log"] = result["turn_log"]
        if layout == "per_heading":
            summary["taken_from_new"] = take_new(work, chapter, wanted)
        written = json.loads((work / "script.json").read_text(encoding="utf-8"))
        if verdicts:
            stray = strays(so_far, written, verdicts)
            if stray and result.get("session_id"):
                again = command(RESTORE.format(work=work, items=stray), work, binary=binary,
                                base=str(result["session_id"]), model=model, env=env, fork=False)
                try:
                    more = call_writer(again, env, run)
                    summary["restore_turn"] = {"usage": usage_of(more), "reply": str(more.get("result") or "")[-600:]}
                    written = json.loads((work / "script.json").read_text(encoding="utf-8"))
                except Limit as stop:
                    summary["restore_turn"] = {"error": "the plan's limit: " + stop.text}
                except Exception as exc:                # the guard below still puts back what stays wrong
                    summary["restore_turn"] = {"error": f"{type(exc).__name__}: {str(exc)[:200]}"}
            written, summary["guard"], summary["put_back"] = guarded(so_far, written, verdicts)
            (work / "script.json").write_text(studio_script.dump(written), encoding="utf-8")
        rounds, problems = bie_checks(written.get("parts") or [], chapter, wanted)
        parts = write_outputs(out, work, chapter, written.get("chapter_title") or title, written.get("parts") or [],
                              rounds, problems, summary["usage"])
        summary.update(status="ok" if not problems else "needs_fix", rewritten=wanted, problems=problems,
                       script=studio_script.counts(chapter, parts))
        if verdicts:
            summary["fixes" if fixes else "verdicts"] = {name_of(n): verdicts[n]["verdict"] for n in wanted}
            summary["verdict_changes"] = {
                name_of(n): changes(next(p for p in so_far["parts"] if p.get("section") == n),
                                    next((p for p in written.get("parts") or [] if p.get("section") == n), {}))
                for n in wanted}
        if verdict:
            before = next(p for p in so_far["parts"] if p.get("section") == wanted[0])
            after = next((p for p in written.get("parts") or [] if p.get("section") == wanted[0]), {})
            summary["verdict"] = verdict
            summary["verdict_changes"] = changes(before, after)
    except SystemExit as exc:
        summary["error"] = str(exc)
    except Exception as exc:                        # the runner publishes the folder either way; the error says why
        summary["error"] = f"{type(exc).__name__}: {str(exc)[:300]}"
    shutil.rmtree(out / "work", ignore_errors=True)
    try:
        summary["forks_deleted"] = len(prune_forks(environment()))
    except Exception:                                   # tidying never decides a job
        pass
    summary["minutes"] = round((time.time() - started) / 60, 1)
    (out / "SUMMARY.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    return summary


def reader_of(given=None):
    """The other AI that reads a script cold: Codex on the ChatGPT plan, nothing billed in rupees; None where it is not signed in."""
    if given is not None:
        return given
    try:
        from bie.model_gateway.live.codex_client import CodexExecClient
        client = CodexExecClient()
        return client if (client.login_status() or {}).get("logged_in") else None
    except Exception:
        return None


def two_sittings(args, work: Path, chapter: dict, wanted: list, so_far: dict, plans, *, binary: str, model: str, env: dict, run, client, out: Path) -> dict:
    """Each wanted heading by ``do_baithak`` into script.json, in the chapter's order; the calls' tokens together, as one result."""
    from bie.brain import do_baithak, studio_script
    use, turns, records, script_ = {"input_tokens": 0, "output_tokens": 0}, [0], [], dict(so_far)
    course = {"learners": args.course or "the learners of this class", "exam": args.course or "their exam", "subject": str(chapter.get("subject") or (chapter.get("map") or {}).get("subject") or "this subject")}
    other = reader_of(client)
    registers = {}
    if (work / "jaanch.json").exists():
        registers = json.loads((work / "jaanch.json").read_text(encoding="utf-8"))

    def ask(words: str, sitting: str) -> tuple:
        result = call_writer(command(words, work, binary=binary, base=sitting, model=model, env=env, fork=False), env, run)
        got = usage_of(result)
        for k in use:
            use[k] += got.get(k) or 0
        turns[0] += int(result.get("num_turns") or 0)
        return str(result.get("session_id") or sitting), {**got, "turns": result.get("num_turns")}
    heads = {h["number"]: h for h in studio_script.headings(chapter)}
    try:
        from bie.model_gateway.live.codex_client import DEFAULT_MODEL
    except Exception:
        DEFAULT_MODEL = ""
    for number in wanted:
        part, record = do_baithak.likho(ask, other, chapter, heads[number], list(script_.get("parts") or []), course=course, work=work, naksha=plans, language=args.language or "Hinglish", model=DEFAULT_MODEL,
                                        register=do_baithak.register_ka(registers, heads[number]))
        records.append(record)
        script_ = dict(script_, parts=in_order([p for p in script_.get("parts") or [] if p.get("section") != number] + [part], chapter))
        (work / "script.json").write_text(studio_script.dump(script_), encoding="utf-8")
        (out / "baithak.json").write_text(json.dumps({"schema": do_baithak.SCHEMA, "headings": records}, ensure_ascii=False, indent=1), encoding="utf-8")
    learnt = [f"- {name_of(r['heading'])}: {x}" for r in records for x in r.get("seekh") or []]
    if learnt:
        (work / "YAADEIN_NEW.md").write_text("\n".join(learnt) + "\n", encoding="utf-8")
    return {"result": "; ".join(f"{name_of(r['heading'])}: {len(r['padhne'])} findings of the readers, {len(r['code'])} left by code" for r in records), "num_turns": turns[0], "usage": use}


def read_verdicts(text: str, chapter: dict, so_far: dict) -> dict:
    """``--verdicts``: JSON {heading (number or film id): {"verdict": Navin's words and what they ask, "lines": the exact
    lines it is about}} as {heading number: item}; every heading must be in the run it judges."""
    if not text.strip():
        return {}
    try:
        raw = json.loads(text)
    except json.JSONDecodeError as exc:
        raise SystemExit(f"verdicts: not JSON ({exc.msg})") from None
    if not isinstance(raw, dict) or not raw:
        raise SystemExit("verdicts: an object of headings")
    have = {p.get("section") for p in so_far.get("parts") or []}
    out = {}
    for key, item in raw.items():
        found = headings_of(str(key), chapter) if str(key).strip() else []
        if len(found) != 1 or found[0] not in have:
            raise SystemExit(f"verdicts: {key!r} is not one heading written in the run it judges (from_run)")
        if (not isinstance(item, dict) or not isinstance(item.get("verdict"), str) or not item["verdict"].strip()
                or not isinstance(item.get("lines"), list) or not item["lines"]
                or not all(isinstance(x, str) and x.strip() for x in item["lines"])):
            raise SystemExit(f"verdicts: {key!r} needs its verdict and the lines it is about")
        out[found[0]] = {"verdict": item["verdict"], "lines": [x.strip() for x in item["lines"]]}
    return out


def read_fixes(text: str, chapter: dict, so_far: dict) -> dict:
    """``--fixes``: JSON {heading (number or film id): {"finding": what an independent science check found, "lines": the
    exact lines it is about}}, read the way his verdicts are (the line guard needs the same form)."""
    if not text.strip():
        return {}
    try:
        raw = json.loads(text)
    except json.JSONDecodeError as exc:
        raise SystemExit(f"fixes: not JSON ({exc.msg})") from None
    if not isinstance(raw, dict) or not raw or not all(isinstance(item, dict) for item in raw.values()):
        raise SystemExit("fixes: an object of headings, each with its finding and lines")
    try:
        return read_verdicts(json.dumps({key: {"verdict": item.get("finding"), "lines": item.get("lines")}
                                         for key, item in raw.items()}), chapter, so_far)
    except SystemExit as exc:
        raise SystemExit(str(exc).replace("verdicts:", "fixes:", 1).replace("its verdict", "its finding")) from None


def strays(before: dict, written: dict, verdicts: dict) -> str:
    """What the guard would put back, as the writer's next task: per heading, the lines not named that changed or went."""
    old = {p.get("section"): p for p in before.get("parts") or []}
    new = {p.get("section"): p for p in written.get("parts") or []}
    out = []
    for number, part in old.items():
        now = new.get(number)
        if number in verdicts and now is not None:
            check = guard(part, now, verdicts[number]["lines"])
            if not check["ok"]:
                why = [f"- {line}" for line in check["strayed"]]
                if check["moved"]:
                    why.append("- (lines you kept are out of their order: put them back in their order)")
                if check["too_many_added"]:
                    why.append(f"- (you added {len(check['added'])} lines: at most {GROW} for each listed line)")
                why += [f"- (you added this line where no listed line is; take it out: {line})"
                        for line in check.get("outside") or []]
                out.append(f"### Heading {name_of(number)}\n" + "\n".join(why))
        elif now is not None and now != part:
            out.append(f"### Heading {name_of(number)}\n- (this heading had no verdict: put it back exactly as it was)")
    return "\n\n".join(out)


def guarded(before: dict, written: dict, verdicts: dict) -> tuple:
    """The written script with S-12 kept: a heading with a verdict whose guard fails, and any heading without one that
    changed, is put back as it was. (script, {heading: guard}, [headings put back])."""
    old = {p.get("section"): p for p in before.get("parts") or []}
    new = {p.get("section"): p for p in written.get("parts") or []}
    report, back, parts = {}, [], []
    for number, part in old.items():
        now = new.get(number)
        if number in verdicts:
            report[name_of(number)] = check = guard(part, now or {}, verdicts[number]["lines"])
            keep = now if now is not None and check["ok"] else part
        else:
            keep = part
        if keep is part and now is not None and now != part:
            back.append(name_of(number))
        parts.append(keep)
    return dict(written, parts=parts), report, back


IDENTITY = ("from_run", "chapter_map", "keep_from", "keep", "videos", "course", "language")


def start_chapter(folder: Path, args) -> dict:
    """A chapter job's first call: the work folder (chapter map, plan, the script so far with the chosen headings in
    it) and its state: the headings to write in the chapter's order and the ones Navin chose."""
    import vm_studio
    from bie.brain import studio_script
    source = args.chapter_map or args.from_run
    if not source:
        raise SystemExit("chapter: chapter_map (the naksha run) or from_run (a script run)")
    chapter = vm_studio.read_json(source, "chapter_map.json")
    plans = vm_studio.maybe_json(source, "naksha.json")
    old = vm_studio.maybe_json(args.from_run, "script.json") if args.from_run else None
    title = (chapter.get("map") or {}).get("chapter_title", "")
    so_far = old if isinstance(old, dict) and old.get("parts") else {"chapter_title": title, "parts": []}
    asked = [v for v in (getattr(args, "keep", "") or "").split(",") if v.strip()]
    kept = headings_of(",".join(asked), chapter) if asked else []
    if len(kept) != len(asked):
        raise SystemExit(f"keep: {getattr(args, 'keep', '')!r} names a heading the chapter does not have")
    if getattr(args, "keep_from", ""):                       # Navin's chosen headings, from the run that holds them
        other = vm_studio.read_json(args.keep_from, "script.json")
        chosen = {p.get("section"): p for p in other.get("parts") or [] if p.get("section") in kept}
        so_far["parts"] = [chosen.pop(p.get("section"), p) for p in so_far["parts"]] + list(chosen.values())
    have = {p.get("section") for p in so_far["parts"]}
    missing = [name_of(h) for h in kept if h not in have]
    if missing:
        raise SystemExit("keep: " + ", ".join(missing) + " is in neither from_run nor keep_from")
    todo = [h for h in headings_of(args.videos, chapter) if h not in kept]
    if not todo:
        raise SystemExit(f"videos: no heading to write ({args.videos!r}, kept {', '.join(map(name_of, kept))})")
    so_far["parts"] = in_order(so_far["parts"], chapter)
    shutil.rmtree(folder, ignore_errors=True)
    work = folder / "work"
    work.mkdir(parents=True)
    (work / "chapter_map.json").write_text(json.dumps(chapter, ensure_ascii=False), encoding="utf-8")
    write_jaanch(work, chapter)
    if isinstance(plans, dict):
        (work / "naksha.json").write_text(json.dumps(plans, ensure_ascii=False), encoding="utf-8")
    (work / "script.json").write_text(studio_script.dump(so_far), encoding="utf-8")
    per = int(getattr(args, "per_window", 0) or PER_WINDOW)
    return {"schema": "bie.chapter-job/1", "job": {k: str(getattr(args, k, "") or "") for k in IDENTITY},
            "title": so_far.get("chapter_title") or title, "todo": todo, "kept": kept, "done": [], "current": None,
            "window": {"start": None, "count": 0}, "per_window": max(1, per), "headings": {}, "rounds": [],
            "usage": {"input_tokens": 0, "output_tokens": 0}, "turns": 0, "calls": 0, "started": time.time()}


def chapter(args, *, run=subprocess.run, binary: str = "", now=time.time) -> dict:
    """Stage ``chapter``: one call writes the next heading of the chapter (see the module text) and ends ``paused``
    with ``resume_at``, or ``ok`` / ``needs_fix`` when the last heading is written."""
    from bie.brain import studio_script
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    folder = out.parent / (out.name + ".work")
    started = now()
    summary = {"schema": "bie.studio-run/1", "section": "studio", "stage": "chapter", "status": "failed", "maker": MAKER,
               "model": f"{MODEL}, effort {EFFORT}", "cost": {"total_inr": 0.0}, "error": None}
    state, work = None, folder / "work"

    def save():
        (folder / "state.json").write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")

    def pause(when: float, why: str):
        state["resume_at"] = when
        save()
        summary.update(status="paused", resume_at=when, waiting_for=why,
                       resume_at_utc=datetime.fromtimestamp(when, timezone.utc).strftime("%Y-%m-%d %H:%M UTC"))

    try:
        env = environment()
        binary = binary or shutil.which("claude") or "claude"
        base = base_session(env)
        if not base and not getattr(args, "fresh", False):
            raise SystemExit("the chat Navin taught is not on this machine yet (sudo bie-claude-setup, step 3); "
                             "a job without it needs \"fresh\": true")
        identity = {k: str(getattr(args, k, "") or "") for k in IDENTITY}
        if (folder / "state.json").exists():
            state = json.loads((folder / "state.json").read_text(encoding="utf-8"))
            if state.get("job") != identity:                 # the same id run again with other fields: start over
                state = None
        if state is None:
            state = start_chapter(folder, args)
            save()
        chapter_map = json.loads((work / "chapter_map.json").read_text(encoding="utf-8"))
        model = model_of(env)
        summary["model"] = f"{model}, effort {EFFORT}"
        t = now()
        window = state["window"]
        if window["start"] is not None and t - window["start"] >= WINDOW:
            window.update(start=None, count=0)
        if state["current"] is None and state["todo"] and window["count"] >= state["per_window"]:
            pause(window["start"] + WINDOW + 120, f"{state['per_window']} headings written in this window of the plan")
        elif state["todo"] or state["current"]:
            fresh_start = state["current"] is None or not state["current"].get("session")
            if state["current"] is None:
                state["current"] = {"heading": state["todo"][0], "session": "", "tries": 0}
                if window["start"] is None:
                    window["start"] = t
                window["count"] += 1
            current = state["current"]
            number = current["heading"]
            if fresh_start:                                  # a heading always starts from the script before it
                if (folder / "before.json").exists() and current.get("began"):
                    shutil.copy(folder / "before.json", work / "script.json")
                else:
                    shutil.copy(work / "script.json", folder / "before.json")
                current["began"] = t
            save()
            check = (f"{sys.executable} tools/script_writer_check.py --script {work}/script.json --chapter "
                     f"{work}/chapter_map.json --heading {shlex.quote(number)}")
            lines = ""
            if state["done"]:
                lines += CHAPTER_WRITTEN.format(names=", ".join(map(name_of, state["done"])))
            if state["kept"]:
                lines += CHAPTER_KEPT.format(names=", ".join(map(name_of, state["kept"])))
            order = [h["number"] for h in studio_script.headings(chapter_map)]
            at = order.index(number)
            if at > 0 and order[at - 1] in set(state["done"]) | set(state["kept"]):
                lines += CHAPTER_BEFORE.format(prev=name_of(order[at - 1]))
            if at + 1 < len(order) and order[at + 1] in state["kept"]:
                lines += CHAPTER_AFTER.format(nxt=name_of(order[at + 1]))
            written_parts = json.loads((work / "script.json").read_text(encoding="utf-8")).get("parts") or []
            if any(p.get("section") not in set(state["done"]) | set(state["kept"]) | {number} for p in written_parts):
                lines += CHAPTER_OLD                         # headings of BIE's older script are still in it
            job = WRITE.format(headings=name_of(number), work=work) + "\n" + CHAPTER.format(
                heading=name_of(number), check=check, work=work, lines=lines)
            task = (TAUGHT if base else "") + TASK.format(course=args.course or "", language=args.language or "Hinglish",
                                                          job=job, work=work, python=sys.executable)
            if current.get("session"):
                cmd = command(CONTINUE.format(work=work) + task, work, binary=binary, base=current["session"],
                              model=model, env=env, fork=False)
            else:
                cmd = command(task, work, binary=binary, base=base, model=model, env=env)
            summary["base_session"] = bool(base)
            state["calls"] += 1
            call_started = now()
            result = stop = error = None
            try:
                result = call_writer(cmd, env, run)
            except Limit as exc:
                stop = exc
            except SystemExit as exc:
                error = exc
            current["spent"] = current.get("spent", 0) + now() - call_started
            if stop is not None:                             # the same fork goes on when the plan opens again
                current["session"] = stop.session or current.get("session") or ""
                pause(stop.reset, "the plan's limit: " + stop.text[:200])
            elif error is not None:
                current["tries"] += 1
                gone = current.get("session") and re.search(r"no conversation found|session.{0,40}not found",
                                                            str(error), re.IGNORECASE)
                current["session"] = ""                       # the next try starts the heading again from before it
                if current["tries"] > RETRIES and not gone:
                    save()
                    raise error
                pause(now() + (0 if gone else RETRY_WAIT), str(error)[:300])
            else:
                if finish_heading(state, folder, work, chapter_map, number, result, current["spent"]):
                    if state["todo"]:
                        pause(now(), "the next heading (other jobs on this machine go first)")
                else:
                    pause(now(), f"heading {name_of(number)} was not written; it is tried again")
        if summary["status"] != "paused":
            problems = {h: v["problems"] for h, v in state["headings"].items() if v.get("problems")}
            summary.update(status="ok" if not problems else "needs_fix", problems=problems)
    except SystemExit as exc:
        summary["error"] = str(exc)
    except Exception as exc:                        # the runner publishes the folder either way; the error says why
        summary["error"] = f"{type(exc).__name__}: {str(exc)[:300]}"
    if state is not None and (work / "script.json").exists():
        try:                                        # what is written so far is published, whatever stopped the call
            chapter_map = json.loads((work / "chapter_map.json").read_text(encoding="utf-8"))
            parts = json.loads((work / "script.json").read_text(encoding="utf-8")).get("parts") or []
            problems = {h: v["problems"] for h, v in state["headings"].items() if v.get("problems")}
            write_outputs(out, work, chapter_map, state["title"], parts, state["rounds"], problems, state["usage"])
            summary.update(rewritten=state["done"], kept=state["kept"], usage=state["usage"], turns=state["turns"],
                           progress={"written": state["done"], "left": state["todo"], "kept": state["kept"],
                                     "now": (state["current"] or {}).get("heading"), "per_window": state["per_window"]},
                           headings=state["headings"], script=studio_script.counts(chapter_map, parts))
        except Exception as exc:
            summary["error"] = summary["error"] or f"publishing: {type(exc).__name__}: {str(exc)[:200]}"
            if summary["status"] != "paused":
                summary["status"] = "failed"
        if summary["status"] in ("ok", "needs_fix"):
            shutil.rmtree(folder, ignore_errors=True)        # the chapter is done: its state goes
        elif summary["status"] == "failed":
            summary["kept_state"] = ("the job's state stays on this machine; a new job can go on from this run folder "
                                     "(from_run, with the headings written here added to keep)")
    try:
        summary["forks_deleted"] = len(prune_forks(environment()))
    except Exception:                                   # tidying never decides a job
        pass
    summary["minutes"] = round((now() - started) / 60, 1)
    (out / "SUMMARY.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    return summary


def finish_heading(state: dict, folder: Path, work: Path, chapter_map: dict, number: str, result: dict,
                   seconds: float) -> bool:
    """A heading the writer finished: only its own part is taken (any other heading it touched is put back as it was,
    so Navin's chosen headings and the ones written before stay), BIE's checks run, and the state moves on. False when
    the writer left the heading out (it is tried again from the script before it)."""
    before = json.loads((folder / "before.json").read_text(encoding="utf-8"))
    try:
        written = json.loads((work / "script.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        written = {}
    mine = next((p for p in written.get("parts") or [] if p.get("section") == number), None)
    if mine is None or mine == next((p for p in before.get("parts") or [] if p.get("section") == number), None):
        state["current"]["tries"] += 1
        state["current"]["session"] = ""
        shutil.copy(folder / "before.json", work / "script.json")
        if state["current"]["tries"] > RETRIES:
            raise SystemExit(f"the writer did not write heading {name_of(number)}")
        return False
    old = {p.get("section"): p for p in before.get("parts") or []}
    new = {p.get("section"): p for p in written.get("parts") or []}
    restored = sorted(s for s in old if s != number and new.get(s) != old[s])
    dropped = sorted(s for s in new if s != number and s not in old)
    parts = in_order([p for p in before.get("parts") or [] if p.get("section") != number] + [mine], chapter_map)
    from bie.brain import studio_script
    (work / "script.json").write_text(studio_script.dump(dict(before, parts=parts)), encoding="utf-8")
    rounds, problems = bie_checks(parts, chapter_map, [number])
    usage = usage_of(result)
    state["rounds"] = [r for r in state["rounds"] if r.get("section") != number] + rounds
    state["headings"][number] = {"problems": problems.get(number, []), "turns": result.get("num_turns"),
                                 "usage": usage, "minutes": round(seconds / 60, 1),
                                 "writer_reply": str(result.get("result") or "")[-800:],
                                 "put_back": restored + dropped, "tries": state["current"]["tries"] + 1,
                                 "turn_log": result.get("turn_log") or {}}
    for key in usage:
        state["usage"][key] += usage[key]
    state["turns"] += int(result.get("num_turns") or 0)
    state["done"].append(number)
    state["todo"] = [h for h in state["todo"] if h != number]
    state["current"] = None
    (folder / "before.json").unlink(missing_ok=True)
    (folder / "state.json").write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")
    return True


def unlock(data: bytes, key: Path, run=subprocess.run) -> bytes:
    """The copy as Claude Code wrote it: AES-256-CBC with PBKDF2 (openssl enc), then gzip.

    CBC has no check of its own on the key: with a wrong key the padding still comes out valid about once in 256 tries,
    openssl exits 0 and hands back noise (PR #293's CI, 3 December 2026: "BadGzipFile: Not a gzipped file" instead of
    "did not unlock"). The copy's sha256 is checked before this, so output that is not the gzip of a copy can only mean
    the wrong key."""
    done = run(["openssl", "enc", "-d", "-aes-256-cbc", "-pbkdf2", "-iter", "200000", "-pass", f"file:{key}"],
               input=data, capture_output=True, timeout=300)
    if done.returncode != 0:
        raise SystemExit("the copy did not unlock with this machine's key (chat.key)")
    try:
        return gzip.decompress(done.stdout)
    except Exception as exc:                                # BadGzipFile, zlib.error, EOFError: noise from a wrong key
        raise SystemExit("the copy did not unlock with this machine's key (chat.key)") from exc


def fetch(url: str) -> bytes:
    if not url.startswith(("https://", "http://")):                         # a file on this machine (tests)
        return Path(url).read_bytes()
    import urllib.request
    with urllib.request.urlopen(url, timeout=300) as answer:
        return answer.read()


def session_of(text: str) -> str:
    """The chat's session id, as its own lines name it."""
    for line in text.splitlines()[:200]:
        try:
            sid = json.loads(line).get("sessionId")
        except (json.JSONDecodeError, AttributeError):
            continue
        if sid and re.fullmatch(r"[0-9a-f-]{36}", str(sid)):
            return str(sid)
    raise SystemExit("the copy names no session id")


def ask(binary: str, sid: str, model: str, env: dict, run) -> dict:
    """One question to the copy, on a copy of it (``--fork-session``), with no tools."""
    cmd = [binary, "-p", COPY_QUESTION, "--resume", sid, "--fork-session", "--model", model, "--effort", "low",
           "--output-format", "json", "--permission-mode", "dontAsk"]
    done = run(cmd, cwd=str(ROOT), env=env, capture_output=True, text=True, timeout=1800)
    try:
        result = json.loads(done.stdout or "{}")
    except json.JSONDecodeError:
        result = {"is_error": True, "result": (done.stdout or done.stderr or "")[-400:]}
    if done.returncode != 0 and not result.get("is_error"):
        result = dict(result, is_error=True, result=str(result.get("result") or done.stderr or "")[-400:])
    usage = result.get("usage") or {}
    result["tokens"] = sum(int(usage.get(k) or 0) for k in ("input_tokens", "cache_read_input_tokens",
                                                             "cache_creation_input_tokens"))
    return result


def _cut(text: str, keep: int) -> tuple:
    """A tool output's text cut to ``keep`` characters with a note of what was left out; (text, cut or not)."""
    if len(text) <= keep:
        return text, False
    return text[:keep] + f"\n[slim copy: {len(text) - keep} more characters of this tool output left out; the file or " \
                         "command can be read or run again]", True


def _slim_result(content, keep: int) -> tuple:
    """A tool result's content in the slim copy: its text cut, its pictures named; (content, cut, pictures)."""
    if isinstance(content, str):
        text, cut = _cut(content, keep)
        return text, int(cut), 0
    if not isinstance(content, list):
        return content, 0, 0
    out, room, cut, pictures = [], keep, 0, 0
    for item in content:
        if isinstance(item, dict) and item.get("type") == "image":
            out.append({"type": "text", "text": "[slim copy: a picture left out]"})
            pictures += 1
        elif isinstance(item, dict) and item.get("type") == "text" and isinstance(item.get("text"), str):
            text, was_cut = _cut(item["text"], max(room, 200))
            room = max(0, room - len(item["text"]))
            out.append(dict(item, text=text))
            cut += int(was_cut)
        else:
            out.append(item)
    return out, cut, pictures


def _slim_value(value, keep: int):
    """The record Claude Code keeps beside a tool result (``toolUseResult``), its long strings cut the same way."""
    if isinstance(value, str):
        return _cut(value, keep)[0]
    if isinstance(value, list):
        return [_slim_value(v, keep) for v in value]
    if isinstance(value, dict):
        return {k: _slim_value(v, keep) for k, v in value.items()}
    return value


def slim_copy(text: str, sid: str, keep: int = SLIM_KEEP) -> tuple:
    """The slim copy of the taught chat (see the module text) under session id ``sid``, and its counts. Every line stays
    in its place; Navin's words and the chat's replies, thinking and tool calls are kept as they are; only the outputs of
    tools (and the record Claude Code keeps beside them) are cut to ``keep`` characters, and pictures in them named."""
    counts = {"lines": 0, "tool_outputs_cut": 0, "pictures_left_out": 0, "characters_before": len(text)}
    out = []
    for line in text.splitlines():
        counts["lines"] += 1
        try:
            entry = json.loads(line)
        except json.JSONDecodeError:
            out.append(line)
            continue
        if not isinstance(entry, dict):
            out.append(line)
            continue
        if "sessionId" in entry:
            entry["sessionId"] = sid
        message = entry.get("message")
        if isinstance(message, dict) and message.get("role") == "user" and isinstance(message.get("content"), list):
            for block in message["content"]:
                if isinstance(block, dict) and block.get("type") == "tool_result":
                    block["content"], cut, pictures = _slim_result(block.get("content"), keep)
                    counts["tool_outputs_cut"] += cut
                    counts["pictures_left_out"] += pictures
        if "toolUseResult" in entry:
            entry["toolUseResult"] = _slim_value(entry["toolUseResult"], keep)
        out.append(json.dumps(entry, ensure_ascii=False))
    slim = "\n".join(out) + "\n"
    counts["characters_after"] = len(slim)
    return slim, counts


def install_slim(args, *, run=subprocess.run, binary: str = "", new_id=None) -> dict:
    """Stage ``copy --slim``: a slim copy of the copy in use, beside it, for a test (see the module text). The copy in
    use and ``BASE_SESSION`` are never touched; an earlier slim copy is moved to ``archive/``, never deleted."""
    import uuid
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    started = time.time()
    summary = {"schema": "bie.studio-run/1", "section": "studio", "stage": "copy", "slim": True, "status": "failed",
               "maker": MAKER, "cost": {"total_inr": 0.0}, "error": None, "keep_characters": SLIM_KEEP}
    env = environment()
    conf, folder = conf_dir(env), project_dir(env)
    binary = binary or shutil.which("claude") or "claude"
    sid, old_slim, moved = "", slim_session(env), None
    try:
        base = base_session(env)
        if not base or not (folder / f"{base}.jsonl").exists():
            raise SystemExit("no copy of the taught chat is in use on this machine (BASE_SESSION and its file)")
        whole = (folder / f"{base}.jsonl").read_text(encoding="utf-8")
        sid = str((new_id or uuid.uuid4)())
        slim, counts = slim_copy(whole, sid)
        summary.update(counts=counts, session=sid, whole_session=base)
        if old_slim and (folder / f"{old_slim}.jsonl").exists():             # an earlier slim copy: kept, never deleted
            (conf / "archive").mkdir(exist_ok=True)
            stamp = time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
            moved = conf / "archive" / f"{stamp}-slim-{old_slim[:8]}.jsonl"
            shutil.move(str(folder / f"{old_slim}.jsonl"), moved)
            summary["archived"] = moved.name
        (folder / f"{sid}.jsonl").write_text(slim, encoding="utf-8")
        (conf / "SLIM_SESSION").write_text(sid + "\n", encoding="utf-8")
        answer = ask(binary, sid, model_of(env), env, run)
        if answer.get("session_id"):                                          # the test's own copy goes at once
            (folder / f"{answer['session_id']}.jsonl").unlink(missing_ok=True)
        reply = str(answer.get("result") or "")
        (conf / "slim-test.txt").write_text(reply, encoding="utf-8")          # the chat's words stay on this machine
        checks = {"answered": not answer.get("is_error"), "knows_the_gold": "11.6.3" in reply,
                  "smaller": counts["characters_after"] < counts["characters_before"]}
        summary.update(tokens=answer["tokens"], checks=checks)
        if not all(checks.values()):
            raise SystemExit("the slim copy did not pass its test: " + ", ".join(k for k, ok in checks.items() if not ok))
        if (conf / "BASE_SESSION").read_text(encoding="utf-8").strip() != base:
            raise SystemExit("BASE_SESSION changed while the slim copy was made")   # never expected; never hidden
        summary["status"] = "ok"
    except SystemExit as exc:
        summary["error"] = str(exc)
    except Exception as exc:
        summary["error"] = f"{type(exc).__name__}: {str(exc)[:300]}"
    if summary["status"] != "ok" and sid:                                     # the earlier slim copy (if any) comes back
        (folder / f"{sid}.jsonl").unlink(missing_ok=True)
        if moved is not None:
            shutil.move(str(moved), folder / f"{old_slim}.jsonl")
            (conf / "SLIM_SESSION").write_text(old_slim + "\n", encoding="utf-8")
        else:
            (conf / "SLIM_SESSION").unlink(missing_ok=True)
    summary["minutes"] = round((time.time() - started) / 60, 1)
    (out / "SUMMARY.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    return summary


def install_copy(args, *, run=subprocess.run, binary: str = "") -> dict:
    """Stage ``copy``: put a newer copy of the taught chat in use, only if it passes its test (see the module text)."""
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    started = time.time()
    summary = {"schema": "bie.studio-run/1", "section": "studio", "stage": "copy", "status": "failed", "maker": MAKER,
               "cost": {"total_inr": 0.0}, "error": None, "sha256": args.sha256}
    env = environment()
    conf, folder = conf_dir(env), project_dir(env)
    binary = binary or shutil.which("claude") or "claude"
    old_sid = base_session(env)
    kept = None
    try:
        key = conf / "chat.key"
        if not key.exists():
            raise SystemExit("this machine has no key for the copy yet (sudo bie-claude-setup, step 3)")
        data = fetch(args.url)
        if hashlib.sha256(data).hexdigest() != args.sha256:
            raise SystemExit("the downloaded copy is not the one the job names (sha256 differs)")
        text = unlock(data, key).decode("utf-8")
        sid = session_of(text)
        summary.update(session=sid, lines=text.count("\n"))
        folder.mkdir(parents=True, exist_ok=True)
        if old_sid and (folder / f"{old_sid}.jsonl").exists():                # kept, never deleted
            (conf / "archive").mkdir(exist_ok=True)
            stamp = time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
            kept = conf / "archive" / f"{stamp}-{old_sid[:8]}.jsonl"
            shutil.move(str(folder / f"{old_sid}.jsonl"), kept)
            summary["archived"] = kept.name
        (folder / f"{sid}.jsonl").write_text(text, encoding="utf-8")
        (conf / "BASE_SESSION").write_text(sid + "\n", encoding="utf-8")
        tries = []
        for model in MODELS:
            answer = ask(binary, sid, model, env, run)
            if answer.get("session_id"):                                      # the test's own copy goes at once
                (folder / f"{answer['session_id']}.jsonl").unlink(missing_ok=True)
            reply = str(answer.get("result") or "")
            tries.append({"model": model, "tokens": answer["tokens"], "error": bool(answer.get("is_error"))})
            if not answer.get("is_error"):
                break
            if not re.search(r"too long|context|too many tokens", reply, re.I):
                break                                                         # not a size problem: no other model helps
        summary["tries"] = tries
        expected = int(getattr(args, "tokens", 0) or 0)
        checks = {"answered": not answer.get("is_error"), "knows_the_gold": "11.6.3" in reply,
                  "memory_whole": answer["tokens"] >= (0.8 * expected if expected else 100_000)}
        summary.update(tokens=answer["tokens"], expected_tokens=expected or None, checks=checks,
                       model=tries[-1]["model"])
        (conf / "copy-test.txt").write_text(reply, encoding="utf-8")         # the chat's words stay on this machine
        if not all(checks.values()):
            raise SystemExit("the new copy did not pass its test: " + ", ".join(k for k, ok in checks.items() if not ok))
        (conf / "MODEL").write_text(tries[-1]["model"] + "\n", encoding="utf-8")
        if answer["tokens"] > COPY_WARN_TOKENS:
            summary["warning"] = f"the copy holds {answer['tokens']} tokens; a job may not fit beside it"
        summary["status"] = "ok"
    except SystemExit as exc:
        summary["error"] = str(exc)
    except Exception as exc:
        summary["error"] = f"{type(exc).__name__}: {str(exc)[:300]}"
    if summary["status"] != "ok" and summary.get("session"):                  # the copy in use before comes back
        sid = summary["session"]
        if kept is not None:
            (folder / f"{sid}.jsonl").unlink(missing_ok=True)
            shutil.move(str(kept), folder / f"{old_sid}.jsonl")
            summary["restored"] = True
        elif not old_sid:
            (folder / f"{sid}.jsonl").unlink(missing_ok=True)
        if old_sid:
            (conf / "BASE_SESSION").write_text(old_sid + "\n", encoding="utf-8")
        else:
            (conf / "BASE_SESSION").unlink(missing_ok=True)
    summary["minutes"] = round((time.time() - started) / 60, 1)
    (out / "SUMMARY.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    return summary


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("stage", choices=["script", "copy", "chapter", "film", "tags", "saancha", "khel"])
    parser.add_argument("--from-run", default="")
    parser.add_argument("--chapter-map", default="")
    parser.add_argument("--videos", default="")
    parser.add_argument("--course", default="")
    parser.add_argument("--language", default="Hinglish")
    parser.add_argument("--max-rounds", default="")           # the writer weighs the checks itself; kept for the job form
    parser.add_argument("--fresh", action="store_true")      # a new session from the skill alone, not the taught chat
    parser.add_argument("--url", default="")                 # stage copy: the locked copy of the taught chat
    parser.add_argument("--sha256", default="")
    parser.add_argument("--tokens", default="0")
    parser.add_argument("--slim", action="store_true")       # stage copy: a slim copy beside the copy in use, for a test
    parser.add_argument("--memory", default="whole", choices=list(MEMORIES))   # stage script: whole, or the slim copy
    parser.add_argument("--verdict", default="")              # stage script: Navin's verdict on one heading of from_run
    parser.add_argument("--verdicts", default="")             # stage script: his verdicts on several headings (JSON, S-12)
    parser.add_argument("--fixes", default="")                # stage script: an independent science check's findings (JSON)
    parser.add_argument("--lean", action="store_true")        # stage script with --fresh: the few-turns way (20 December 2026)
    parser.add_argument("--layout", default="file", choices=list(LAYOUTS))   # stage script: the material per heading
    parser.add_argument("--keep", default="")                 # stage chapter: the headings Navin chose, never rewritten
    parser.add_argument("--keep-from", default="")            # stage chapter: the run that holds them, when from_run does not
    parser.add_argument("--per-window", type=int, default=PER_WINDOW)
    parser.add_argument("--resume-from", default="")         # stage film: a failed film run, its finished steps kept
    parser.add_argument("--brain", default="claude", choices=["claude", "codex"])   # stage film: who plans and directs
    parser.add_argument("--redo", default="")                # stage film with resume_from: finished steps done again
    parser.add_argument("--mp4", action="store_true")         # stage film: also play and record the film as an MP4
    parser.add_argument("--tall", action="store_true")        # with --mp4: also the 9:16 page, recorded and measured
    parser.add_argument("--chhaya", default="")              # stage film: a stage tags run, the film made from its chhaya
    parser.add_argument("--form", default="")                # stage film with chhaya: "code", BIE's code writes the form
    parser.add_argument("--place-fresh", action="store_true")  # stage film: the place step in its own session (t1b)
    parser.add_argument("--no-review", action="store_true")  # stage film with form code: no review step (padav 5, kadam 3)
    parser.add_argument("--form-again", default="")          # stage film with resume_from: the passed film's shots formed again
    parser.add_argument("--writer-model", default="")        # stage tags: the writer's model (opus, sonnet, haiku)
    parser.add_argument("--effort", default="")              # stage tags: the writer's effort level
    parser.add_argument("--film-from", default="")           # stage khel: the heading's film run (its picture and maps)
    parser.add_argument("--out", required=True)
    args = parser.parse_args(argv)
    if args.stage == "copy":
        summary = install_slim(args) if args.slim else install_copy(args)
        print(json.dumps({k: summary.get(k) for k in ("status", "error", "minutes", "tokens", "checks")}, ensure_ascii=False))
        return 0 if summary["status"] == "ok" else 1
    if args.stage == "film":                     # tools/vm_claude_film.py (Navin, 2 December 2026, 22:47)
        import vm_claude_film
        summary = vm_claude_film.run_film(args)
        print(json.dumps({k: summary.get(k) for k in ("status", "error", "minutes", "problems")}, ensure_ascii=False))
        return 0 if summary["status"] in ("ok", "needs_fix") else 1
    if args.stage == "saancha":                  # tools/vm_claude_saancha.py (Raasta 2, 23 December 2026)
        import vm_claude_saancha
        summary = vm_claude_saancha.run_saancha(args)
        print(json.dumps({k: summary.get(k) for k in ("status", "error", "heading", "rounds", "mel", "minutes")}, ensure_ascii=False))
        return 0 if summary["status"] in ("ok", "needs_fix") else 1
    if args.stage == "tags":                     # tools/vm_claude_tags.py (Navin, 5 December 2026, 18:34)
        import vm_claude_tags
        summary = vm_claude_tags.run_tags(args)
        print(json.dumps({k: summary.get(k) for k in ("status", "error", "minutes", "rounds")}, ensure_ascii=False))
        return 0 if summary["status"] in ("ok", "needs_fix") else 1
    if args.stage == "khel":                     # tools/vm_claude_khel.py (part 6, step 5; Navin's security yes, 13 December 2026, on a card)
        import vm_claude_khel
        summary = vm_claude_khel.run_khel(args)
        print(json.dumps({k: summary.get(k) for k in ("status", "error", "minutes", "check")}, ensure_ascii=False))
        return 0 if summary["status"] in ("ok", "needs_fix") else 1
    if args.stage == "chapter":
        summary = chapter(args)
        print(json.dumps({k: summary.get(k) for k in ("status", "error", "minutes", "rewritten", "resume_at_utc")},
                         ensure_ascii=False))
        return 0 if summary["status"] in ("ok", "needs_fix", "paused") else 1
    summary = script(args)
    print(json.dumps({k: summary.get(k) for k in ("status", "error", "minutes", "rewritten")}, ensure_ascii=False))
    return 0 if summary["status"] in ("ok", "needs_fix") else 1


if __name__ == "__main__":
    import istemal                       # what this job ran, for BIE's istemal register (Navin, 21 December 2026)
    raise SystemExit(istemal.traced(main))
