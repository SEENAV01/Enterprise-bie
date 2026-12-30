"""Who comes next (31 December 2026): from a chapter and the runs there are, the jobs that can be laid now, the ones that wait and for what, and how long the rest takes.

Why. Navin, 3 December 2026: "one button ko kitab dun to kaam lagatar hota hi rahe" (register 3.6). Until today every job was written by hand: which script is the newest, which form was made from it, whether the
slips need a picture, which run the film is to read. That is a rule and not a thought, and a slip of the hand cost two jobs in the week before.

The way of one heading (measured on 11.6, part c, 30 December):

    script -> soch (what is to be seen, line by line) -> slip (the worlds of its games, on which its film is told) -> tasveer (only where a world needs a picture) -> film, part by part, with its notes' page

What was made from an older thing is old itself: a new script makes the form old, a new form the slips. A step that came back with a fault is not sent again as it was: the same job gives the same fault; it stops there
and says so, and the rest of the chapter goes on. (A picture is drawn anew each time, so it has a second try.)

Nothing here lays a job, asks an AI or spends anything: ``agle`` says what could be laid, and only for what Navin has said yes to (``haan``); a chapter without his yes comes back as a plan. No subject is known here."""
from __future__ import annotations

import re
import statistics

SCHEMA = "bie.sutradhar/1"
KADAM = ("script", "soch", "slip", "tasveer", "film")
MAKER = {"script": "claude", "soch": "claude", "slip": "claude", "tasveer": "codex", "film": "claude"}      # whose belt it runs on: the two go side by side
MINUTE = {"script": 23.0, "soch": 4.0, "slip": 3.0, "tasveer": 2.0, "film": 24.0}      # where no run has been measured yet
BAAR = {"slip": 2, "tasveer": 2}                            # how often a step may be tried on one and the same thing
BANA = {"film": ("ok", "needs_fix")}             # a film always comes with a list of what it lacks; it is made all the same
VIDEO = re.compile(r"h\d+(?:-\d+)*[a-z]?$")
ID = re.compile(r"[^a-z0-9]+")


def heading(video: str) -> str:
    """h11-6c -> h11-6."""
    return re.sub(r"[a-z]$", "", video)


def kadam_ka(job: dict) -> str | None:
    """Which step a job is, None for one that is not on this way."""
    if job.get("section") != "studio":
        return None
    stage = job.get("stage")
    if stage in ("script", "chapter"):
        return "script"
    if stage == "tags":
        return "slip" if "khel" in str(job.get("videos") or "").split(",") else "soch"
    return stage if stage in ("tasveer", "film") else None


def _run(url) -> str:
    return str(url or "").rstrip("/").split("/")[-1]


