"""BIE job runner for Navin's private Codex machine (Task 044, deployment/codex-vm/).

The machine is signed in to Codex with Navin's ChatGPT Pro plan and holds the checker's Gemini keys. It
never runs this public repository's GitHub Actions (OpenAI: ChatGPT sign-in only on trusted private
machines, never for public repositories). Work reaches it as job files instead:

  python tools/codex_vm.py poll     run every queued job once (a systemd timer calls this every 2 minutes)
  python tools/codex_vm.py status   sign-in state, plan usage and the last jobs (for Navin and Claude)

A job is ``jobs/<id>.json`` on the ``codex-jobs`` branch (written by Claude through GitHub, later by the
one-button app). The runner checks every field against a fixed list, runs ``tools/run_brain.py`` from
``main`` without a shell (sections ``image`` and ``look``: ``tools/vm_image.py``, pictures through the plan, and
``tools/vm_look.py``, the LOOK-01 look check; Task 046; ``voice``: ``tools/vm_voice.py speak``, the clone voice on the CPU,
audio kept on the machine), publishes the run folder to ``blindtest-results`` (``runs/vm-<id>-<section>/``)
and writes ``jobs/<id>.result.json`` next to the job. Keys never leave the machine: run_brain redacts them
and the auth file stays in CODEX_HOME. Only people with write access to the repository can add a job. A job that
ends a call ``paused`` (a chapter job between headings, ``tools/vm_claude.py chapter``) gets no result yet: the runner
notes its ``resume_at`` in ``BIE_HOME/paused/<id>``, publishes the run folder and ``progress/<id>.json``, and runs it
again once that time has come; the other jobs run in between.

Environment (systemd sets it from /etc/bie/bie.env): BIE_HOME (default /var/lib/bie), BIE_REPO_URL (git
remote, default the repository over SSH with the deploy key), BIE_GIT_SSH (ssh command with the key),
CODEX_HOME, AICREDITS_GEMINI_API_KEY, GEMINI_API_KEY (Navin's free Google AI Studio key, added 25 October 2026;
sample content only, never student data), optional BIE_CODEX_MODEL. With both Gemini keys set the direct Google
key wins unless a job's ``routes`` says ``google=aicredits``; a job for the free key carries
``"routes": "google=direct", "models": "google=gemini-3.8-flash"`` (the free tier does not serve gemini-4-argon
or gemini-3.1-pro).
"""
from __future__ import annotations

import argparse
import fcntl
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
JOB_SCHEMA = "bie.vm-job/1"
JOBS_BRANCH = "codex-jobs"
RESULTS_BRANCH = "blindtest-results"
SECTIONS = ("understand", "lesson", "director", "notes", "game", "visual", "canvas", "chain", "image", "look", "coder",
            "showplan", "notespages", "gamelevels",   # Phase 1 part C (agreement of 3 November 2026)
            "studio",  # the film-first course studio (Navin, 18 November 2026): tools/vm_studio.py, stage "questions" first
            "voice",   # P1-D: the clone voice on the CPU (tools/vm_voice.py speak); audio stays on the machine
            "bank",    # the data bank's private copy (Navin, 17 December 2026): tools/data_bank.py private, index only
            "backup")  # its encrypted, versioned backups (Navin, 17 December 2026): tools/bank_backup.py
# "coder" (Task 046 Part D2 addendum, Navin 2 November 2026): BIE's coder draws an SVG for each need no source had
# (run_brain --section coder --from-run <canvas run> --library <shared library>), through the plan like the canvas section.
# Task 046 one-shot test (Navin, 26 October 2026): "image" makes pictures with Codex's built-in image_gen tool through the
# ChatGPT plan (tools/vm_image.py, prompts written by BIE, at most 4 images) and returns the image files; "look" runs the
# LOOK-01 look check with the free Google reviewer (tools/vm_look.py). Both are fixed commands, like run_brain.
# a studio film's picture look: studio_film.CUTAWAY_STYLES, or "mixed" (Navin's hybrid of 22 November 2026: close-ups of
# machinery as structures with a controlled sheen, whole structures matte in controlled light)
LOOKS = ("glossy", "mixed", "matte", "structure", "close_up", "overview", "asli", "asli_mixed")
TOOL_SECTIONS = ("image", "look", "voice", "bank", "backup")
# "bank" (Navin, 17 December 2026, his approved scope: "Index only. Existing VM. Restricted access. No original media
# migration. No credentials or secrets. No unnecessary privilege expansion. No additional paid resources."): the data
# bank's index built on this machine from one pinned commit of the runs branch, read through GitHub's public endpoints
# with no key, written owner-only to BIE_HOME/data_bank; the job carries only its commit, the run folder only numbers,
# and the command runs with an environment that holds no key.
BANK_FIELDS = {"job", "id", "section", "commit", "note"}
# "backup" (Navin, 17 December 2026: a separate private GitHub repository for encrypted data bank backups, "approved for
# the current encrypted index and manifest backup only"; the write credential out of reach of BIE's other jobs; the
# master key never on this machine): the vault belongs to its own user "bievault" (deployment/codex-vm/bie-vault-setup,
# run once by Navin), and this runner may only ask it, through one sudo rule, to back up the bank (handed over on stdin)
# or to verify every known version. No setup, key or address ever comes in a job.
BACKUP_FIELDS = {"job", "id", "section", "action", "note"}
BACKUP_ACTIONS = ("backup", "verify")
VAULT = ["sudo", "-n", "-u", "bievault", "/usr/local/sbin/bie-vault"]
STUDIO_STAGES = ("questions", "naksha", "script", "films", "games", "book", "pyq", "dub", "copy",  # dub: autodub (Navin, 21 November 2026)
                 "chapter",    # the chapter's headings one after another by the taught chat (Navin, 28 November 2026)
                 "free",       # Codex ka khula namuna: no BIE film rules, only the script and Navin's goal (1 December 2026)
                 "scenes",     # the scene planner: each line's screen and way of showing (Navin, 1 December 2026)
                 "film",       # one heading's film by the Claude maker, built by BIE (Navin, 2 December 2026, 22:47)
                 "student",    # the AI student: reads only a script run's script, answers the book's questions (padav 2a)
                 "reviewer",   # the blind second reviewer of a script run, heading by heading (design v2, padav 2a)
                 "tags",       # the writer tags a heading's lines with the sawaal-suchi (design v2, padav 2; 5 December 2026)
                 "saancha",    # the writer writes a heading's shared model from the book; code checks it (24 December 2026)
                 "khel",       # a heading's revision game by the Claude maker, built by BIE (part 6, step 5; 12 December 2026)
                 "tasveer")    # the games of a tags run that need a picture of their own: Codex draws and points, BIE's eyes and code do the
                               # rest (29 December 2026; tools/vm_khel_tasveer.py)
