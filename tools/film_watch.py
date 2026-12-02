"""Watch a BIE film the way a learner does, then make it an MP4 (Navin, 2 December 2026: "mere batane ki bajaye tum khud
video dekho"; Claude's own viewing of the v2 film of 11.6.3a found, by playing it whole, faults that three stills per line
had missed: a hydrogen that stayed whole beside its proton, a ball that floated uphill on its own, a cut question card).

1. ``record``: the film page opens full screen (``#cinema``) in a headless browser (Playwright, Apache-2.0), plays from
   the start and is recorded as video; the player's events (each line's start, meetings, words, water, sounds) and a
   check of the screen four times a second (text outside the frame, a moving part gone see-through) are kept.
2. ``check``: per line, how much of it the screen moves and its longest still stretch, from the recording (ffmpeg).
3. ``mp4``: the recording cut to the film, with its sound (``bie.brain.film_sound``: the voice clips at their times, the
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

STILL_S = 3.5            # a line whose screen stays still this long is reported (the v2 film: 10.6 s on line 35)
VIEW = {"width": 1280, "height": 720}


def film_data(page_text: str) -> dict:
    start = page_text.index("const F=") + len("const F=")
    return json.loads(page_text[start:page_text.index(";const NS=", start)])


def record(page: Path, out: Path, *, limit_s: float = 900) -> dict:
    """Play the film whole and record it; returns {video, mark (video s of the flash), mark_t (page ms), events, audits,
    ended (page ms)}."""
    from playwright.sync_api import sync_playwright
    out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
        ctx = browser.new_context(viewport=VIEW, record_video_dir=str(out), record_video_size=VIEW)
        tab = ctx.new_page()
        tab.goto(page.resolve().as_uri() + "#cinema")
        # a big film (round four: 29 MB of pictures) is still decoding when it opens; the flash waits for every picture
        tab.wait_for_function("document.readyState === 'complete' && !!window.BIEFilm", timeout=120000)
        tab.evaluate("() => Promise.all([...document.images].map(i => i.decode ? i.decode().catch(() => 0) : 0))")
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
                return {t: performance.now(), shot: s.shot, k: s.sentence, playing: s.playing, outside: a.outside, ghost: a.ghost}; }""")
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
            "mark": flash_at(Path(video))}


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
        lines.append({"n": n + 1, "shot": shot.get("id"), "k": e["k"], "start": round(a, 2), "end": round(b, 2),
                      "text": (shot["sentences"][e["k"]] or {}).get("text", ""), "outside": outside, "ghost": ghost})
    for line, m in zip(lines, motion(Path(rec["video"]), film0, [(x["start"], x["end"]) for x in lines])):
        line.update(m)
        where = f"line {line['n']} ({line['shot']})"
        if line["outside"]:
            problems.append(f"{where}: text outside the frame: {', '.join(line['outside'])}")
        if line["ghost"]:
            problems.append(f"{where}: a moving part went see-through: {', '.join(line['ghost'])}")
        if line["still"] >= STILL_S:
            problems.append(f"{where}: the screen stays still for {line['still']} s")
    events = [dict(e, t=round(sec(e["t"]), 3)) for e in rec["events"] if e["kind"] != "play" and e["t"] >= play_t]
    return {"film_start": round(film0, 3), "seconds": round(end, 2), "lines": lines, "events": events,
            "problems": problems}


def mp4(page: Path, rec: dict, report: dict, out: Path) -> Path:
    """The recording cut to the film, with its whole sound (voice, sounds, music), as out/film.mp4."""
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
    target = out / "film.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{report['film_start']:.3f}", "-i", rec["video"], "-i", str(sound),
                    "-t", f"{report['seconds']:.2f}", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart",
                    str(target)], check=True)
    return target


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("page", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--no-mp4", action="store_true")
    ap.add_argument("--again", action="store_true", help="use the recording already in OUT_DIR (record.json)")
    a = ap.parse_args(argv)
    kept = a.out / "record.json"
    rec = json.loads(kept.read_text(encoding="utf-8")) if a.again and kept.exists() else record(a.page, a.out)
    kept.write_text(json.dumps(rec), encoding="utf-8")
    report = check(a.page, rec)
    if not a.no_mp4:
        report["mp4"] = str(mp4(a.page, rec, report, a.out))
    (a.out / "watch.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({"seconds": report["seconds"], "lines": len(report["lines"]), "problems": report["problems"],
                      "mp4": report.get("mp4")}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
