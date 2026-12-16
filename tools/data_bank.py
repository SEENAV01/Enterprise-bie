"""The data bank's index: every run BIE has made, one clean record each (books part 5; Task 353).

Navin, 15 December 2026 (ROADMAP, "The long road"): make many courses with the present system and keep a data bank of
every run (input, output, checks, verdict), so that the data is ready when BIE's own small models are trained; GPT-6.3
Astra's list of fields the same day (permitted source, model and software versions, Navin's feedback, rejected outputs,
each with its provenance and licence). 18:51: the repository stays public, so the bank lives on private storage and
never in the repository: this tool writes its index only outside the working tree.

What a record holds (schema ``bie.data-bank/1``), read from what each run already keeps (its ``SUMMARY.json`` and the
list of its files, on the branch the VM pushes runs to):
- what the run was (section, stage, the film or course), who made it (brain, model) and at what cost (₹, minutes);
- how it ended: its status and the number of problems its checks left;
- where it came from: the runs it was built on (a chhaya, a resumed run), so a chain can be followed back;
- every file by its content address (git blob id) and size, not its content: the bank points, the branch keeps;
- Navin's verdict where he gave one, from the passed outputs he locked (``tests/fixtures/passed_outputs``);
- its use: ``training`` is "no" for every run until Navin decides (training on a publisher's books is a question of
  rights to settle first), and a run that keeps sound files is marked, since a voice may be his.

Usage:
  python3 tools/data_bank.py index OUT.jsonl [--ref origin/blindtest-results]
  python3 tools/data_bank.py summary OUT.jsonl
"""
from __future__ import annotations

import argparse
import gzip
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
SCHEMA = "bie.data-bank/1"
REF = "origin/blindtest-results"
RUNS = "runs/"
PASSED = ROOT / "tests" / "fixtures" / "passed_outputs"
TRAINING = {"training": "no", "why": "no run is used for training until Navin decides (the books' training rights first)"}
KINDS = (("audio", r"\.(?:wav|mp3|m4a|ogg|opus|flac|aac)$"), ("film", r"\.(?:mp4|webm|mov|gif)$"),
         ("picture", r"\.(?:png|jpe?g|webp|svg)$"), ("page", r"\.html?$"), ("data", r"\.(?:json|jsonl|gz)$"),
         ("text", r"\.(?:md|txt|csv|log)$"))
RUN_LINK = re.compile(r"\bruns/([A-Za-z0-9][\w.-]*)")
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
        "marks": marks,
    }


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


def outside_repo(out: Path, root: Path = ROOT) -> bool:
    """The bank is private: its index is never written inside the (public) repository's working tree."""
    try:
        out.resolve().relative_to(root.resolve())
    except ValueError:
        return True
    return False


def index(out: Path, ref: str = REF, cwd: Path = ROOT) -> list:
    if not outside_repo(out, cwd):
        raise SystemExit(f"the data bank is private: write its index outside the repository, not to {out}")
    runs = from_git(ref, cwd)
    said = verdicts(runs=[n for n, _, _ in runs])
    records = [record(name, files, summary, said.get(name), ref) for name, files, summary in runs]
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records), encoding="utf-8")
    return records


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
            "training_yes": sum(1 for r in records if r["use"]["training"] != "no")}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("index")
    a.add_argument("out", type=Path)
    a.add_argument("--ref", default=REF)
    b = sub.add_parser("summary")
    b.add_argument("index", type=Path)
    args = ap.parse_args(argv)
    if args.cmd == "index":
        records = index(args.out, args.ref)
    else:
        records = [json.loads(line) for line in args.index.read_text(encoding="utf-8").splitlines() if line.strip()]
    print(json.dumps(summary(records), ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