# naksha: the chapter's teaching plan in two shapes from Section 1's chapter map (Navin, 21 November 2026)
# "voice" (P1-D, Navin 5 November 2026): Chatterbox Multilingual speaks a video's narration sentences on this machine's
# CPU (Rs 0) with its built-in voice or Navin's clip (/etc/bie/voice, "sirf VM par private"); the audio stays in
# BIE_HOME/private/voice/<job id>/ and only numbers (seconds, characters, durations.json) are published.
REFERENCES = ("default", "navin")
# level: Navin's answer when BIE's level check stops a reading run ("stopped: level"): the run teaches at this profile
# and trusts it (run_brain --level <id> --trust-level). Only the ids of bie/brain/rulebook/level_profiles.json, and only
# for the sections run_brain reads a book in (Navin, 24 December 2026, on a card: Physics Chapter 2 at "Class 11, NEET/JEE",
# and his security yes "Haan, 'level' khaana jodo"; the book read as school because physics words are short).
LEVELS = tuple(sorted(json.loads((ROOT / "bie" / "brain" / "rulebook" / "level_profiles.json").read_text(encoding="utf-8"))["profiles"]))
LEVEL_SECTIONS = ("understand", "lesson", "director", "notes", "game", "visual", "chain")
# stage tags may name the writer's model and effort (Navin, 6 December 2026, 01:33: "sasti jaanch kar lete hai tg2 ko
# halke model par dobara chala kar"): a Claude Code alias and an effort level, nothing else
WRITER_MODELS = ("opus", "sonnet", "haiku")
EFFORTS = ("low", "medium", "high", "xhigh", "max")
FRESH_ENV = "BIE_VM_FRESH"         # set on the one re-run of a poll after the checkout moved to a newer main
MAKERS = ("codex", "google", "openai", "claude")
# "claude" (Navin, 26 November 2026: "tumhe hi script writing ke kaam mein baitha deta hun vm ke raaste se"): the chapter
# script written by Claude Code on this machine with Navin's Claude plan and the bie-script-writer skill
# (tools/vm_claude.py); only for studio script so far
CLAUDE_STAGES = ("script", "copy", "chapter",   # copy: a newer locked copy of the taught chat (Navin, 27 November 2026)
                 "film",    # film: a heading's film planned and directed by Claude, built by BIE, pictures by Codex
                            # (Navin, 2 December 2026, 22:47: "yess for the claude film step"; tools/vm_claude_film.py)
                 "tags",    # tags: every line of one heading tagged with the sawaal-suchi; no command, BIE checks
                            # (Navin, 5 December 2026, 18:34: "Shuru karo"; tools/vm_claude_tags.py)
                 "saancha", # saancha: a heading's process as one checked model, from the book; no command, the same limits as
                            # tags (Raasta 2, Navin, 23 December 2026, 23:09; tools/vm_claude_saancha.py)
                 "khel")    # khel: a heading's game form and world plan by Claude, checked, built, voiced and played by
                            # BIE; one read-only command, tools/khel_check.py (Navin's security yes, 13 December 2026, on a card;
                            # tools/vm_claude_khel.py)
# film with maker codex (Navin, 3 December 2026: "claude vm ko aur chatgpt vm ko bhi apne saman barabar le aao"): the
# same film stage, Codex read-only as its brain, the skill in its message (tools/film_brain.py)
FILM_MAKERS = ("claude", "codex")
# chapter (Navin, 28 November 2026, "Option 1 chapter job ka code banaunga"): one call per heading; the job ends each call
# "paused" with resume_at and runs again when that time comes, so other jobs run between its headings (tools/vm_claude.py)
COPY_URL = "https://raw.githubusercontent.com/SEENAV01/Enterprise-bie/"
REVIEWERS = ("google", "openai", "codex")      # codex: the checker on the plan too (Navin, 27 October 2026)
URL = re.compile(r"^https://[A-Za-z0-9._~:/?#\[\]@!$&'()*+,;=%-]{1,400}$")
FIELDS = {
    "id": re.compile(r"^[a-z0-9][a-z0-9-]{2,60}$"),
    "pages": re.compile(r"^[0-9][0-9,\- ]{0,59}$"),
    "videos": re.compile(r"^[A-Za-z0-9_,-]{1,60}$"),
    "course": re.compile(r"^[^\n\r\x00]{1,400}$"),
    "models": re.compile(r"^[a-z]+=[A-Za-z0-9/._:-]+(,[a-z]+=[A-Za-z0-9/._:-]+)*$"),
    "routes": re.compile(r"^[a-z]+=[a-z]+(,[a-z]+=[a-z]+)*$"),
    "reviewer_model": re.compile(r"^[A-Za-z0-9/._:-]{1,80}$"),
    "language": re.compile(r"^[A-Za-z ]{2,30}$"),
    "stage": re.compile(r"^[a-z]{3,20}$"),
    "keep": re.compile(r"^[A-Za-z0-9_,-]{1,200}$"),
    "commit": re.compile(r"^[0-9a-f]{40}$"),
}
DEFAULTS = {"maker": "codex", "reviewer": "google", "max_inr": 300, "workers": 2, "max_rounds": 3}
RUN_TIMEOUT = 8 * 3600


class JobError(ValueError):
    pass


