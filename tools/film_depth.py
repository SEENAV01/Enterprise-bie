"""Depth maps of a film's photos for the player's 2.5D camera (Navin, 2 December 2026: "2.5 d camera kyu nahi bana").

Each picture gets a small grey depth map (near is light, far is dark) from Depth Anything V2 Small, which runs on the CPU in
about two seconds a picture; the player then moves near things a little more than far ones, so a still photo looks like a
real place the camera moves in. Run with the parts environment's Python (torch and transformers):

    python tools/film_depth.py OUT_DIR PICTURE [PICTURE ...]

writes OUT_DIR/<picture stem>-depth.jpg for each picture and prints {picture: depth file} as JSON.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

MODEL = "depth-anything/Depth-Anything-V2-Small-hf"
REVISION = "5426e4f0f36572d16453bbda7a8389317b1bef99"     # pinned (2 December 2026)
LICENCE = "Apache-2.0 (Depth Anything V2 Small; the Base and Large models are CC-BY-NC-4.0 and are not used)"
WIDTH = 480                                                # the player only needs a coarse map


def make(pictures: list, out: Path) -> dict:
    from PIL import Image, ImageFilter
    from transformers import pipeline
    out.mkdir(parents=True, exist_ok=True)
    pipe = pipeline("depth-estimation", model=MODEL, revision=REVISION, device="cpu")
    done = {}
    for picture in pictures:
        picture = Path(picture)
        depth = pipe(Image.open(picture).convert("RGB"))["depth"].convert("L")
        depth = depth.resize((WIDTH, round(depth.height * WIDTH / depth.width))).filter(ImageFilter.GaussianBlur(1.2))
        target = out / f"{picture.stem}-depth.jpg"
        depth.save(target, quality=85)
        done[str(picture)] = str(target)
    return done


if __name__ == "__main__":
    print(json.dumps(make(sys.argv[2:], Path(sys.argv[1]))))
