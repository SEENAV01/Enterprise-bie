"""Render a BIE film to MP4 frame by frame on the page's own clock (Navin, 10 December 2026, on the blind A/B of k17
beside Claude's demo: "film a has a better experience film b is neat and smooth ... thoda neat and smooth").

``film_watch`` plays the film in a browser at its real speed and records the screen. On the slow studio machine the
browser could not draw 25 pictures a second while a large picture was zoomed and moved, so the recording, laid out
again by the page's clock, showed each picture twice: k17's camera moved at 12.5 pictures a second (a whole-frame
change, then the same frame again: 1:50, 2:11, 2:31, 2:36), where the demo, recorded on a faster machine, changed
every frame. A recording is only as smooth as the machine that plays it.

This tool does not play the film. It runs the page's clock itself (Playwright's clock, as ``film_look`` does: timers,
animation frames and ``performance.now``; CSS animations set to the same film time), with the voice replaced by a wait
of the voice's own length, and takes the screen once every 1/25 film second: every frame of the MP4 is the page at its
own moment, however slow the machine. Each step runs the page's animation frames of those 40 ms as it would play them
(``run_for``), so the eased follows glide at their own speed. The sound is laid on as ``film_watch`` lays it (the voice
clips at the times the player started them, the sounds of its events, the music).

Two parts at once (Navin, 10 December 2026, 19:02: "kya isse film banne ka kaam slow to nhi ho jaaega"; k18's render
took 12.5 minutes where k17's recording took 6.9): the film is cut at the start of a shot near its middle that shows a
picture for the first time, and each half is rendered by its own browser at the same time. The second half begins with
the player's own jump to that shot (its ``show``, as its line list does) and is lined up on that shot's first line event, so no time is spent
running the clock through the first half; measured on b1's page, the jumped frame differs from the frame reached by
running the whole clock by under 2 levels in 255. If the two halves do not meet (their frames at the cut differ by more
than ``CUT_MAX``), the second half is rendered again from the start of the film, so the film is never wrong, only slower.

Out: OUT_DIR/film.mp4 and OUT_DIR/render.json (lines, events, seconds, frames, minutes, parts).

Usage: python tools/film_render.py FILM.html OUT_DIR [--fps 25] [--limit SECONDS] [--parts 1|2]
"""
from __future__ import annotations

import argparse
import base64
import json
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT))

FPS = 25
QUALITY = 92                # the screen as JPEG into ffmpeg; the MP4 is encoded once from these
CUT_MAX = 6.0               # mean difference (0-255) of the two halves' frames at the same moment above which it is redone
SEAM_FRAMES = 12            # that moment: this many frames after the cut (the line's own changes have begun in both)
SPLIT_AT = 0.5              # the share of the film the first half takes, the nearest fresh shot start to it
# an empty stage: job b3's MP4 (11 December 2026, rendered in two halves on the VM) showed 54 s of the plain stage colour
# where the dam and the thylakoid should have been (Navin found it at 1:40). Those frames' stage area had a grey spread of
# 0.5 (0-255); every frame with a picture in b2's and b3's MP4s was above 10.
EMPTY_SPREAD = 4.0
EMPTY_RUN_S = 1.5           # an empty stage longer than this is a fault (a fade between shots is shorter)
# two browsers at once only with this much memory free (MemAvailable, GiB): job b3's two halves on the VM lost the
# molecules, names and then the pictures of its first half, while the same page rendered whole here in two halves with
# about 7 GiB free; one browser (b2) rendered right on the VM
HALVES_MEMORY_GIB = 5.0


LOCK = "bie-film-render.lock"   # in the machine's temp folder: one render again at a time on the machine


class alone_on_machine:
    """A lock for the whole machine (``fcntl.flock`` on a file in its temp folder): what runs inside it runs while no
    other BIE render does its own again. Where there is no ``fcntl`` (not Linux) it does nothing."""

    def __enter__(self):
        import tempfile
        self.f = None
        try:
            import fcntl
            self.f = open(Path(tempfile.gettempdir()) / LOCK, "a+")
            fcntl.flock(self.f, fcntl.LOCK_EX)
        except (ImportError, OSError):
            self.f = None
        return self

    def __exit__(self, *exc):
        if self.f is not None:
            try:
                import fcntl
                fcntl.flock(self.f, fcntl.LOCK_UN)
            finally:
                self.f.close()
        return False


