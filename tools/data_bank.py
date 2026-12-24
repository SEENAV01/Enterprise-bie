"""The data bank's index: every run BIE has made, one clean record each (books part 5; Task 353).

Navin, 15 December 2026 (ROADMAP, "The long road"): make many courses with the present system and keep a data bank of
every run (input, output, checks, verdict), so that the data is ready when BIE's own small models are trained; GPT-6.3
Astra's list of fields the same day (permitted source, model and software versions, Navin's feedback, rejected outputs,
each with its provenance and licence). 18:51: the repository stays public, so the bank lives on private storage and
never in the repository: this tool writes its index only outside the working tree.

What a record holds (schema ``bie.data-bank/2``), read from what each run already keeps (its ``SUMMARY.json`` and the
list of its files, on the branch the VM pushes runs to):
- what the run was (section, stage, the film or course), who made it (brain, model) and at what cost (₹, minutes);
- how it ended: its status and the number of problems its checks left;
- where it came from: the runs it was built on (a chhaya, a resumed run), so a chain can be followed back;
- every file by its content address (git blob id) and size, not its content: the bank points, the branch keeps;
- Navin's verdict where he gave one, from the passed outputs he locked (``tests/fixtures/passed_outputs``);
- its use: ``training`` is "no" for every run (actual training is a later decision of Navin's), and a run that keeps
  sound files is marked, since a voice may be his;
- its training eligibility (Navin, 17 December 2026: his lawyer's scope covers his own material, BIE's outputs, the
  AI-written parts and the NCERT book's parts): ``eligible`` says which of these the run holds and what still keeps it
  out (a voice not yet known to be a machine's, a fake provider, no clean check, material held back for the Unseen
  Chapter Challenge); eligible is not verified, and only verified material may go into a training set;
- its collection, exactly one of Navin's separate collections (source, knowledge, teaching, visual, scientific,
  correction, preference, research), and ``evaluation`` for what is held back; ``leaks`` finds any file shared between
  what may train and what evaluates, which must be none.

The private copy (Navin, 17 December 2026, approved scope: "Index only. Existing VM. Restricted access. No original
media migration. No credentials or secrets. No unnecessary privilege expansion. No additional paid resources. Verify
integrity, record count and access permissions."): the VM job section ``bank`` runs ``private``. It builds the same
index on the machine from one pinned commit of the runs branch, read through GitHub's public endpoints without any key
(one tree listing, then each run's SUMMARY.json), writes it with owner-only access (folder 0700, files 0600) into
``BIE_HOME/data_bank``, reads it back and checks it, and publishes only numbers (records, sha256, sizes, modes), never
the index itself.

Usage:
  python3 tools/data_bank.py index OUT.jsonl [--ref origin/blindtest-results | --commit SHA]
  python3 tools/data_bank.py summary OUT.jsonl
  python3 tools/data_bank.py private --commit SHA --dest DIR --out RUN_FOLDER
  python3 tools/data_bank.py rollback --dest DIR --sha256 SHA
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import os
import re
import stat
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
SCHEMA = "bie.data-bank/2"   # 2: collections and eligibility (17 December 2026)
REF = "origin/blindtest-results"
RUNS = "runs/"
PASSED = ROOT / "tests" / "fixtures" / "passed_outputs"
TRAINING = {"training": "no", "why": "no run is used for training until Navin decides to train (a later decision)"}
# Navin, 17 December 2026 (his card, after his lawyer's advice): what the training scope covers
SCOPE = {"navin": "his own material: verdicts, golden namune, his rules and notes",
         "bie_output": "BIE's outputs: films, games, scripts, scene plans",
         "ai_written": "parts written by AI (Claude, Codex, Gemini), under their companies' own terms too",
         "ncert": "the NCERT book's parts: lines, figures, tables"}
SCOPE_DECIDED = "Navin, 17 December 2026 (card): within his lawyer's scope"
# Navin's separate collections (17 December 2026, section 12); training, validation and independent evaluation sets
# are made from them later and kept apart
COLLECTIONS = ("source", "knowledge", "teaching", "visual", "scientific", "correction", "preference", "research",
               "evaluation", "unsorted")
BY_STAGE = {("understand", None): "source", ("studio", "naksha"): "knowledge", ("studio", "chapter"): "knowledge",
            ("studio", "questions"): "knowledge", ("chain", None): "knowledge", ("lesson", None): "teaching",
            ("studio", "script"): "teaching", ("studio", "tags"): "teaching", ("studio", "saancha"): "scientific", ("studio", "pyq"): "teaching",
            ("studio", "book"): "teaching", ("studio", "student"): "teaching", ("notespages", None): "teaching",
            ("studio", "khel"): "teaching", ("gamelevels", None): "teaching", ("game", None): "teaching",
            ("studio", "film"): "visual", ("studio", "films"): "visual", ("studio", "dub"): "visual",
            ("image", None): "visual", ("look", None): "visual", ("canvas", None): "visual",
            ("showplan", None): "visual", ("coder", None): "visual", ("voice", None): "visual",
            ("studio", "reviewer"): "preference", ("studio", "free"): "research"}
CORRECTION = re.compile(r"(?i)(?:^|-)(?:fx\d+|fix|again|resume|redo|rv\d+|retry)(?:-|$|\d)")
PREFERENCE = re.compile(r"(?i)(?:^|-)(?:ab\d*|blind\w*|verdict\w*)(?:-|$)")
RESEARCH = re.compile(r"(?i)(?:^|-)(?:demo|probe|check|test|trial|smoke|canary|try|access|decision|inputs|benchmark)"
                      r"(?:-|$|\d)")
SCIENTIFIC = re.compile(r"(?i)ganit|ledger|hisaab|rasayan|equation")
KINDS = (("audio", r"\.(?:wav|mp3|m4a|ogg|opus|flac|aac)$"), ("film", r"\.(?:mp4|webm|mov|gif)$"),
         ("picture", r"\.(?:png|jpe?g|webp|svg)$"), ("page", r"\.html?$"), ("data", r"\.(?:json|jsonl|gz)$"),
         ("text", r"\.(?:md|txt|csv|log)$"))
RUN_LINK = re.compile(r"\bruns/([A-Za-z0-9][\w.-]*)")
REPO = "SEENAV01/Enterprise-bie"
COMMIT = re.compile(r"^[0-9a-f]{40}$")
API = "https://api.github.com/repos/{repo}/git/trees/{commit}?recursive=1"
RAW = "https://raw.githubusercontent.com/{repo}/{commit}/{path}"
JOB = re.compile(r"\bjob ([a-z0-9][\w-]*)\b", re.I)


def kind_of(path: str) -> str:
    for kind, pattern in KINDS:
        if re.search(pattern, path, re.I):
            return kind
    return "other"


def _strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for v in value.values():
            yield from _strings(v)
    elif isinstance(value, list):
        for v in value:
            yield from _strings(v)


def came_from(summary: dict, name: str) -> list:
    """The runs a run was built on: every run its summary points to (a chhaya's run, a resumed run, a source run)."""
    found = []
    for text in _strings(summary):
        for m in RUN_LINK.finditer(text):
            run = m.group(1).rstrip(".")
            if run != name and run not in found:
                found.append(run)
    return found


def _section_of(name: str):
    """A run without a summary: its section from its folder's name ("vm-<job>-brain-<section>")."""
    m = re.search(r"-brain-([a-z]+)$", name)
    return m.group(1) if m else None


def _cost(summary: dict):
    cost = summary.get("cost")
    if isinstance(cost, dict):
        cost = cost.get("total_inr")
    return round(float(cost), 2) if isinstance(cost, (int, float)) else None


def record(name: str, files: list, summary: dict | None, verdict: dict | None = None, where: str = REF) -> dict:
    """One run's record. ``files`` is [(path inside the run, blob id, bytes)]; ``summary`` its SUMMARY.json (or None)."""
    s = summary if isinstance(summary, dict) else {}
    kinds = Counter(kind_of(p) for p, _, _ in files)
    usage = s.get("usage") if isinstance(s.get("usage"), dict) else {}
    marks = []
    if kinds.get("audio"):
        marks.append("sound files: a voice may be Navin's own (private); check whose before any use")
    if s.get("fake"):
        marks.append("made with a fake provider: proves the path, not the quality")
    from bie.brain import band
    held = next((band.held_out(t) for t in [name, *(p for p, _, _ in files), *_strings(s.get("film") or ""),
                                                 *_strings(s.get("course") or "")] if band.held_out(t)), "")
    use = dict(TRAINING)
    if held:                                 # the challenge's own material: kept for testing only, never for training
        use.update(test_only=True, why=held)
    use["eligible"] = eligibility(name, s, kinds, verdict, held, files)
    return {
        "schema": SCHEMA,
        "id": name,
        "where": f"{where.split('/')[-1]}:{RUNS}{name}",
        "what": {"schema": s.get("schema"), "section": s.get("section") or _section_of(name), "stage": s.get("stage"),
                 "subject": s.get("film") or s.get("course") or s.get("chapter") or None},
        "maker": {"brain": s.get("brain"), "model": s.get("model") or s.get("models"), "who": s.get("maker")},
        "cost_inr": _cost(s),
        "minutes": s.get("minutes"),
        "tokens": {k: usage[k] for k in ("input_tokens", "output_tokens") if k in usage} or None,
        "status": s.get("status") if s else "no summary",
        "problems": len(s.get("problems") or []) if isinstance(s.get("problems"), list) else None,
        "came_from": came_from(s, name),
        "files": {"count": len(files), "bytes": sum(b for _, _, b in files), "by_kind": dict(sorted(kinds.items()))},
        "content": [{"path": p, "blob": blob, "bytes": b} for p, blob, b in sorted(files)],
        "verdict": verdict,
        "use": use,
        "collection": collection(name, s, held, kinds),
        "marks": marks,
    }


def collection(name: str, summary: dict, held: str = "", kinds: Counter | None = None) -> str:
    """The one collection a run belongs to: held-back material is evaluation; a fix, a blind test or a demo by its
    name; else by its section and stage."""
    if held:
        return "evaluation"
    job = re.sub(r"^vm-", "", re.sub(r"-brain-[a-z]+$", "", name))
    if CORRECTION.search(job) or summary.get("resume_from") or summary.get("from_run"):
        return "correction"
    if PREFERENCE.search(job):
        return "preference"
    if RESEARCH.search(job) or summary.get("fake"):
        return "research"
    if SCIENTIFIC.search(job):
        return "scientific"
    section = summary.get("section") or _section_of(name)
    found = BY_STAGE.get((section, summary.get("stage")), BY_STAGE.get((section, None)))
    if found is None and kinds and (kinds.get("film") or kinds.get("picture")):
        found = "visual"                     # an early render run (the Money chapter's films, a golden film)
    return found or "unsorted"


def eligibility(name: str, summary: dict, kinds: Counter, verdict, held: str, files: list) -> dict:
    """Which parts of Navin's training scope the run holds, and what still keeps it out of any training set."""
    covers = ["bie_output"]
    who = " ".join(str(summary.get(k) or "") for k in ("maker", "brain", "model", "models", "reviewer"))
    if re.search(r"(?i)codex|claude|gemini|gpt|google|image_gen", who):
        covers.append("ai_written")
    if verdict:
        covers.append("navin")
    book = " ".join([name, str(summary.get("film") or ""), str(summary.get("course") or ""),
                     str(summary.get("chapter") or "")] + [p for p, _, _ in files[:50]])
    if re.search(r"(?i)\bke[a-z]{2}\d{3}|ncert|photosynthesis|tissue|chapter|kitab|book", book) or \
            (summary.get("section") or _section_of(name)) == "understand":
        covers.append("ncert")
    out = []
    if held:
        out.append("held back for the Unseen Chapter Challenge: evaluation only")
    if kinds.get("audio"):
        out.append("sound files: check whose voice before any use (Navin's own voice stays private)")
    if summary.get("fake"):
        out.append("a fake provider: proves the path, not the content")
    if not summary or summary.get("status") != "ok" or (summary.get("problems") or []):
        out.append("not checked clean (status not ok, or problems left)")
    verified = bool(verdict and verdict.get("result") == "passed")
    return {"scope": SCOPE_DECIDED, "covers": sorted(set(covers)), "kept_out_by": out, "verified": verified,
            "may_enter_a_set": verified and not out}


def leaks(records: list) -> list:
    """Files (by content address) found both in a record that may enter a training or validation set and in one kept
    for evaluation: none may exist."""
    evaluation = {c["blob"] for r in records if r.get("collection") == "evaluation" for c in r["content"]}
    return sorted({c["blob"] for r in records if r.get("collection") != "evaluation"
                   for c in r["content"] if c["blob"] in evaluation})


def verdicts(passed: Path = PASSED, runs: list | None = None) -> dict:
    """Navin's verdicts, by run: each passed output he locked names the runs it came from (``runs/<name>``) or its job
    ("job kh6"); the verdict is his words as the fixture keeps them, with the fixture's path."""
    out = {}
    names = runs or []
    for path in sorted(passed.rglob("*.json*")):
        try:
            raw = path.read_bytes()
            data = json.loads(gzip.decompress(raw) if path.suffix == ".gz" else raw)
        except (OSError, ValueError):
            continue
        said = data.get("accepted") or data.get("passed")
        if not said:
            continue
        words = said if isinstance(said, str) else f"{said.get('who', '')}, {said.get('when', '')}: '{said.get('words', '')}'"
        source = " ".join(_strings(data.get("source"))) + " " + (said.get("what", "") if isinstance(said, dict) else "")
        linked = [m.group(1).rstrip(".") for m in RUN_LINK.finditer(source)]
        if not linked:                   # only a job named ("job kh6"): never a job it was built from ("the chhaya of
            for job in JOB.findall(source):                                       # job ch4" is k18's input, not k18)
                linked += [n for n in names if n.startswith(f"vm-{job}-")]
        for run in dict.fromkeys(linked):
            out.setdefault(run, {"result": "passed", "by": "Navin", "words": words[:400],
                                 "locked": str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path)})
    return out