class Haal:
    """What stands, read from the runs in the order they ended. A run: {"run": its folder's name, "job": the job, "status", "minutes", "summary": what it says of itself (films, khel)}."""

    def __init__(self, chapter: dict, runs: list, phir=()):
        self.chapter, self.runs = chapter, [r for r in runs if kadam_ka(r["job"]) and r["run"] not in phir]
        self.by = {r["run"]: r for r in self.runs}

    def ok(self, r: dict) -> bool:
        return r["status"] in BANA.get(kadam_ka(r["job"]), ("ok",))

    def videos(self, r: dict) -> list:
        """What a run is of: a picture is of what its slips are of."""
        said = [v for v in str(r["job"].get("videos") or "").split(",") if VIDEO.match(v)]
        up = self.by.get(_run(r["job"].get("from_run")))
        return said or (self.videos(up) if up and kadam_ka(r["job"]) == "tasveer" else [])

    def script(self, unit: str) -> str:
        """The newest script that has this heading: the chapter's own, or one in which its lines were changed since."""
        got = self.chapter["script"]
        for r in self.runs:
            if kadam_ka(r["job"]) == "script" and self.ok(r) and heading(unit) in [heading(v) for v in self.videos(r)] and self._ghar(r["run"]) == self._ghar(self.chapter["script"]):
                got = r["run"]
        return got

    def _ghar(self, run: str) -> str:
        """The first script a line of changed ones comes from: another chapter's (or a trial's) is none of ours."""
        for _ in range(60):
            up = self.by.get(run)
            nxt = _run(up["job"].get("from_run")) if up and kadam_ka(up["job"]) == "script" else ""
            if not nxt:
                return run
            run = nxt
        return run

    def mila(self, step: str, unit: str, se: dict) -> tuple:
        """(the newest good run of a step for this unit made from just these, [those that were tried on the same and came back])."""
        good, bad = None, []
        for r in self.runs:
            job = r["job"]
            if kadam_ka(job) != step or unit not in self.videos(r) or any(_run(job.get(k)) != v for k, v in se.items()):
                continue
            good, bad = (r, []) if self.ok(r) else (good, bad + [r])
        return good, bad

    def form(self, unit: str, script: str) -> tuple:
        """The newest form of what is to be seen in this script's lines; a slip's run that was given none wrote it on its way."""
        good, bad = self.mila("soch", unit, {"from_run": script})
        at = self.runs.index(good) if good else -1
        for r in self.runs[at + 1:]:
            if kadam_ka(r["job"]) == "slip" and not r["job"].get("chhaya") and unit in self.videos(r) and _run(r["job"].get("from_run")) == script and self.ok(r):
                good, bad = r, []
        return good, bad

    def kadi(self, step: str, unit: str, se: str, key: str) -> list:
        """The runs of a step that begin at ``se``, or at one that does: a try goes on from the one before it."""
        line, out = {se}, []
        for r in self.runs:
            if kadam_ka(r["job"]) == step and unit in self.videos(r) and _run(r["job"].get(key)) in line:
                line.add(r["run"])
                out.append(r)
        return out

    def slip(self, unit: str, soch: dict) -> tuple:
        """The slips of a form. Where a point came without its world they are written once more, and then the run with the most of them is taken."""
        tried = ([soch] if kadam_ka(soch["job"]) == "slip" else []) + self.kadi("slip", unit, soch["run"], "chhaya")
        good = [r for r in tried if self.ok(r)]
        drawn = [r for r in good if tasveer_chahiye(r) and self.tasveer(unit, r)[0]]
        if drawn:                                                    # one line has its picture already: it is gone on with, and no other begun
            return drawn[-1], []
        whole = [r for r in good if _kami(r) == 0]
        if whole or len(tried) >= BAAR["slip"] and good:
            return (whole or sorted(good, key=lambda r: -_kami(r)))[-1], []
        return None, tried

    def tasveer(self, unit: str, slip: dict) -> tuple:
        tried = self.kadi("tasveer", unit, slip["run"], "from_run")
        good = [r for r in tried if self.ok(r)]
        return (good[-1], []) if good else (None, tried)


def _kami(slip: dict) -> int:
    """How many teaching points of a slip's run have neither a world nor a word why they have none."""
    khel = (slip.get("summary") or {}).get("khel") or {}
    return max(0, int(khel.get("points") or 0) - int(khel.get("bane") or 0) - sum((khel.get("nahi") or {}).values()))


def tasveer_chahiye(slip: dict) -> bool:
    """Does any of its worlds wait for a picture of its own, a game's or one that all the heading's films share (``chitra_suchi``)?"""
    summary = slip.get("summary") or {}
    khel = summary.get("khel") or {}
    return any(khel.get(k) for k in ("dhaara", "jaal", "pehchaan", "sharir")) or bool((summary.get("chitra") or {}).get("pictures"))


def _job(chapter: dict, step: str, unit: str, taken: set, **more) -> dict:
    url = lambda run: chapter["runs"].rstrip("/") + "/" + run
    name = base = ID.sub("-", f"{chapter['naam']}-{step}-{unit}".lower()).strip("-")[:56]
    n = 2
    while name in taken:
        name, n = f"{base}-{n}", n + 1
    taken.add(name)
    out = {"job": "bie.vm-job/1", "id": name, "section": "studio", "stage": {"soch": "tags", "slip": "tags"}.get(step, step), "maker": MAKER[step], "course": chapter["course"], "language": chapter["language"], "max_inr": 1}
    for key in ("from_run", "chapter_map", "chhaya"):
        if more.get(key):
            out[key] = url(more.pop(key))
    return {**out, **{k: v for k, v in more.items() if v not in (None, "")}}


