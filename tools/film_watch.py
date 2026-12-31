"""Watch a BIE film the way a learner does, then make it an MP4 (Navin, 2 December 2026: "mere batane ki bajaye tum khud
video dekho"; Claude's own viewing of the v2 film of 11.6.3a found, by playing it whole, faults that three stills per line
had missed: a hydrogen that stayed whole beside its proton, a ball that floated uphill on its own, a cut question card).

1. ``record``: the film page opens full screen (``#cinema``) in a headless browser (Playwright, Apache-2.0), plays from
   the start and is recorded as video; the player's events (each line's start, meetings, words, water, sounds) and a
   check of the screen four times a second (text outside the frame or under the subtitle, a moving part gone see-through)
   are kept.
2. ``align``: the recording laid out again by the page's clock, which every frame carries in a strip at its top (job
   cf1r: on a slow machine the recording ran up to 35 s behind the page), so each picture sits at its own moment.
3. ``check``: per line, how much of it the screen moves and its longest still stretch, from the recording (ffmpeg).
4. ``mp4``: the recording cut to the film, with its sound (``bie.brain.film_sound``: the voice clips at their times, the
   events' sounds and a soft music bed by the shots' moods), as H.264 + AAC.

Usage: python tools/film_watch.py FILM.html OUT_DIR [--no-mp4]. Writes OUT_DIR/watch.json and OUT_DIR/film.mp4.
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
sys.path.insert(0, str(ROOT))

# what the subtitle covers: a name, a big word or a sketch's text whose box meets the subtitle's own box (the brain test of
# 3 December 2026: the VM Claude found by eye that the bottom ~12 % of a picture sits under the subtitle; film B lost its
# OXIDATION OF WATER, its ATP's label, its wedge and three names there)
UNDER_JS = """() => { const sub = document.getElementById('sub'); if (!sub || !(sub.textContent || '').trim()) return [];
    const S = sub.getBoundingClientRect(); if (!S.width || !S.height) return []; const out = [];
    document.querySelectorAll('#stage .pin,#stage .qcard,#stage .bigw,#stage .flab,#stage .came,#stage .skt').forEach(e => {
        const r = e.getBoundingClientRect(), cs = getComputedStyle(e);
        if (!r.width || cs.visibility === 'hidden' || +cs.opacity < .2) return;
        const w = Math.min(r.right, S.right) - Math.max(r.left, S.left), h = Math.min(r.bottom, S.bottom) - Math.max(r.top, S.top);
        if (w > 2 && h > 2 && w * h > 0.3 * r.width * r.height) out.push((e.textContent || '').trim().slice(0, 40)); });
    return out; }"""
STILL_S = 3.5            # a line whose screen stays still this long is reported (the v2 film: 10.6 s on line 35)
VIEW = {"width": 1280, "height": 720}
TALL = {"width": 720, "height": 1280}     # a phone held upright: tall.html, the whole picture above and close up below
# The clock strip (job cf1r, 3 December 2026): on the slow studio machine the browser's recording ran behind the page's
# own clock, 1.5 s at line 2 and 35 s by line 44, so the MP4's pictures lagged its voice and lines 45-48 fell off its
# end. One flash at the start cannot see that. Now every frame carries the page's clock: a strip of CELLS black or white
# cells over the top CLOCK_ROWS rows (first cell white, last black, the 30 between the milliseconds of performance.now()),
# painted each animation frame; the recording is then laid out again by the clock it shows, so a picture always sits at
# its own moment, and the strip is covered by the row below it (ffmpeg fillborders, smear).
CLOCK_ROWS, CELLS, FPS = 8, 32, 25
MIN_READ = 0.8           # below this share of readable frames the clock is not trusted (the flash is used, reported)
MIN_FPS = 10             # fewer different pictures a second than this is a choppy film (reported)
CLOCK_JS = """() => { const w = window.innerWidth, n = %d, rows = %d, s = document.createElement('div'), cells = [];
    s.id = 'bie-clock'; s.style.cssText = 'position:fixed;left:0;top:0;display:flex;pointer-events:none;z-index:2147483647';
    for (let i = 0; i < n; i++) { const c = document.createElement('i');
        c.style.cssText = 'display:block;height:' + rows + 'px;width:' + (w / n) + 'px;background:#000'; s.appendChild(c); cells.push(c); }
    document.documentElement.appendChild(s);
    const draw = () => { const v = Math.round(performance.now()) & 0x3fffffff; cells[0].style.background = '#fff';
        for (let b = 0; b < n - 2; b++) cells[1 + b].style.background = ((v >> (n - 3 - b)) & 1) ? '#fff' : '#000';
        requestAnimationFrame(draw); };
    requestAnimationFrame(draw); }""" % (CELLS, CLOCK_ROWS)


def film_data(page_text: str) -> dict:
    start = page_text.index("const F=") + len("const F=")
    return json.loads(page_text[start:page_text.index(";const NS=", start)])


def record(page: Path, out: Path, *, limit_s: float = 900, tall: Path | None = None) -> dict:
    """Play the film whole and record it; returns {video, mark (video s of the flash), mark_t (page ms), events, audits,
    ended (page ms)}. With ``tall`` (the film's tall.html, every screen, 9 December 2026) that page is recorded at a phone
    held upright; it shows the film page twice and answers the same calls."""
    view = TALL if tall else VIEW
    from playwright.sync_api import sync_playwright
    out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
        ctx = browser.new_context(viewport=view, record_video_dir=str(out), record_video_size=view)
        tab = ctx.new_page()
        tab.goto(tall.resolve().as_uri() + "#autoplay" if tall else page.resolve().as_uri() + "#cinema")
        # a big film (round four: 29 MB of pictures) is still decoding when it opens; the flash waits for every picture
        tab.wait_for_function("document.readyState === 'complete' && !!window.BIEFilm && "
                              "(!window.BIEFilm.ready || window.BIEFilm.ready())", timeout=120000)
        tab.evaluate("() => Promise.all([...document.images].map(i => i.decode ? i.decode().catch(() => 0) : 0))")
        tab.evaluate(CLOCK_JS)
        tab.wait_for_timeout(2500)
        # a white flash ties the page's clock to the video's: its first white frame is mark_t in the page, read when the
        # frame with the flash is drawn (round four: read before the paint, the clock ran 3.3 s ahead of the video and the
        # MP4's voice ran ahead of its pictures)
        mark_t = tab.evaluate("""() => new Promise(done => { const d = document.createElement('div');
            d.style.cssText = 'position:fixed;inset:0;background:#ff00ff;z-index:99999'; document.body.appendChild(d);
            requestAnimationFrame(() => { const t = performance.now(); setTimeout(() => d.remove(), 600); done(t); }); })""")
        tab.wait_for_timeout(1200)
        tab.evaluate("() => window.BIEFilm.play()")
        audits, t0 = [], time.time()
        while time.time() - t0 < limit_s:
            row = tab.evaluate("""() => { const s = window.BIEFilm.state(), a = window.BIEFilm.audit();
                return {t: performance.now(), shot: s.shot, k: s.sentence, playing: s.playing, outside: a.outside, ghost: a.ghost,
                        under: (""" + UNDER_JS + """)()}; }""")
            audits.append(row)
            if not row["playing"] and time.time() - t0 > 5:
                break
            tab.wait_for_timeout(250)
        tab.wait_for_timeout(1200)
        events = tab.evaluate("() => window.BIEFilm.events")
        ended = tab.evaluate("() => performance.now()")
        video = tab.video.path()
        ctx.close()
        browser.close()
    return {"video": str(video), "mark_t": mark_t, "events": events, "audits": audits, "ended": ended,
            "mark": flash_at(Path(video)), "view": dict(view)}


def flash_at(video: Path) -> float:
    """The video second of the first magenta frame (the flash). Magenta, not white: a page still loading is white, and
    a white flash was once found in the blank page before it, so the MP4's voice ran 2.7 s ahead of its pictures."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-t", "40", "-vf", "fps=25,scale=32:18,format=rgb24",
                          "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    size = 32 * 18 * 3
    for i in range(len(raw) // size):
        frame = raw[i * size:(i + 1) * size]
        r, g, b = (sum(frame[c::3]) / (size // 3) for c in range(3))
        if r > 200 and b > 200 and g < 80:
            return i / 25
    return 0.0


def read_cells(row: bytes) -> int | None:
    """The page's millisecond on one frame's clock strip (CELLS grey levels, one per cell), or None when unreadable."""
    if len(row) != CELLS or row[0] < 160 or row[-1] > 96:
        return None
    if any(64 < v < 192 for v in row[1:-1]):      # a cell between black and white: a frame caught mid-change
        return None
    value = 0
    for v in row[1:-1]:
        value = value * 2 + (1 if v >= 128 else 0)
    return value


def clock_of(video: Path, run=subprocess.run) -> list:
    """Every recorded frame's page millisecond (None where the strip cannot be read), in the recording's order."""
    raw = run(["ffmpeg", "-v", "error", "-i", str(video), "-fps_mode", "passthrough", "-vf",
               f"crop=iw:{CLOCK_ROWS}:0:0,scale={CELLS}:1:flags=area,format=gray", "-f", "rawvideo", "-"],
              capture_output=True, check=True).stdout
    stamps, last = [], None
    for i in range(len(raw) // CELLS):
        t = read_cells(raw[i * CELLS:(i + 1) * CELLS])
        if t is not None and last is not None and t < last:      # the clock never goes back: a misread
            t = None
        stamps.append(t)
        if t is not None:
            last = t
    return stamps


def picks(stamps: list, start_ms: float, end_ms: float, fps: int = FPS) -> list:
    """For each frame of the film (fps, from start_ms to end_ms of the page's clock), the recorded frame that shows it:
    the last one whose clock is not after that moment (the first readable one before the film's first picture)."""
    known = [(t, i) for i, t in enumerate(stamps) if t is not None]
    if not known:
        return []
    out, j = [], 0
    for k in range(max(0, int(round((end_ms - start_ms) * fps / 1000)))):
        moment = start_ms + k * 1000 / fps
        while j + 1 < len(known) and known[j + 1][0] <= moment:
            j += 1
        out.append(known[j][1])
    return out


def lay_out(video: Path, chosen: list, target: Path, fps: int = FPS, view: dict | None = None) -> Path:
    """The recording laid out again: frame k of target is recorded frame chosen[k]; the clock strip is covered. ``view``
    is the recording's own size (a tall page is 720 x 1280; the first tall film was squeezed into 16:9 here)."""
    w, h = (view or VIEW)["width"], (view or VIEW)["height"]
    size = w * h * 3
    src = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(video), "-fps_mode", "passthrough", "-vf",
                            f"scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE,
                           stderr=subprocess.DEVNULL)      # it is stopped once the film's last picture is read
    dst = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}",
                            "-r", str(fps), "-i", "-", "-vf", f"fillborders=top={CLOCK_ROWS}:mode=smear", "-c:v", "libx264",
                            "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", str(target)],
                           stdin=subprocess.PIPE)
    at, frame = -1, b""
    try:
        for want in chosen:
            while at < want:
                got = src.stdout.read(size)
                if len(got) < size:
                    break
                frame, at = got, at + 1
            dst.stdin.write(frame)
    finally:
        dst.stdin.close()
        src.kill()
        src.stdout.close()
        src.wait()
        if dst.wait() != 0:
            raise RuntimeError("ffmpeg could not write the laid-out recording")
    return target


def align(rec: dict, out: Path, run=subprocess.run) -> dict:
    """Lay the recording out by the page's clock: {video (film second 0 = the play), read, fps, lag, used}. When the
    strip cannot be read on enough frames, {used: False}, and the film keeps the flash's timing (reported)."""
    stamps = clock_of(Path(rec["video"]), run)
    play_t = next((e["t"] for e in rec["events"] if e["kind"] == "play"), rec["mark_t"])
    end_t = rec["ended"] - 1200
    inside = [t for t in stamps if t is not None and play_t <= t <= end_t]
    span = max(1.0, (end_t - play_t) / 1000)
    native = probe_fps(Path(rec["video"]), run)
    first = next((i for i, t in enumerate(stamps) if t is not None and t >= play_t), None)
    last = next((i for i in range(len(stamps) - 1, -1, -1) if stamps[i] is not None and stamps[i] <= end_t), None)
    frames_in = (last - first + 1) if first is not None and last is not None and last >= first else 0
    readable = sum(1 for t in stamps[first:last + 1] if t is not None) if frames_in else 0
    report = {"read": round(readable / frames_in, 3) if frames_in else 0.0, "fps": round(len(set(inside)) / span, 1),
              "used": False}
    lags = [i / native - (rec["mark"] + (t - rec["mark_t"]) / 1000) for i, t in enumerate(stamps) if t is not None]
    if lags:
        report["lag"] = round(max(lags, key=abs), 2)      # how far the flash alone would have put this picture
    if report["read"] < MIN_READ or not inside:
        return report
    chosen = picks(stamps, play_t, end_t)
    report.update(video=str(lay_out(Path(rec["video"]), chosen, out / "laid.mp4", view=rec.get("view"))), used=True)
    return report


def probe_fps(video: Path, run=subprocess.run) -> float:
    """The recording's own frame rate (Playwright records 25 a second; that is the answer when it cannot be read)."""
    got = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate", "-of",
               "csv=p=0", str(video)], capture_output=True, text=True)
    try:
        a, b = (got.stdout or "").strip().splitlines()[0].split("/")
        return float(a) / float(b) if float(b) and 1 <= float(a) / float(b) <= 120 else float(FPS)
    except (ValueError, IndexError, AttributeError):
        return float(FPS)


