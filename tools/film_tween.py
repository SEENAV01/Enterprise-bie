"""In-between frames for a story told in photo frames (Navin, 2 December 2026, 12:37: the heads moved "ajeeb ... pakda jata
hai ki ai ka kaam hai natural smooth nhi hai peeche chhap rehti hai during motion"). Cutting a head out of a photo and
turning it left a mark behind; now the whole picture changes, from one frame of the story to the next, through frames that
FILM (Frame Interpolation for Large Motion, Google Research, Apache-2.0; the TorchScript export of
jkawamoto/frame-interpolation-pytorch, pinned) draws between them, so a hand rises and a head turns smoothly, with
nothing left behind. It runs on the CPU (about 15 s a frame at 960x540). Run with the parts environment's Python:

    python tools/film_tween.py OUT_DIR N FRAME_A FRAME_B [FRAME_C ...]

writes OUT_DIR/<a stem>__<b stem>-<k>.webp, N frames between each two neighbours, and prints
{"a|b": [file, ...]} as JSON. The film player plays them on the line's word (a sentence's ``clip``).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

MODEL_REPO = "jkawamoto/frame-interpolation-pytorch"
MODEL_FILE = "film_net_fp32.pt"
REVISION = "992f769136e99bcf126f16f84a2f21a310a29f6f"     # pinned (2 December 2026)
LICENCE = "Apache-2.0 (FILM, google-research/frame-interpolation; TorchScript export by jkawamoto)"
WIDTH = 960


def model_path() -> Path:
    from huggingface_hub import hf_hub_download
    return Path(hf_hub_download(MODEL_REPO, MODEL_FILE, revision=REVISION))


def tween(frames: list, n: int, out: Path, model: str | None = None) -> dict:
    import numpy as np
    import torch
    from PIL import Image
    out.mkdir(parents=True, exist_ok=True)
    net = torch.jit.load(str(model or model_path()), map_location="cpu").eval()

    def load(path):
        image = Image.open(path).convert("RGB")
        image = image.resize((WIDTH, round(image.height * WIDTH / image.width)))
        return torch.from_numpy(np.asarray(image, dtype=np.float32) / 255).permute(2, 0, 1)[None]

    done = {}
    for a_path, b_path in zip(frames, frames[1:]):
        a, b = load(a_path), load(b_path)
        h, w = a.shape[2], a.shape[3]
        pad = lambda x: torch.nn.functional.pad(x, (0, (-w) % 64, 0, (-h) % 64), mode="replicate")
        a, b = pad(a), pad(b)
        files = []
        with torch.no_grad():
            for k in range(1, n + 1):
                mid = net(a, b, torch.tensor([[k / (n + 1)]], dtype=torch.float32))[0, :, :h, :w]
                image = Image.fromarray((mid.clamp(0, 1).permute(1, 2, 0).numpy() * 255).astype("uint8"))
                target = out / f"{Path(a_path).stem}__{Path(b_path).stem}-{k:02d}.webp"
                image.save(target, "WEBP", quality=74)
                files.append(str(target))
        done[f"{a_path}|{b_path}"] = files
    return done


if __name__ == "__main__":
    print(json.dumps(tween(sys.argv[3:], int(sys.argv[2]), Path(sys.argv[1]))))