def from_git(ref: str = REF, cwd: Path = ROOT) -> list:
    """Every run on ``ref``: [(name, [(path, blob, bytes)], summary or None)], reading only the trees and each
    SUMMARY.json (a clone without blobs fetches just those)."""
    tree = subprocess.run(["git", "ls-tree", "-r", "-l", ref, RUNS], cwd=cwd, capture_output=True, text=True,
                          check=True).stdout
    runs = {}
    for line in tree.splitlines():
        meta, path = line.split("\t", 1)
        _, kind, blob, size = meta.split()
        if kind != "blob" or not path.startswith(RUNS):
            continue
        name, _, inner = path[len(RUNS):].partition("/")
        if inner:
            runs.setdefault(name, []).append((inner, blob, int(size) if size.isdigit() else 0))
    out = []
    for name in sorted(runs):
        summary = None
        if any(p == "SUMMARY.json" for p, _, _ in runs[name]):
            text = subprocess.run(["git", "cat-file", "-p", f"{ref}:{RUNS}{name}/SUMMARY.json"], cwd=cwd,
                                  capture_output=True, text=True).stdout
            try:
                summary = json.loads(text)
            except ValueError:
                summary = None
        out.append((name, runs[name], summary))
    return out


def _get(url: str, attempts: int = 4) -> bytes:
    """A public GitHub address, with no key and no cookie (the bank's copy uses no credentials)."""
    for attempt in range(attempts):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "bie-data-bank", "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except OSError:
            if attempt == attempts - 1:
                raise
            time.sleep(2 ** attempt)
    raise OSError(url)