def ek(chapter: dict, haal: Haal, unit: str, bindu: list, taken: set) -> list:
    """One heading (or one part of it) as rows, one for each step that is still to be done, in their order: {"video", "kadam", "haal": "lagao" (it can be laid now), "ruka" (it came back, or its script is not there) or
    "baad" (after the one before it), "job"?, "kyun"?}. ``bindu``: its teaching points that have a game, once the form is there."""
    script = haal.script(unit)
    if not script:
        return [{"video": unit, "kadam": s, "haal": "ruka" if s == "script" else "baad", **({"kyun": "no script of this heading yet"} if s == "script" else {})} for s in KADAM]
    rows, base = [], {"from_run": script, "chapter_map": chapter.get("naksha") if chapter.get("naksha") != script else None}

    def aage(step, video, good, bad, **more):
        """The step's row when it is not done: laid, or stopped because the same thing came back already."""
        if good:
            return False
        if len(bad) >= BAAR.get(step, 1):
            rows.append({"video": video, "kadam": step, "haal": "ruka", "kyun": f"{bad[-1]['run']}: {bad[-1]['status']}; the same job would give the same: look at it first"})
        else:
            rows.append({"video": video, "kadam": step, "haal": "lagao", "job": _job(chapter, step, video, taken, **more)})
        return True

    def baaki(steps, videos=None):
        videos = videos or (chapter.get("films") or {}).get(unit) or [unit]
        return rows + [{"video": v, "kadam": s, "haal": "baad"} for s in steps for v in (videos if s == "film" else [unit])]

    soch, bad = haal.form(unit, script)
    if aage("soch", unit, soch, bad, videos=unit, effort="low", **base):
        return baaki(("slip", "tasveer", "film"))
    parts = [v for v in (soch.get("summary") or {}).get("films") or [] if v == unit or heading(v) == unit] or [unit]
    last = soch
    if bindu:
        slip, bad = haal.slip(unit, soch)
        if aage("slip", unit, slip, bad, videos=",".join([unit, "khel", *[b.rsplit("-", 1)[-1] for b in bindu]]), effort="low", chhaya=soch["run"], **base):
            return baaki(("tasveer", "film"), parts)
        last = slip
    if tasveer_chahiye(last):
        pic, bad = haal.tasveer(unit, last)
        if aage("tasveer", unit, pic, bad, from_run=last["run"]):
            return baaki(("film",), parts)
        last = pic
    for v in parts:
        aage("film", v, *haal.mila("film", v, {"from_run": script, "chhaya": last["run"]}), videos=v, chhaya=last["run"], **FILM, **({"mp4": True} if v in (chapter.get("mp4") or ()) else {}), **base)
    return rows


def agle(chapter: dict, runs: list, *, bindu=None, taken=(), chal=(), phir=()) -> dict:
    """What can be laid now. ``chapter``: {"naam": a short name for its jobs, "script": the run its script is in, "naksha": the run its map is in, "runs": where the runs lie, "course", "language", "units": its headings
    in order, "films"?: {unit: its films' names, where they are known before its form is}, "haan": {unit: the last step he has said yes to}, "mp4"?: the films of which he wants an MP4 too}. ``bindu``(run, unit): the teaching points of a form that have a game. ``taken``: job ids that are used. ``chal``: jobs that wait or run now. ``phir``: runs that
    came back for a cause that has been mended since: they count as if they had not been.
    {"jobs": those with his yes, one for each belt that is free, "rows": every step still to be done, "poore": the units that are done, "haan_chahiye": the units that could go on and have no yes}."""
    haal, taken = Haal(chapter, runs, phir), {r["job"].get("id") for r in runs} | set(taken) | {j.get("id") for j in chal}
    rows, poore, bina = [], [], []
    busy = {(v, kadam_ka(j)) for j in chal for v in str(j.get("videos") or "").split(",") if VIDEO.match(v)} | {("", _run(j.get("from_run"))) for j in chal if kadam_ka(j) == "tasveer"}
    for unit in chapter["units"]:
        script = haal.script(unit)
        soch = haal.form(unit, script)[0] if script else None
        mine = ek(chapter, haal, unit, list(bindu(soch["run"], unit) if bindu and soch else []), taken)
        yes = (chapter.get("haan") or {}).get(unit)
        for row in mine:
            if row["haal"] == "lagao" and ((row["video"], row["kadam"]) in busy or ("", _run(row["job"].get("from_run"))) in busy and row["kadam"] == "tasveer"):
                row["haal"] = "chal raha"
            elif row["haal"] == "lagao" and (not yes or KADAM.index(row["kadam"]) > KADAM.index(yes)):
                row["haal"] = "haan chahiye"
        rows += mine
        if not mine:
            poore.append(unit)
        elif any(r["haal"] == "haan chahiye" for r in mine):
            bina.append(unit)
    free = {"claude", "codex"} - {str(j.get("maker")) for j in chal}
    jobs = []
    for maker in sorted(free):                                       # what is nearest to its end goes first: a heading begun is finished before the next is begun
        mine = [r for r in rows if r["haal"] == "lagao" and r["job"]["maker"] == maker]
        if mine:
            jobs.append(max(mine, key=lambda r: KADAM.index(r["kadam"]))["job"])
    return {"schema": SCHEMA, "jobs": jobs, "rows": rows, "poore": poore, "haan_chahiye": bina}


