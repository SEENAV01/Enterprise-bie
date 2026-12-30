"""What comes next in a chapter, read from the jobs and runs there are (bie/brain/sutradhar.py). It lays nothing: with --out it writes the job files that may be laid, for a person (or Claude) to look at and push.

    chapter.json: {"naam", "script": <the run its script is in>, "course", "language", "units"?: [headings, else all of the script's], "haan": {heading: the last step Navin has said yes to}}

    python tools/sutradhar.py --chapter chapter.json --jobs <the jobs folder of the branch codex-jobs> --runs <a folder of runs, or the address they are read from> [--phir run,run] [--out folder]"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from bie.brain import sutradhar  # noqa: E402

RUNS = "https://raw.githubusercontent.com/SEENAV01/Enterprise-bie/blindtest-results/runs"


def padho(where: str, run: str, name: str) -> dict:
    """A file of a run, {} when it is not there."""
    try:
        if where.startswith("https://"):
            with urllib.request.urlopen(f"{where.rstrip('/')}/{run}/{name}", timeout=60) as got:
                return json.loads(got.read())
        return json.loads(Path(where, run, name).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def runs_of(jobs: Path, where: str, units: list) -> tuple:
    """(the runs that touch these headings, oldest first; the jobs that wait or run)."""
    out, wait, heads = [], [], {sutradhar.heading(u) for u in units}
    for file in sorted(jobs.glob("*.json")):
        if file.name.endswith(".result.json"):
            continue
        try:
            job = json.loads(file.read_text(encoding="utf-8"))
        except ValueError:
            continue
        step = sutradhar.kadam_ka(job)
        said = {sutradhar.heading(v) for v in str(job.get("videos") or "").split(",") if sutradhar.VIDEO.match(v)}
        if not step or said and not said & heads:
            continue
        end = file.with_name(file.name[:-5] + ".result.json")
        if not end.exists():
            wait.append(job)
            continue
        got = json.loads(end.read_text(encoding="utf-8"))
        run = str(got.get("results") or "").rstrip("/").split("/")[-1]
        if run:
            out.append({"run": run, "job": job, "status": got.get("status"), "minutes": got.get("minutes"), "at": got.get("finished_at") or 0.0})
    out.sort(key=lambda r: r["at"])
    known = {r["run"] for r in out}
    out = [r for r in out if sutradhar.kadam_ka(r["job"]) != "tasveer" or sutradhar._run(r["job"].get("from_run")) in known]
    for r in out:
        if sutradhar.kadam_ka(r["job"]) in ("soch", "slip"):
            r["summary"] = padho(where, r["run"], "SUMMARY.json")
    return out, wait


def bhaag(where: str, run: str) -> dict:
    """{heading: its films}, as the chapter's script is cut; {} when its script is not there."""
    from bie.brain import studio_script
    script, out = padho(where, run, "script.json"), {}
    for q in studio_script.film_questions(script, padho(where, run, "chapter_map.json"))["questions"] if script else []:
        out.setdefault(sutradhar.heading(q["id"]), []).append(q["id"])
    return out


def bindu_of(where: str):
    def bindu(run: str, unit: str) -> list:
        films = padho(where, run, "soch.json").get("films") or {}
        return list(dict.fromkeys(str(b["point"]) for f, x in films.items() if f == unit or sutradhar.heading(f) == unit for b in x.get("baatein") or [] if b.get("khel")))
    return bindu


def likho(got: dict, time: dict) -> str:
    word = {"lagao": "can be laid now", "chal raha": "is running", "haan chahiye": "needs Navin's yes", "ruka": "stopped", "baad": "after the one before it"}
    rows = [f"{r['video']:10} {r['kadam']:8} {word[r['haal']]}{': ' + r['kyun'] if r.get('kyun') else ''}" for r in got["rows"]]
    return "\n".join([*rows, f"done: {', '.join(got['poore']) or 'none'}", f"left: {time['ghante']} h with both belts side by side (claude {time['claude']} h, codex {time['codex']} h)", f"to be laid now: {', '.join(j['id'] for j in got['jobs']) or 'nothing'}"])


def main(argv=None) -> int:
    ask = argparse.ArgumentParser(description=__doc__)
    ask.add_argument("--chapter", required=True)
    ask.add_argument("--jobs", required=True)
    ask.add_argument("--runs", default=RUNS)
    ask.add_argument("--phir", default="")
    ask.add_argument("--out", default="")
    args = ask.parse_args(argv)
    chapter = {"runs": RUNS, **json.loads(Path(args.chapter).read_text(encoding="utf-8"))}
    films = bhaag(args.runs, chapter["script"])
    chapter = {"naksha": chapter["script"], "units": list(films), "films": films, **chapter}
    runs, wait = runs_of(Path(args.jobs), args.runs, chapter["units"])
    got = sutradhar.agle(chapter, runs, bindu=bindu_of(args.runs), chal=wait, taken=[f.stem for f in Path(args.jobs).glob("*.json")], phir=[x for x in args.phir.split(",") if x])
    print(likho(got, sutradhar.samay(got["rows"], sutradhar.minute(runs))))
    if args.out:
        import codex_vm
        Path(args.out).mkdir(parents=True, exist_ok=True)
        for job in got["jobs"]:
            codex_vm.validate(job)
            Path(args.out, job["id"] + ".json").write_text(json.dumps(job, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