def validate(job: dict) -> dict:
    """The job with defaults, or JobError naming the first bad field. Unknown fields are refused."""
    if not isinstance(job, dict) or job.get("job") != JOB_SCHEMA:
        raise JobError(f"job: must be a {JOB_SCHEMA} object")
    allowed = {"job", "id", "section", "source", "chapter_map", "from_run", "resume_from", "library", "pages", "videos", "course",
               "maker", "reviewer", "reviewer_model", "models", "routes", "max_inr", "workers", "max_rounds", "language",
               "with_visual", "with_canvas", "with_show", "render", "fake", "note", "prompts", "request", "max_images", "stage",
               "pyqs", "reference", "max_lines", "look", "fresh", "lean", "url", "sha256", "tokens", "verdict", "verdicts", "fixes", "keep",
               "keep_from",
               "per_window", "plan", "voice_from", "review", "film_from", "redo", "mp4", "tall", "writer_model", "effort",
               "chhaya",
               "form", "form_again", "commit", "action", "layout", "slim", "memory", "place_fresh", "level"}
    unknown = sorted(set(job) - allowed)
    if unknown:
        raise JobError("unknown fields: " + ", ".join(unknown))
    out = dict(DEFAULTS, **job)
    if out.get("section") not in SECTIONS:
        raise JobError("section: one of " + ", ".join(SECTIONS))
    if out["section"] == "bank" and (set(job) - BANK_FIELDS or not FIELDS["commit"].match(str(out.get("commit") or ""))):
        raise JobError("bank: only id, commit (the runs branch's full commit id) and a note")
    if out.get("commit") and out["section"] != "bank":
        raise JobError("commit: only for bank")
    if out["section"] == "backup":
        if set(job) - BACKUP_FIELDS or out.get("action") not in BACKUP_ACTIONS:
            raise JobError("backup: only id, action (backup or verify) and a note")
    elif out.get("action"):
        raise JobError("action: only for backup")
    if "level" in out and (out["level"] not in LEVELS or out["section"] not in LEVEL_SECTIONS):
        raise JobError("level: one of " + ", ".join(LEVELS) + ", only for " + ", ".join(LEVEL_SECTIONS))
    if out.get("look") and out["look"] not in LOOKS:      # how a studio film's pictures are drawn (Navin, 24 November 2026)
        raise JobError("look: one of " + ", ".join(LOOKS))
    if out["maker"] not in MAKERS or out["reviewer"] not in REVIEWERS:
        raise JobError("maker or reviewer: not allowed")
    for name in ("source", "chapter_map", "from_run", "resume_from", "library", "prompts", "request", "pyqs", "keep_from", "plan",
                 "voice_from", "film_from", "chhaya"):
        if out.get(name) and not URL.match(str(out[name])):
            raise JobError(f"{name}: an https URL")
    if out.get("film_from") and not (out["section"] == "studio" and out.get("stage") in ("book", "khel")
                                     and re.fullmatch(r"[A-Za-z0-9_-]{1,40}", str(out.get("videos") or ""))):
        raise JobError("film_from: only for studio book or khel, with one heading in videos (the film's own heading)")
    # khel: one heading's game (its sub-headings with it) by the Claude maker, played on the picture of its film run
    if out["section"] == "studio" and out.get("stage") == "khel" and (
            out["maker"] != "claude" or not out.get("from_run") or not out.get("film_from")
            or not re.fullmatch(r"h[0-9]+(-[0-9]+){0,3}", str(out.get("videos") or ""))):
        raise JobError("studio khel: maker claude, from_run (the script run), film_from (the heading's film run) and one "
                       "heading in videos as a film id (for example h11-6: heading 11.6 and its sub-headings)")
    if out["section"] == "image" and not out.get("prompts"):
        raise JobError("prompts: needed for image")
    if out["section"] == "look" and not out.get("request"):
        raise JobError("request: needed for look")
    if (out.get("prompts") or "max_images" in out) and out["section"] != "image" or out.get("request") and out["section"] != "look":
        raise JobError("prompts, request and max_images: only for image and look")
    if out["section"] == "voice":
        if not out.get("from_run") or not re.fullmatch(r"[A-Za-z0-9_-]{1,40}", str(out.get("videos") or "")):
            raise JobError("voice: from_run (a lesson run) and one video id in videos")
        out.setdefault("reference", "default")
        out.setdefault("max_lines", 8)
        if out["reference"] not in REFERENCES:
            raise JobError("reference: default or navin")
        if isinstance(out["max_lines"], bool) or not isinstance(out["max_lines"], int) or not 1 <= out["max_lines"] <= 400:
            raise JobError("max_lines: between 1 and 400")
    elif "reference" in out or "max_lines" in out:
        raise JobError("reference and max_lines: only for voice")
    if "max_images" in out and (isinstance(out["max_images"], bool) or out["max_images"] not in (1, 2, 3, 4)):
        raise JobError("max_images: between 1 and 4")
    for name, pattern in FIELDS.items():
        if out.get(name) not in (None, "") and not pattern.match(str(out[name])):
            raise JobError(f"{name}: not allowed")
    if out["section"] in ("understand", "chain") and not out.get("source"):
        raise JobError("source: needed for understand and chain")
    if out["section"] == "studio" and out.get("stage", "questions") == "questions" and not out.get("source"):
        raise JobError("source: needed for studio questions")
    if out["section"] == "studio" and out.get("stage") in ("naksha", "script", "films", "games", "book", "dub", "student",
                                                            "reviewer", "tags", "saancha", "tasveer") and not out.get("from_run"):
        raise JobError(f"from_run: needed for studio {out.get('stage')} (the earlier run: questions Navin said yes to, or films)")
    if out["section"] == "studio" and out.get("stage") == "dub" and not out.get("language"):
        raise JobError("language: needed for studio dub (the target codes, for example 'ta te ml mr en')")
    if out["section"] == "studio" and out.get("stage") == "pyq" and not (out.get("source") and out.get("pyqs")):
        raise JobError("source and pyqs: needed for studio pyq (the chapter PDF and the questions JSON)")
    if out.get("pyqs") and not (out["section"] == "studio" and out.get("stage") == "pyq"):
        raise JobError("pyqs: only for studio pyq")
    if out["section"] == "studio" and out.get("stage", "questions") not in STUDIO_STAGES:
        raise JobError("stage: one of " + ", ".join(STUDIO_STAGES))
    if out["section"] != "studio" and out.get("stage"):
        raise JobError("stage: only for studio")
    if out["maker"] == "claude" and not (out["section"] == "studio" and out.get("stage") in CLAUDE_STAGES):
        raise JobError("maker claude: only for studio " + ", ".join(CLAUDE_STAGES))
    if "fresh" in out and (out["maker"] != "claude" or not isinstance(out["fresh"], bool)):
        raise JobError("fresh: true or false, only with maker claude (a new session instead of the taught chat)")
    # slim: a slim copy of the taught chat beside the copy in use, for a blind test only (Navin, 19 December 2026, his
    # security yes "Haan, karo"); memory: which copy a script job forks ("whole", the copy in use, or "slim")
    if "slim" in out and (out.get("slim") is not True or out.get("stage") != "copy" or out["section"] != "studio"
                          or any(name in out for name in ("url", "sha256", "tokens"))):
        raise JobError("slim: true, only for studio copy, without url, sha256 and tokens")
    if "memory" in out and (out["maker"] != "claude" or out.get("stage") != "script" or out["memory"] not in ("whole", "slim")
                            or out.get("fresh")):
        raise JobError("memory: whole or slim, only for studio script with maker claude, not with fresh")
    if out["section"] == "studio" and out.get("stage") == "copy" and out.get("slim") is True:
        if out["maker"] != "claude":
            raise JobError("studio copy: only with maker claude")
    elif out["section"] == "studio" and out.get("stage") == "copy":
        if out["maker"] != "claude":
            raise JobError("studio copy: only with maker claude")
        if not str(out.get("url") or "").startswith(COPY_URL) or not re.fullmatch(r"[0-9a-f]{64}", str(out.get("sha256") or "")):
            raise JobError("studio copy: url (a file of this repository on GitHub) and sha256 (64 hex)")
        if not isinstance(out.get("tokens", 0), int) or out.get("tokens", 0) < 0:
            raise JobError("tokens: the copy's size in tokens, a whole number")
    elif any(name in out for name in ("url", "sha256", "tokens")):
        raise JobError("url, sha256 and tokens: only for studio copy")
    # verdict: Navin's verdict on one heading as BIE's writer wrote it in an earlier run, applied by the writer itself
    # (Navin, 27 November 2026: c3 is the golden benchmark once its start and end follow rule B3)
    if "verdict" in out:
        if out["maker"] != "claude" or out.get("stage") != "script":
            raise JobError("verdict: only for studio script with maker claude")
        if not isinstance(out["verdict"], str) or not 20 <= len(out["verdict"].strip()) <= 3000:
            raise JobError("verdict: Navin's words and what they ask, 20 to 3000 characters")
        if not out.get("from_run") or "," in str(out.get("videos") or "") or not out.get("videos"):
            raise JobError("verdict: from_run (the run he judged) and one heading in videos")
    # layout: how a script job lays out the writer's material ("file" as before; "per_heading": the chapter and the script
    # so far one heading per file, the heading written into a file of its own; the writer's cost experiment of 18 December
    # 2026, NIYAM S-18)
    if "layout" in out:
        if (out["maker"] != "claude" or out.get("stage") != "script" or "verdict" in out or "verdicts" in out
                or "fixes" in out):
            raise JobError("layout: only for studio script with maker claude, not with verdict, verdicts or fixes")
        if out["layout"] not in ("file", "per_heading"):
            raise JobError("layout: file or per_heading")
    # verdicts: Navin's verdicts on several headings after a review of the whole chapter (4 December 2026), each with the
    # exact lines it is about; BIE's line guard keeps every other line (rule S-12)
    if "verdicts" in out:
        if out["maker"] != "claude" or out.get("stage") != "script" or "verdict" in out:
            raise JobError("verdicts: only for studio script with maker claude, not with verdict")
        items = out["verdicts"]
        if not isinstance(items, dict) or not 1 <= len(items) <= 40 or not out.get("from_run"):
            raise JobError("verdicts: 1 to 40 headings of from_run (the run he judged)")
        for key, item in items.items():
            lines = item.get("lines") if isinstance(item, dict) else None
            if (not isinstance(item, dict) or not isinstance(item.get("verdict"), str)
                    or not 20 <= len(item["verdict"].strip()) <= 3000 or not isinstance(lines, list)
                    or not 1 <= len(lines) <= 120 or not all(isinstance(x, str) and 0 < len(x.strip()) <= 600 for x in lines)):
                raise JobError(f"verdicts: {key}: his words (20 to 3000 characters) and 1 to 120 exact lines")
    # fixes: an independent science check's findings on headings of from_run, each with the exact lines it is about, fixed
    # by the writer under the same line guard as his verdicts (Navin, 20 December 2026: "Independent science verification
    # for every heading"); the writer is told they are a checker's findings, not his words
    if "fixes" in out:
        if out["maker"] != "claude" or out.get("stage") != "script" or "verdict" in out or "verdicts" in out:
            raise JobError("fixes: only for studio script with maker claude, not with verdict or verdicts")
        items = out["fixes"]
        if not isinstance(items, dict) or not 1 <= len(items) <= 40 or not out.get("from_run"):
            raise JobError("fixes: 1 to 40 headings of from_run (the run that was checked)")
        for key, item in items.items():
            lines = item.get("lines") if isinstance(item, dict) else None
            if (not isinstance(item, dict) or not isinstance(item.get("finding"), str)
                    or not 20 <= len(item["finding"].strip()) <= 6000 or not isinstance(lines, list)
                    or not 1 <= len(lines) <= 120 or not all(isinstance(x, str) and 0 < len(x.strip()) <= 600 for x in lines)):
                raise JobError(f"fixes: {key}: the finding (20 to 6000 characters) and 1 to 120 exact lines")
    # lean: the new-session writer's few-turns way (Navin, 20 December 2026: "innovation laao aur kharcha aur bhi kam karo"),
    # tried beside the plain new-session writer and judged blind; the material and the skill are the same
    if "lean" in out and (out["lean"] is not True or out["maker"] != "claude" or out.get("stage") != "script"
                          or out.get("fresh") is not True or any(k in out for k in ("verdict", "verdicts", "fixes", "layout"))):
        raise JobError("lean: true, only for a studio script job with maker claude and fresh true, writing headings")
    # chapter: the chapter's headings by the taught chat; keep: the headings Navin chose (from keep_from where that run
    # holds them), never rewritten; per_window: headings in one of the plan's five-hour windows
    if out["section"] == "studio" and out.get("stage") == "chapter":
        if out["maker"] != "claude":
            raise JobError("studio chapter: only with maker claude")
        if not (out.get("chapter_map") or out.get("from_run")):
            raise JobError("studio chapter: chapter_map (the naksha run) or from_run (the script so far)")
        if "per_window" in out and (isinstance(out["per_window"], bool) or not isinstance(out["per_window"], int)
                                    or not 1 <= out["per_window"] <= 12):
            raise JobError("per_window: between 1 and 12")
        if out.get("keep_from") and not out.get("keep"):
            raise JobError("keep_from: with keep (the headings to take from it)")
    elif any(name in out for name in ("keep", "keep_from", "per_window")):
        raise JobError("keep, keep_from and per_window: only for studio chapter")
    # film: one heading's film planned and directed by Claude with the bie-scene-planner skill, built by BIE, its
    # pictures drawn by Codex (Navin, 2 December 2026, 22:47: "yess for the claude film step")
    if out["section"] == "studio" and out.get("stage") == "tags" and (out["maker"] != "claude" or not out.get("videos")):
        raise JobError("studio tags: maker claude and one heading in videos (for example h11-6-3a)")
    if out["section"] == "studio" and out.get("stage") == "saancha" and (
            out["maker"] != "claude" or not re.fullmatch(r"h\d{1,2}(-\d{1,2}){1,3}", str(out.get("videos") or ""))):
        raise JobError("studio saancha: maker claude and one heading in videos (for example h12-4-2)")
    if ("writer_model" in out or "effort" in out) and not (out["section"] == "studio" and out.get("stage") in ("tags", "saancha")):
        raise JobError("writer_model and effort: only for studio tags and saancha")
    if "writer_model" in out and out["writer_model"] not in WRITER_MODELS:
        raise JobError("writer_model: one of " + ", ".join(WRITER_MODELS))
    if "effort" in out and out["effort"] not in EFFORTS:
        raise JobError("effort: one of " + ", ".join(EFFORTS))
    if out["section"] == "studio" and out.get("stage") == "film":
        if out["maker"] not in FILM_MAKERS:
            raise JobError("studio film: maker claude or codex (the same stage, skill and checks; Navin, 3 December 2026)")
        if not out.get("from_run") or not out.get("videos") or "," in str(out.get("videos")):
            raise JobError("studio film: from_run (the script run) and one film in videos")
    elif out["section"] == "studio" and out.get("resume_from"):
        raise JobError("resume_from: in the studio only for stage film (a failed film run, its finished steps kept)")
    if out.get("chhaya") and not (out["section"] == "studio" and out.get("stage") in ("film", "tags")):
        raise JobError("chhaya: only for studio film (a stage tags run whose chhaya the film is made from) or tags (an earlier "
                       "filling, mended where today's checks find a fault)")
    if out.get("form") and not (out.get("form") == "code" and out.get("chhaya") and out.get("maker", "claude") == "claude"):
        raise JobError("form: \"code\", only with chhaya and maker claude (BIE's code writes the film form from it)")
    if out.get("review") is False and out["section"] == "studio" and out.get("stage") == "film" and out.get("form") != "code":
        raise JobError("review false: only for a studio film with form code (the film built from code's own form)")
    if "mp4" in out and (not isinstance(out["mp4"], bool) or not (out["section"] == "studio" and out.get("stage") == "film")):
        raise JobError("mp4: true or false, only for studio film (the film is its HTML page; an MP4 only when asked)")
    if "place_fresh" in out and (not isinstance(out["place_fresh"], bool) or not (
            out["section"] == "studio" and out.get("stage") == "film" and (out.get("maker") or "claude") == "claude")):
        raise JobError("place_fresh: true or false, only for a studio film made by Claude (the place step in its own session)")
    if "tall" in out and (not isinstance(out["tall"], bool) or out.get("mp4") is not True):
        raise JobError("tall: true or false, only with mp4 true (the 9:16 MP4 and its look only when asked)")
    if out.get("redo") and not (out["section"] == "studio" and out.get("stage") == "film" and out.get("resume_from")
                                and re.fullmatch(r"[a-z ,]{1,60}", str(out["redo"]))):
        raise JobError("redo: only for studio film with resume_from, the steps to do again (place, review ...)")
    if out.get("form_again") and not (out["section"] == "studio" and out.get("stage") == "film" and out.get("resume_from")
                                      and out.get("form") == "code"
                                      and re.fullmatch(r"S\d{1,3}(,S\d{1,3}){0,30}", str(out["form_again"]))):
        raise JobError("form_again: only for studio film with resume_from and form code, the shots to form again (S3,S9)")
    if out["section"] in ("lesson", "notes", "game", "notespages", "gamelevels") and not out.get("chapter_map"):
        raise JobError("chapter_map: needed for lesson, notes and game")
    if out["section"] in ("director", "visual", "canvas", "coder", "showplan") and not out.get("from_run"):
        raise JobError("from_run: needed for director, visual, canvas and coder")
    # max_rounds up to 6 since the Money lesson resume -e (29 October 2026): the checker named new findings each round, and a
    # Codex round costs plan time, not rupees (the rupee cap is max_inr); the default stays 3.
    for name, low, high in (("max_inr", 1, 1000), ("workers", 1, 4), ("max_rounds", 1, 6)):
        value = out[name]
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not low <= value <= high:
            raise JobError(f"{name}: between {low} and {high}")
    for name in ("with_visual", "with_canvas", "with_show", "render", "fake", "review"):
        if name in out and not isinstance(out[name], bool):
            raise JobError(f"{name}: true or false")
    if out.get("fake") and os.environ.get("BIE_VM_ALLOW_FAKE") != "1":
        raise JobError("fake: only in tests")
    return out