FILM = {"form": "code", "review": False}                 # how a film is asked for: its lines' form by code, no second look by an AI. It is its HTML page; an MP4 only of those that chapter["mp4"] names (7.5 of the 22.4 minutes of job bi5-a)
MP4 = ("render mp4", "watch for mp4", "watch for tall mp4", "mp4", "tall mp4")


def minute(runs: list, last: int = 6) -> dict:
    """How long a step takes, that of the form for each of its films: the middle of its last good runs, else what is written above. A film that was asked for in another way (its form written by an AI, a second look) took
    three times as long and says nothing of these. The minutes of its MP4 are not counted: it is asked for one here and there."""
    out = {}
    for step in KADAM:
        took = [(float(r["minutes"]) - (sum(((r.get("summary") or {}).get("times") or {}).get(x) or 0 for x in MP4) if step == "film" else 0)) / (max(1, len((r.get("summary") or {}).get("films") or [])) if step == "soch" else 1) for r in runs if kadam_ka(r["job"]) == step and r["status"] in BANA.get(step, ("ok",)) and r.get("minutes")
                and (step != "soch" or (r.get("summary") or {}).get("films")) and (step != "film" or all(r["job"].get(k) == v for k, v in FILM.items()))]
        out[step] = round(statistics.median(took[-last:]), 1) if took else MINUTE[step]
    return out


def samay(rows: list, took: dict) -> dict:
    """How long all that is still to be done takes, with the two belts side by side: {"ghante": till the last one is done, "claude", "codex": the hours of each belt}. A stopped step counts as done once: it is an estimate of
    the machine's time, not of the time it lies waiting for a look."""
    belt, ready, own = {"claude": 0.0, "codex": 0.0}, {}, {"claude": 0.0, "codex": 0.0}
    films = {}
    for r in rows:
        if r["kadam"] == "film":
            films[heading(r["video"])] = films.get(heading(r["video"]), 0) + 1
    left = [(heading(r["video"]), r["kadam"]) for r in rows]
    while left:
        def start(x):
            return max(belt[MAKER[x[1]]], ready.get(x[0], 0.0))
        first = {u: next(KADAM.index(k) for v, k in left if v == u) for u, _ in left}
        now = min((x for x in left if KADAM.index(x[1]) == first[x[0]]), key=lambda x: (start(x), -KADAM.index(x[1])))
        a, m, long = start(now), MAKER[now[1]], took[now[1]] * (films.get(now[0], 1) if now[1] == "soch" else 1)
        belt[m] = a + long
        own[m] += long
        if now[1] != "film":                                         # its films wait for the picture, not for each other
            ready[now[0]] = belt[m]
        left.remove(now)
    return {"ghante": round(max(belt.values()) / 60, 1), **{m: round(v / 60, 1) for m, v in own.items()}}