def memory_free_gib() -> float | None:
    """MemAvailable from /proc/meminfo in GiB, or None where there is none."""
    try:
        for line in Path("/proc/meminfo").read_text().splitlines():
            if line.startswith("MemAvailable:"):
                return round(int(line.split()[1]) / 1024 / 1024, 2)
    except (OSError, ValueError, IndexError):
        return None
    return None


def _step_js() -> str:
    """CSS animations to the film time, then the player's state: the clock, whether it plays, and its last line event."""
    import film_look
    return ("() => { (" + film_look.ANIM_JS + ")(); const s = window.BIEFilm.state(), e = window.BIEFilm.events; "
            "let last = null; for (let j = e.length - 1; j >= 0; j--) if (e[j].kind === 'line') { last = e[j]; break; } "
            "return {t: performance.now(), nabz: typeof nabz === 'undefined' ? null : nabz, playing: s.playing, last: last && {shot: last.shot, k: last.k, t: last.t}}; }")


# the pictures decoded again before a frame is taken: at every new shot and once a second. On the VM a page's pictures
# were dropped from Chromium's decoded-image memory while the clock stood still, and frames were taken before they came
# back: job w10a-film-122a (22 December 2026) showed the plain stage in 13 stretches, and again when rendered alone,
# while the same page rendered here, and its frames in film_look, showed every picture
DECODE = "img, image"       # (``film_look.tasveerein_kholo``)
DECODE_EVERY = 25           # frames (one second at 25 fps)


# One drawing for each picture taken. The page's clock gives an animation frame every 16 ms, so each picture of the MP4 (every
# 40 ms) was drawn two or three times and all but the last thrown away: more than half of a frame's time (measured on film
# 11.6c, 31 December 2026). Here a frame is asked for at the picture's own moment and at no other. The page's timers (when
# a line begins, when a word comes) keep their own milliseconds; what glides goes by the time that has passed (``piche`` in
# studio_player.html).
FRAME_JS = """([t0, step]) => { const kal = window.setTimeout.bind(window), band = window.clearTimeout.bind(window);
  window.requestAnimationFrame = f => { const now = performance.now(), past = (((now - t0) % step) + step) % step;
    return kal(() => f(performance.now()), Math.max(1, step - past)); };
  window.cancelAnimationFrame = id => band(id); }"""


# A picture made when it is asked for (31 December 2026). A screenshot asks the browser to lay out, draw and hand over a
# picture beside those it makes for its own screen; with the browser's frames under our own hand it makes one picture for
# each we take and none between. The pictures are the same to the last pixel (compared on film 11.6c); a browser without it
# takes screenshots as before (``Tasveer``).
APNE_FRAME = ["--enable-begin-frame-control", "--run-all-compositor-stages-before-draw", "--disable-new-content-rendering-timeout"]


class Tasveer:
    """The page's picture at this moment, as JPEG bytes: the browser's own frame made for it where the browser can
    (``apna``), else a screenshot. A frame in which nothing changed hands over no picture: it is the last one."""

    def __init__(self, cdp, apna: bool):
        self.cdp, self.apna, self.last = cdp, apna, b""

    def lo(self) -> bytes:
        how = {"format": "jpeg", "quality": QUALITY, "optimizeForSpeed": True}
        for _ in range(20 if self.apna else 0):       # a page's first frames may come before it is laid out and hand over nothing: asked again, for a screenshot waits for a frame that nobody else makes
            got = self.cdp.send("HeadlessExperimental.beginFrame", {"screenshot": how}).get("screenshotData")
            if got:
                self.last = base64.b64decode(got)
            if self.last:
                return self.last
            time.sleep(0.05)
        self.last = base64.b64decode(self.cdp.send("Page.captureScreenshot", how)["data"])
        return self.last