def argv(job: dict, out: Path, python: str = sys.executable) -> list:
    """The command for a validated job (no shell, every value its own argument)."""
    if job["section"] == "image":
        return [python, "-B", str(ROOT / "tools" / "vm_image.py"), "--prompts", str(job["prompts"]), "--out", str(out),
                "--max-images", str(job.get("max_images", 4))]
    if job["section"] == "look":
        cmd = [python, "-B", str(ROOT / "tools" / "vm_look.py"), "--request", str(job["request"]), "--out", str(out),
               "--max-inr", str(job["max_inr"])]
        for name in ("models", "routes"):
            if job.get(name):
                cmd += ["--" + name, str(job[name])]
        return cmd
    if job["section"] == "studio" and (job.get("maker") == "claude" or job.get("stage") == "film"):
        cmd = [python, "-B", str(ROOT / "tools" / "vm_claude.py"), job["stage"], "--out", str(out)]
        if job.get("stage") == "film":       # the film stage's brain: Claude Code, or Codex read-only
            cmd += ["--brain", job.get("maker") or "claude"]
        for name in ("chapter_map", "from_run", "course", "language", "videos", "resume_from", "redo", "chhaya", "form",
                     "form_again", "film_from"):
            if job.get(name):
                cmd += ["--" + name.replace("_", "-"), str(job[name])]
        if job.get("fresh"):
            cmd.append("--fresh")
        if job.get("lean") is True and job.get("stage") == "script":   # 20 December 2026: the few-turns way
            cmd.append("--lean")
        if job.get("slim") is True and job.get("stage") == "copy":          # a slim copy for a test (19 December 2026)
            cmd.append("--slim")
        if job.get("memory") in ("whole", "slim") and job.get("stage") == "script":
            cmd += ["--memory", job["memory"]]
        if job.get("mp4") is True and job.get("stage") == "film":    # the film recorded as an MP4 too (asked for)
            cmd.append("--mp4")
            if job.get("tall") is True:                              # and the 9:16 page recorded too (asked for)
                cmd.append("--tall")
        if job.get("review") is False and job.get("stage") == "film":   # padav 5, kadam 3: no review step
            cmd.append("--no-review")
        if job.get("place_fresh") is True and job.get("stage") == "film":   # 19 December 2026: place in its own session
            cmd.append("--place-fresh")
        if job.get("stage") in ("tags", "saancha"):       # the tag writer's model and effort, when the job names them
            for name in ("writer_model", "effort"):
                if job.get(name):
                    cmd += ["--" + name.replace("_", "-"), str(job[name])]
        for name in ("url", "sha256", "tokens", "verdict", "keep", "keep_from", "per_window", "layout"):
            if job.get(name):
                cmd += ["--" + name.replace("_", "-"), str(job[name])]
        if job.get("verdicts"):
            cmd += ["--verdicts", json.dumps(job["verdicts"], ensure_ascii=False)]
        if job.get("fixes"):
            cmd += ["--fixes", json.dumps(job["fixes"], ensure_ascii=False)]
        return cmd
    if job["section"] == "studio":
        cmd = [python, "-B", str(ROOT / "tools" / "vm_studio.py"), "--stage", job.get("stage") or "questions",
               "--out", str(out), "--max-rounds", str(job["max_rounds"])]
        for name in ("source", "chapter_map", "from_run", "library", "pages", "course", "language", "videos", "pyqs", "look",
                     "plan", "voice_from", "film_from"):
            if job.get(name):                       # chapter_map: films from a script run (the naksha run it was written from);
                                                    # library: a picture cupboard of its own (Navin, 24 November 2026);
                                                    # plan: Navin's golden screen plan for a film (1 December 2026)
                cmd += ["--" + name.replace("_", "-"), str(job[name])]
        if job.get("review"):                       # films: every line's frames on one page (review task A6)
            cmd += ["--review"]
        return cmd
    if job["section"] == "bank":
        return [python, "-B", str(ROOT / "tools" / "data_bank.py"), "private", "--commit", job["commit"],
                "--dest", str(home() / "data_bank"), "--out", str(out)]
    if job["section"] == "backup":                 # the vault user's two commands, nothing else
        return VAULT + [job["action"]]
    if job["section"] == "voice":
        return [python, "-B", str(ROOT / "tools" / "vm_voice.py"), "speak", "--from-run", str(job["from_run"]),
                "--video", str(job["videos"]), "--out", str(out), "--private", str(home() / "private" / "voice" / job["id"]),
                "--max-lines", str(job["max_lines"]), "--reference", str(job["reference"])]
    cmd = [python, "-B", str(ROOT / "tools" / "run_brain.py"), "--section", job["section"], "--out", str(out),
           "--maker", job["maker"], "--reviewer", job["reviewer"], "--max-inr", str(job["max_inr"]),
           "--workers", str(job["workers"]), "--max-rounds", str(job["max_rounds"])]
    flags = {"source": "--source", "chapter_map": "--chapter-map", "from_run": "--from-run", "resume_from": "--resume-from", "library": "--library",
             "pages": "--pages", "videos": "--videos", "course": "--course", "reviewer_model": "--reviewer-model",
             "models": "--models", "routes": "--routes", "language": "--language"}
    for name, flag in flags.items():
        if job.get(name):
            cmd += [flag, str(job[name])]
    for name in ("with_visual", "with_canvas", "with_show", "render", "fake"):
        if job.get(name):
            cmd.append("--" + name.replace("_", "-"))
    if job.get("level"):                            # Navin's answer to a level stop, trusted (24 December 2026)
        cmd += ["--level", str(job["level"]), "--trust-level"]
    return cmd


