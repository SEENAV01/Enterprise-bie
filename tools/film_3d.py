"""Render a film's 3D story scenes into frames (Navin, 2 December 2026, 12:37: try 3D characters, inside a photo and as a
whole story in 3D style). A scene is JSON for bie/brain/scene3d.html: a set built by code, people from Quaternius' CC0
characters (downloaded pinned from the CC0 collection on Hugging Face, kept in a cache), their animations and head moves,
and a camera path. The page runs in a headless browser (Playwright, Apache-2.0) with three.js (MIT, BIE's pinned
0.186.1); every frame is drawn at its own time, so the result does not depend on the machine's speed.

    python tools/film_3d.py SCENE.json OUT_DIR

SCENE.json: {"three": path to three's package folder, "segments": [{"id", "seconds", "fps", "scene": {...}}]}. Writes
OUT_DIR/<id>-<k>.webp (with transparency when the scene has no set) and prints {id: [files]} as JSON.
"""
from __future__ import annotations

import functools
import http.server
import json
import shutil
import sys
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "bie" / "brain" / "scene3d.html"
CHARACTERS_REPO = "rxr1/quaternius-glb"
CHARACTERS_REVISION = "d88d996d875b3e83b523e817e84fb21fe7f44dcf"     # pinned (2 December 2026)
LICENCE = "CC0-1.0 (3D characters by Quaternius, quaternius.com; the collection's LICENSES.md); three.js MIT"
CHARACTERS = {
    "man_suit": "engine/animatedmen__Smooth_Male_Suit/animatedmen__Smooth_Male_Suit.glb",
    "man_shirt": "engine/animatedmen__Smooth_Male_Shirt/animatedmen__Smooth_Male_Shirt.glb",
    "woman_dress": "engine/animatedwomen__Smooth_Female_Dress/animatedwomen__Smooth_Female_Dress.glb",
    "woman_casual": "engine/animatedwomen__Smooth_Female_Casual/animatedwomen__Smooth_Female_Casual.glb",
}


def character(name: str) -> Path:
    from huggingface_hub import hf_hub_download
    return Path(hf_hub_download(CHARACTERS_REPO, CHARACTERS[name], repo_type="dataset", revision=CHARACTERS_REVISION))


def render(spec: dict, out: Path) -> dict:
    from playwright.sync_api import sync_playwright
    out.mkdir(parents=True, exist_ok=True)
    site = out / "_site"
    if site.exists():
        shutil.rmtree(site)
    (site / "models").mkdir(parents=True)
    shutil.copytree(Path(spec["three"]), site / "three", ignore=shutil.ignore_patterns("src", "*.map"))
    shutil.copy(PAGE, site / "index.html")
    used = {p["model"] for seg in spec["segments"] for p in seg["scene"].get("people") or []}
    for name in used:
        shutil.copy(character(name), site / "models" / f"{name}.glb")
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(site))
    handler.log_message = lambda *a, **k: None
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    done = {}
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
            for seg in spec["segments"]:
                scene = dict(seg["scene"])
                scene["people"] = [dict(person, model=f"models/{person['model']}.glb") for person in scene.get("people") or []]
                tab = browser.new_page(viewport={"width": scene.get("width", 960), "height": scene.get("height", 540)})
                tab.add_init_script("window.SCENE=" + json.dumps(scene) + ";")
                tab.goto(f"http://127.0.0.1:{server.server_port}/index.html")
                tab.wait_for_function("window.sceneReady !== undefined", timeout=60000)
                tab.evaluate("window.sceneReady")
                fps, files = seg.get("fps", 12), []
                for k in range(max(1, round(seg["seconds"] * fps))):
                    tab.evaluate(f"window.frame({k / fps})")
                    target = out / f"{seg['id']}-{k:03d}.webp"
                    tab.locator("canvas").screenshot(path=str(target.with_suffix(".png")), omit_background=True)
                    from PIL import Image, ImageDraw
                    image = Image.open(target.with_suffix(".png"))
                    if scene.get("cut_below"):      # a person behind something in the photo (a bench): hidden below its edge
                        image = image.convert("RGBA")
                        w, h = image.size
                        edge = [(x * w / 100, y * h / 100) for x, y in scene["cut_below"]]
                        mask = Image.new("L", (w, h), 255)
                        ImageDraw.Draw(mask).polygon(edge + [(w, h), (0, h)], fill=0)
                        image.putalpha(Image.composite(image.getchannel("A"), mask, mask))
                    image.save(target, "WEBP", quality=72)
                    target.with_suffix(".png").unlink()
                    files.append(str(target))
                done[seg["id"]] = files
                tab.close()
            browser.close()
    finally:
        server.shutdown()
    return done


if __name__ == "__main__":
    print(json.dumps(render(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")), Path(sys.argv[2]))))
