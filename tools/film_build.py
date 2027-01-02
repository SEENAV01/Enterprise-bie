"""Build a film page from a director's film form and a build spec, the way Navin's passed films of 2 December 2026 were
built (the dam the way of round two, "10 mein se 10"; the scientists' story as the blend of ways 1 and 4, "achha bana
hai blend"). Before this, each film had its own build script in a scratch folder; this one tool does the same steps for
any film, so a film is made the same way by any maker (Claude here, the VM Claude, Codex):

1. the pictures (one per shot, rule D8: a shot that names ``same_as`` reuses that picture) and any state pictures;
2. the cut parts (``vm_studio.cut_parts``, SAM + LaMa), made once and kept by a key of the placement and the pictures,
   or taken from earlier cuts (``parts_kept``);
3. the voice (Kokoro through ``studio_voice``, cached per line) and the people's side voices (``side_say``), which the
   player plays after the teacher's line;
4. flip-books of photo frames through FILM's in-between frames, every pair measured again here (``film_tween.checked``:
   a pair too far apart is a cut, never a melt; Navin, 2 December 2026, 19:29);
5. depth maps for the 2.5D camera on the photos named in ``depth``;
6. the English under the film (rule F-1), the player page (``studio_film.player_data``), and a report with BIE's checks.

Then ``tools/film_watch.py PAGE OUT`` plays the film whole, checks it and makes the MP4.

Usage: python tools/film_build.py SPEC.json  (paths in the spec are relative to the spec's folder)

The spec: {"film": "film.json", "question": "q.json", "chapter": "chapter.txt", "subject": "NEET + Class 11 Biology
(NCERT)", "pictures": {"G1": "img/membrane.png", ...}, "states": {"G10": ["a.png", "b.png"]}, "placed": "placed.json",
"parts_kept": ["cache/parts/<key>", ...], "cache": "cache", "tweens": ["tween_lab.json", ...], "trust": ["a|b"],
"flips": {"P11|0": ["img/lab-1.png", ...]}, "depth": ["G9"], "english": "en.json", "three": "node_modules/three" (only
for 3D scenes), "mathjax": "film-tools" (the folder holding node_modules/mathjax-full; only for formulas), "out": "out",
"page": "film.html"}
"""
from __future__ import annotations

import base64
import hashlib
import json
import math
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]


def _p(base: Path, value) -> Path:
    path = Path(value)
    return path if path.is_absolute() else base / path