class Repo:
    """The machine's clone; pushes go through the deploy key (BIE_GIT_SSH)."""

    def __init__(self, url: str, folder: Path):
        self.url, self.folder = url, folder

    def git(self, *args, cwd=None, check=True):
        env = dict(os.environ)
        if os.environ.get("BIE_GIT_SSH"):
            env["GIT_SSH_COMMAND"] = os.environ["BIE_GIT_SSH"]
        return subprocess.run(["git", "-c", "user.name=BIE Codex VM", "-c", "user.email=bie-vm@users.noreply.github.com", *args],
                              cwd=cwd or self.folder, env=env, capture_output=True, text=True, check=check)

    def fetch(self, *branches):
        if not (self.folder / ".git").exists():
            self.folder.mkdir(parents=True, exist_ok=True)
            self.git("init", "-q")
            self.git("remote", "add", "origin", self.url)
        for branch in branches:
            self.git("fetch", "-q", "origin", f"+refs/heads/{branch}:refs/remotes/origin/{branch}", check=False)

    def files(self, branch: str, folder: str) -> list:
        done = self.git("ls-tree", "--name-only", f"origin/{branch}", folder + "/", check=False)
        return sorted(line for line in done.stdout.splitlines() if line)

    def show(self, branch: str, path: str) -> str:
        return self.git("show", f"origin/{branch}:{path}").stdout

    def commit_files(self, branch: str, files: dict, message: str, attempts: int = 4):
        """Add or replace files on a branch and push, retrying when someone else pushed first. Only the branch's list of
        files comes down, never the files: the results branch holds 6.2 GB of old runs, and fetching them all to add one
        folder took every job 10 to 14 minutes (measured 27 December 2026; the same commit is made in a second this way)."""
        for attempt in range(attempts):
            with tempfile.TemporaryDirectory(prefix="bie-push-") as work:
                work = Path(work)
                self.git("init", "-q", cwd=work)
                self.git("remote", "add", "origin", self.url, cwd=work)
                self.git("config", "remote.origin.promisor", "true", cwd=work)
                self.git("config", "remote.origin.partialclonefilter", "blob:none", cwd=work)
                exists = self.git("fetch", "-q", "--depth=1", "--filter=blob:none", "origin", branch, cwd=work, check=False).returncode == 0
                if exists:
                    self.git("read-tree", "FETCH_HEAD", cwd=work)
                for relative, source in files.items():
                    if isinstance(source, Path) and source.is_dir():        # a run's folder replaces the one before it
                        self.git("rm", "-r", "-q", "--cached", "--ignore-unmatch", "--", relative, cwd=work)
                        rows = [(f"{relative}/{f.relative_to(source).as_posix()}", f) for f in sorted(source.rglob("*")) if f.is_file()]
                    elif isinstance(source, Path):
                        rows = [(relative, source)]
                    else:
                        text = work / ".git" / "bie-text"
                        text.write_text(source, encoding="utf-8")
                        rows = [(relative, text)]
                    for name, path in rows:
                        blob = self.git("hash-object", "-w", "--no-filters", "--", str(path.resolve()), cwd=work).stdout.strip()
                        mode = "100755" if os.access(path, os.X_OK) else "100644"
                        self.git("update-index", "--add", "--cacheinfo", f"{mode},{blob},{name}", cwd=work)
                tree = self.git("write-tree", "--missing-ok", cwd=work).stdout.strip()
                parent = ["-p", "FETCH_HEAD"] if exists else []
                commit = self.git("commit-tree", tree, *parent, "-m", message, cwd=work).stdout.strip()
                if self.git("push", "-q", "origin", f"{commit}:refs/heads/{branch}", cwd=work, check=False).returncode == 0:
                    return
            time.sleep(2 ** attempt)
        raise RuntimeError(f"could not push to {branch}")