def apne_frame_chalte(p, view: dict) -> bool:
    """Whether this machine's browser makes its frames on our word: tried on an empty page, so that a film is never the
    first to find out."""
    browser = None
    try:
        browser = p.chromium.launch(args=APNE_FRAME)
        tab = browser.new_context(viewport=view).new_page()
        tab.set_default_timeout(15000)
        tab.set_content("<body style='background:#246'>")
        cdp = tab.context.new_cdp_session(tab)
        cdp.send("HeadlessExperimental.enable")
        for _ in range(8):                            # the first frame may come before the page is laid out, and hands over no picture: once in four on two browsers at once, and that film was taken with screenshots, half as fast (1 January 2027)
            if cdp.send("HeadlessExperimental.beginFrame", {"screenshot": {"format": "jpeg"}}).get("screenshotData"):
                return True
            time.sleep(0.1)
        return False
    except Exception:  # noqa: BLE001 - any browser that cannot do it takes screenshots
        return False
    finally:
        if browser is not None:
            browser.close()


def line_starts(events: list, t0: float) -> list:
    """The player's line events from the play on, once each (play() announces the first line twice)."""
    starts = []
    for e in events:
        if e.get("kind") == "line" and e.get("t", 0) >= t0 - 1 and not (
                starts and (starts[-1]["shot"], starts[-1]["k"]) == (e.get("shot"), e.get("k"))):
            starts.append(e)
    return starts


def lines_of(events: list, t0: float, end_s: float) -> list:
    """[{n, shot, k, start, end}] in film seconds from the play, the shot by its id as the watcher's report has it."""
    starts = line_starts(events, t0)
    sec = lambda t: (t - t0) / 1000
    ends = [sec(starts[i + 1]["t"]) for i in range(len(starts) - 1)] + [end_s]
    return [{"n": n, "shot_index": e.get("shot"), "k": e.get("k"), "start": round(max(0.0, sec(e["t"])), 3),
             "end": round(end, 3)} for n, (e, end) in enumerate(zip(starts, ends), 1)]


def encoder(target: Path, fps: int) -> subprocess.Popen:
    """ffmpeg reading JPEG frames on its input, writing an H.264 video without sound."""
    return subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(fps), "-c:v", "mjpeg",
                             "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                             str(target)], stdin=subprocess.PIPE)


def _chabi(shot: dict):
    """The picture that a shot is on, by which its return is known; None for a world that is told (``ghatna``: a chain, molecules, a
    count): each of its frames is made from the film's time alone, and nothing of it is remembered."""
    return None if shot.get("ghatna") else shot.get("img") or shot.get("svg") or shot.get("id")


def _lambai(shot: dict) -> float:
    return sum(float(s.get("dur") or 0) + float(s.get("after") or 0) for s in shot.get("sentences") or [])


def lautte(data: dict, cut: tuple) -> list:
    """The shots before a cut whose picture comes again after it. A return keeps what the player remembers of its picture, the names
    earlier lines left on it, and the second half's browser never saw them (job b6c, 11 December 2026, cut at S5: "proton
    gradient" was gone on S8, "neeche ka paani = stroma" on S9): these are shown to it first, with no picture taken."""
    keys = [_chabi(s) for s in data.get("shots") or []]
    return [i for i in range(cut[0]) if keys[i] is not None and keys[i] in keys[cut[0]:]]


def pehle_se(data: dict, cut: tuple) -> tuple:
    """The line from which the second half's browser plays on into the cut, with no picture taken: the one before it in a told world,
    the whole shot before it where a painted picture goes over into the next. So the change from one picture to the next is in
    the MP4 as the player makes it, and not a jump."""
    i, k = cut
    if k:
        return i, k - 1
    shot = data["shots"][i - 1]
    return (i - 1, 0) if _chabi(shot) is not None else (i - 1, max(0, len(shot.get("sentences") or []) - 1))


