"""Naap: what a heading cost, part by part, from the records every VM run already leaves (register step 3.5).

Navin, 23 December 2026, 23:09: "Time, tokens aur resource consumption ka measurement (3.5) shuruaat se chalu rakhna";
the goal (21 December): a book like NCERT Class 11 Biology in at most half of the week's tokens and 72 hours.

Nothing is run and nothing is asked of an AI. Read here:

* ``runs/vm-<job>-*/SUMMARY.json`` on the ``blindtest-results`` branch: stage, maker, tokens, minutes;
* ``jobs/<job>.json`` and ``jobs/<job>.result.json`` on ``codex-jobs``: the heading, the run it went on from, the date
  and the machine's minutes.

For a heading there are two numbers, and they are never mixed:

* **is output ka kharcha**: the newest finished run of each part and the runs it went on from (a film made again by code
  alone carries the cost of the plan and pictures it reuses), each run counted once;
* **sab milakar**: every run ever made for the heading, tests and second tries too.

    python tools/naap.py 12.6 [12.2 ...] [--json out.json] [--git .]

The share of the week is an estimate: 26 M Claude input tokens were about 1 % of the week on Navin's plan (measured on
job c3, 27 November 2026). ``BIE_WEEK_TOKENS`` replaces it when a newer reading is taken.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUNS, JOBS = "origin/blindtest-results", "origin/codex-jobs"
WEEK_TOKENS = 2_600_000_000
# the goal of 21 December, shared over the book's headings (19 chapters, about 280 headings: Chapter 11 and 12's count)
GOAL = {"week_percent": 50.0, "hours": 72.0, "headings": 280}
PARTS = ("kitaab", "naksha", "script", "chhaya", "film", "game", "notes", "aur")
STAGE = {"understand": "kitaab", "naksha": "naksha", "script": "script", "chapter": "script", "tags": "chhaya", "saancha": "naksha",
         "film": "film", "khel": "game", "book": "notes"}


def week_tokens() -> int:
    try:
        return int(os.environ.get("BIE_WEEK_TOKENS") or WEEK_TOKENS)
    except ValueError:
        return WEEK_TOKENS


def heading_of(name: str) -> tuple[str, str]:
    """("12.6", "b") of "h12-6b"; ("12.4.1", "") of "h12-4-1"; ("", "") when it is not a heading id."""
    m = re.fullmatch(r"h?(\d{1,2}(?:[-.]\d{1,2}){0,3})([a-z]?)", str(name or "").strip())
    return (m[1].replace("-", "."), m[2]) if m else ("", "")


def job_of(run: str) -> str:
    """The job id of a run folder or of a link to one: "w11a-film-126a" of ".../runs/vm-w11a-film-126a-brain-studio"."""
    m = re.search(r"vm-([A-Za-z0-9._-]+?)-brain-[a-z]+/?$", str(run or "").strip())
    return m[1] if m else ""


class Git:
    """The records as they are on the two branches (nothing is checked out)."""

    def __init__(self, repo: Path):
        self.repo = Path(repo)

    def _git(self, *args, text: str | None = None) -> str:
        return subprocess.run(["git", "-C", str(self.repo), *args], input=text, capture_output=True, text=True,
                              check=True).stdout

    def _many(self, ref: str, paths: list) -> dict:
        """{path: parsed JSON} of the files, read in one git call."""
        proc = subprocess.run(["git", "-C", str(self.repo), "cat-file", "--batch"],
                              input="".join(f"{ref}:{p}\n" for p in paths).encode(), capture_output=True, check=True)
        out, data, at = {}, proc.stdout, 0
        for p in paths:
            end = data.index(b"\n", at)
            head = data[at:end].decode("utf-8", "replace")
            at = end + 1
            if head.endswith(" missing"):
                continue
            size = int(head.split()[-1])
            body, at = data[at:at + size], at + size + 1
            try:
                out[p] = json.loads(body)
            except ValueError:                        # a half-written record says nothing
                continue
        return out

    def records(self) -> dict:
        """{job id: {"summary", "job", "result"}} of every VM run and job."""
        out: dict[str, dict] = {}
        names = self._git("ls-tree", "--name-only", RUNS, "runs/").split()
        paths = {f"{n}/SUMMARY.json": job_of(n) for n in names if job_of(n)}
        for p, doc in self._many(RUNS, list(paths)).items():
            out.setdefault(paths[p], {})["summary"] = doc
        files = [n for n in self._git("ls-tree", "--name-only", JOBS, "jobs/").split() if n.endswith(".json")]
        for p, doc in self._many(JOBS, files).items():
            if not isinstance(doc, dict):
                continue
            name = p.split("/")[-1]
            kind = "result" if name.endswith(".result.json") else "job"
            out.setdefault(re.sub(r"(\.result)?\.json$", "", name), {})[kind] = doc
        return out


def row(job_id: str, rec: dict) -> dict | None:
    """One run in the form this page counts, or None when it is not a heading's run (or never ran)."""
    s, j, r = (rec.get(k) if isinstance(rec.get(k), dict) else {} for k in ("summary", "job", "result"))
    if not s:
        return None
    stage = str(j.get("stage") or s.get("stage") or s.get("section") or "")
    names = [x.strip() for x in str(j.get("videos") or j.get("headings") or j.get("only") or "").split(",") if x.strip()]
    if s.get("film") and isinstance(s["film"], str):
        names = names or [s["film"]]
    if isinstance(s.get("heading"), dict) and s["heading"].get("number"):
        names = names or [str(s["heading"]["number"])]
    heads = [h for h in (heading_of(n) for n in names) if h[0]]
    u = s.get("usage") if isinstance(s.get("usage"), dict) else {}
    maker = str(s.get("maker") or j.get("maker") or "").lower()
    minutes = r.get("minutes") if r.get("minutes") is not None else s.get("minutes")
    return {"job": job_id, "stage": stage, "part": STAGE.get(stage, "aur"),
            "headings": sorted({h[0] for h in heads}), "piece": heads[0][1] if len(heads) == 1 else "",
            "claude": maker.startswith("claude"),
            "in": int(u.get("input_tokens") or 0), "out": int(u.get("output_tokens") or 0),
            "minutes": float(minutes or 0), "at": float(r.get("finished_at") or 0),
            "from_time": float(r.get("started_at") or 0),
            "status": str(s.get("status") or ""), "times": s.get("times") or {},
            # a film goes on from the run it resumed; a script job that only mends a script goes on from the one it mends
            "after": job_of(j.get("resume_from") or (j.get("from_run") if j.get("fixes") else "") or ""), "share": max(1, len({h[0] for h in heads}))}