def home() -> Path:
    return Path(os.environ.get("BIE_HOME") or "/var/lib/bie")


def head() -> str:
    run = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True, text=True, check=False)
    return run.stdout.strip()


def repo() -> Repo:
    url = os.environ.get("BIE_REPO_URL") or "git@github.com:SEENAV01/Enterprise-bie.git"
    return Repo(url, home() / "state-repo")


def waiting(stem: str) -> bool:
    """A paused job (a chapter job between headings) whose time to go on has not come yet."""
    path = home() / "paused" / stem
    if not path.exists():
        return False
    try:
        return float(json.loads(path.read_text(encoding="utf-8")).get("resume_at") or 0) > time.time()
    except (ValueError, OSError):
        return False


def queued(rep: Repo) -> list:
    names = rep.files(JOBS_BRANCH, "jobs")
    finished = {n[:-len(".result.json")] for n in names if n.endswith(".result.json")}
    done_dir = home() / "done"
    local = {p.name for p in done_dir.iterdir()} if done_dir.exists() else set()
    ready = [n for n in names if n.endswith(".json") and not n.endswith(".result.json")
             and n[:-len(".json")] not in finished and Path(n).stem not in local and not waiting(Path(n).stem)]
    # a paused chapter job whose time has come goes after the jobs waiting for their first turn (29 November 2026: job
    # kk2's one picture waited behind k2's headings because "k2-..." sorts before "kk2-..."; k2 itself says "other jobs
    # on this machine go first")
    return sorted(ready, key=lambda n: (home() / "paused" / Path(n).stem).exists())


def ganit_files(env: dict, download: bool) -> dict:
    """The mathematics reader's files for the page reader (Navin, 15 December 2026, on a card: "Math reader banao"):
    fetched once into BIE_HOME/ganit from their fixed addresses and checked against their sha256 (bie.brain.ganit);
    the job's environment names the folder. A machine that cannot fetch them reads pages as before."""
    try:
        if str(ROOT) not in sys.path:
            sys.path.insert(0, str(ROOT))
        from bie.brain import ganit
        folder = ganit.fetch(home() / "ganit", download=download)
    except Exception as exc:
        return {"ready": False, "error": f"{type(exc).__name__}: {str(exc)[:200]}"}
    if folder is None:
        return {"ready": False}
    env["BIE_GANIT_MODELS"] = str(folder)
    return {"ready": True}