def from_api(commit: str, repo: str = REPO, get=_get) -> list:
    """The same list as ``from_git``, for one pinned commit of the runs branch, read through GitHub's public endpoints:
    one recursive tree listing (paths, blob ids, sizes) and each run's SUMMARY.json. Nothing else is downloaded, so no
    picture, film or sound leaves the branch."""
    if not COMMIT.match(commit or ""):
        raise SystemExit("commit: the runs branch's full 40-character commit id")
    listing = json.loads(get(API.format(repo=repo, commit=commit)))
    if listing.get("truncated"):
        raise SystemExit("the tree listing came back truncated: the index would miss runs")
    runs = {}
    for item in listing.get("tree") or []:
        path = item.get("path") or ""
        if item.get("type") != "blob" or not path.startswith(RUNS):
            continue
        name, _, inner = path[len(RUNS):].partition("/")
        if inner:
            runs.setdefault(name, []).append((inner, item.get("sha"), int(item.get("size") or 0)))
    out = []
    for name in sorted(runs):
        summary = None
        if any(p == "SUMMARY.json" for p, _, _ in runs[name]):
            quoted = urllib.parse.quote(f"{RUNS}{name}/SUMMARY.json")
            try:
                summary = json.loads(get(RAW.format(repo=repo, commit=commit, path=quoted)).decode("utf-8"))
            except ValueError:
                summary = None
        out.append((name, runs[name], summary))
    return out


