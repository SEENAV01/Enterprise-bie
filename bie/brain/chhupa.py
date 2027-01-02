"""A painted thing that the voice has not brought yet is not in the picture yet (2 January 2027).

Why. Nothing stands on the stage before the voice has brought it, and nothing bears a name before the voice has said it (F-0a, TG-134). On the stages that code draws that holds. A painted picture has all its things in it from the first moment: in the cell of 11.10.4 b three
orange lumps lay under the CO₂, in the lines on CO₂, on the blocked raw material and on the reactions, and only eight lines later did the voice say "enzymes". One who hears nothing asked each time what the lumps were (lines 20 and 38 of the film's first try).

What. Of a thing that no one knows by sight, whose box and points the look gave (``parts`` of the map), the first line is found on which the voice says its name. On the lines before, where its picture is seen, the picture is shown without it: code cuts it out and lets the
ground close over its place. On its word it comes in, with its name pinned to it. That is done only where the ground can close truly: a thing that lies free on an even ground, with no other named thing in its box; a guard cell, which makes the pore that is spoken of, stays.
A thing of which the voice never speaks is there from the start.

The pictures without it are written beside the run's pictures (``bina/``) and are used by the film's build alone: maps, states, notes and games know only the drawn ones."""
from __future__ import annotations

import json
import re
from pathlib import Path

FILE = "chhupa.json"
BADA = .2               # of the frame: what is larger leaves a hole that no ground can close
FARK, JUDA = 26.0, .03  # how far in colour from the ground round a body a point is another thing (Lab), and how much of that border may be so
SAAF = 9.0              # how uneven the ground round it may be (mean step of brightness from pixel to pixel, 0 to 255, at 1000 pixels across)


def _norm(x):
    from .chhaya_film import norm
    return norm(x)


def kaun(tags: dict, maps: dict, texts: list) -> list:
    """[{"duniya", "naam", "line", "picture", "part"}]: what stays away from its picture until the line on which the voice first says its name."""
    from . import tasveer_karo
    from .chhaya_film import points_of
    from .pal_karo import ANJAANI
    rows, out = {int(r.get("n") or 0): r for r in tags.get("lines") or []}, []
    kosh = [str(v.get("naam")) for v in tags.get("vastu_kosh") or [] if str(v.get("scale")) in ANJAANI]
    bola = lambda naam, n: bool(re.search(rf"(?<!\w){re.escape(_norm(naam))}s?(?!\w)", _norm(texts[n - 1])))
    for world, w in (maps.get("worlds") or {}).items():
        mine = [n for n in sorted(rows) if 0 < n <= len(texts) and _norm(rows[n].get("duniya")) == _norm(world)]
        for p in w.get("parts") or []:
            naam = next((k for k in kosh if _norm(k) == _norm(p.get("name"))), "")
            box, inside = p.get("box") or [], p.get("inside") or []
            if not naam or len(box) != 4 or len(inside) < 3 or w.get("vastu") or _norm(naam) in _norm(world):
                continue
            line = next((n for n in range(1, len(texts) + 1) if bola(naam, n)), 0)
            if line not in mine or line == mine[0]:      # never said, said on another picture, or said as the picture is first seen
                continue
            others = [k for k, v in (w.get("at") or {}).items() if _norm(k) != _norm(naam) and not tasveer_karo.JAGAH_BADI.search(k) and any(box[0] <= q[0] <= box[2] and box[1] <= q[1] <= box[3] for q in points_of(v))]
            if not others:
                out.append({"duniya": world, "naam": naam, "line": line, "picture": str(w.get("picture") or ""), "part": {"box": box, "inside": inside, "outside": p.get("outside") or []}})
    return out


