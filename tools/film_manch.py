"""Render a manch scene (bie/brain/manch.py, manch.html): Codex's plate and movers, every position from a gati model.

    python tools/film_manch.py SCENE.json OUT_DIR [--mp4 NAME.mp4] [--fps 30]

SCENE.json:
{"plate": "plate.jpg", "tracks": {"near": 0.72, "far": 0.62}, "far_scale": 0.86, "gati": "keph102_2_1",
 "story_from": 0, "seconds": 16,
 "movers": [{"id": "apni", "cheez": "apni", "lane": "near", "engine": "engine-red.png", "coach": "coach-red.png",
             "cut": true, "naam": "aapki train", "colour": "#c62828", "engine_m": 20, "coach_m": 23}],
 "camera": [{"from": 0, "mode": "fixed", "c": 60, "w": 140}, {"from": 7, "ease": 1.4, "mode": "follow", "mover": "apni",
             "offset": -70, "w": 140}],
 "marks": {...}, "subs": [[from, to, text]]}
Paths are relative to SCENE.json's folder. Writes OUT_DIR/frames/fNNNN.png (and the MP4 when asked)."""
from __future__ import annotations

import argparse
import functools
import http.server
import json
import shutil
import subprocess
import sys
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from bie.brain import manch  # noqa: E402
from bie.brain.saancha import gati  # noqa: E402

PAGE = ROOT / "bie" / "brain" / "manch.html"
PX_PER_M = 14.0          # the movers are put together at this scale and drawn smaller or larger by the page


def build(scene: dict, base: Path, out: Path, fps: int) -> dict:
    """The page's spec: the movers put together to their true lengths, and every frame's places and velocities."""
    from PIL import Image
    model = gati.lao(scene["gati"])
    out.mkdir(parents=True, exist_ok=True)
    shutil.copy(base / scene["plate"], out / "plate.jpg")
    movers = []
    for m in scene["movers"]:
        def picture(name):
            p = base / m[name]
            return manch.cut(p) if m.get("cut") else Image.open(p).convert("RGBA")
        length = float(gati.lambai(model, m["cheez"])) or float(m.get("length_m") or 20)
        strip = manch.train(picture("engine"), picture("coach"), length, PX_PER_M,
                            engine_m=float(m.get("engine_m", 20)), coach_m=float(m.get("coach_m", 23)))
        strip.save(out / f"{m['id']}.png")
        movers.append({"id": m["id"], "img": f"{m['id']}.png", "lane": m.get("lane", "near"),
                       "length_m": strip.width / PX_PER_M, "naam": m.get("naam", m["id"]), "colour": m.get("colour", "#c62828")})
    frames = []
    for i in range(int(scene["seconds"] * fps) + 1):
        t = i / fps
        story = scene.get("story_from", 0) + t
        frames.append({"t": round(t, 4),
                       "x": {m["id"]: float(gati.x(model, m["cheez"], story)) for m in scene["movers"]},
                       "v": {m["id"]: float(gati.v(model, m["cheez"], story)) for m in scene["movers"]}})
    spec = {"fps": fps, "seconds": scene["seconds"], "plate": "plate.jpg", "plate_c": scene.get("plate_c", 0),
            "tracks": scene.get("tracks", {"near": 0.72, "far": 0.62}), "layers": scene.get("layers"), "far_scale": scene.get("far_scale", 0.86),
            "movers": movers, "frames": frames, "camera": scene["camera"], "marks": scene.get("marks", {}),
            "subs": scene.get("subs", [])}
    (out / "spec.json").write_text(json.dumps(spec), encoding="utf-8")
    shutil.copy(PAGE, out / "manch.html")
    return spec


def render(out: Path, spec: dict, fps: int) -> int:
    """Every frame drawn at its own time in a headless browser (so the result does not depend on the machine's speed)."""
    from playwright.sync_api import sync_playwright
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args):                   # no line per request
            pass
    handler = functools.partial(Quiet, directory=str(out))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    frames = out / "frames"
    frames.mkdir(exist_ok=True)
    n = int(spec["seconds"] * fps)
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport={"width": 1280, "height": 720})
        page.goto(f"http://127.0.0.1:{server.server_address[1]}/manch.html")
        page.wait_for_function("window.ready===true", timeout=60000)
        for i in range(n + 1):
            page.evaluate("t=>renderAt(t)", i / fps)
            page.locator("canvas").screenshot(path=str(frames / f"f{i:04d}.png"))
        browser.close()
    server.shutdown()
    server.server_close()
    return n + 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("scene")
    ap.add_argument("out")
    ap.add_argument("--mp4", default="")
    ap.add_argument("--fps", type=int, default=30)
    args = ap.parse_args(argv)
    scene_path = Path(args.scene).resolve()
    scene = json.loads(scene_path.read_text(encoding="utf-8"))
    out = Path(args.out).resolve()
    spec = build(scene, scene_path.parent, out, args.fps)
    count = render(out, spec, args.fps)
    if args.mp4:
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-framerate", str(args.fps), "-i", str(out / "frames" / "f%04d.png"),
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", str(out / args.mp4)],
                       check=True)
    print(json.dumps({"frames": count, "mp4": str(out / args.mp4) if args.mp4 else ""}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