def split_shot(data: dict, share: float = SPLIT_AT) -> tuple | None:
    """Where to cut the film: (shot, line), nearest to ``share`` of it by the lines' voice and silences; None when it is too short to be
    worth two browsers, or stands on one painted picture from end to end. A painted picture is cut only before its first line; a
    told world at any line of it. Of two places alike the one before which fewer pictures have to be shown again
    (``lautte``). Until 1 January 2027 a film was cut only where no earlier picture came again: 20 of 43 films had no such place, a film told on
    one world among them, whose MP4 took 10.5 of its job's 16.8 minutes in one browser of two cores (bi9-d)."""
    shots, rows, at = data.get("shots") or [], [], 0.0
    for i, shot in enumerate(shots):
        for k, s in enumerate(shot.get("sentences") or []):
            rows.append((at, i, k))
            at += float(s.get("dur") or 0) + float(s.get("after") or 0)
    if at < 60:
        return None
    best = None
    for start, i, k in rows[1:]:
        if k and _chabi(shots[i]) is not None or not 0.2 <= start / at <= 0.8:
            continue
        far = abs(start / at - share) + 0.25 * sum(_lambai(shots[j]) for j in {*lautte(data, (i, k)), *([i - 1] if not k and _chabi(shots[i - 1]) is not None else [])}) / at      # what is shown again costs a part of its time
        if best is None or far < best[0] - 1e-9:
            best = (far, i, k)
    return best and best[1:]


def _nishan(cut: tuple) -> str:
    """A cut's name in the files and on the command line: "3" for a shot's first line, "3.4" for its fifth."""
    return f"{cut[0]}.{cut[1]}" if cut[1] else str(cut[0])


def _kaat(text) -> tuple:
    """The cut that a name says."""
    shot, _, line = str(text).partition(".")
    return int(shot), int(line or 0)


def empty_stretches(video: Path, every: float = 0.5) -> list:
    """Where a video shows only the plain stage (no picture): [[start s, end s], ...] of runs longer than EMPTY_RUN_S,
    from frames every ``every`` seconds, 160 x 90 grey, the stage area above the subtitle band."""
    w, h, stage = 160, 90, 68
    done = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-vf", f"fps={1 / every:g},scale={w}:{h},format=gray",
                           "-f", "rawvideo", "-"], capture_output=True, check=False)
    data, size = done.stdout, w * h
    runs, start = [], None
    count = len(data) // size
    for i in range(count + 1):
        empty = False
        if i < count:
            px = data[i * size:i * size + w * stage]
            mean = sum(px) / len(px)
            spread = (sum((v - mean) ** 2 for v in px) / len(px)) ** 0.5
            empty = spread < EMPTY_SPREAD
        if empty and start is None:
            start = i * every
        elif not empty and start is not None:
            if i * every - start > EMPTY_RUN_S:
                runs.append([round(start, 1), round(i * every, 1)])
            start = None
    return runs


KHADA_MS = 4000             # film time without a beat of the player's drawing loop before its page is taken to stand still (its own watch starts the loop again after 1.5 s)
RUKA_PEHLA, RUKA = 240.0, 60.0      # seconds without a picture before a browser is taken to stand still: up to the first one, and after it


class Khada(RuntimeError):
    """The film's page stood still while its clock went on: its words come and nothing of it is drawn."""


class Pahra:
    """A watch on the browser while the film is taken: when no picture has come for ``ruka`` seconds, the browser that this
    process started is ended, so that the call that waits for it returns with an error (a browser's own calls have no time
    limit: one that stood still held its job, and every job behind it, for the two hours that the whole render may take)."""

    def __init__(self, pehla: float = RUKA_PEHLA, ruka: float = RUKA):
        import threading
        self.hadd, self.ruka, self.at, self.fired, self.band = pehla, ruka, time.monotonic(), False, threading.Event()
        self.kaam, self.ginti = "the browser to start", 0      # what is waited for now, and how many pictures have come: said when it stood still
        self.dhaaga = threading.Thread(target=self._dekho, daemon=True)

    def tasveer(self) -> None:
        self.at, self.hadd, self.ginti = time.monotonic(), self.ruka, self.ginti + 1

    def _dekho(self) -> None:
        while not self.band.wait(1.0):
            if time.monotonic() - self.at > self.hadd:
                self.fired = True
                _band_karo()
                return

    def __enter__(self):
        self.dhaaga.start()
        return self

    def __exit__(self, *exc):
        self.band.set()
        return False