def outside_repo(out: Path, root: Path = ROOT) -> bool:
    """The bank is private: its index is never written inside the (public) repository's working tree."""
    try:
        out.resolve().relative_to(root.resolve())
    except ValueError:
        return True
    return False


def build(runs: list) -> list:
    """The records for a list of runs (from ``from_git`` or ``from_api``), with Navin's verdicts from the passed outputs."""
    said = verdicts(runs=[n for n, _, _ in runs])
    return [record(name, files, summary, said.get(name), REF) for name, files, summary in runs]


def text_of(records: list) -> str:
    return "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records)


def index(out: Path, ref: str = REF, cwd: Path = ROOT, runs: list | None = None) -> list:
    if not outside_repo(out, cwd) or not outside_repo(out, ROOT):
        raise SystemExit(f"the data bank is private: write its index outside the repository, not to {out}")
    records = build(runs if runs is not None else from_git(ref, cwd))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text_of(records), encoding="utf-8")
    return records


def _mode(path: Path) -> str:
    return oct(stat.S_IMODE(path.stat().st_mode))[2:].zfill(4)


def _write_private(path: Path, text: str) -> None:
    """Owner-only, and whole or not at all: a half-written index is never left in its place."""
    tmp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(text)
        f.flush()
        os.fsync(f.fileno())
    os.chmod(tmp, 0o600)
    os.replace(tmp, path)