def rows(records: dict) -> dict:
    return {k: x for k, x in ((k, row(k, v)) for k, v in records.items()) if x}


def chain(all_rows: dict, job: str) -> list:
    """The run and every run it went on from, each once."""
    out = []
    while job and job in all_rows and job not in out:
        out.append(job)
        job = all_rows[job]["after"]
    return out


def clock(list_of_rows: list) -> float:
    """The minutes on the clock in which at least one of the runs was going: runs side by side are counted once."""
    total, end = 0.0, 0.0
    for a, b in sorted((r["from_time"], r["at"]) for r in list_of_rows if r["from_time"] and r["at"] > r["from_time"]):
        total += max(0.0, b - max(a, end))
        end = max(end, b)
    return round(total / 60, 1)


def add(list_of_rows: list) -> dict:
    """The sum of runs; a run that made several headings gives each its share."""
    t = {"runs": len(list_of_rows), "claude_tokens": 0, "codex_tokens": 0, "minutes": 0.0}
    for r in list_of_rows:
        t["claude_tokens" if r["claude"] else "codex_tokens"] += (r["in"] + r["out"]) / r["share"]
        t["minutes"] += r["minutes"] / r["share"]
    t.update(claude_tokens=round(t["claude_tokens"]), codex_tokens=round(t["codex_tokens"]), minutes=round(t["minutes"], 1))
    t["clock"] = clock(list_of_rows)
    t["week_percent"] = round(100 * t["claude_tokens"] / week_tokens(), 2)
    return t