def _band_karo() -> int:
    """The browsers that this process started, ended; how many programs that were."""
    import os
    import signal
    rows = [line.split(None, 2) for line in subprocess.run(["ps", "-eo", "pid,ppid,args"], capture_output=True, text=True).stdout.splitlines()[1:]]
    mine, grew = {os.getpid()}, True
    while grew:
        more = {int(pid) for pid, parent, *_ in rows if int(parent) in mine} - mine
        mine, grew = mine | more, bool(more)
    ended = 0
    for pid, _, args in (row for row in rows if len(row) == 3):
        if int(pid) in mine and int(pid) != os.getpid() and "chrom" in args.split()[0].lower():
            try:
                os.kill(int(pid), signal.SIGKILL)
                ended += 1
            except (ProcessLookupError, PermissionError):
                pass
    return ended


def render(page: Path, out: Path, fps: int = FPS, limit_s: float = 3600.0, parts: int | None = None) -> dict:
    """The film rendered frame by frame on its own clock into out/film.mp4, with its sound; in two halves at once
    when the machine has two cores and the film a fresh shot near its middle (``parts`` 1 forces one browser)."""
    import os
    import film_watch
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    started = time.time()
    cut = None
    free = memory_free_gib()
    two = (os.cpu_count() or 1) >= 2 and (free is None or free >= HALVES_MEMORY_GIB)
    if (parts or (2 if two else 1)) >= 2:
        import film_watch as _fw
        cut = split_shot(_fw.film_data(Path(page).read_text(encoding="utf-8")))
    if cut is None:
        whole = render_part(page, out / "silent.mp4", fps=fps, limit_s=limit_s)
        report = _report(fps, [whole], [out / "silent.mp4"], out)
    else:
        halves = _two_halves(page, out, cut, fps, limit_s)
        report = _report(fps, halves["parts"], halves["videos"], out)
        report["parts"] = halves["note"]
        empty = empty_stretches(out / "silent.mp4")
        if empty:
            # a half lost its pictures (job b3): the whole film again in one browser, and the report says why
            whole = render_part(page, out / "silent.mp4", fps=fps, limit_s=limit_s)
            report = _report(fps, [whole], [out / "silent.mp4"], out)
            report["parts"] = f"redone in one browser: the two halves showed an empty stage at {empty}"
    report["empty"] = empty_stretches(out / "silent.mp4")     # what the MP4 still shows empty: a fault for the run
    if report["empty"]:
        # one browser lost its pictures too (job w6b-film-126b, 21 December 2026: the stage empty from 24.5 s to the
        # end, while the machine's other worker built and rendered its own film): once more, alone on the machine
        lost = report["empty"]
        with alone_on_machine():
            again_free = memory_free_gib()
            whole = render_part(page, out / "silent.mp4", fps=fps, limit_s=limit_s)
        report = dict(_report(fps, [whole], [out / "silent.mp4"], out), parts=report.get("parts"))
        report["again"] = {"empty_before": lost, "memory_free_gib": again_free}
        report["empty"] = empty_stretches(out / "silent.mp4")
    report["memory_free_gib"] = free
    report["mp4"] = str(film_watch.mp4(page, {"video": str(out / "silent.mp4"), "clock": {}, "copy": True}, report, out, "film.mp4"))
    (out / "silent.mp4").unlink(missing_ok=True)
    report["minutes"] = round((time.time() - started) / 60, 2)
    (out / "render.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    return report


def _two_halves(page: Path, out: Path, cut: tuple, fps: int, limit_s: float) -> dict:
    """Each half in its own process and browser, at the same time; the second half again from the film's start when
    the two do not meet at the cut."""
    folder, cut = out / "parts", _nishan(cut)
    folder.mkdir(exist_ok=True)
    me = [sys.executable, "-B", str(Path(__file__).resolve()), str(page), str(folder), "--fps", str(fps),
          "--limit", str(limit_s)]
    jobs = [subprocess.Popen(me + ["--part", f"0:{cut}"]), subprocess.Popen(me + ["--part", f"{cut}:"])]
    if any(j.wait() for j in jobs):
        raise RuntimeError("a half of the film could not be rendered")
    first = json.loads((folder / "part-0.json").read_text(encoding="utf-8"))
    second = json.loads((folder / f"part-{cut}.json").read_text(encoding="utf-8"))
    gap = _seam(folder / "seam-0.jpg", folder / f"seam-{cut}.jpg")
    note = {"cut_at_shot": cut, "seam": round(gap, 2), "redone": False,
            "minutes": [first.get("minutes"), second.get("minutes")]}
    if gap > CUT_MAX:                       # the jump did not land where the film was: the second half the slow way
        if subprocess.run(me + ["--part", f"{cut}:", "--from-start"]).returncode:
            raise RuntimeError("the second half could not be rendered again")
        second = json.loads((folder / f"part-{cut}.json").read_text(encoding="utf-8"))
        note.update(redone=True, seam_after=round(_seam(folder / "seam-0.jpg", folder / f"seam-{cut}.jpg"), 2))
    return {"parts": [first, second], "videos": [folder / "part-0.mp4", folder / f"part-{cut}.mp4"], "note": note}


def _seam(a: Path, b: Path) -> float:
    """How far apart the two halves are at the same film moment, SEAM_FRAMES after the cut (mean, 0-255): the first
    half renders that far past the cut for this frame only."""
    from PIL import Image, ImageChops, ImageStat
    if not (a.exists() and b.exists()):
        return 255.0
    one, two = Image.open(a).convert("RGB"), Image.open(b).convert("RGB")
    if one.size != two.size:
        return 255.0
    return sum(ImageStat.Stat(ImageChops.difference(one, two)).mean) / 3


def _report(fps: int, parts: list, videos: list, out: Path) -> dict:
    """The halves joined: their frames into out/silent.mp4, their line events on one film clock."""
    silent = out / "silent.mp4"
    if len(videos) > 1:
        listing = out / "parts" / "list.txt"
        listing.write_text("".join(f"file '{Path(v).resolve()}'\n" for v in videos), encoding="utf-8")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(listing), "-c", "copy",
                        str(silent)], check=True)
    events, offset, frames, ids = [], 0.0, 0, parts[0]["ids"]
    for part in parts:
        events += [dict(e, t=e["t"] + offset * 1000) for e in part["events"]]
        offset += part["frames"] / fps
        frames += part["frames"]
    seconds = frames / fps
    lines = lines_of(events, 0.0, seconds)
    for line in lines:
        i = line.pop("shot_index")
        line["shot"] = ids[i] if i is not None and 0 <= i < len(ids) else "?"
    return {"how": "film_render: the page's own clock, one screen every 1/%d s" % fps, "fps": fps,
            "apne_frame": all(part.get("apne_frame") for part in parts), **({"galti": list(dict.fromkeys(g for part in parts for g in part.get("galti") or []))} if any(part.get("galti") for part in parts) else {}), **({"atka": [part["atka"] for part in parts if part.get("atka")]} if any(part.get("atka") for part in parts) else {}),
            "seconds": round(seconds, 3), "frames": frames, "film_start": 0.0, "lines": lines,
            "events": [dict(e, t=round(e["t"] / 1000, 3)) for e in events if e.get("t", 0) >= 0]}