def main_commit() -> str:
    run = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True, text=True, check=False)
    return run.stdout.strip()


def _read_index(path: Path) -> list:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def _schema_of(path: Path):
    try:
        with path.open(encoding="utf-8") as f:
            return json.loads(f.readline()).get("schema")
    except (OSError, ValueError):
        return None


def compare(old: list, new: list, same_commit: bool) -> dict:
    """What a refresh changes. From the same runs commit, a refresh may only add or reshape fields: the same runs, with
    the same files, statuses, makers and costs."""
    o, n = {r["id"]: r for r in old}, {r["id"]: r for r in new}
    kept = ("where", "what", "maker", "cost_inr", "minutes", "status", "problems", "came_from", "files", "content")
    both = o.keys() & n.keys()
    changed = sorted(i for i in both if any(o[i].get(k) != n[i].get(k) for k in kept))
    # a verdict Navin gave since (a newly locked output) is added, never changed or taken away
    verdicts_added = sorted(i for i in both if not o[i].get("verdict") and n[i].get("verdict"))
    verdicts_changed = sorted(i for i in both if o[i].get("verdict") and o[i].get("verdict") != n[i].get("verdict"))
    out = {"old_records": len(o), "new_records": len(n), "added": len(n.keys() - o.keys()),
           "removed": len(o.keys() - n.keys()), "runs_changed": len(changed), "examples": changed[:5],
           "verdicts_added": len(verdicts_added), "verdicts_changed": len(verdicts_changed),
           "new_fields": sorted({k for r in new for k in r} - {k for r in old for k in r})}
    out["ok"] = not same_commit or (out["added"] == out["removed"] == out["runs_changed"] == out["verdicts_changed"]
                                    == 0)
    return out


