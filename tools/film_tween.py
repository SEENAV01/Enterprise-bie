"""In-between frames for a story told in photo frames (Navin, 2 December 2026, 12:37: the heads moved "ajeeb ... pakda jata
hai ki ai ka kaam hai natural smooth nhi hai peeche chhap rehti hai during motion"). Cutting a head out of a photo and
turning it left a mark behind; now the whole picture changes, from one frame of the story to the next, through frames that
FILM (Frame Interpolation for Large Motion, Google Research, Apache-2.0; the TorchScript export of
jkawamoto/frame-interpolation-pytorch, pinned) draws between them, so a hand rises and a head turns smoothly, with
nothing left behind. It runs on the CPU (about 15 s a frame at 960x540). Run with the parts environment's Python:

    python tools/film_tween.py OUT_DIR N FRAME_A FRAME_B [FRAME_C ...] [--trust A_STEM|B_STEM,...]
    python tools/film_tween.py --check MADE.json BASE_DIR [--trust ...]   (measure frames made earlier again)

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
# A face is a small part of a wide picture, so its melt hides in the mean: the room of 11.6.3a scored 4.8-6.7 and the
# woman's head still melted (Navin, 2 December 2026, 20:37: "agarbatti mein mahila sar ghumati hai tab thoda melting
# effect hai"). So the change left inside each face (found by YuNet, MIT, pinned) is measured too. Measured that night:
# the clean pairs' faces 3.7-22.8 (Nobel, the doubting hall, the calm lab, Mitchell's watched pair 11.9); the melted
# ones 33-59 (the room's head turns 46 and 59, the old hall 33-48, Mitchell bent over to finger up 37).
FACE_MAX = 25.0
FACE_REPO = "opencv/face_detection_yunet"
FACE_FILE = "face_detection_yunet_2023mar.onnx"
FACE_REVISION = "3cc26e7f1014a5ee5d74a42acee58bafc9d0a310"   # pinned (2 December 2026)
FACE_SHA256 = "8f2383e4dd3cfbb4553ea8718107fc0423210dc964f9f4280604804ed2552fa4"
FACE_LICENCE = "MIT (YuNet, Shiqi Yu; OpenCV model zoo; an ONNX graph, no code runs from it)"


def _residual(a_path, b_path):
    """The grey-level change left after warping the second frame onto the first along the optical flow between them
    (Farneback, at 480 px): what the motion cannot explain."""
    import cv2
    import numpy as np
    load = lambda p: cv2.resize(cv2.cvtColor(cv2.imread(str(p)), cv2.COLOR_BGR2GRAY), (480, 270))
    a, b = load(a_path), load(b_path)
    flow = cv2.calcOpticalFlowFarneback(a, b, None, 0.5, 4, 21, 5, 7, 1.5, 0)
    h, w = a.shape
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
    back = cv2.remap(b.astype(np.float32), xs + flow[..., 0], ys + flow[..., 1], cv2.INTER_LINEAR)
    return np.abs(back - a.astype(np.float32))


def jump(a_path, b_path) -> float:
    """How far apart two frames are: the mean of the change their motion does not explain."""
    return round(float(_residual(a_path, b_path).mean()), 2)


def face_model_path() -> Path:
    import hashlib
    from huggingface_hub import hf_hub_download
    path = Path(hf_hub_download(FACE_REPO, FACE_FILE, revision=FACE_REVISION))
    if hashlib.sha256(path.read_bytes()).hexdigest() != FACE_SHA256:
        raise RuntimeError("the face model's sha256 does not match the pinned one")
    return path


def face_jump(a_path, b_path, model=None):
    """The largest change the motion cannot explain inside any face of either frame (YuNet finds the faces at 960 px),
    or None when the frames hold no face or the face model cannot be had (then only the whole-frame jump decides, and
    the report says so)."""
    import cv2
    try:
        detector = cv2.FaceDetectorYN.create(str(model or face_model_path()), "", (960, 540), 0.6, 0.3, 50)
    except Exception:
        return None
    boxes = []
    for path in (a_path, b_path):
        _, found = detector.detect(cv2.resize(cv2.imread(str(path)), (960, 540)))
        boxes += [f[:4] for f in (found if found is not None else [])]
    if not boxes:
        return None
    residual = _residual(a_path, b_path)
    values = []
    for x, y, w, h in boxes:
        x0, y0, x1, y1 = (int(max(0, v / 2)) for v in (x, y, x + w, y + h))
        if x1 > x0 + 2 and y1 > y0 + 2:
            values.append(float(residual[y0:y1, x0:x1].mean()))
    return round(max(values), 1) if values else None


def far_apart(gap: float, face, *, smooth_max: float = SMOOTH_MAX, face_max: float = FACE_MAX) -> bool:
    """Too far apart for FILM: the whole frame changed too much, or a face did."""
    return gap > smooth_max or (face is not None and face > face_max)


def model_path() -> Path:
    from huggingface_hub import hf_hub_download
    return Path(hf_hub_download(MODEL_REPO, MODEL_FILE, revision=REVISION))


def badla_hissa(a_path, b_path, kinara: float = 0.04) -> tuple | None:
    """(left, top, right, bottom), in parts of the picture, of all that two states of one picture do not share (bie/brain/chitra_haalat.py puts the rest back as it was): only this much is drawn between them, which takes a fraction of the time. None for
    two frames that differ all over."""
    import numpy as np
    from PIL import Image
    x, y = (np.asarray(Image.open(p).convert("RGB").resize((480, 270), Image.BOX), dtype=np.float32) for p in (a_path, b_path))
    far = np.abs(x - y).max(axis=2) > 6
    if not far.any():
        return None
    rows, cols = np.where(far.any(axis=1))[0], np.where(far.any(axis=0))[0]
    box = tuple(float(v) for v in (max(0.0, cols[0] / 480 - kinara), max(0.0, rows[0] / 270 - kinara), min(1.0, (cols[-1] + 1) / 480 + kinara), min(1.0, (rows[-1] + 1) / 270 + kinara)))
    return box if (box[2] - box[0]) * (box[3] - box[1]) < 0.6 else None


def khud(a_path, b_path, out: Path, maps: dict | None = None) -> tuple:
    """The thing itself carried from the one state to the other by code (``bie/brain/beech.py``, 2 January 2027): (its frames, what was measured); no frames where the two cannot be laid on each other, and FILM is asked as before."""
    sys.path[:0] = [str(Path(__file__).resolve().parents[1])]
    from bie.brain import beech, chitra_haalat
    a, b = Path(a_path).stem, Path(b_path).stem
    kaise = (maps or {}).get("kaise") or ""       # of which kind the line's action is: "ghar" (what leaves one place arrives in another), "toot" (it breaks or falls); else a thing that bends, curls, opens or fills goes as it did
    more = {"jagah": beech.jagahen(maps, a, 75), "wahan": beech.jagahen(maps, b, 75)} if kaise else {"jagah": beech.jagahen(maps or {}, a)}
    if kaise == "toot":
        more["gire"] = tuple([Path(a_path).with_name(f"{n}.png") for n in side if Path(a_path).with_name(f"{n}.png").exists()] for side in beech.kram(maps, a, b))
    made, note = beech.banao(a_path, b_path, beech.naksha(maps or {}, a, b), **more, baar=beech.baar(maps or {}, a, b), ghul=tuple(sorted((a, b))) in chitra_haalat.ghulte(maps or {}))
    way, clock = note.pop("raah", None), note.pop("ghadi", None)
    for name, mark in (("pehle", "~c"), ("baad", "~d")):      # before the first state and after the last it goes round (bie/brain/khokhla.py)
        beech.likho(note.pop(name, None) or [], out, f"{a}__{b}", nishan=mark)
    (out / f"{a}__{b}~t.json").unlink(missing_ok=True)
    if made and clock:
        (out / f"{a}__{b}~t.json").write_text(json.dumps(clock), encoding="utf-8")
    if made and way:                             # where each of the map's places stands in every frame, for what has to know it (light that falls on a leaf as it shrivels)
        (out / f"{a}__{b}~b.json").write_text(json.dumps(way), encoding="utf-8")
        (out / f"{a}__{b}~k.json").write_text(json.dumps(beech.andar_kya(a_path, b_path, beech.naksha(maps or {}, a, b), beech.jagahen(maps or {}, b), beech.baar(maps or {}, a, b))), encoding="utf-8")
    return beech.likho(made, out, f"{a}__{b}"), note


def phool(full, empty, out: Path, maps: dict | None = None) -> list:
    """The full thing pressed from inside (``beech.phoolo``), as files ``<full>~p-01.webp`` and on."""
    sys.path[:0] = [str(Path(__file__).resolve().parents[1])]
    from bie.brain import beech
    out.mkdir(parents=True, exist_ok=True)
    return beech.likho(beech.phoolo(full, empty, beech.naksha(maps or {}, Path(full).stem, Path(empty).stem)), out, Path(full).stem, nishan="~p")


def is_khud(files: list) -> bool:
    return bool(files) and all("~b-" in Path(f).name for f in files)


def tween(frames: list, n: int, out: Path, model: str | None = None, *, smooth_max: float = SMOOTH_MAX,
          trusted: tuple = (), maps: dict | None = None) -> dict:
    out.mkdir(parents=True, exist_ok=True)
    done, report, rest = {}, {}, []
    for a_path, b_path in zip(frames, frames[1:]):
        files, note = khud(a_path, b_path, out, maps)
        if files:
            done[f"{a_path}|{b_path}"], report[f"{Path(a_path).stem}|{Path(b_path).stem}"] = files, note
        else:
            rest.append((a_path, b_path))
    if rest:
        more, said = _film(rest, n, out, model, smooth_max=smooth_max, trusted=trusted)
        done.update(more)
        report.update(said)
    (out / "tween-report.json").write_text(json.dumps(report, indent=1), encoding="utf-8")
    return done


def _film(pairs: list, n: int, out: Path, model: str | None = None, *, smooth_max: float = SMOOTH_MAX, trusted: tuple = ()) -> tuple:
    import numpy as np
    import torch
    from PIL import Image
    net = torch.jit.load(str(model or model_path()), map_location="cpu").eval()

    def load(path):
        image = Image.open(path).convert("RGB")
        image = image.resize((WIDTH, round(image.height * WIDTH / image.width)))
        return torch.from_numpy(np.asarray(image, dtype=np.float32) / 255).permute(2, 0, 1)[None]

    done, report = {}, {}
    for a_path, b_path in pairs:
        pair, gap, face = f"{Path(a_path).stem}|{Path(b_path).stem}", jump(a_path, b_path), face_jump(a_path, b_path)
        a, b = load(a_path), load(b_path)
        box = badla_hissa(a_path, b_path)
        if far_apart(gap, face, smooth_max=smooth_max) and pair not in trusted:   # FILM would melt them: a cut
            done[f"{a_path}|{b_path}"], report[pair] = [], {"jump": gap, "face": face, "how": "cut"}
            continue
        report[pair] = {"jump": gap, "face": face, "how": "film", **({"hissa": [round(v, 2) for v in box]} if box else {})}
        h, w = a.shape[2], a.shape[3]
        x0, y0, x1, y1 = (int(box[0] * w), int(box[1] * h), int(box[2] * w), int(box[3] * h)) if box else (0, 0, w, h)
        whole, a, b = a, a[:, :, y0:y1, x0:x1], b[:, :, y0:y1, x0:x1]      # two states of one picture (bie/brain/chitra_haalat.py) differ in a part of it: only that is drawn between them
        ch, cw = y1 - y0, x1 - x0
        pad = lambda x: torch.nn.functional.pad(x, (0, (-cw) % 64, 0, (-ch) % 64), mode="replicate")
        a, b = pad(a), pad(b)
        files = []
        with torch.no_grad():
            for k in range(1, n + 1):
                mid = whole[0].clone()
                mid[:, y0:y1, x0:x1] = net(a, b, torch.tensor([[k / (n + 1)]], dtype=torch.float32))[0, :, :ch, :cw]
                image = Image.fromarray((mid.clamp(0, 1).permute(1, 2, 0).numpy() * 255).astype("uint8"))
                target = out / f"{Path(a_path).stem}__{Path(b_path).stem}-{k:02d}.webp"
                image.save(target, "WEBP", quality=74)
                files.append(str(target))
        done[f"{a_path}|{b_path}"] = files
    return done, report


def checked(made: dict, *, base: Path | None = None, smooth_max: float = SMOOTH_MAX, trusted: tuple = ()) -> tuple:
    """In-between frames made earlier, measured again when a film is built, so no old file escapes the jump check
    (Navin, 2 December 2026, 19:29: the most melting was in line 17, the hall leaning towards the board; its frames were
    made before the check existed and were used again unmeasured; they scored 13). ``made`` is what ``tween`` printed,
    {"A_PATH|B_PATH": [frame, ...]} (paths relative to ``base`` when not absolute). Returns (kept, report): a pair whose
    two key frames are farther apart than ``smooth_max`` keeps no frames (a cut), unless it is in ``trusted`` (its
    stems, "a|b"); a face that changed more than FACE_MAX makes a pair far apart too. The report gives each pair's
    jump, its face jump (None: no face, or no face model) and how it goes."""
    root = Path(base) if base else Path(".")
    kept, report = {}, {}
    for key, files in made.items():
        a_path, b_path = (Path(x) if Path(x).is_absolute() else root / x for x in key.split("|"))
        pair = f"{a_path.stem}|{b_path.stem}"
        if is_khud(files):                       # measured as they were made, by how the two lie on each other (bie/brain/beech.py); the jump is FILM's own measure
            kept[key], report[pair] = list(files), {"jump": None, "face": None, "how": "khud"}
            continue
        gap, face = jump(a_path, b_path), face_jump(a_path, b_path)
        far = far_apart(gap, face, smooth_max=smooth_max) and pair not in trusted
        kept[key] = [] if far else list(files)
        report[pair] = {"jump": gap, "face": face, "how": "cut" if far else ("film" if files else "cut")}
    return kept, report


if __name__ == "__main__":
    args = sys.argv[1:]
    trusted = tuple(args[args.index("--trust") + 1].split(",")) if "--trust" in args else ()
    if "--trust" in args:
        del args[args.index("--trust"):args.index("--trust") + 2]
    known = None
    if "--maps" in args:                         # the map's own places, in both states of a picture (bie/brain/beech.py)
        known = json.loads(Path(args[args.index("--maps") + 1]).read_text(encoding="utf-8"))
        del args[args.index("--maps"):args.index("--maps") + 2]
    if args and args[0] == "--phool":           # python tools/film_tween.py --phool OUT_DIR FULL EMPTY [--maps maps.json]
        print(json.dumps(phool(args[2], args[3], Path(args[1]), known)))
    elif args and args[0] == "--ho-sakta":      # python tools/film_tween.py --ho-sakta FIRST SECOND: whether the thing can go from the one to the other (bie/brain/beech.py)
        sys.path[:0] = [str(Path(__file__).resolve().parents[1])]
        from bie.brain import beech
        print(json.dumps(beech.ho_sakta(args[1], args[2])))
    elif args and args[0] == "--check":           # python tools/film_tween.py --check MADE.json BASE_DIR [--trust a|b,...]
        kept, report = checked(json.loads(Path(args[1]).read_text(encoding="utf-8")), base=Path(args[2]), trusted=trusted)
        print(json.dumps({"kept": kept, "report": report}))
    else:
        print(json.dumps(tween(args[2:], int(args[1]), Path(args[0]), trusted=trusted, maps=known)))