def measure(all_rows: dict, heading: str) -> dict:
    """The heading's cost: ``output`` (the newest finished run of each part and what it went on from), ``all`` (every
    run), each by part, and how far it is from the goal's share for one heading."""
    mine = [r for r in all_rows.values() if heading in r["headings"]]
    done = [r for r in mine if r["status"] in ("ok", "needs_fix")]
    output, parts_out, parts_all, used = [], {}, {}, []
    for part in PARTS:
        every = [r for r in mine if r["part"] == part]
        if every:
            parts_all[part] = add(every)
        best = {}
        for r in sorted((x for x in done if x["part"] == part), key=lambda x: (x["at"], x["job"])):
            best[r["piece"]] = r["job"]
        if best and any(best):                         # parts a, b, c... were made: a whole-heading try is not the output
            best.pop("", None)
        jobs = []
        for job in best.values():
            jobs += [x for x in chain(all_rows, job) if x not in jobs]
        if jobs:
            got = [all_rows[x] for x in jobs]
            parts_out[part] = dict(add(got), jobs=jobs)
            output += [x for x in got if x["job"] not in used]
            used += jobs
    out, whole = add(output), add(mine)
    goal = {"week_percent": round(GOAL["week_percent"] / GOAL["headings"], 3),
            "minutes": round(60 * GOAL["hours"] / GOAL["headings"], 1)}
    return {"heading": heading, "output": out, "all": whole, "parts": parts_out, "parts_all": parts_all, "goal": goal,
            "times_over": {"tokens": round(out["week_percent"] / goal["week_percent"], 1) if goal["week_percent"] else None,
                           "minutes": round((out["clock"] or out["minutes"]) / goal["minutes"], 1)}}


def _m(n: float) -> str:
    return f"{n / 1e6:.1f} M" if n >= 1e5 else f"{n / 1e3:.0f} K" if n else "0"


def markdown(m: dict) -> str:
    """The heading's page, in simple Hinglish."""
    out = [f"## {m['heading']} ka naap", "",
           "| Hissa | Claude token | Codex token | VM minute (jod) | Ghadi ke minute | Hafte ka % (andaaza) | Sab koshishein milakar (Claude) |",
           "|---|---|---|---|---|---|---|"]
    for part in PARTS:
        p, a = m["parts"].get(part), m["parts_all"].get(part)
        if p or a:
            p = p or {"claude_tokens": 0, "codex_tokens": 0, "minutes": 0, "clock": 0, "week_percent": 0}
            out.append(f"| {part} | {_m(p['claude_tokens'])} | {_m(p['codex_tokens'])} | {p['minutes']:g} | {p['clock']:g} | "
                       f"{p['week_percent']:g} % | {_m(a['claude_tokens']) if a else '-'} ({a['runs'] if a else 0} run) |")
    o, a, g, t = m["output"], m["all"], m["goal"], m["times_over"]
    out += [f"| **Kul** | **{_m(o['claude_tokens'])}** | {_m(o['codex_tokens'])} | {o['minutes']:g} | **{o['clock']:g}** | "
            f"**{o['week_percent']:g} %** | {_m(a['claude_tokens'])} ({a['runs']} run) |", "",
            f"Lakshya ek heading ka: hafte ka {g['week_percent']:g} % aur {g['minutes']:g} minute. "
            f"Abhi token {t['tokens']:g} guna aur samay {t['minutes']:g} guna zyada."]
    return "\n".join(out) + "\n"


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("headings", nargs="+", help="heading numbers, as 12.6")
    parser.add_argument("--git", default=str(ROOT), help="the repository whose two record branches are read")
    parser.add_argument("--json", default="")
    args = parser.parse_args(argv)
    got = rows(Git(Path(args.git)).records())
    pages = [measure(got, h) for h in args.headings]
    if args.json:
        Path(args.json).write_text(json.dumps(pages, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\n".join(markdown(m) for m in pages))
    return 0


if __name__ == "__main__":
    sys.exit(main())
