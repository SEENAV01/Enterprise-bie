"""In-between frames for a story told in photo frames (Navin, 2 December 2026, 12:37: the heads moved "ajeeb ... pakda jata
hai ki ai ka kaam hai natural smooth nhi hai peeche chhap rehti hai during motion"). Cutting a head out of a photo and
turning it left a mark behind; now the whole picture changes, from one frame of the story to the next, through frames that
FILM (Frame Interpolation for Large Motion, Google Research, Apache-2.0; the TorchScript export of
jkawamoto/frame-interpolation-pytorch, pinned) draws between them, so a hand rises and a head turns smoothly, with
nothing left behind. It runs on the CPU (about 15 s a frame at 960x540). Run with the parts environment's Python:

    python tools/film_tween.py OUT_DIR N FRAME_A FRAME_B [FRAME_C ...] [--trust A_STEM|B_STEM,...]

writes OUT_DIR/<a stem>__<b stem>-<k>.webp, N frames between each two neighbours, and prints
{"a|b": [file, ...]} as JSON. The film player plays them on the line's word (a sentence's ``clip``).

The jump check (Navin, 2 December 2026: "Tarika 1 mein wo tasveer melting effect ab bhi khatak rha hai"; his yes to the
fix, 16:06): FILM melts a hand or a face when two frames are too far apart. ``jump`` measures, with OpenCV's optical flow
(Apache-2.0), how much of the change between two frames the motion cannot explain; above ``SMOOTH_MAX`` the pair is a
plain cut (no frames between: a cross-fade of two faces turning shows both faces at once), unless the pair was watched
and passed (``trusted``). OUT_DIR/tween-report.json says, for each pair, its jump and which way it went.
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
SMOOTH_MAX = 7.5       # the jump above which FILM melts (measured on 2 December's frames: Nobel 3.5-6.3, the room 4.9-6.7
#                        and the calm lab 5.5-7.1 stayed clean; the lab pairs that melted were 8.3-23, among them two heads
#                        turning at 8.3; a watched pair that stayed clean above it may be trusted)


def jump(a_path, b_path) -> float:
    """How far apart two frames are, as the change their motion does not explain: the mean grey-level difference left
    after warping the second frame onto the first along the optical flow between them (Farneback, at 480 px)."""
    import cv2
    import numpy as np
    load = lambda p: cv2.resize(cv2.cvtColor(cv2.imread(str(p)), cv2.COLOR_BGR2GRAY), (480, 270))
    a, b = load(a_path), load(b_path)
    flow = cv2.calcOpticalFlowFarneback(a, b, None, 0.5, 4, 21, 5, 7, 1.5, 0)
    h, w = a.shape
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
    back = cv2.remap(b.astype(np.float32), xs + flow[..., 0], ys + flow[..., 1], cv2.INTER_LINEAR)
    return round(float(np.abs(back - a.astype(np.float32)).mean()), 2)


def model_path() -> Path:
    from huggingface_hub import hf_hub_download
    return Path(hf_hub_download(MODEL_REPO, MODEL_FILE, revision=REVISION))


def tween(frames: list, n: int, out: Path, model: str | None = None, *, smooth_max: float = SMOOTH_MAX,
          trusted: tuple = ()) -> dict:
    import numpy as np
    import torch
    from PIL import Image
    out.mkdir(parents=True, exist_ok=True)
    net = torch.jit.load(str(model or model_path()), map_location="cpu").eval()

    def load(path):
        image = Image.open(path).convert("RGB")
        image = image.resize((WIDTH, round(image.height * WIDTH / image.width)))
        return torch.from_numpy(np.asarray(image, dtype=np.float32) / 255).permute(2, 0, 1)[None]

    done, report = {}, {}
    for a_path, b_path in zip(frames, frames[1:]):
        pair, gap = f"{Path(a_path).stem}|{Path(b_path).stem}", jump(a_path, b_path)
        a, b = load(a_path), load(b_path)
        if gap > smooth_max and pair not in trusted:          # too far apart: FILM would melt them, so a cut
            done[f"{a_path}|{b_path}"], report[pair] = [], {"jump": gap, "how": "cut"}
            continue
        report[pair] = {"jump": gap, "how": "film"}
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
    (out / "tween-report.json").write_text(json.dumps(report, indent=1), encoding="utf-8")
    return done


def checked(made: dict, *, base: Path | None = None, smooth_max: float = SMOOTH_MAX, trusted: tuple = ()) -> tuple:
    """In-between frames made earlier, measured again when a film is built, so no old file escapes the jump check
    (Navin, 2 December 2026, 19:29: the most melting was in line 17, the hall leaning towards the board; its frames were
    made before the check existed and were used again unmeasured; they scored 13). ``made`` is what ``tween`` printed,
    {"A_PATH|B_PATH": [frame, ...]} (paths relative to ``base`` when not absolute). Returns (kept, report): a pair whose
    two key frames are farther apart than ``smooth_max`` keeps no frames (a cut), unless it is in ``trusted`` (its
    stems, "a|b"); the report gives each pair's jump and how it goes."""
    root = Path(base) if base else Path(".")
    kept, report = {}, {}
    for key, files in made.items():
        a_path, b_path = (Path(x) if Path(x).is_absolute() else root / x for x in key.split("|"))
        pair = f"{a_path.stem}|{b_path.stem}"
        gap = jump(a_path, b_path)
        far = gap > smooth_max and pair not in trusted
        kept[key] = [] if far else list(files)
        report[pair] = {"jump": gap, "how": "cut" if far else ("film" if files else "cut")}
    return kept, report


if __name__ == "__main__":
    args = sys.argv[1:]
    trusted = tuple(args[args.index("--trust") + 1].split(",")) if "--trust" in args else ()
    if "--trust" in args:
        del args[args.index("--trust"):args.index("--trust") + 2]
    print(json.dumps(tween(args[2:], int(args[1]), Path(args[0]), trusted=trusted)))