def render_part(page: Path, target: Path, fps: int = FPS, limit_s: float = 3600.0, start: tuple = (0, 0),
                stop: tuple | None = None, from_start: bool = False) -> dict:
    """Frames of the film from ``start`` (a shot and a line of it) until ``stop`` (or the end) into
    ``target``; the events in ms from the first frame. The film's first line starts with play(); another with the player's own
    jump (``show``), or, ``from_start``, by running the clock from the film's start to it. A browser that stands still is
    ended (``Pahra``) and the part taken once more with screenshots; one that stands still then too is an error."""
    kyun = ""
    for bina in (False, True):
        with Pahra() as pahra:
            try:
                got = _render_part(page, target, fps, limit_s, start, stop, from_start, pahra, bina)
                return dict(got, atka=f"{kyun}; taken again with screenshots") if kyun else got
            except Exception as exc:
                if not (pahra.fired or isinstance(exc, Khada)):
                    raise
                kyun = str(exc) if isinstance(exc, Khada) else f"the browser stood still for {pahra.hadd:g} s after {pahra.ginti} pictures, waiting for {pahra.kaam}"
                if bina:
                    raise RuntimeError(f"{kyun}, with screenshots too") from exc


def _render_part(page: Path, target: Path, fps: int, limit_s: float, start: tuple, stop: tuple | None, from_start: bool, pahra: Pahra, bina: bool) -> dict:
    from playwright.sync_api import sync_playwright
    import film_look
    import film_watch
    step_ms = 1000 / fps
    frames, began = 0, time.time()
    beech = tuple(start) != (0, 0)            # not the film's first line: the page is taken there
    seam = Path(target).with_name(f"seam-{_nishan(start)}.jpg")
    seam.unlink(missing_ok=True)
    with sync_playwright() as p:
        apna = not bina and apne_frame_chalte(p, film_look.VIEW)
        browser = p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required", *(APNE_FRAME if apna else [])])
        pahra.kaam = "the page to open"
        made = {}

        def haath(ctx, tab):                          # the browser's frames under our hand, for this page
            cdp = ctx.new_cdp_session(tab)
            if apna:
                cdp.send("HeadlessExperimental.enable")
            made["tasveer"] = Tasveer(cdp, apna)
            return made["tasveer"].lo if apna else None
        ctx, tab = film_look.khol(browser, page, frame=haath)
        pahra.kaam = "the film to come to this part"
        tasveer, STEP_JS = made["tasveer"], _step_js()
        tab.evaluate("() => window.BIEFilm.play()")
        if beech:
            jump = "([i, k]) => { stop(); show(i, k); if (!playing) document.getElementById('play').click(); }"
            if not from_start:                        # the pictures that come again, then the player's own jump to the line before, playing on into this one
                data = film_watch.film_data(Path(page).read_text(encoding="utf-8"))
                se = pehle_se(data, tuple(start))
                for i in (i for i in lautte(data, tuple(start)) if i != se[0]):
                    tab.evaluate(jump, [i, 0])
                    state, aaya = tab.evaluate(STEP_JS), False
                    while state["playing"] and not (aaya and state["last"]["shot"] != i):      # until its last line is over
                        aaya = aaya or bool(state["last"] and state["last"]["shot"] == i)
                        tab.clock.run_for(200)
                        state = tab.evaluate(STEP_JS)
                tab.evaluate(jump, list(se))
            state = tab.evaluate(STEP_JS)
            while not (state["last"] and (state["last"]["shot"], state["last"]["k"]) == tuple(start)):
                tab.clock.run_for(20)
                state = tab.evaluate(STEP_JS)
                if not state["playing"]:
                    raise RuntimeError(f"the film ended before {_nishan(start)}")
            t0 = state["last"]["t"]                   # lined up on the shot's first line, as the first half ends
        else:
            t0 = tab.evaluate("() => performance.now()")
        enc = encoder(target, fps)
        film_t, done = (tab.evaluate("() => performance.now()") - t0) / 1000, False
        now = t0 + film_t * 1000
        if step_ms == int(step_ms):
            tab.evaluate(FRAME_JS, [t0, step_ms])
        try:
            tab.evaluate(film_look.ANIM_JS)
            seen_shot, state = -1, tab.evaluate(STEP_JS)
            while film_t < limit_s and not done:
                this_shot = state["last"]["shot"] if state.get("last") else None
                if this_shot != seen_shot or frames % DECODE_EVERY == 0:
                    pahra.kaam = "the stage's pictures to be decoded"
                    film_look.tasveerein_kholo(tab, DECODE, tasveer.lo if apna else None)      # every picture of the stage decoded before its frame is taken
                    seen_shot = this_shot
                pahra.kaam = "the browser's picture"
                shot = tasveer.lo()
                enc.stdin.write(shot)
                pahra.tasveer()
                if beech and frames == SEAM_FRAMES:
                    seam.write_bytes(shot)            # the moment the first half also takes
                frames += 1
                # the clock moves exactly one frame: frame k shows the page at k/fps seconds after the play
                goal = t0 + frames * step_ms
                pahra.kaam = "the page's clock to move on by one picture"
                if goal > now:
                    tab.clock.run_for(int(round(goal - now)) or 1)
                state = tab.evaluate(STEP_JS)         # CSS animations to the new film time, and the player's state
                now, film_t = state["t"], (state["t"] - t0) / 1000
                if state.get("nabz") is not None and now - state["nabz"] > KHADA_MS:
                    raise Khada(f"the page's drawing loop stood still at {film_t:.1f} s of the film")
                done = not state["playing"] and film_t > 3
                last = state["last"]
                if stop is not None and last and (last["shot"], last["k"]) == tuple(stop) and last["t"] <= now:
                    done = True                       # the second half starts here
                    # the same moment the second half takes SEAM_FRAMES after its start, on this half's clock
                    goal = last["t"] + SEAM_FRAMES * step_ms
                    if goal > now:
                        tab.clock.run_for(int(round(goal - now)) or 1)
                    tab.evaluate(STEP_JS)
                    seam.write_bytes(tasveer.lo())
        finally:
            enc.stdin.close()
            enc.wait()
        events, galti = tab.evaluate("() => window.BIEFilm.events"), tab.evaluate("() => window.BIEGalti || []")
        ids = tab.evaluate("() => F.shots.map(s => s.id)")
        ctx.close()
        browser.close()
    if enc.returncode:
        raise RuntimeError("ffmpeg could not write the frames")
    end = t0 + frames * step_ms
    kept = [dict(e, t=e["t"] - t0) for e in events if t0 - 1 <= e.get("t", 0) < end]
    if beech:          # the jump's own play and first lines are not the film's: its shot's first line stands at 0
        kept = [e for e in kept if e.get("kind") != "play" and not (
            e.get("kind") == "line" and (e.get("shot"), e.get("k")) != tuple(start) and e["t"] < 1)]
    return {"frames": frames, "events": kept, "ids": ids, "start": list(start), "stop": stop and list(stop), "apne_frame": apna, **({"galti": galti} if galti else {}),
            "minutes": round((time.time() - began) / 60, 2)}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("page", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--fps", type=int, default=FPS)
    ap.add_argument("--limit", type=float, default=3600.0, help="stop after this many film seconds")
    ap.add_argument("--parts", type=int, default=None, help="1: one browser; 2: two halves at once (the default "
                    "on a machine with two cores)")
    ap.add_argument("--part", default="", help=argparse.SUPPRESS)          # START:STOP, one half (``_two_halves``)
    ap.add_argument("--from-start", action="store_true", help=argparse.SUPPRESS)
    a = ap.parse_args(argv)
    if a.part:
        start, _, stop = a.part.partition(":")
        a.out.mkdir(parents=True, exist_ok=True)
        got = render_part(a.page, a.out / f"part-{start}.mp4", a.fps, a.limit, start=_kaat(start),
                          stop=_kaat(stop) if stop else None, from_start=a.from_start)
        (a.out / f"part-{start}.json").write_text(json.dumps(got, ensure_ascii=False), encoding="utf-8")
        return 0
    report = render(a.page, a.out, a.fps, a.limit, parts=a.parts)
    print(json.dumps({k: report[k] for k in ("seconds", "frames", "minutes", "mp4")}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    import istemal                       # what ran, for BIE's istemal register, when a VM job started this program
    raise SystemExit(istemal.traced(main))
