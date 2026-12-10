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

Out: OUT_DIR/film.mp4 and OUT_DIR/render.json (lines, events, seconds, frames, minutes).

Usage: python tools/film_render.py FILM.html OUT_DIR [--fps 25] [--limit SECONDS]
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

def _step_js() -> str:
    import film_look
    return ("() => { (" + film_look.ANIM_JS + ")(); const s = window.BIEFilm.state(); "
            "return {t: performance.now(), playing: s.playing}; }")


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
                             "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                             str(target)], stdin=subprocess.PIPE)


def render(page: Path, out: Path, fps: int = FPS, limit_s: float = 3600.0) -> dict:
    """The film rendered frame by frame on its own clock into out/film.mp4, with its sound."""
    from playwright.sync_api import sync_playwright
    import film_look
    import film_watch
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    started = time.time()
    step_ms = 1000 / fps
    silent = out / "silent.mp4"
    frames = 0
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
        ctx = browser.new_context(viewport=film_look.VIEW)
        tab = ctx.new_page()
        tab.clock.install()
        tab.goto(page.resolve().as_uri() + "#cinema")
        tab.wait_for_function("document.readyState === 'complete' && !!window.BIEFilm", timeout=120000)
        tab.evaluate("() => Promise.all([...document.images].map(i => i.decode ? i.decode().catch(() => 0) : 0))")
        tab.clock.pause_at(tab.evaluate("() => Date.now()") + 50)
        tab.evaluate(film_look.SILENT_JS)
        tab.clock.run_for(500)
        cdp = ctx.new_cdp_session(tab)
        tab.evaluate("() => window.BIEFilm.play()")
        t0 = tab.evaluate("() => performance.now()")
        enc = encoder(silent, fps)
        STEP_JS = _step_js()
        film_t, done = 0.0, False
        try:
            tab.evaluate(film_look.ANIM_JS)
            while film_t < limit_s and not done:
                shot = cdp.send("Page.captureScreenshot", {"format": "jpeg", "quality": QUALITY,
                                                          "optimizeForSpeed": True})
                enc.stdin.write(base64.b64decode(shot["data"]))
                frames += 1
                # the clock moves exactly one frame: frame k shows the page at k/fps seconds after the play
                target = t0 + frames * step_ms
                now = tab.evaluate("() => performance.now()")
                if target > now:
                    tab.clock.run_for(int(round(target - now)) or 1)
                state = tab.evaluate(STEP_JS)         # CSS animations to the new film time, and the player's state
                film_t = (state["t"] - t0) / 1000
                done = not state["playing"] and film_t > 3
        finally:
            enc.stdin.close()
            enc.wait()
        events = tab.evaluate("() => window.BIEFilm.events")
        ids = tab.evaluate("() => F.shots.map(s => s.id)")
        ctx.close()
        browser.close()
    if enc.returncode:
        raise RuntimeError("ffmpeg could not write the frames")
    seconds = frames / fps
    lines = lines_of(events, t0, seconds)
    for line in lines:
        i = line.pop("shot_index")
        line["shot"] = ids[i] if i is not None and 0 <= i < len(ids) else "?"
    report = {"how": "film_render: the page's own clock, one screen every 1/%d s" % fps, "fps": fps,
              "seconds": round(seconds, 3), "frames": frames, "film_start": 0.0, "lines": lines,
              "events": [dict(e, t=round((e["t"] - t0) / 1000, 3)) for e in events if e.get("t", 0) >= t0]}
    report["mp4"] = str(film_watch.mp4(page, {"video": str(silent), "clock": {}}, report, out, "film.mp4"))
    silent.unlink(missing_ok=True)
    report["minutes"] = round((time.time() - started) / 60, 2)
    (out / "render.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    return report


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("page", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--fps", type=int, default=FPS)
    ap.add_argument("--limit", type=float, default=3600.0, help="stop after this many film seconds")
    a = ap.parse_args(argv)
    report = render(a.page, a.out, a.fps, a.limit)
    print(json.dumps({k: report[k] for k in ("seconds", "frames", "minutes", "mp4")}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