def motion(video: Path, start: float, spans: list) -> list:
    """[{moving (% of the line), still (longest still seconds)}] per [a, b] span in film seconds."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{start:.3f}", "-i", str(video), "-vf",
                          "fps=5,scale=160:90,format=gray", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    size = 160 * 90
    frames = [raw[i * size:(i + 1) * size] for i in range(len(raw) // size)]
    diff = [0.0] + [sum(abs(a - b) for a, b in zip(frames[i][::7], frames[i - 1][::7])) / (size / 7)
                    for i in range(1, len(frames))]
    out = []
    for a, b in spans:
        d = diff[int(a * 5):max(int(a * 5) + 1, int(b * 5))]
        moving = [v > 0.35 for v in d]
        run = best = 0
        for m in moving:
            run = 0 if m else run + 1
            best = max(best, run)
        out.append({"moving": round(100 * sum(moving) / max(1, len(moving))), "still": round(best / 5, 1)})
    return out


def check(page: Path, rec: dict) -> dict:
    """Per line: start and end (film seconds from the play), motion, and the screen checks; and the problems."""
    data = film_data(page.read_text(encoding="utf-8"))
    play_t = next((e["t"] for e in rec["events"] if e["kind"] == "play"), rec["mark_t"])
    film0 = rec["mark"] + (play_t - rec["mark_t"]) / 1000          # the video second the film starts
    sec = lambda t: (t - play_t) / 1000
    starts = [e for e in rec["events"] if e["kind"] == "line" and e["t"] >= play_t]
    end = sec(rec["ended"]) - 1.2
    lines, problems = [], []
    for n, e in enumerate(starts):
        a, b = max(0.0, sec(e["t"])), sec(starts[n + 1]["t"]) if n + 1 < len(starts) else end
        shot = data["shots"][e["shot"]]
        rows = [r for r in rec["audits"] if a <= sec(r["t"]) < b]
        outside = sorted({x for r in rows for x in r["outside"]})
        ghost = sorted({x for r in rows for x in r["ghost"]})
        under = sorted({x for r in rows for x in r.get("under") or [] if x and x not in outside})
        lines.append({"n": n + 1, "shot": shot.get("id"), "k": e["k"], "start": round(a, 2), "end": round(b, 2),
                      "text": (shot["sentences"][e["k"]] or {}).get("text", ""), "outside": outside, "ghost": ghost,
                      "under": under})
    clock = rec.get("clock") or {}
    video = Path(rec["video"])
    if clock.get("used"):                     # the recording laid out by the page's clock: film second 0 is the play
        video, film0 = Path(clock["video"]), 0.0
    elif clock:
        problems.append(f"the page's clock could be read on only {round(100 * clock.get('read', 0))}% of the recorded "
                        "frames, so the film keeps the flash's timing (its pictures may drift from its voice)")
    if clock.get("used") and clock.get("fps", FPS) < MIN_FPS:
        problems.append(f"the recording is choppy: {clock['fps']} different pictures a second (the machine was slow)")
    for line, m in zip(lines, motion(video, film0, [(x["start"], x["end"]) for x in lines])):
        line.update(m)
        where = f"line {line['n']} ({line['shot']})"
        if line["outside"]:
            problems.append(f"{where}: text outside the frame: {', '.join(line['outside'])}")
        if line["under"]:
            problems.append(f"{where}: text under the subtitle: {', '.join(line['under'])}")
        if line["ghost"]:
            problems.append(f"{where}: a moving part went see-through: {', '.join(line['ghost'])}")
        if line["still"] >= STILL_S:
            problems.append(f"{where}: the screen stays still for {line['still']} s")
    events = [dict(e, t=round(sec(e["t"]), 3)) for e in rec["events"] if e["kind"] != "play" and e["t"] >= play_t]
    report = {"film_start": round(film0, 3), "seconds": round(end, 2), "lines": lines, "events": events,
              "problems": problems}
    if clock:
        report["clock"] = {k: v for k, v in clock.items() if k != "video"}
    return report


def mp4(page: Path, rec: dict, report: dict, out: Path, name: str = "film.mp4") -> Path:
    """The recording cut to the film, with its whole sound (voice, sounds, music), as out/<name> (film.mp4). A film that was
    rendered frame by frame (``copy``) is encoded already and begins at its first frame: only the sound is laid on."""
    from bie.brain import film_sound
    data = film_data(page.read_text(encoding="utf-8"))
    clips = out / "clips"
    clips.mkdir(exist_ok=True)
    lines = []
    for line in report["lines"]:
        sentence = next(s for i, sh in enumerate(data["shots"]) if sh.get("id") == line["shot"]
                        for k, s in enumerate(sh["sentences"]) if k == line["k"])
        uri, wav = sentence.get("audio") or "", None
        if uri.startswith("data:"):
            raw = clips / f"{line['n']:03d}.src"
            raw.write_bytes(base64.b64decode(uri.split(",", 1)[1]))
            wav = clips / f"{line['n']:03d}.wav"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-ac", "1", "-ar", str(film_sound.RATE), str(wav)],
                           check=True)
        lines.append({"start": line["start"], "audio": wav, "dur": line["end"] - line["start"]})
    for e in report["events"]:                # the words people in the story say aloud, at their times
        if e.get("kind") != "say":
            continue
        try:
            uri = data["shots"][e["shot"]]["sentences"][e["k"]]["voices"][e["i"]]["audio"]
        except (IndexError, KeyError, TypeError):
            continue
        raw, wav = clips / f"say-{e['shot']}-{e['k']}-{e['i']}.src", clips / f"say-{e['shot']}-{e['k']}-{e['i']}.wav"
        raw.write_bytes(base64.b64decode(uri.split(",", 1)[1]))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-ac", "1", "-ar", str(film_sound.RATE), "-af", "volume=0.8",
                        str(wav)], check=True)
        lines.append({"start": e["t"], "audio": wav, "dur": 1.0})
    moods, shots = [], {}
    for line in report["lines"]:
        shots.setdefault(line["shot"], [line["start"], line["end"]])[1] = line["end"]
    for sh in data["shots"]:
        if sh.get("id") in shots and sh.get("mood"):
            moods.append((shots[sh["id"]][0], shots[sh["id"]][1], sh["mood"]))
    sound = film_sound.write_wav(film_sound.track(lines, report["events"], moods, report["seconds"]), out / "sound.wav")
    target = out / name
    clock = rec.get("clock") or {}
    video = clock["video"] if clock.get("used") else rec["video"]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{report['film_start']:.3f}", "-i", video, "-i", str(sound),
                    "-t", f"{report['seconds']:.2f}", "-map", "0:v", "-map", "1:a", *(["-c:v", "copy"] if rec.get("copy") else ["-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "20", "-pix_fmt", "yuv420p"]), "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart",
                    str(target)], check=True)
    return target


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("page", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--no-mp4", action="store_true")
    ap.add_argument("--again", action="store_true", help="use the recording already in OUT_DIR (record.json)")
    ap.add_argument("--tall", action="store_true", help="record the film's tall.html (a phone held upright) as film-tall.mp4")
    a = ap.parse_args(argv)
    tall = a.page.with_name("tall.html") if a.tall else None
    if tall and not tall.exists():
        raise SystemExit(f"no tall page beside the film: {tall}")
    end = "-tall" if tall else ""
    kept = a.out / f"record{end}.json"
    rec = json.loads(kept.read_text(encoding="utf-8")) if a.again and kept.exists() else record(a.page, a.out, tall=tall)
    if "clock" not in rec:
        rec["clock"] = align(rec, a.out)
    kept.write_text(json.dumps(rec), encoding="utf-8")
    report = check(a.page, rec)
    if not a.no_mp4:
        report["mp4"] = str(mp4(a.page, rec, report, a.out, f"film{end}.mp4"))
    (a.out / f"watch{end}.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({"seconds": report["seconds"], "lines": len(report["lines"]), "problems": report["problems"],
                      "mp4": report.get("mp4")}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