def _version_name(raw: bytes, made_at: float) -> str:
    return time.strftime("%Y%m%dT%H%M%SZ", time.gmtime(made_at)) + "-" + hashlib.sha256(raw).hexdigest()[:12] + ".jsonl"


def private(dest: Path, out: Path, commit: str, get=_get) -> dict:
    """The bank's private copy on this machine (job section ``bank``), refreshed safely (Navin, 17 December 2026: "Preserve
    the existing working index before refreshing it ... Build and validate the new index separately before replacing
    the active copy. Keep rollback possible."):

    1. the active index, if there is one, is kept first in ``versions/`` (owner-only, by date and hash);
    2. the new index is built into ``staging/``, read back from the disk and checked there (whole records, unique ids,
       no training use, no leaks into evaluation) and compared with the active one (from the same runs commit only
       fields may change, never the runs);
    3. only if every check passes does it replace the active index (one atomic rename), and the manifest records the
       history; otherwise the active index stays as it was and the staging copy is removed.

    Any kept version can be made active again with ``rollback``. Publishes only numbers (``out/SUMMARY.json``)."""
    os.umask(0o077)
    dest, out = Path(dest).resolve(), Path(out).resolve()
    if not outside_repo(dest, ROOT) or dest == out or out in dest.parents or dest in out.parents:
        raise SystemExit("the bank's folder: outside the repository and apart from the published run folder")
    summary = {"schema": "bie.data-bank-copy/2", "section": "bank", "status": "failed", "commit": commit,
               "main": main_commit(), "cost": {"total_inr": 0.0}, "error": None}
    started = time.time()
    staging = dest / "staging"
    try:
        records = build(from_api(commit, get=get))
        text = text_of(records)
        for d in (dest, dest / "versions", staging):
            d.mkdir(parents=True, exist_ok=True)
            os.chmod(d, 0o700)
        target, manifest_path = dest / "index.jsonl", dest / "MANIFEST.json"
        old_manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}
        before_raw = target.read_bytes() if target.exists() else None
        before = hashlib.sha256(before_raw).hexdigest() if before_raw is not None else None
        kept_as = None
        if before_raw is not None:                                  # 1. the working index kept before anything else
            kept_as = dest / "versions" / _version_name(before_raw, float(old_manifest.get("made_at") or time.time()))
            if not kept_as.exists():
                _write_private(kept_as, before_raw.decode("utf-8"))
            if hashlib.sha256(kept_as.read_bytes()).hexdigest() != before:
                raise ValueError("the kept copy of the working index does not match it")
        staged = staging / "index.jsonl"                            # 2. built and checked apart
        _write_private(staged, text)
        raw = staged.read_bytes()                                   # read back what is on the disk, not what was meant
        back = [json.loads(line) for line in raw.decode("utf-8").splitlines() if line.strip()]
        digest = hashlib.sha256(raw).hexdigest()
        checks = {"records_written": len(records), "records_read_back": len(back),
                  "same_bytes": raw == text.encode("utf-8"),
                  "every_record_whole": all(r.get("schema") == SCHEMA and r.get("id") for r in back),
                  "ids_unique": len({r["id"] for r in back}) == len(back),
                  "no_training_yes": all(r["use"]["training"] == "no" for r in back),
                  "no_leaks": not leaks(back)}
        compared = None
        if before_raw is not None:
            compared = compare(_read_index(target), back, old_manifest.get("runs_commit") == commit)
            checks["refresh_changes_no_run"] = compared["ok"]
        passed = all(checks.values()) and checks["records_written"] == checks["records_read_back"]
        made_at = time.time()
        history = list(old_manifest.get("history") or ([] if before is None else [
            {"sha256": before, "records": old_manifest.get("records"), "runs_commit": old_manifest.get("runs_commit"),
             "made_at": old_manifest.get("made_at"), "schema": _schema_of(target)}]))
        if passed:                                                  # 3. one atomic switch, the history kept
            mine_version = dest / "versions" / _version_name(raw, made_at)
            _write_private(mine_version, text)
            os.replace(staged, target)
            history.append({"sha256": digest, "records": len(back), "runs_commit": commit, "made_at": made_at,
                            "schema": SCHEMA, "file": f"versions/{mine_version.name}"})
            manifest = {"schema": "bie.data-bank-manifest/2", "index": target.name, "sha256": digest, "bytes": len(raw),
                        "records": len(back), "runs_commit": commit, "main": summary["main"], "made_at": made_at,
                        "replaced_sha256": before if before and before != digest else None,
                        "previous": f"versions/{kept_as.name}" if kept_as else None, "history": history}
            _write_private(manifest_path, json.dumps(manifest, ensure_ascii=False, indent=1))
        else:
            staged.unlink(missing_ok=True)
        active = target.read_bytes() if target.exists() else b""
        modes = {"folder": _mode(dest), "index": _mode(target), "manifest": _mode(manifest_path),
                 "versions": _mode(dest / "versions")}
        owner_only = all(not int(m, 8) & 0o077 for m in modes.values())
        files = [dest, target, manifest_path, *sorted((dest / "versions").iterdir())]
        mine = all(p.stat().st_uid == os.getuid() for p in files)
        ok = passed and owner_only and mine and hashlib.sha256(active).hexdigest() == digest
        summary.update(status="ok" if ok else "failed", records=len(back), sha256=digest, bytes=len(raw),
                       private_path=str(target), modes=modes, owner_only=owner_only, owned_by_runner=mine,
                       checks=checks, replaced_sha256=before if before and before != digest else None,
                       active_sha256=hashlib.sha256(active).hexdigest() if active else None,
                       versions_kept=len(list((dest / "versions").iterdir())), compared=compared,
                       numbers=summary_of(back),
                       error=None if ok else ("the new index failed a check; the working index was left as it was"
                                              if not passed else "a check failed: see checks, modes"))
    except (OSError, ValueError, SystemExit) as exc:
        summary["error"] = f"{type(exc).__name__}: {str(exc)[:300]}"
    finally:
        if staging.exists() and not any(staging.iterdir()):
            staging.rmdir()
    summary["minutes"] = round((time.time() - started) / 60, 2)
    out.mkdir(parents=True, exist_ok=True)
    (out / "SUMMARY.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
    return summary


def rollback(dest: Path, sha256: str) -> dict:
    """Make a kept version the active index again (its hash checked first); the replaced one is kept too."""
    os.umask(0o077)
    dest = Path(dest).resolve()
    found = [p for p in sorted((dest / "versions").glob("*.jsonl"))
             if hashlib.sha256(p.read_bytes()).hexdigest() == sha256]
    if not found:
        raise SystemExit(f"no kept version with sha256 {sha256}")
    target, manifest_path = dest / "index.jsonl", dest / "MANIFEST.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}
    if target.exists():
        raw = target.read_bytes()
        keep = dest / "versions" / _version_name(raw, float(manifest.get("made_at") or time.time()))
        if not keep.exists():
            _write_private(keep, raw.decode("utf-8"))
    text = found[0].read_text(encoding="utf-8")
    _write_private(target, text)
    records = [json.loads(line) for line in text.splitlines() if line.strip()]
    manifest.update(sha256=sha256, bytes=len(text.encode("utf-8")), records=len(records), made_at=time.time(),
                    rolled_back_to=f"versions/{found[0].name}")
    manifest.setdefault("history", []).append({"sha256": sha256, "records": len(records), "rolled_back": True,
                                               "made_at": manifest["made_at"], "file": f"versions/{found[0].name}"})
    _write_private(manifest_path, json.dumps(manifest, ensure_ascii=False, indent=1))
    return {"status": "ok", "sha256": sha256, "records": len(records), "from": found[0].name}


def summary_of(records: list) -> dict:
    """Numbers only (for a public run folder): no run's files or words."""
    full = summary(records)
    return {k: full[k] for k in ("runs", "with_summary", "status", "cost_inr", "files", "gb", "chained", "with_sound",
                                 "training_yes", "collections", "eligible", "may_enter_a_set", "leaks")} | {
        "with_verdict": len(full["with_verdict"])}


def summary(records: list) -> dict:
    stages = Counter((r["what"]["stage"] or r["what"]["section"] or "other") for r in records)
    return {"runs": len(records),
            "with_summary": sum(1 for r in records if r["status"] != "no summary"),
            "by_kind": dict(stages.most_common()),
            "status": dict(Counter(r["status"] for r in records).most_common()),
            "with_verdict": sorted(r["id"] for r in records if r["verdict"]),
            "cost_inr": round(sum(r["cost_inr"] or 0 for r in records), 2),
            "files": sum(r["files"]["count"] for r in records),
            "gb": round(sum(r["files"]["bytes"] for r in records) / 1e9, 2),
            "chained": sum(1 for r in records if r["came_from"]),
            "with_sound": sum(1 for r in records if r["files"]["by_kind"].get("audio")),
            "training_yes": sum(1 for r in records if r["use"]["training"] != "no"),
            "collections": dict(Counter(r.get("collection") or "unsorted" for r in records).most_common()),
            "eligible": dict(Counter(c for r in records for c in (r["use"].get("eligible") or {}).get("covers") or [])
                             .most_common()),
            "may_enter_a_set": sum(1 for r in records if (r["use"].get("eligible") or {}).get("may_enter_a_set")),
            "leaks": len(leaks(records))}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("index")
    a.add_argument("out", type=Path)
    a.add_argument("--ref", default=REF)
    a.add_argument("--commit", default="", help="read this commit through GitHub's public endpoints instead of git")
    b = sub.add_parser("summary")
    b.add_argument("index", type=Path)
    c = sub.add_parser("private")
    c.add_argument("--commit", required=True)
    c.add_argument("--dest", type=Path, required=True)
    c.add_argument("--out", type=Path, required=True)
    r = sub.add_parser("rollback", help="make a kept version the active index again")
    r.add_argument("--dest", type=Path, required=True)
    r.add_argument("--sha256", required=True)
    args = ap.parse_args(argv)
    if args.cmd == "rollback":
        print(json.dumps(rollback(args.dest, args.sha256), ensure_ascii=False))
        return 0
    if args.cmd == "private":
        result = private(args.dest, args.out, args.commit)
        print(json.dumps({k: result.get(k) for k in ("status", "records", "sha256", "modes", "error")}, ensure_ascii=False))
        return 0 if result["status"] == "ok" else 1
    if args.cmd == "index":
        records = index(args.out, args.ref, runs=from_api(args.commit) if args.commit else None)
    else:
        records = [json.loads(line) for line in args.index.read_text(encoding="utf-8").splitlines() if line.strip()]
    print(json.dumps(summary(records), ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