def flipbook(keys: list, between: dict, dur: float, uri, fps: int = 12, par: float | None = None, lamba: bool = False, gire: float | None = None) -> dict:
    """The key frames in turn with the in-between frames from each to the next (a pair backwards plays its frames
    backwards: a head that turns and turns back), the first and last key held longest, so the whole lasts the line.
    ``par``: the second at which the voice says that it changes: until then the first stands, and it goes to the last without a stop (1 January 2027: a change came in the middle of its line, whatever word that was). ``lamba``: what it is filled with is seen to come in (a crowd): it takes its time, where the line has it."""
    frames, index, order = [], {}, []

    def at(path):
        if str(path) not in index:
            index[str(path)] = len(frames)
            frames.append(uri(Path(path), 960))
        return index[str(path)]

    def mid(a, b):
        a, b = Path(a).stem, Path(b).stem
        return between.get((a, b)) or list(reversed(between.get((b, a)) or []))
    pairs = list(zip(keys, keys[1:]))
    if any("~b-" in Path(f).name for a, b in pairs for f in mid(a, b)):      # the thing itself goes (bie/brain/beech.py): as long as such a thing takes, not as long as there are frames
        return _apni_ghadi(keys, pairs, between, at, frames, dur, par, gire) or _hote_hue(keys, pairs, mid, at, frames, order, dur, par, lamba=lamba, gire=gire)
    moving = sum(len(mid(a, b)) for a, b in pairs)
    hold = max(2, round((dur * fps - moving) / max(1, len(keys))))
    first = None if par is None or len(keys) < 2 else max(2, min(round(par * fps), round(dur * fps) - moving - 2 * len(keys)))
    for i, key in enumerate(keys):
        last = i == len(keys) - 1
        order += [at(key)] * (hold if first is None and (i == 0 or last) else max(2, hold // 2) if first is None else first if i == 0 else max(2, round(dur * fps) - len(order)) if last else 2)
        if i + 1 < len(keys):
            order += [at(f) for f in mid(key, keys[i + 1])]
    return {"frames": frames, "order": order, "fps": fps, "overlay": False}


HOTE = (1.1, 2.6)        # seconds that one change takes: less is a jump, more and the eye goes elsewhere
HOTE_LAMBA = 3.4         # ... and at most where what comes in, or goes out, is to be followed by the eye (the passed sample's cell took so long, 2 January 2027)
HOTE_PAR = 2.0           # ... and what it is given where the line has room before its word


def _apni_ghadi(keys: list, pairs: list, between: dict, at, frames: list, dur: float, par: float | None, gire: float | None, fps: int = 24) -> dict | None:
    """A way whose pictures have a clock of their own (bie/brain/khokhla.py: waves, a crack, a fall, each as quick as it is): it lets go on the word that says so; what comes before is drawn together a little where the line is short, and the water goes round before and after. None for any other way."""
    from bisect import bisect_right
    clocks = []
    for a, b in pairs:
        files = between.get((Path(a).stem, Path(b).stem)) or []
        note = Path(files[0]).with_name(f"{Path(a).stem}__{Path(b).stem}~t.json") if files else None
        if note is None or not note.exists():
            return None
        clocks.append((files, json.loads(note.read_text(encoding="utf-8"))))
    way, when = [keys[0]], [clocks[0][1]["t"][0]]
    for (files, c), (_, b) in zip(clocks, pairs):
        way += [*files, b]
        when += c["t"][1:]
    c, folder = clocks[0][1], Path(clocks[0][0][0]).parent
    name = lambda pair: f"{Path(pair[0]).stem}__{Path(pair[1]).stem}"
    before, after = sorted(folder.glob(f"{name(pairs[0])}~c-*.webp")), sorted(folder.glob(f"{name(pairs[-1])}~d-*.webp"))
    go, end, turn = c["gira"], c["ant"], c["chakkar"]
    word = min(max(gire if gire is not None else .6 * dur, 1.2), max(1.2, dur - 2.2))
    quick = min(1.5, max(1.0, go / max(.1, word - .3)))
    order, kahan = [], []
    for i in range(round(dur * fps)):
        t = i / fps
        s = go - (word - t) * quick if t < word else go + (t - word)
        if s < 0 and before:
            order.append(at(before[int((s % turn) / turn * len(before)) % len(before)]))
            kahan.append(0)
        elif s > end and after:
            order.append(at(after[int(((s - end) % turn) / turn * len(after)) % len(after)]))
            kahan.append(len(way) - 1)
        else:
            k = max(0, bisect_right(when, s) - 1)
            order.append(at(way[k]))
            kahan.append(k)
    return {"frames": frames, "order": order, "fps": fps, "overlay": False, "kahan": kahan, "apni": 1}


def _hote_hue(keys: list, pairs: list, mid, at, frames: list, order: list, dur: float, par: float | None, fps: int = 24, lamba: bool = False, gire: float | None = None) -> dict:
    """``flipbook`` for a change that goes on before the eye: from its word it sets in slowly, runs and comes to rest (2 January 2027: a leaf had shrivelled in a cut, a wheel was blown up in half a second)."""
    begin = .2 * dur if par is None else par
    top = HOTE_LAMBA if lamba else HOTE[1]
    most = max([top] + [len(mid(a, b)) / 21 for a, b in pairs])      # (stroke by stroke it takes as long as its strokes)
    each = most if most > top else max(HOTE[0], min(most, (dur - begin - .25) / len(pairs)))
    begin = max(.15, min(max(begin, .55), dur - .1 - each * len(pairs)))      # how it was before is seen first, also where the change is the line's first word
    each = min(each, max(.5, (dur - begin) / len(pairs)))
    if most == top and each < HOTE_PAR:      # its word is the line's last: it has begun by then, and is not rushed through (11.10.4 b, line 26: "dheeli padkar latak jaati hain")
        early = min(.9, (HOTE_PAR - each) * len(pairs), max(0.0, begin - 1.2))
        begin, each = begin - early, each + early / len(pairs)
    order += [at(keys[0])] * max(2, round(begin * fps))
    way, kahan = [keys[0]] + [f for a, b in pairs for f in (*mid(a, b), b)], [0] * len(order)
    from bie.brain import tukde
    falls = next((i for i, (a, b) in enumerate(pairs) if len(mid(a, b)) == tukde.KITNE), None)
    if falls is not None:                                # it breaks on the word that says so, and falls as quickly as things fall (bie/brain/tukde.py); what came before has the time until then, and what comes after the rest
        start = sum(len(mid(a, b)) + 1 for a, b in pairs[:falls])
        go, left = round(tukde.SHURU * (tukde.KITNE + 1)), (1 - tukde.SHURU) * (tukde.KITNE + 1) / 24
        after = len(way) - 1 - (start + tukde.KITNE + 1)
        when = min(max(gire or 0, begin + .9 * falls + .35), dur - left - .25 - 1.3 * (len(pairs) - 1 - falls))
        begin = min(begin, when - .9 * falls - .35)
        end = min(dur - .25, when + left + 2.8 * (len(pairs) - 1 - falls))
        knots = [(begin, 0), (when - .3, start), (when, start + go), (when + left, start + tukde.KITNE + 1), (max(end, when + left + .01), start + tukde.KITNE + 1 + after)]
        kahan, order = [], []
        for i in range(round(dur * fps)):
            t = i / fps
            k = max((n for n, q in enumerate(knots) if q[0] <= t), default=0)
            a, b = knots[k], knots[min(k + 1, len(knots) - 1)]
            s = min(1.0, max(0.0, (t - a[0]) / (b[0] - a[0]))) if b[0] > a[0] else 0.0
            kahan.append(round(a[1] + (b[1] - a[1]) * s))
            order.append(at(way[kahan[-1]]))
        return {"frames": frames, "order": order, "fps": fps, "overlay": False, "kahan": kahan}
    for k in range(1, max(6, round(each * len(pairs) * fps)) + 1):
        s = k / max(6, round(each * len(pairs) * fps))
        kahan.append(round((s if most > top else s * s * (3 - 2 * s)) * (len(way) - 1)))
        order.append(at(way[kahan[-1]]))
    order += [at(keys[-1])] * max(2, round(dur * fps) - len(order))
    return {"frames": frames, "order": order, "fps": fps, "overlay": False, "kahan": kahan + [len(way) - 1] * (len(order) - len(kahan))}


def dabta(clip: dict, files: list, par: float | None, dur: float, uri) -> dict:
    """A flip-book whose last picture is pressed from inside from the word on (``beech.phoolo``): out quickly, back with a shiver, every .8 s."""
    if not files:
        return clip
    fps, order, frames = clip["fps"], list(clip["order"]), list(clip["frames"])
    first, still = len(frames), order[-1]
    frames += [uri(Path(f), 960) for f in files]
    come = max((i for i in range(1, len(order)) if order[i] != order[i - 1]), default=0) + 2      # never before it is full
    begin = max(come, round((dur * .5 if par is None else par - .15) * fps))
    for i in range(begin, len(order)):
        t = (i - begin) / fps % .8
        out = (t / .14) if t < .14 else math.exp(-(t - .14) * 5.5) * (.5 + .5 * math.cos((t - .14) * 15))
        z = round(min(1.0, max(0.0, out)) * len(files))
        order[i] = first + z - 1 if z else still
    return dict(clip, frames=frames, order=order)


def badalti(h: dict, keys: list, between: dict, clip: dict, folder: Path) -> list:
    """[(second, outline)] of the thing on which light falls as its picture changes (the outlines lie beside the frames, ``film_tween.khud``); the first is put into ``h``. [] when it stands."""
    from bie.brain.chhaya_film import norm
    for a, b in zip(keys, keys[1:]):
        for x, y, back in ((a, b, False), (b, a, True)):
            path = folder / f"{Path(x).stem}__{Path(y).stem}~b.json"
            if not path.exists():
                continue
            way = next((v for k, v in json.loads(path.read_text(encoding="utf-8")).items() if norm(k) == norm(h["par"])), None)
            if not way:
                continue
            way = way[::-1] if back else way
            order, out, seen = clip["order"], [], order_first(clip["order"])
            h["poly"] = way[0]
            for z in range(2, len(way), 2):              # (the frames lie in the clip in the order in which they are first shown)
                if z in seen:
                    out.append((round(seen[z] / clip["fps"], 2), way[z]))
            return [*out, (round(out[-1][0] + .1, 2), way[-1])] if out else []
    return []


def bharta(h: dict, keys: list, between: dict, clip: dict, folder: Path) -> bool:
    """A crowd in a thing that fills or empties on its line (``hote_hue``, "kan"): its outline and how far the change has come, second by second, and by what it comes in, are put into ``h``. False when nobody knows where the thing's outline goes."""
    from bie.brain import beech
    from bie.brain.chhaya_film import norm
    shapes = badalti(h, keys, between, clip, folder)
    if not shapes:
        return False
    path = next((folder / f"{x.stem}__{y.stem}~k.json" for a, b in zip(map(Path, keys), map(Path, keys[1:])) for x, y in ((a, b), (b, a)) if (folder / f"{x.stem}__{y.stem}~k.json").exists()), None)
    known = json.loads(path.read_text(encoding="utf-8")) if path else {}
    many, n = int(known.get("baar") or 1), len(shapes) - 1
    far = lambda i: (i + 1) / (n + 1)
    h["star"] = [[0.0, 0.0], *[[t, round(beech.baar_baar(far(i), many)[0] if many > 1 else far(i), 3)] for i, (t, _) in enumerate(shapes[:-1])], [shapes[-1][0], 1.0]]
    if many > 1:                                     # where what does the work stands, second by second: as it goes back the barrel fills, as it comes it is pushed on
        h["haath"] = [[t, round(beech.baar_baar(far(i), many)[1], 3)] for i, (t, _) in enumerate(shapes[:-1])]
    keep = max(1, n // 14)
    h["kabhi"] = [[t, p] for i, (t, p) in enumerate(shapes) if i % keep == 0 or i == n]
    thick = next((v for k, v in (known.get("moti") or {}).items() if norm(k) == norm(h["par"])), 0)
    h.update({**({"moti": thick} if thick else {}), **{k: known[k] for k in ("aaye", "naali") if known.get(k)}})
    return True


def raaste(naam: str, keys: list, clip: dict, folder: Path) -> list:
    """[(second, outline)] of one place through all the pictures that the line goes by (``clip["kahan"]``: which of them stands at each moment); where the front has been ("~naya") is all that it has reached so far. [] when nobody knows."""
    from bie.brain import beech
    from bie.brain.chhaya_film import norm
    if not clip.get("kahan"):
        return []
    at, done, lines, last = 0, [], {}, None
    for a, b in zip(keys, keys[1:]):
        way = None
        for x, y, back in ((a, b, False), (b, a, True)):
            path = folder / f"{Path(x).stem}__{Path(y).stem}~b.json"
            if path.exists():
                known = json.loads(path.read_text(encoding="utf-8"))
                way = next((v for k, v in known.items() if norm(k) == norm(naam) and (k.startswith("~") == naam.startswith("~"))), None)
                n = len(next(iter(known.values()), []))
                way = way[::-1] if way and back else way
                break
        else:
            n = 2
        for z in range(n):
            q = (way or {})[z] if way else last
            if naam.startswith("~") and q and done:
                q = beech.jod(done, q)
            if q:
                lines[at + z] = q
        last = lines.get(at + n - 1, last)
        done = last if naam.startswith("~") and last else done
        at += n - 1
    out, was, line = [], None, None
    for i, g in enumerate(clip["kahan"]):
        if g != was and g in lines and (not out or i / clip["fps"] - out[-1][0] >= .11 or g == at):
            line = _sidha(lines[g], line)
            out.append((round(i / clip["fps"], 2), line))
        was = g
    return out


def _sidha(line: list, was: list | None, n: int = 48) -> list:
    """A closed line in ``n`` even steps, begun where it lies nearest to the beginning of the one before: so that a point of the one goes to its own of the next."""
    far = [0.0]
    ring = [*line, line[0]]
    for a, b in zip(ring, ring[1:]):
        far.append(far[-1] + math.hypot(b[0] - a[0], (b[1] - a[1]) * .5625))
    out, j = [], 0
    for k in range(n):
        d = far[-1] * k / n
        while j < len(far) - 2 and far[j + 1] < d:
            j += 1
        f = (d - far[j]) / ((far[j + 1] - far[j]) or 1)
        out.append([round(ring[j][0] + (ring[j + 1][0] - ring[j][0]) * f, 2), round(ring[j][1] + (ring[j + 1][1] - ring[j][1]) * f, 2)])
    turn = lambda q: sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(q, [*q[1:], q[0]]))
    out = out[::-1] if turn(out) < 0 else out
    if was:
        k = min(range(n), key=lambda k: sum(abs(out[(i + k) % n][0] - was[i][0]) + abs(out[(i + k) % n][1] - was[i][1]) for i in range(0, n, 4)))
        out = out[k:] + out[:k]
    return out


def behta(keys: list, clip: dict, folder: Path) -> list:
    """The waters of a line's picture that flow: [{"kabhi": [[second, outline]], "taraf": which way}]. A river whose bank gives way and that stands still itself has done nothing (Navin, 2 January 2027)."""
    from bie.brain.beech import NADI
    names = {n for f in folder.glob("*~b.json") if Path(f).name.split("__")[0] in {Path(k).stem for k in keys} for n in json.loads(f.read_text(encoding="utf-8")) if NADI.search(n)}
    out = []
    for naam in sorted(names):
        way = raaste(naam, keys, clip, folder)
        if way:
            step = max(1, len(way) // 20)
            mid = sum(p[0] for p in way[-1][1]) / len(way[-1][1])
            out.append({"kabhi": [[t, q] for i, (t, q) in enumerate(way) if i % step == 0 or i == len(way) - 1], "taraf": 1 if mid >= 50 else -1})
    return out


def do_ghar_bharo(h: dict, keys: list, clip: dict, folder: Path) -> bool:
    """The two homes of a line (``bie/brain/do_ghar.py``) as the picture changes: the outline of each through the change, when it begins and how long it lasts, the colour of the grains. False when the picture's change does not tell where they are."""
    begin = None
    for k in ("a", "b"):
        home = h[k]
        foot = home.pop("foot", "")
        way = raaste(home.get("naam") or foot, keys, clip, folder) if home.get("naam") or foot else []
        if (home.get("naam") or foot) and len(way) < 2:
            return False
        if foot:                                     # no place is known into which it goes: it comes to lie about its foot, as wide as so much of it has gone
            whole, first = _naap(way[0][1]), way[0][1]
            x, y, w = sum(q[0] for q in first) / len(first), max(q[1] for q in first), (max(q[0] for q in first) - min(q[0] for q in first)) / 2
            oval = lambda f: [[round(x + w * (.7 + 1.6 * f) * math.cos(6.2832 * i / 48), 2), round(y + w * (.1 + .42 * f) * math.sin(6.2832 * i / 48), 2)] for i in range(48)]
            way = [(t, oval(max(0.0, 1 - _naap(q) / (whole or 1)))) for t, q in way]
        if way:
            step = max(1, len(way) // 26)
            home["kabhi"] = [[t, q] for i, (t, q) in enumerate(way) if i % step == 0 or i == len(way) - 1]
            home["poly"] = home["kabhi"][0][1]
            begin = way[0][0] if begin is None else begin
            h["T"] = round(max(h.get("T") or 0, way[-1][0]), 2)
    if begin is None:
        return False
    h["n"] = int(max(60, min(420 if "daana" in (h["a"]["haal"], h["b"]["haal"]) else 190, 9 * _naap(h["a"]["poly"])))) if h["a"].get("kabhi") else 110
    if not h["a"].get("kabhi"):
        h["b"]["n"] = int(max(40, min(140, 9 * _naap(h["b"]["kabhi"][-1][1]))))
    where = h.get("hokar")
    if isinstance(where, dict):
        if where.get("at"):
            h["hokar"] = [where["at"]]
        else:                                        # a flame that goes down with what it burns
            way = raaste(where.get("naam") or where["upar"], keys, clip, folder)
            high = 0 if where.get("naam") else 5
            h["hokar"] = [[t, round(sum(p[0] for p in q) / len(q), 1), round((sum(p[1] for p in q) / len(q) if where.get("naam") else min(p[1] for p in q)) - high, 1)] for t, q in way[:: max(1, len(way) // 16)]] if way else None
            if not h["hokar"]:
                h.pop("hokar")
    sheesha_lagao(h, begin, len(clip["kahan"]) / clip["fps"], [p for _, q in raaste(str(h.get("par") or ""), keys, clip, folder) for p in q])
    return True


def sheesha_lagao(h: dict, begin: float, lamba: float, pura: list = ()) -> None:
    """What is bound in something solid is seen in a round glass beside the thing (``bie/brain/anu_sheesha.py``), and no grain lies on the thing itself. The glass stands at the side where more is free; its small ring goes along with the place where it happens."""
    from bie.brain import anu_sheesha
    got = anu_sheesha.chalao(h.get("parivaar") or "", str(h.get("par") or ""), max(lamba, h["T"] + .6), begin, max(begin + 1, h["T"] - .2))
    if not got:
        return
    r, up, side = 16.5, 33.0, 0
    way = h["b"].get("kabhi") if h["parivaar"] in ("zang",) else h["a"].get("kabhi") or h["b"].get("kabhi")
    thing = [*pura] or [p for _, q in way for p in q]
    x0, x1 = min(p[0] for p in thing), max(p[0] for p in thing)
    low = min(p[1] for p in thing)
    right = 100 - x1 >= x0 - 4
    x = round(min(98.5 - r, max(x1 + r + 5, 80.0)) if right else max(1.5 + r, min(x0 - r - 5, 20.0)), 1)
    if x1 - x0 > 55:                                   # the thing goes all across: the glass stands over it, its names beside it
        r = round(max(10.5, min(r, (low - 5) / 3.56)), 1)
        up, x, side = round(3 + r * 1.78, 1), 62.0 if right else 38.0, 1 if right else -1
    near = lambda q: min(q, key=lambda p: (p[0] - x) ** 2 + ((p[1] - up) * .5625) ** 2)
    ring, last = [], None
    for t, q in way[:: max(1, len(way) // 12)]:
        p = near(q)
        last = p if last is None else [last[0] + (p[0] - last[0]) * .6, last[1] + (p[1] - last[1]) * .6]
        ring.append([t, round(last[0], 1), round(last[1], 1)])
    h["sheesha"] = {**got, "x": x, "y": up, "r": r, **({"bagal": side} if side else {}), "chhalla": ring if len(ring) > 1 else [*ring, [ring[0][0] + 1, *ring[0][1:]]]}


def _naap(poly: list) -> float:
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(poly, [*poly[1:], poly[0]]))) / 200


def nazdeek(s: dict, picture: Path | None, cache: Path) -> None:
    """What of the line's picture its happenings have to know (``bie/brain/paas_se.py``): whether the air before which vapour rises is dark, and, where a line is seen from near, what does the work itself, large and sharp (``hote_hue.nazdeek``)."""
    from bie.brain import paas_se
    for h in s.get("hote") or []:
        if h.get("kya") == "bhaap" and picture and paas_se.andhera(picture, h["tak"]):
            h["gehra"] = 1
    near = next((h for h in s.get("hote") or [] if h.get("kya") == "kaam" and h.get("paas") is not None), None)
    cut = paas_se.tukda(picture, near["jagah"][near["paas"]]) if near and picture else None
    if cut:
        import cv2
        from bie.brain import hote_hue
        name = cache / "paas" / hashlib.sha1(f"{picture}{near['jagah'][near['paas']]}{picture.stat().st_size}".encode()).hexdigest()[:16]
        name.parent.mkdir(parents=True, exist_ok=True)
        for k in ("chitra", "peeche"):
            path = name.with_name(f"{name.name}-{k}.webp")
            cv2.imwrite(str(path), cut[k], [cv2.IMWRITE_WEBP_QUALITY, 84])
            cut[k] = "data:image/webp;base64," + base64.b64encode(path.read_bytes()).decode()
        hote_hue.nazdeek(s, cut)


def order_first(order: list) -> dict:
    out = {}
    for i, k in enumerate(order):
        out.setdefault(k, i)
    return out


def kept_cut(saved: dict, folder: Path, paths: dict, skip=()) -> tuple:
    """The layers and plates of a kept cut for the shots this film has: a shot's plate (its picture with the parts taken
    out and filled) and the plate of each of its state pictures ("<shot id>~<n>", the frame where the hands push the
    ball). Navin, 2 December 2026, 22:01: in the golden film the hands and the ball stood still behind the ones that
    moved, as in the first dream film; the push frame's plate had been left out, so its own hands and ball stayed."""
    layers = {sid: layer for sid, layer in saved["layers"].items() if sid in paths and sid not in skip}
    plates = {key: folder / name for key, name in saved["plates"].items() if key.partition("~")[0] in layers}
    return layers, plates


def measured(made: Path, base: Path, trust: tuple, python: str = "") -> tuple:
    """``film_tween.checked`` on the in-between frames listed in ``made``; in the parts environment (``python``) when this
    one has no OpenCV (the studio machine's main environment), so every pair is measured wherever the film is built."""
    import importlib.util
    import subprocess
    import film_tween
    if importlib.util.find_spec("cv2") is not None or not python:
        return film_tween.checked(json.loads(made.read_text(encoding="utf-8")), base=base, trusted=trust)
    cmd = [python, str(Path(film_tween.__file__)), "--check", str(made), str(base)] + (["--trust", ",".join(trust)] if trust else [])
    done = json.loads(subprocess.run(cmd, capture_output=True, text=True, check=True, timeout=1800).stdout.strip().splitlines()[-1])
    return done["kept"], done["report"]


def dark_ink(film: dict, paths: dict) -> int:
    """A written word (white ink) whose place on the picture is light gets dark ink: "slope −, velocity −" stood white on
    the drawn graph's white card, 1.3 to 1 (job ph23-b, 2.2c, line 28). How many were changed."""
    import numpy as np
    from PIL import Image
    changed, seen = 0, {}
    for shot in film["shots"]:
        words = [k for x in shot.get("sentences") or [] for k in x.get("sketch") or []
                 if k.get("kind") == "text" and k.get("style") == "ink" and k.get("text") and k.get("points")]
        if not words or shot["id"] not in paths:
            continue
        path = str(paths[shot["id"]])
        if path not in seen:
            seen[path] = np.asarray(Image.open(path).convert("L").resize((320, 180)))
        for k in words:
            (x, y), half = k["points"][0], 0.62 * len(k["text"])           # a sketch word is 2.1 of the frame's 100 high
            a = seen[path][max(0, int((y - 2) * 1.8)):int((y + 3) * 1.8) + 1, max(0, int((x - half) * 3.2)):int((x + half) * 3.2) + 1]
            if a.size and np.median(a) > 190 and np.percentile(a, 20) > 150:
                k["style"], changed = "syahi", changed + 1
    return changed


def build(spec_path: Path) -> dict:
    import film_tween
    import vm_studio
    from bie.brain import hote_hue, samay, studio, studio_film, studio_voice, uchharan
    base = spec_path.resolve().parent
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    out = _p(base, spec.get("out") or "out")
    out.mkdir(parents=True, exist_ok=True)
    film = json.loads(_p(base, spec["film"]).read_text(encoding="utf-8"))
    question = json.loads(_p(base, spec["question"]).read_text(encoding="utf-8")) if spec.get("question") else {}
    question["chapter_terms"] = frozenset(question.get("chapter_terms") or [])
    chapter = _p(base, spec["chapter"]).read_text(encoding="utf-8") if spec.get("chapter") else ""
    cache = _p(base, spec.get("cache") or "cache")

    # 1 · pictures
    pictures = {sid: _p(base, p) for sid, p in (spec.get("pictures") or {}).items()}
    states = {sid: [_p(base, p) for p in ps] for sid, ps in (spec.get("states") or {}).items()}
    paths, images = {}, {}
    for shot in film["shots"]:
        sid, same = shot["id"], (shot["visual"].get("same_as") or "").strip()
        if same and same in paths:
            paths[sid] = paths[same]
            if shot["visual"].get("turn") == 90:
                paths[sid] = vm_studio.turned_picture(paths[same], out / f"{sid}-turned.png")
        elif sid in pictures and pictures[sid].exists():
            paths[sid] = pictures[sid]
        else:
            continue                                   # a missing picture: studio_film.missing_pictures names it
        images[sid] = vm_studio.image_uri(paths[sid])
    stepped = {sid: [vm_studio.image_uri(p) for p in ps] for sid, ps in states.items()}
    dark_ink(film, paths)
    # the photo-look manch's shots (bie/brain/manch.py): the plate with its tracks, the movers cut and put together to
    # their true length, their motion from the gati model; the player draws them live
    stages, stage_problems = {}, []
    manch_pictures = {k: _p(base, v) for k, v in (spec.get("manch_pictures") or {}).items()}
    for shot in film["shots"]:
        scene = (shot.get("visual") or {}).get("manch") if (shot.get("visual") or {}).get("type") == "manch" else None
        if scene:
            from bie.brain import manch
            try:
                stages[shot["id"]] = manch.stage(scene, manch_pictures)
            except (KeyError, OSError, ValueError) as exc:
                stage_problems.append(f"{shot['id']}: the manch stage could not be made: {type(exc).__name__}: {exc}")

    # a measuring line's real place behind it, and the thing itself on it (bie/brain/zameen.py): from the manch's own pictures
    from bie.brain import zameen
    peeche, no_place = zameen.hisse(film, manch_pictures)
    if no_place:                                       # its line stands on the plain ground then, as before
        zameen.bina(film, peeche)

    # 2 · cut parts: kept cuts first, then the film's own placement cut once and kept
    layers, plates, cut = {}, {}, {"wanted": 0, "cut": 0, "problems": []}

    def take(folder: Path):
        saved = json.loads((folder / "cut.json").read_text(encoding="utf-8"))
        got_layers, got_plates = kept_cut(saved, folder, paths, skip=set(layers))
        layers.update(got_layers)
        plates.update(got_plates)
        for k in ("wanted", "cut"):
            cut[k] += saved["report"].get(k) or 0
        cut["problems"] += saved["report"].get("problems") or []
    for folder in spec.get("parts_kept") or []:
        take(_p(base, folder))
    if spec.get("placed"):
        placed = json.loads(_p(base, spec["placed"]).read_text(encoding="utf-8"))
        wanted = {sid: v for sid, v in placed.items() if sid in paths and sid not in layers}
        if wanted:
            # the state pictures go to the cutter too: a part that moves in the n-th of visual.steps is cut from that
            # state's picture (the golden film's ball pushed up the slope; the VM rehearsal of 2 December 2026 found
            # them left out, so a maker's own film could not cut them)
            their_states = {sid: ps for sid, ps in states.items() if sid in wanted}
            keyed = [wanted, {s: hashlib.sha1(paths[s].read_bytes()).hexdigest() for s in wanted}]
            # which parts leave their place is part of the cut: a part that glowed at the first build and leaves after the
            # review needs the picture cleaned under it
            keyed.append({s["id"]: sorted(r["id"] for r in studio_film.part_requests(s, wanted[s["id"]].get("parts") or {})
                                          if r["moves"]) for s in film["shots"] if s["id"] in wanted})
            if their_states:                               # (a film without state pictures keeps its old cache key)
                keyed.append({s: [hashlib.sha1(p.read_bytes()).hexdigest() for p in ps if p.exists()]
                              for s, ps in their_states.items()})
            key = hashlib.sha1(json.dumps(keyed, sort_keys=True).encode()).hexdigest()[:16]
            kept = cache / "parts" / key
            if not (kept / "cut.json").exists():
                part_film = {"shots": [s for s in film["shots"] if s["id"] in wanted]}
                got_layers, got_plates, report = vm_studio.cut_parts(part_film, wanted, paths, out / "parts",
                                                                     python=spec.get("python") or None,
                                                                     extras=vm_studio.ensure_parts_extras if
                                                                     spec.get("python") else lambda py: {"installed": False},
                                                                     states=their_states)
                kept.mkdir(parents=True, exist_ok=True)
                names = {}
                for sid, path in got_plates.items():
                    names[sid] = f"plate-{sid}{Path(path).suffix}"
                    shutil.copy(path, kept / names[sid])
                (kept / "cut.json").write_text(json.dumps({"layers": got_layers, "report": report, "plates": names}),
                                               encoding="utf-8")
            take(kept)
    vm_studio.apply_plates(vm_studio.patch_plates(film, plates, layers, out / "parts"), images, stepped)

    # 3 · voice and the people's side voices
    voice, why = studio_voice.make()        # fetched once to $BIE_HOME/models/kokoro when missing (a new machine)
    audio, voices = {}, {}
    (cache / "voice").mkdir(parents=True, exist_ok=True)
    for shot in film["shots"]:
        for k, sentence in enumerate(shot["sentences"]):
            if voice:
                said = uchharan.respell(sentence.get("voice") or sentence["roman"], {})
                clip = cache / "voice" / (hashlib.sha1((studio_voice.name() + "|" + said).encode()).hexdigest()[:20] + ".json")
                if clip.exists():
                    audio[(shot["id"], k)] = json.loads(clip.read_text(encoding="utf-8"))
                else:
                    audio[(shot["id"], k)] = voice.say(said)
                    clip.write_text(json.dumps(audio[(shot["id"], k)]), encoding="utf-8")
            for i, v in enumerate(sentence.get("voices") or []):
                voices[(shot["id"], k, i)] = studio_voice.side_say(v["text"], v["who"])
    seconds = {(sh["id"], k): float((audio.get((sh["id"], k)) or {}).get("dur") or 4.0)
               for sh in film["shots"] for k in range(len(sh["sentences"]))}

    # 4 · flip-books, every pair of frames measured again
    trust = tuple(spec.get("trust") or ())
    jumps, between = {}, {}
    for name in spec.get("tweens") or []:
        kept_frames, report = measured(_p(base, name), base, trust, spec.get("python") or "")
        jumps.update(report)
        for key, files in kept_frames.items():
            a, b = (Path(x).stem for x in key.split("|"))
            between[(a, b)] = [_p(base, f) if _p(base, f).exists() else ROOT / f for f in files]
    clips, moved = {}, {}                                # moved: {(shot, line): the places whose outline nobody knows once the picture has changed}
    for key, frames in (spec.get("flips") or {}).items():
        sid, k = key.split("|")[0], int(key.split("|")[1])
        if (sid, k) in seconds:
            on, line = str((spec.get("flip_par") or {}).get(key) or ""), next((s["sentences"][k] for s in film["shots"] if s["id"] == sid), {})
            text = samay.Bola.of(line.get("roman", ""), line.get("voice") or "")
            keys = [_p(base, f) for f in frames]
            from bie.brain import do_ghar
            breaks = do_ghar.toot_shabd(str(line.get("roman") or ""))
            clips[(sid, k)] = flipbook(keys, between, seconds[(sid, k)], vm_studio.image_uri, par=studio_film.said_on(on, text, seconds[(sid, k)]) if on else None, gire=studio_film.said_on(breaks, text, seconds[(sid, k)]) if breaks else None, lamba=any(h.get("kya") == "kan" and h.get("on") for h in line.get("hote") or []))
            push = (spec.get("phool") or {}).get(key)
            if push:                                     # the wall goes out under what presses on it, and comes back, again and again
                clips[(sid, k)] = dabta(clips[(sid, k)], sorted((_p(base, "tween")).glob(f"{push[0]}~p-*.webp")), studio_film.said_on(push[2], text, seconds[(sid, k)]) if push[2] else None, seconds[(sid, k)], vm_studio.image_uri)
            if clips[(sid, k)].pop("apni", None) is None and (flows := behta(keys, clips[(sid, k)], base / "tween")):      # (its own pictures already flow)
                line["jal"] = flows
            for h in line.get("hote") or []:
                if h.get("kya") == "kaam" and keys[0].stem.endswith("-bina") and not keys[-1].stem.endswith("-bina"):      # it is not seen at work before it is seen (bie/brain/chhupa.py)
                    h["dikhe"] = studio_film.said_on(on, text, seconds[(sid, k)]) or 0
                if h.get("kya") == "kirnein" and h.get("poly"):
                    h["nishan"] = hote_hue.nishan(h["poly"], badalti(h, keys, between, clips[(sid, k)], base / "tween"))
                if h.get("kya") == "ghar" and do_ghar_bharo(h, keys, clips[(sid, k)], base / "tween"):
                    if h["what"] == "dana" and h["a"].get("kabhi"):
                        from bie.brain import paas_se
                        h["rang"] = paas_se.rang(keys[0], h["a"]["poly"])
                if h.get("kya") == "kan":
                    if len({f.name for f in keys}) > 1 and not bharta(h, keys, between, clips[(sid, k)], base / "tween"):
                        moved.setdefault((sid, k), set()).add(h["par"])
    for shot in film["shots"]:
        ab: dict = {}                                    # where a place that is filled stands after each line
        for k, s in enumerate(shot["sentences"]):
            for h in [h for h in s.get("hote") or [] if h.get("kya") == "kan"]:
                was = ab.get(h["par"], h["poly"])
                if not h.get("on") and not h.get("star"):
                    h["poly"] = was
                    if was is None or (shot["id"], k) in moved and h["par"] in moved[(shot["id"], k)]:      # it only stood there from the line before, and its place is drawn elsewhere now
                        s["hote"].remove(h)
                        ab[h["par"]] = None
                        continue
                ab[h["par"]] = (h.get("kabhi") or [[0, h["poly"]]])[-1][1]
                size = max(hote_hue.rakba(h["poly"]), hote_hue.rakba(ab[h["par"]]))
                if h["what"] != "hawa":
                    h["n"] = int(max(34, min(130, size * 5.5)))      # as many as its place has room for, at its largest
            hote_hue.phir_dekho(shot["sentences"][k - 1] if k else {}, s)
            for h in [h for h in s.get("hote") or [] if h.get("kya") == "ghar" and not h.get("T")]:
                s["hote"].remove(h)                      # its picture does not change, or nobody knows where it is: the picture alone tells it
            nazdeek(s, next((p for p in ([_p(base, f) for f in ((spec.get("flips") or {}).get(f"{shot['id']}|{k}") or [])[-1:]] + [_p(base, (spec.get("pictures") or {}).get(shot["id"]) or "")]) if p.is_file()), None), cache)
            for h in s.get("hote") or []:
                if h.get("kya") == "kirnein" and "nishan" not in h:
                    h["nishan"] = hote_hue.nishan(h["poly"])
                if h.get("kya") != "kan":
                    h.pop("poly", None)
    for clip in clips.values():
        clip.pop("kahan", None)

    # 3D scenes (visual.scene3d), line by line as long as each line's voice, as the round-four build did; the spec's
    # "three" names three.js's folder (node_modules/three). A film without 3D scenes skips this.
    if any((s.get("visual") or {}).get("scene3d") for s in film["shots"]):
        made3d, firsts = vm_studio.scene_clips(film, seconds, out / "scene3d", str(_p(base, spec.get("three") or "three")),
                                               python=spec.get("python") or "", fps=int(spec.get("fps3d") or 10))
        clips.update(made3d)
        for sid, first in firsts.items():
            paths[sid] = first
            images[sid] = vm_studio.image_uri(first)

    # 5 · depth for the 2.5D camera
    depths = {}
    if spec.get("depth"):
        depths = vm_studio.depth_maps({sid: paths[sid] for sid in spec["depth"] if sid in paths},
                                      {sid: ps for sid, ps in states.items() if sid in spec["depth"]}, out / "depth",
                                      python=spec.get("python") or "")

    # 6 · English, the page, the report
    english_by = json.loads(_p(base, spec["english"]).read_text(encoding="utf-8")) if spec.get("english") else {}
    english = {(sh["id"], k): english_by.get(f"{sh['id']}|{k}") or english_by.get(s["roman"]) or ""
               for sh in film["shots"] for k, s in enumerate(sh["sentences"])}
    # the film cupboard's formulas, drawn now by MathJax (the spec's "mathjax" names its folder); no MathJax code goes in
    from bie.brain import film_almaari
    wanted = film_almaari.formulas(film)
    rendered = film_almaari.render_formulas(wanted, _p(base, spec["mathjax"]) if spec.get("mathjax") else "missing") \
        if wanted else {}
    formula_problems = [f"formula {t!r} could not be drawn: {r.get('error')}" for t, r in rendered.items()
                        if not isinstance(r, str)]
    from bie.brain import patri
    data = studio_film.player_data(film, images=images, audio=audio, chapter=chapter, question=question,
                                   tint=studio.subject_tint(spec.get("subject") or ""), parts=layers, steps=stepped,
                                   english=english, sounds=vm_studio.film_sounds(), depths=depths, voices=voices,
                                   clips=clips, formulas=rendered, stages=stages)
    if peeche:
        data["hisse"] = {**(data.get("hisse") or {}), **peeche}
    parda = {}
    if spec.get("parda"):                                # what is read on the screen, in the screen's language (bie/brain/parda_bhasha.py): the last thing before the page is written
        from bie.brain import parda_bhasha
        parda = parda_bhasha.lagao(data, json.loads(_p(base, spec["parda"]).read_text(encoding="utf-8")), {str(s.get("text")): str(s.get("en") or "") for sh in data["shots"] for s in sh["sentences"]})
    page = studio_film.html(data, vm_studio.PLAYER.read_text(encoding="utf-8"))
    page_path = out / (spec.get("page") or "film.html")
    page_path.write_text(page, encoding="utf-8")
    # every screen (Navin, 9 December 2026): beside the page, the same film for a phone held upright
    tall_path = page_path.with_name("tall.html")
    tall_path.write_text(studio_film.tall_html(page_path.name, str(film.get("title") or "BIE film")), encoding="utf-8")
    report = {"page": str(page_path), "tall": str(tall_path), "voice": studio_voice.name() if voice else f"no voice ({why})",
              # each line's English beside it, as film_check puts it, so rule E8 reads the act in any language
              "problems": studio_film.problems(_with_english(film, english), question),
              "dream_problems": studio_film.dream_problems(film) + askew_spins(film, layers) + formula_problems + stage_problems,
              "missing": studio_film.missing_pictures(film, images) + studio_film.missing_stages(film, stages), "no_english": [f"{s}|{k}" for (s, k), t in english.items() if not t],
              **({"jagah_peeche": {"bane": sorted(peeche), "nahi": no_place}} if peeche or no_place else {}),
              **({"parda": parda} if parda else {}),
              "parts": cut, "side_voices": len(voices), "flip_books": len(clips), "jumps": jumps,
              "cuts": sorted(p for p, r in jumps.items() if r["how"] == "cut"),
              # a chain's world and a thing on its way, looked at from their own clocks with the sound off (``ghatna_kahani.teen_pal``, ``patri.jaanch``): what a line tells and the eye would not see, and an answer seen before its question
              "bina_awaaz": {str(sh.get("id")): sh["ghatna"]["jaanch"] if sh.get("ghatna") else patri.jaanch(sh["patri"]) for sh in data["shots"] if sh.get("ghatna") or sh.get("patri")},
              "minutes": round(sum(s["dur"] for sh in data["shots"] for s in sh["sentences"]) / 60, 1),
              "page_mb": round(len(page) / 1e6, 1)}
    (out / "build-report.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    return report


ROUND = 0.8      # a face-on wheel's cut outline is nearly round: the golden's turbine 0.94, CF1 0.88


def roundness(img) -> float | None:
    """How round a cut part's outline is: the ratio of its short to its long axis (1 for a circle), from the spread of
    its opaque pixels; None when it cannot be read."""
    import base64
    import io
    import numpy as np
    from PIL import Image
    try:
        data = base64.b64decode(str(img).split(",", 1)[1]) if str(img).startswith("data:") else Path(img).read_bytes()
        alpha = np.asarray(Image.open(io.BytesIO(data)).convert("RGBA"))[:, :, 3]
    except Exception:
        return None
    ys, xs = np.nonzero(alpha > 128)
    if len(xs) < 50:
        return None
    small, big = np.sort(np.linalg.eigvalsh(np.cov(np.vstack([xs, ys]).astype(float))))
    return round(float(np.sqrt(small / big)), 2) if big > 0 else None


def _with_english(film: dict, english: dict) -> dict:
    """A copy of the film with each sentence's English on it (rule E8 reads it); the built film is not changed."""
    import copy
    film = copy.deepcopy(film)
    for sh in film.get("shots") or []:
        for k, s in enumerate(sh.get("sentences") or []):
            if english.get((sh.get("id"), k)) and not s.get("english"):
                s["english"] = english[(sh.get("id"), k)]
    return film


def askew_spins(film: dict, layers: dict) -> list:
    """A part that spins turns in the picture's plane, so it must be drawn face-on, its axle toward the camera: a wheel
    drawn at an angle is an ellipse, and turning that ellipse is the wrong turn Navin saw in the VM film's dam
    (3 December 2026: "baandh wali tasveer mein turbine ko galat tarike se ghumaya gaya hai")."""
    out = []
    for shot in film.get("shots") or []:
        spinning = {a.get("part") for s in shot.get("sentences") or [] for a in s.get("acts") or [] if a.get("do") == "spin"}
        for layer in layers.get(shot.get("id")) or []:
            if layer.get("id") not in spinning or layer.get("spin"):
                continue    # a part seen from the side turns about its upright line in its own frames (part_spin)
            ratio = roundness(layer.get("img"))
            if ratio is not None and ratio < ROUND:
                out.append(f"{shot.get('id')}: part {layer.get('id')} spins but is drawn at an angle (its outline is "
                           f"{ratio} as wide as it is long): a turning part is drawn face-on, its axle toward the camera, "
                           "or it turns wrongly; ask for it face-on, or let it not spin")
    return out


if __name__ == "__main__":
    result = build(Path(sys.argv[1]))
    print(json.dumps({k: v for k, v in result.items() if k != "jumps"}, ensure_ascii=False, indent=1))