def run_one(rep: Repo, name: str, *, python: str = sys.executable) -> dict:
    started = time.time()
    result = {"job": Path(name).stem, "started_at": started}
    try:
        job = validate(json.loads(rep.show(JOBS_BRANCH, name)))
        if job["id"] != Path(name).stem:
            raise JobError("id: must match the file name")
    except (JobError, ValueError) as exc:
        result.update(status="refused", error=str(exc)[:300], finished_at=time.time())
        return result
    out = home() / "runs" / job["id"]
    shutil.rmtree(out, ignore_errors=True)
    out.mkdir(parents=True)
    env = dict(os.environ)
    if job["section"] == "bank":         # no key, no sign-in, no OCR or model files: only what the copy needs
        env = bank_env(os.environ)
        return run_bank(rep, job, out, env, result, started, python)
    if job["section"] == "backup":       # through the vault user only; this user never holds the vault's key
        return run_backup(rep, job, out, result, started, python)
    try:                                 # the page reader's OCR (Navin, 11 December 2026: "BIE khud laaye"), no root
        if str(Path(__file__).resolve().parent) not in sys.path:
            sys.path.insert(0, str(Path(__file__).resolve().parent))
        import vm_tesseract
        on_vm = home().resolve() == Path("/var/lib/bie") or os.environ.get("BIE_OCR_UNPACK") == "1"
        ocr = vm_tesseract.ensure(home(), unpack=on_vm)
    except Exception as exc:             # a machine without apt still runs its jobs, without OCR
        ocr = {"tesseract": "", "how": "failed", "error": f"{type(exc).__name__}: {str(exc)[:200]}"}
    if ocr.get("tesseract"):
        env["BIE_TESSERACT"] = ocr["tesseract"]
    result["ocr"] = {k: ocr[k] for k in ("how", "version", "error") if ocr.get(k)}
    result["ganit"] = ganit_files(env, home().resolve() == Path("/var/lib/bie") or os.environ.get("BIE_OCR_UNPACK") == "1")
    try:
        done = subprocess.run(argv(job, out, python), cwd=ROOT, capture_output=True, text=True, timeout=RUN_TIMEOUT,
                              env=env)
        result["exit_code"] = done.returncode
        (out / "RUN_LOG.txt").write_text(done.stdout[-200000:], encoding="utf-8")     # annotations only; keys redacted
    except subprocess.TimeoutExpired:
        result["exit_code"] = None
        result["error"] = f"the job did not finish within {RUN_TIMEOUT // 3600} hours"
    summary = json.loads((out / "SUMMARY.json").read_text(encoding="utf-8")) if (out / "SUMMARY.json").exists() else {}
    folder = f"runs/vm-{job['id']}-brain-{job['section']}"
    try:
        rep.commit_files(RESULTS_BRANCH, {folder: out}, f"VM job {job['id']} ({job['section']})")
        published = f"{RESULTS_BRANCH}:{folder}"
    except (RuntimeError, subprocess.CalledProcessError):
        published = f"not published; kept on the machine in {out}"
    result.update(status=summary.get("status", "failed"), results=published, finished_at=time.time(),
                  minutes=round((time.time() - started) / 60, 1),
                  cost_inr=(summary.get("cost") or {}).get("total_inr"),
                  plan_usage_after=summary.get("plan_usage_after"),
                  quality=summary.get("quality"), map_status=summary.get("map_status"),
                  failed_parts=summary.get("failed_parts"),
                  stop_reason=summary.get("stop_reason"), error=summary.get("error") or result.get("error"))
    if summary.get("stage") == "chapter":                  # how far the chapter is, and when it goes on
        result.update(progress=summary.get("progress"), resume_at=summary.get("resume_at"),
                      resume_at_utc=summary.get("resume_at_utc"), waiting_for=summary.get("waiting_for"))
    if job["section"] == "image":
        result.update(images_made=sum(1 for r in summary.get("images") or [] if r.get("status") == "made"),
                      plan_usage_before=summary.get("plan_usage_before"))
    if job["section"] == "look":
        result.update(look=summary.get("table"), reference=summary.get("reference"))
    if job["section"] == "voice":
        result.update(voice=summary.get("totals"), reference=summary.get("reference"))
    return result


BANK_ENV = ("PATH", "LANG", "LC_ALL", "HTTPS_PROXY", "https_proxy", "NO_PROXY", "no_proxy", "SSL_CERT_FILE")


def bank_env(environ) -> dict:
    """The bank's command sees no key: only the path, the language, a proxy if the machine has one, and BIE_HOME."""
    env = {k: environ[k] for k in BANK_ENV if environ.get(k)}
    env.update(BIE_HOME=str(home()), HOME=str(home()), PYTHONDONTWRITEBYTECODE="1")
    return env


def bank_tar(folder: Path) -> bytes:
    """The bank's index and manifest as a tar, the only thing handed to the vault user."""
    import io
    import tarfile
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w") as tar:
        for name in ("index.jsonl", "MANIFEST.json"):
            tar.add(str(folder / name), arcname=name, recursive=False)
    return buf.getvalue()