def bina(rgb, part: dict):
    """The picture (an RGB array) without the thing, or (None, why not)."""
    import cv2
    import numpy as np
    h, w = rgb.shape[:2]
    px = lambda q: (min(w - 1, int(q[0] / 100 * w)), min(h - 1, int(q[1] / 100 * h)))
    (x0, y0), (x1, y1), pad = px(part["box"][:2]), px(part["box"][2:]), int(.02 * w)
    gc = np.full((h, w), cv2.GC_BGD, np.uint8)
    gc[max(0, y0 - pad):y1 + pad, max(0, x0 - pad):x1 + pad] = cv2.GC_PR_BGD
    for q in part["inside"]:
        cv2.circle(gc, px(q), max(2, int(.012 * w)), int(cv2.GC_FGD), -1)
    for q in part["outside"]:
        cv2.circle(gc, px(q), max(2, int(.008 * w)), int(cv2.GC_BGD), -1)
    cv2.grabCut(cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR), gc, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK)
    mask = ((gc == cv2.GC_FGD) | (gc == cv2.GC_PR_FGD)).astype(np.uint8)
    n, label, stats, _ = cv2.connectedComponentsWithStats(mask)
    tukde = [i for i in range(1, n) if any(label[px(q)[1], px(q)[0]] == i for q in part["inside"])]      # only what one of the points lies in
    mask = np.isin(label, tukde).astype(np.uint8) if tukde else mask * 0
    share = lambda pts: sum(bool(mask[px(q)[1], px(q)[0]]) for q in pts) / max(1, len(pts))
    if share(part["inside"]) < .75 or share(part["outside"]) > .2:
        return None, "its outline is not sure"
    if mask.mean() > BADA:
        return None, "it is too large"
    step = max(2, round(w / 1000))
    hole = cv2.dilate(mask, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)), iterations=step * 8)
    ring = cv2.dilate(hole, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)), iterations=step * 16) - hole
    grey = cv2.cvtColor(cv2.resize(rgb, (1000, round(h * 1000 / w)), interpolation=cv2.INTER_AREA), cv2.COLOR_RGB2GRAY).astype(np.float32)
    steep = np.hypot(cv2.Sobel(grey, cv2.CV_32F, 1, 0) / 8, cv2.Sobel(grey, cv2.CV_32F, 0, 1) / 8)
    small = cv2.resize(ring, (grey.shape[1], grey.shape[0]), interpolation=cv2.INTER_NEAREST) > 0
    if not small.any():
        return None, "no ground is round it"
    uneven = float(np.percentile(steep[small], 90))
    if uneven > SAAF:
        return None, f"the ground round it is not even ({uneven:.1f})"
    lab = cv2.cvtColor(cv2.GaussianBlur(rgb, (0, 0), 1.5 * step), cv2.COLOR_RGB2Lab).astype(np.float32)
    core = cv2.erode(mask, np.ones((3, 3), np.uint8), iterations=step * 3) > 0
    for i in tukde:                                      # each body by itself: what reaches out of it over its border (a stalk, a stem, a rail) holds it, and it does not lie free
        mine = cv2.dilate((label == i).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)), iterations=step * 14) > 0
        edge = mine & (hole == 0)
        if not edge.any():
            return None, "no ground is round it"
        off = np.linalg.norm(lab[edge] - np.median(lab[edge], axis=0), axis=1)
        if float((off > FARK).mean()) > JUDA:
            return None, "it does not lie free"
    if core.any():                                       # more of the same stand elsewhere: with these gone the others would be as strange as before
        c = lab[core]
        like = (np.linalg.norm(lab - np.median(c, axis=0), axis=2) < max(8.0, 1.5 * float(np.median(np.linalg.norm(c - np.median(c, axis=0), axis=1))))) & (hole == 0)
        if like.mean() > .25 * mask.mean():
            return None, "more of the same stand elsewhere in the picture"
    half = cv2.resize(rgb, (w // 2, h // 2), interpolation=cv2.INTER_AREA)
    shut = cv2.inpaint(half, cv2.resize(hole, (w // 2, h // 2), interpolation=cv2.INTER_NEAREST), 7, cv2.INPAINT_TELEA)
    shut = cv2.resize(cv2.GaussianBlur(shut, (0, 0), 3 * step), (w, h), interpolation=cv2.INTER_CUBIC).astype(np.float32)
    grain = rgb.astype(np.float32) - cv2.GaussianBlur(rgb, (0, 0), 6 * step).astype(np.float32)      # the ground's own grain, taken from beside the place
    ys, xs = np.where(hole > 0)
    for dx, dy in ((d * k, e * k) for k in (w // 12, w // 9, w // 7, w // 5) for d, e in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1))):
        there = (ys + dy >= 0) & (ys + dy < h) & (xs + dx >= 0) & (xs + dx < w)
        free = there.copy()
        free[there] = (hole[ys[there] + dy, xs[there] + dx] == 0) & (np.abs(grain[ys[there] + dy, xs[there] + dx]).max(axis=1) < 9)
        shut[ys[free], xs[free]] += grain[ys[free] + dy, xs[free] + dx]
        left = ~free
        ys, xs = ys[left], xs[left]
        if not len(ys):
            break
    soft = cv2.GaussianBlur(hole.astype(np.float32), (0, 0), 2.5 * step)[..., None]
    return np.clip(rgb * (1 - soft) + shut * soft, 0, 255).astype(np.uint8), ""


def banao(work: Path) -> dict:
    """chhupa.json and the pictures without it for a run's folder: {"hai": [...], "baaki": {name: why it stays in the picture}}."""
    import numpy as np
    from PIL import Image
    work, read = Path(work), lambda name: json.loads((Path(work) / name).read_text(encoding="utf-8"))
    texts = [str(x.get("roman") or "") for x in read("question.json").get("teacher_lines") or []]
    hai, baaki = [], {}
    for one in kaun(read("chhaya.json"), read("maps.json"), texts):
        stem = re.sub(r"-\d+$", "", one["picture"])
        frames = sorted(p for p in (work / "pictures").glob("*.*") if p.suffix in (".png", ".jpg") and (p.stem == one["picture"] or re.fullmatch(re.escape(stem) + r"-\d+", p.stem)))
        made, why = {}, "its picture is not there"
        for p in frames:
            img, why = bina(np.array(Image.open(p).convert("RGB")), one["part"])
            if img is None:
                made = {}
                break
            (work / "bina").mkdir(exist_ok=True)
            Image.fromarray(img).save(work / "bina" / f"{p.stem}-bina.jpg", quality=93)
            made[p.name] = f"../bina/{p.stem}-bina.jpg"
        if made:
            hai.append({k: one[k] for k in ("duniya", "naam", "line", "picture")} | {"bina": made})
        else:
            baaki[f"{one['duniya']}: {one['naam']}"] = why
    (work / FILE).write_text(json.dumps({"hai": hai, "baaki": baaki}, ensure_ascii=False, indent=1), encoding="utf-8")
    return {"hai": hai, "baaki": baaki}


def padho(work: Path) -> list:
    """What this run keeps away until its word; []."""
    path = Path(work) / FILE
    try:
        return json.loads(path.read_text(encoding="utf-8")).get("hai") or [] if path.exists() else []
    except (OSError, ValueError):
        return []


def form_mein(karo: dict, tags: dict, hai: list) -> dict:
    """The lines of the form without a light on what is not there yet."""
    rows, out = {int(r.get("n") or 0): r for r in tags.get("lines") or []}, dict(karo)
    for one in hai:
        for n, r in rows.items():
            es = out.get(str(n))
            if n < one["line"] and _norm(r.get("duniya")) == _norm(one["duniya"]) and isinstance(es, list):
                out[str(n)] = [e for e in es if not (isinstance(e, dict) and _norm(re.sub(r"\s+\d$", "", str(e.get("chamke") or ""))) == _norm(one["naam"]))]
    return out


def flips_mein(film: dict, flips: dict, hai: list, pehli) -> dict:
    """The film's flip-books with the picture without it on the lines before, and with it from its word on. ``pehli(shot id)``: the picture that the shot stands on where no flip-book names one."""
    from .chhaya_film import on_word
    lines, par, n = dict(flips.get("lines") or {}), dict(flips.get("par") or {}), 0
    for shot in film.get("shots") or []:
        for k, s in enumerate(shot.get("sentences") or []):
            n += 1
            one = next((x for x in hai if _norm(x["duniya"]) == _norm(shot.get("place")) and n <= x["line"]), None)
            if not one:
                continue
            key = f"{shot.get('id')}|{k}"
            way = lines.get(key) or [str(pehli(shot.get("id")) or "")]
            kam = [one["bina"].get(x) for x in way]
            if not all(kam):
                continue
            lines[key] = kam if n < one["line"] else [kam[0], *way]
            if n == one["line"] and len(way) == 1 and (word := on_word(str(s.get("roman") or ""), one["naam"]) or on_word(str(s.get("roman") or ""), one["naam"] + "s")):
                par[key] = word
    return {**flips, "lines": lines, **({"par": par} if par else {})}


def main(argv=None) -> int:
    import sys
    args = list(sys.argv[1:] if argv is None else argv)
    print(json.dumps(banao(Path(args[0])), ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