def run_backup(rep, job: dict, out: Path, result: dict, started: float, python: str) -> dict:
    summary = {"schema": "bie.vault-backup/1", "action": job["action"], "status": "failed", "cost": {"total_inr": 0.0}}
    try:
        stdin = bank_tar(home() / "data_bank") if job["action"] == "backup" else b""
        done = subprocess.run(argv(job, out, python), input=stdin, capture_output=True, timeout=3600,
                              env=bank_env(os.environ))
        result["exit_code"] = done.returncode
        try:
            summary = json.loads(done.stdout.decode("utf-8"))
        except ValueError:
            summary["error"] = ("the vault is not set up on this machine yet (sudo bie-vault-setup)"
                                if b"sudo" in done.stderr or b"password" in done.stderr else
                                (done.stderr.decode("utf-8", "replace")[-300:] or "no answer from the vault"))
    except (OSError, subprocess.TimeoutExpired) as exc:
        summary["error"] = f"{type(exc).__name__}: {str(exc)[:200]}"
    (out / "SUMMARY.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
    (out / "RUN_LOG.txt").write_text(json.dumps({k: summary.get(k) for k in ("action", "status", "version", "error")}),
                                     encoding="utf-8")
    folder = f"runs/vm-{job['id']}-brain-{job['section']}"
    try:
        rep.commit_files(RESULTS_BRANCH, {folder: out}, f"VM job {job['id']} ({job['section']})")
        published = f"{RESULTS_BRANCH}:{folder}"
    except (RuntimeError, subprocess.CalledProcessError):
        published = f"not published; kept on the machine in {out}"
    result.update(status=summary.get("status", "failed"), results=published, finished_at=time.time(),
                  minutes=round((time.time() - started) / 60, 1), cost_inr=0.0, error=summary.get("error"),
                  backup={k: summary.get(k) for k in ("action", "version", "places", "versions_known", "unchanged",
                                                      "verified", "verified_versions", "verification", "scope")})
    return result


def run_bank(rep, job: dict, out: Path, env: dict, result: dict, started: float, python: str) -> dict:
    try:
        done = subprocess.run(argv(job, out, python), cwd=ROOT, capture_output=True, text=True, timeout=3600, env=env)
        result["exit_code"] = done.returncode
        (out / "RUN_LOG.txt").write_text(done.stdout[-20000:] + done.stderr[-4000:], encoding="utf-8")
    except subprocess.TimeoutExpired:
        result.update(exit_code=None, error="the bank's copy did not finish within an hour")
    for path in out.iterdir():                     # the run folder is public: numbers only, never the index
        if path.name not in ("SUMMARY.json", "RUN_LOG.txt"):
            shutil.rmtree(path, ignore_errors=True) if path.is_dir() else path.unlink()
    summary = json.loads((out / "SUMMARY.json").read_text(encoding="utf-8")) if (out / "SUMMARY.json").exists() else {}
    folder = f"runs/vm-{job['id']}-brain-{job['section']}"
    try:
        rep.commit_files(RESULTS_BRANCH, {folder: out}, f"VM job {job['id']} ({job['section']})")
        published = f"{RESULTS_BRANCH}:{folder}"
    except (RuntimeError, subprocess.CalledProcessError):
        published = f"not published; kept on the machine in {out}"
    result.update(status=summary.get("status", "failed"), results=published, finished_at=time.time(),
                  minutes=round((time.time() - started) / 60, 1), cost_inr=0.0,
                  bank={k: summary.get(k) for k in ("records", "sha256", "bytes", "modes", "owner_only", "commit", "main")},
                  error=summary.get("error") or result.get("error"))
    return result


def poll(*, python: str = sys.executable, update_main: bool = True) -> list:
    lock_path = home() / "poll.lock"
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    with lock_path.open("w") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return []                                           # the previous poll is still running a job
        if update_main:
            before = head()
            subprocess.run(["git", "-C", str(ROOT), "fetch", "-q", "origin", "main"], check=False)
            subprocess.run(["git", "-C", str(ROOT), "checkout", "-q", "--detach", "origin/main"], check=False)
            if head() != before and os.environ.get(FRESH_ENV) != "1":
                # This process loaded the runner before the checkout moved, so it would check jobs with the old rules
                # (26 October 2026: the first image job after PR #77 was refused as "unknown fields"). Poll again,
                # once, with the code just checked out; the lock is released by closing it.
                lock.close()
                os.execve(python, [python, "-B", str(Path(__file__).resolve()), "poll"], dict(os.environ, **{FRESH_ENV: "1"}))
            installed = home() / "pyproject.sha256"
            current = hashlib.sha256((ROOT / "pyproject.toml").read_bytes()).hexdigest()
            if not installed.exists() or installed.read_text() != current:      # dependencies changed on main
                subprocess.run([python, "-m", "pip", "install", "-q", "-e",
                                f"{ROOT}[document-intelligence,document-intelligence-layout]"], check=True)
                # the studio's voice and pictures: a failed install must not stop the other jobs (films then say why)
                subprocess.run([python, "-m", "pip", "install", "-q", "-e", f"{ROOT}[studio]"], check=False)
                # OPSIN's jar for the chemical names (bie/brain/rasayan.py), checked by its sha256; Java comes with the
                # studio extra (jdk4py). Navin, 21 December 2026, 22:06: "lga do java". A failed fetch stops nothing:
                # the name check then says why it found nothing
                subprocess.run([python, "-B", "-m", "bie.brain.rasayan", "--fetch"], check=False, cwd=str(ROOT),
                               capture_output=True, timeout=300)
                installed.write_text(current)
        rep = repo()
        rep.fetch(JOBS_BRANCH)
        names = queued(rep)
        # An assembly line (Navin, 10 December 2026: "is film mein 38 minute lage ... yeh jyada hai"; b2 spent 23 of its
        # 38 minutes waiting on Claude and Codex while the machine's two cores sat idle): up to SLOTS jobs run at once.
        # The parts of a film job that work the machine itself (eyes, build, look, render) take the machine in turn
        # (``vm_claude_film.timed``), so one film renders while the next is planned and drawn. The checkout moved before
        # any job started and does not move until all of them are done; the queue is read once, as before.
        if len(names) <= 1 or SLOTS <= 1:
            return [finish(rep, name, run_one(rep, name, python=python)) for name in names]
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(max_workers=SLOTS) as pool:
            done_ = [pool.submit(lambda n: finish(rep, n, run_one(rep, n, python=python)), name) for name in names]
            results = [f.result() for f in done_]
        return results


SLOTS = 2          # jobs at once (the assembly line); the machine's own work still goes one at a time


def finish(rep, name: str, result: dict) -> dict:
    """A job's result recorded: a paused chapter job notes when it goes on, a finished job is marked done on the machine
    (never run twice, even if reporting fails) and its result is pushed next to the job."""
    stem = Path(name).stem
    if result["status"] == "paused":                # a chapter job between headings: it runs again at resume_at
        (home() / "paused").mkdir(parents=True, exist_ok=True)
        (home() / "paused" / stem).write_text(json.dumps({"resume_at": result.get("resume_at") or time.time()}),
                                              encoding="utf-8")
        try:
            rep.commit_files(JOBS_BRANCH, {f"progress/{stem}.json": json.dumps(result, indent=1, sort_keys=True)
                                           + "\n"}, f"VM job {stem}: paused")
        except (RuntimeError, subprocess.CalledProcessError):
            print(json.dumps({"job": result["job"], "warning": "progress not pushed"}), flush=True)
        print(json.dumps({k: result.get(k) for k in ("job", "status", "minutes", "resume_at_utc", "results")}),
              flush=True)
        return result
    (home() / "paused" / stem).unlink(missing_ok=True)
    (home() / "done").mkdir(parents=True, exist_ok=True)            # never run a job twice, even if reporting fails
    (home() / "done" / stem).write_text(result["status"], encoding="utf-8")
    try:
        rep.commit_files(JOBS_BRANCH, {f"jobs/{stem}.result.json": json.dumps(result, indent=1, sort_keys=True) + "\n"},
                         f"VM job {stem}: {result['status']}")
    except (RuntimeError, subprocess.CalledProcessError):
        print(json.dumps({"job": result["job"], "warning": "result not pushed"}), flush=True)
    print(json.dumps({k: result.get(k) for k in ("job", "status", "minutes", "cost_inr", "results")}), flush=True)
    return result


def status() -> dict:
    sys.path.insert(0, str(ROOT))
    from bie.model_gateway.live.codex_client import CodexExecClient
    client = CodexExecClient()
    from bie.model_gateway.live.config import RESELLER_PROVIDER_KEY_ENV, key_for, route_for
    keys = {"direct": bool(key_for("google")),
            "aicredits": bool((os.environ.get(RESELLER_PROVIDER_KEY_ENV["aicredits"]["google"]) or "").strip())}
    try:
        via = route_for("google")[0] or "none"
    except ValueError as exc:                            # a wrong BIE_GEMINI_VIA in bie.env
        via = "invalid: " + str(exc)[:80]
    # Presence only, never a key or a piece of one. The default route is what a job without "routes" gets.
    out = {"login": client.login_status(), "gemini_key_set": keys["direct"] or keys["aicredits"], "gemini_keys": keys,
           "gemini_default_route": via}
    out["plan_usage"] = client.plan_usage() if out["login"]["logged_in"] else {"unavailable": "not signed in"}
    try:                                                 # the script writer (maker claude), presence only
        sys.path.insert(0, str(ROOT / "tools"))
        import vm_claude
        out["claude"] = vm_claude.login_status()
    except Exception as exc:
        out["claude"] = {"unavailable": type(exc).__name__}
    done = home() / "done"
    out["last_jobs"] = {p.name: p.read_text() for p in sorted(done.iterdir())[-5:]} if done.exists() else {}
    return out


def main(argv_=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=("poll", "status"))
    parser.add_argument("--no-update", action="store_true", help="tests: do not move this checkout to origin/main")
    args = parser.parse_args(argv_)
    if args.command == "status":
        print(json.dumps(status(), indent=1))
        return 0
    poll(update_main=not args.no_update)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
