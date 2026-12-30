"""Patri: a thing on a way that goes up and down (a car on a roller coaster, a trolley on a slope, a ball in a bowl) moves by the law of energy, on the way that the picture has (30 December 2026).

Why. The film of 11.6 (V1) said "the second chain pulls the car up to a peak still higher than the first", and the car did not climb; mended (PR #676) it slid up its rails like a cut-out, for no
reason. Navin (30 December 2026): "Roller coaster ko actual working experiment banao: Motor OFF vs Motor ON." What the child must see is why the second pull is needed: let go from the first peak
a car climbs the second hill only a little and comes back; when the motor runs, the chain takes it up.

So: ``rail`` finds the way in the picture itself, along the points the map gives (a path of least cost through the pixels, for the points lie a hundredth or two beside the rail and wheels that float
are seen at once); ``daud`` runs the thing on it by energy (its height against its speed, a little lost to friction; a chain that pulls holds it at its own speed); ``kaho`` reads from the lines what is
done when (let go, motor off, comes back, motor on, up there), and sets the clock of the run so that the turning point comes on its word. The heights and the pull are the picture's; how fast time goes is
code's choice and is never told as a number. No AI is asked; no subject is known here."""
from __future__ import annotations

import heapq
import math
import re

H = 0.5625                                      # a picture's height in its widths
DS = 0.4                                        # percent of the width between two points of the way
FPS = 30
GHARSHAN = 0.035                                # what of its weight a rolling thing loses on its way, about
PAAS = 3.2                                      # so far beside the map's points the rail is looked for (percent of the width)
JAATA = re.compile(r"(?i)\b(?:gaadi|car|trolley|coaster|dabba|gend|ball|bead|moti|cart|sledge|skater)\b")
CHAIN = re.compile(r"(?i)\b(?:chain|motor|lift|kheench\w*|crane|winch)\b")
CHOTI = re.compile(r"(?i)\b(?:choti|peak|top|oonch\w*|shikhar)\b")
BAND = re.compile(r"\b(?:band|bina motor|motor ke bina|off|nahi chal\w*|apne aap)\b")
CHALU = re.compile(r"\b(?:chalu|chalao|chala do|chalti|on kar\w*|motor on|kheench\w*|le jaati|le jaata)\b")
THODA = re.compile(r"\b(?:thoda|thodi|zara|kuchh?|aadhi|aadhe)\b")
WAPAS = re.compile(r"\b(?:laut\w*|wapas|vapas)\b")
UTAR = re.compile(r"\b(?:utar\w*|utri|chhod\w*|chhuti|neeche)\b")


def _px(p, w, h):
    return p[0] / 100 * w, p[1] / 100 * h


ALAG = re.compile(r"(?i)oonchai|height|unchai|khamba|pole|scale|patti\b|motor\b(?!.*chain)|sign|board")      # stands by the way, and is no point on it


def tarteeb(at: dict, apna: str = "") -> list:
    """The map's points on the way, in order along it: every named line of three points or more, and the single points (a peak, a dip, a start) that are on it too. ``apna``: the name of the thing that goes on it: where that
    stands is over the way, not on it."""
    far = lambda a, b: math.hypot(a[0] - b[0], (a[1] - b[1]) * H)
    ways = [[list(map(float, q)) for q in v] for n, v in at.items() if isinstance(v, list) and len(v) >= 3 and isinstance(v[0], (list, tuple)) and not ALAG.search(n)]
    if not ways:
        return []
    ways = sorted((w if w[0][0] <= w[-1][0] else w[::-1] for w in ways), key=lambda w: w[0][0])
    keep = []
    for w in ways:                                                   # two names of one stretch
        if not any(min(far(w[len(w) // 2], q) for q in k) < 2.5 for k in keep):
            keep.append(w)
    words = set(re.findall(r"\w{3,}", apna.lower()))
    ek = [q for n, v in at.items() if not ALAG.search(n) and not (words and set(re.findall(r"\w{3,}", n.lower())) and set(re.findall(r"\w{3,}", n.lower())) <= words)
          for q in ([v] if isinstance(v, list) and len(v) == 2 and not isinstance(v[0], (list, tuple)) else v if isinstance(v, list) and len(v) == 2 else [])]
    points = [q for w in keep for q in w]
    lo, hi = min(q[0] for q in points), max(q[0] for q in points)
    for q in sorted((list(map(float, q)) for q in ek), key=lambda q: q[0]):
        near = min(far(q, p) for p in points)
        inside = lo < q[0] < hi
        if near > 0.8 and (near < 9 if inside else near < 30):
            points.append(q)
    points.sort(key=lambda q: q[0])
    out = []
    for q in points:                                                 # a point far off the line through its neighbours is something else that stands there
        if not out or far(out[-1], q) > 0.8:
            out.append(q)
    return out


def rail(picture, points: list) -> list:
    """The way itself, in percent of the picture: from the first of the map's points to the last along what the picture has there. Without a picture, or where nothing is found, the points' own smooth line."""
    guess = _naram(_ghana(points, DS))
    if picture is None or len(points) < 3:
        return guess
    import numpy as np
    from PIL import Image
    im = picture if isinstance(picture, Image.Image) else Image.open(picture)
    W = 900
    im = im.convert("RGB").resize((W, round(W * im.height / im.width)), Image.LANCZOS)
    px = np.asarray(im).astype(float)
    hh = px.shape[0]
    grey = px.mean(axis=2)
    sharp = np.zeros_like(grey)                                      # how much the picture changes at a point: a rail is two bright lines with a dark one between
    sharp[:, 1:-1] += np.abs(grey[:, 2:] - grey[:, :-2])
    sharp[1:-1, :] += np.abs(grey[2:, :] - grey[:-2, :])
    pad = np.pad(sharp, 1, mode="edge")
    sharp = sum(pad[1 + dy:1 + dy + hh, 1 + dx:1 + dx + W] for dy in (-1, 0, 1) for dx in (-1, 0, 1)) / 9
    cost = 1.0 / (0.06 + np.clip(sharp / 60.0, 0, 1))
    line = [_px(q, W, hh) for q in guess]
    # only a belt round the guess is looked at, and the farther from it the dearer
    belt = {}
    r = PAAS / 100 * W
    for gx, gy in line[::2]:
        for y in range(max(0, int(gy - r)), min(hh, int(gy + r) + 1)):
            for x in range(max(0, int(gx - r)), min(W, int(gx + r) + 1)):
                d = math.hypot(x - gx, y - gy)
                if d <= r and d < belt.get((x, y), 1e9):
                    belt[(x, y)] = d
    price = {q: float(cost[q[1], q[0]]) * (1 + 0.9 * (d / r) ** 2) for q, d in belt.items()}
    near = lambda p: min(belt, key=lambda q: (q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2 + (0 if price[q] < 4 else 40)) if belt else None
    a, b = near(line[0]), near(line[-1])
    seen, prev, heap = {a: 0.0}, {}, [(0.0, a)]
    while heap:
        c, q = heapq.heappop(heap)
        if q == b:
            break
        if c > seen[q]:
            continue
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                n = (q[0] + dx, q[1] + dy)
                if n == q or n not in price:
                    continue
                k = c + price[n] * (1.414 if dx and dy else 1.0)
                if k < seen.get(n, 1e18):
                    seen[n], prev[n] = k, q
                    heapq.heappush(heap, (k, n))
    if b not in prev:
        return guess
    way = [b]
    while way[-1] != a:
        way.append(prev[way[-1]])
    way = [(x / W * 100, y / hh * 100) for x, y in way[::-1]]
    return _naram(_ghana(way, DS), 5)


def _ghana(points: list, ds: float) -> list:
    """The same line with a point every ``ds``: straight where two are near, through the given ones."""
    out = [list(points[0])]
    for a, b in zip(points, points[1:]):
        far = math.hypot(b[0] - a[0], (b[1] - a[1]) * H)
        n = max(1, round(far / ds))
        out += [[a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n] for i in range(1, n + 1)]
    return out


def _naram(points: list, by: int = 6) -> list:
    """A line without corners: each point the weighted mean of its neighbours; the ends stay."""
    w = [math.exp(-0.5 * (i / (by * 0.5)) ** 2) for i in range(-by, by + 1)]
    out = []
    for i in range(len(points)):
        k = min(by, i, len(points) - 1 - i)
        use = w[by - k:by + k + 1]
        s = sum(use)
        out.append([sum(points[i + j - k][c] * use[j] for j in range(2 * k + 1)) / s for c in (0, 1)])
    return out


class Raah:
    """A way: ``at(s)`` its point, ``u(s)`` its height, in widths of the picture; ``chotiyan`` where it is highest, ``ghati`` where it is lowest between them."""

    def __init__(self, points: list):
        self.p = [(x / 100, y / 100 * H) for x, y in points]
        self.L = [0.0]
        for a, b in zip(self.p, self.p[1:]):
            self.L.append(self.L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
        top = lambda i: self.p[i][1]
        n, far = len(self.p), max(4, len(self.p) // 25)
        self.chotiyan = [i for i in range(far, n - far) if top(i) == min(top(j) for j in range(i - far, i + far + 1)) and top(i) < min(top(max(0, i - 4 * far)), top(min(n - 1, i + 4 * far))) - 0.01]
        self.chotiyan = [i for k, i in enumerate(self.chotiyan) if not k or i - self.chotiyan[k - 1] > far]
        self.all = self.L[-1]

    def _i(self, s):
        lo, hi = 0, len(self.L) - 1
        while hi - lo > 1:
            m = (lo + hi) // 2
            lo, hi = (m, hi) if self.L[m] <= s else (lo, m)
        return lo, min(1.0, max(0.0, (s - self.L[lo]) / max(1e-9, self.L[hi] - self.L[lo])))

    def at(self, s):
        i, u = self._i(min(self.all, max(0.0, s)))
        a, b = self.p[i], self.p[min(i + 1, len(self.p) - 1)]
        return a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u

    def dhaal(self, s, d=0.006):
        """How steeply it rises here (up is above nothing): the sine of the slope."""
        a, b = self.at(s - d), self.at(s + d)
        far = math.hypot(b[0] - a[0], b[1] - a[1]) or 1e-9
        return (a[1] - b[1]) / far

    def paas(self, x, y) -> float:
        """The place on the way nearest to a point (percent of the picture)."""
        q = (x / 100, y / 100 * H)
        i = min(range(len(self.p)), key=lambda i: (self.p[i][0] - q[0]) ** 2 + (self.p[i][1] - q[1]) ** 2)
        return self.L[i]


def daud(raah: Raah, s0: float, T: float, *, v0: float = 0.0, g: float = 0.35, motor: list = (), tham: float | None = None) -> list:
    """The run: [[t, s, v]] every 1/FPS s. ``g``: how strongly it falls, in widths a second a second (code's clock). ``motor``: [(from, till, s from, s to, speed)]: while it runs and the thing is on its stretch, the
    chain holds it at that speed. ``tham``: where it is braked to a stand once it has been beyond this place and comes back to it: a car that rocks to and fro in the dip for a minute takes the eye from what is said."""
    s, v, out, n, gaya, brake = s0, v0, [], 8, False, False
    dt = 1.0 / FPS / n
    for k in range(int(T * FPS) + 1):
        t = k / FPS
        out.append([round(t, 3), s, v])
        for j in range(n):
            tt = t + j * dt
            if tham is not None:
                gaya = gaya or s > tham + 0.03 and v <= 0
                brake = brake or gaya and s <= tham + 0.02
            pull = next((m for m in motor if m[0] <= tt < m[1] and m[2] - 0.012 <= s <= m[3]), None)
            if pull:
                v = pull[4] if s < pull[3] - 1e-4 else 0.0
                s = min(pull[3], s + v * dt)
                continue
            slope = raah.dhaal(s)
            a = -g * slope
            lose = GHARSHAN * g * math.sqrt(max(0.0, 1 - slope * slope)) + (0.06 if not brake else 3.2) * abs(v)
            if abs(v) < 1e-3 and abs(a) <= lose:
                v = 0.0
                continue
            v += (a - math.copysign(lose, v if abs(v) > 1e-6 else a)) * dt
            s = min(raah.all, max(0.0, s + v * dt))
            if s <= 0.0 or s >= raah.all:
                v = 0.0
    return out


# ---- what the lines do with it -----------------------------------------------------------------------------------------
def kaho(raah: Raah, lines: list, ghar: float, chain: tuple, neeche: float | None = None) -> dict:
    """What is done when, from the lines' own words. ``lines``: [{"bol", "a", "b", "kab": function(word) -> its second or None}]; ``ghar``: where the thing stands in the picture; ``neeche``: where it comes to stand when nothing pulls it (there, or in the dip when the picture has it up on the first peak); ``chain``: (from, to) of the way that
    the second pull has. {"rows": [[t, s]], "motor": [[from, till]], "likha": [[from, till, "band" | "chalu"]], "choti": the height it was let go from, or None}."""
    end = lines[-1]["b"] + 0.4
    def word(rx, after=-1.0, before=1e9):
        for x in lines:
            for m in rx.finditer(x["bol"].lower()):
                t = x["kab"](m[0])
                t = x["a"] + (m.start() / max(1, len(x["bol"]))) * (x["b"] - x["a"]) if t is None else t
                if after < t < before:
                    return t
        return None
    off = next((x for x in lines if BAND.search(x["bol"].lower())), None)
    on = word(CHALU, after=off["a"] + 1.0 if off else -1.0)
    peak = next((raah.L[i] for i in raah.chotiyan if raah.L[i] < ghar - 0.05), None)      # the peak it came down from: where the way begins on it, its beginning
    peak = 0.0 if peak is None and ghar > 0.05 and raah.at(0.0)[1] < raah.at(ghar)[1] - 0.05 else peak
    neeche = ghar if neeche is None else neeche
    if neeche > ghar + 0.05:                                         # it stands on the first peak, or just past it: there it is let go
        peak = ghar - 0.012
    speed = 0.0
    out = {"rows": [], "motor": [], "likha": [], "choti": None}
    rows, t0, s = [], 0.0, ghar
    if off and peak is not None:                                     # let go from the first peak: it runs down, climbs a little, comes back
        begin = min([t for t in (word(UTAR, before=off["b"]), word(CHOTI, before=off["b"])) if t is not None] or [off["a"]])
        most = word(THODA, after=off["a"]) or word(WAPAS, after=off["a"]) or off["a"] + 0.6 * (off["b"] - off["a"])
        begin = max(0.2, min(begin, most - 3.0))
        best = None
        for g in (0.09, 0.11, 0.14, 0.18, 0.23, 0.3, 0.4, 0.55, 0.75, 1.0):      # the clock of the run: its turning point is to come on the word; it may wait a little on the peak, and crawls only when it must
            run = daud(raah, peak + 0.012, min(end, on or end) - begin, g=g, tham=neeche)
            top = next((r[0] for p, r in zip(run, run[1:]) if p[1] > neeche + 0.02 and p[2] > 0 >= r[2]), None)
            if top is None:
                continue
            wait = min(3.2, max(0.0, most - begin - top))
            dam = abs(begin + wait + top - most) + 0.3 * wait + 12 * max(0.0, 0.16 - g)
            if best is None or dam < best[0]:
                best = (dam, g, run, wait)
        pehli = next((x for x in lines if x["b"] <= off["a"] + 1e-6 and UTAR.search(x["bol"].lower())), None)      # a line of its own tells that it comes down
        if best and pehli:
            rows += _do_baat(raah, peak + 0.012, neeche, word(UTAR, after=pehli["a"] - 0.01) or pehli["a"], pehli["b"], word(BAND, after=off["a"] - 0.01) or off["a"], most, off["b"], min(end, on or end))
            out["choti"], s = raah.at(peak)[1] / H * 100, rows[-1][1]
            out["likha"].append([round(max(0.0, off["a"] - 0.2), 2), round((on or end) - 0.1, 2), "band"])
            t0 = rows[-1][0]
        elif best:
            start, begin = peak + 0.012, begin + best[3]
            rows += [[0.0, start], [round(begin, 3), start]] + [[round(begin + t, 3), q] for t, q, _ in best[2][1:] if begin + t <= min(end, on or end)]
            out["choti"], out["g"], s = raah.at(peak)[1] / H * 100, best[1], best[2][-1][1]
            out["likha"].append([round(max(0.0, off["a"] - 0.2), 2), round((on or end) - 0.1, 2), "band"])
            t0 = rows[-1][0]
    if on is not None:
        far = chain[1] - min(s, chain[0])
        till = word(CHOTI, after=on + 1.2) or lines[-1]["b"] - 0.6
        last = next((x for x in lines if x["a"] <= on < x["b"] + 0.5), lines[-1])
        till = min(max(till, on + 2.6), max(last["b"] + 0.3, on + 3.0))
        speed = far / max(1.2, till - on - 0.4)
        if not rows:
            rows = [[0.0, s]]
        while rows and rows[-1][0] > on:
            s = rows.pop()[1]
        s = rows[-1][1]
        n = int((till - on + 0.2) * FPS)
        for k in range(1, n + 1):                                    # taken by the chain: it goes at the chain's own speed, up to it from where it stands
            t = on + k / FPS
            u = min(1.0, (t - on) / 0.5)
            s = min(chain[1], s + speed * (u * u * (3 - 2 * u)) / FPS)
            rows.append([round(t, 3), s])
        out["motor"].append([round(on, 2), round(max(till, rows[-1][0]) + 0.3, 2)])
        out["likha"].append([round(on - 0.1, 2), round(end, 2), "chalu"])
    out["rows"] = [[t, round(q, 5)] for t, q in rows] or [[0.0, round(ghar, 5)]]
    out["speed"] = round(speed, 4)
    return out


def _do_baat(raah: Raah, s0: float, ghar: float, utar: float, aaya: float, band: float, most: float, wapas: float, end: float) -> list:
    """One run told by two lines: it comes down while the first is said ("utar kar doosri pahadi ke paas aayi hai") and is there when that ends; while the voice turns to the next it goes on in slow motion; it climbs
    from the word that the motor is off, its turning point comes on its own word, and it is back when the line ends. The way and the speeds are those of the one free run; only its clock is slower or quicker. [[t, s], ...]."""
    run = daud(raah, s0, 60.0, g=0.18, tham=ghar)
    neeche = next((r[0] for r in run if r[1] >= ghar), None)
    top = next((p[0] for p, r in zip(run, run[1:]) if p[1] > ghar + 0.02 and p[2] > 0 >= r[2]), None)
    if neeche is None or top is None:
        return [[0.0, s0]]
    aaya = max(aaya, utar + 1.6)
    band = max(band, aaya)
    dheere = min((band - aaya) * 0.12, 0.3 * (top - neeche))         # so far it has gone on in slow motion
    most = max(most, band + 1.2)
    knots = [(0.0, utar), (neeche, aaya), (neeche + dheere, band), (top, most)]
    back = next((r[0] for r in run if r[0] > top and r[1] <= ghar + 0.02), None)
    last = (most - band) / (top - neeche - dheere)
    if back:
        last = min(last, max(0.4 * last, (wapas - most) / (back - top)))
    knots.append((60.0, most + (60.0 - top) * last))
    out, j = [[0.0, s0]], 0
    for t, s, _ in run:
        while j < len(knots) - 2 and t > knots[j + 1][0]:
            j += 1
        (a, x), (b, y) = knots[j], knots[j + 1]
        at = x + (y - x) * ((t - a) / (b - a) if b > a else 1.0)
        if at > end:
            break
        if at > out[-1][0] + 1e-4:
            out.append([round(at, 3), s])
    return out


def pehchano(world: dict, lines: list) -> dict | None:
    """Is this world a thing on a way with a pull on it? From its map: {"part": the id of the thing that is cut out, "points": the way's points in order, "chain": the points of the last stretch that pulls}, or None."""
    at = world.get("at") or {}
    part = next((p for p in world.get("parts") or [] if JAATA.search(f"{p.get('name')} {p.get('id')}".replace("_", " ")) and not CHAIN.search(str(p.get("name"))) and len(p.get("box") or []) == 4), None)
    pulls = [(n, v) for n, v in at.items() if isinstance(v, list) and len(v) >= 3 and isinstance(v[0], (list, tuple)) and CHAIN.search(n)]
    points = tarteeb(at, f"{(part or {}).get('name') or ''}")
    if not part or len(points) < 8 or not any(CHAIN.search(str(x)) or CHOTI.search(str(x)) for x in lines):
        return None
    if not pulls and (way := _chadhai(points)) and any(CHAIN.search(str(x)) for x in lines):
        pulls = [(next((n for n in at if CHAIN.search(n)), "chain"), way)]
    if not pulls:
        return None
    name, chain = max(pulls, key=lambda q: max(p[0] for p in q[1]))
    return {"part": part["id"], "points": points, "chain": sorted(([float(a), float(b)] for a, b in chain), key=lambda q: q[0]), "chain_naam": name,
            "box": part["box"], **({"khamba": at[k]} if (k := next((k for k in at if re.search(r"(?i)oonchai|height|unchai", k) and not isinstance(at[k][0], list)), None)) else {})}


def _chadhai(points: list) -> list:
    """The way's climb to a peak higher than the one before it, from the dip between them: what a pull is needed for. The map of 11.6's second roller coaster (job bi6-g, 31 December 2026) had the whole rail in 22 points and its chain by no
    name; the car was then slid from place to place, through the air. [] when the way has no such climb."""
    high = min(range(len(points)), key=lambda i: points[i][1])
    if high < 3:
        return []
    dip = max(range(high), key=lambda i: points[i][1])
    if dip < 1 or min(p[1] for p in points[:dip]) <= points[high][1] + 2 or points[dip][1] - points[high][1] < 8 or high - dip < 2:
        return []
    return points[dip:high + 1]


def taiyaar(form: dict, picture=None) -> dict:
    """The form with the way found on its picture: {"part", "raah": [[x, y], ...], "ghar": s of the thing where it stands, "chain": [s from, s to], ...}. The way under the thing itself is hidden by it: it is drawn through."""
    points = rail(picture, form["points"])
    if points[-1][1] <= min(q[1] for q in points) + 0.3:             # the map's way ends on the peak: a peak goes down on its other side as it came up, or the car would stand up there as on the slope
        x, back = points[-1][0], [q for q in points[:-1] if points[-1][0] - q[0] < 6][::-1]
        points = points + [[2 * x - q[0], q[1]] for q in back]
    b = form["box"]
    foot = ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)                    # square to the way from its middle: of a car that leans on a slope the lowest point is not where it stands
    raah = Raah(points)
    ghar = raah.paas(*foot)
    half = (b[2] - b[0]) / 200 + 0.012                               # where the thing stands the picture shows the thing and no rail: an even bend from the one side of it to the other
    i0, i1 = raah._i(ghar - half)[0], raah._i(ghar + half)[0]
    if 2 < i0 < i1 < len(points) - 3:
        a, z = points[i0], points[i1]
        ta, tz = [points[i0][k] - points[i0 - 3][k] for k in (0, 1)], [points[i1 + 3][k] - points[i1][k] for k in (0, 1)]
        n = i1 - i0
        ka, kz = n / 3, n / 3
        for j in range(1, n):
            u = j / n
            h = (2 * u ** 3 - 3 * u * u + 1, u ** 3 - 2 * u * u + u, 3 * u * u - 2 * u ** 3, u ** 3 - u * u)
            points[i0 + j] = [h[0] * a[k] + h[1] * ta[k] * ka + h[2] * z[k] + h[3] * tz[k] * kz for k in (0, 1)]
        points = _naram(points, 3)
        raah = Raah(points)
        ghar = raah.paas(*foot)
    top = [i for i in raah.chotiyan if raah.L[i] > ghar]
    s0 = max(ghar, raah.paas(*form["chain"][0]))
    s1 = raah.L[top[0]] if top else raah.paas(*form["chain"][-1])
    # where it comes to stand when nothing pulls it: where the picture has it, if that is low; one that the picture shows up on the first peak comes to stand in the dip, at the foot of the second hill
    dip = max((i for i in range(len(points)) if raah.L[i] < s1), key=lambda i: points[i][1], default=None)
    neeche = ghar
    if dip is not None and raah.L[dip] > ghar + 0.05:
        first = min(points[i][1] for i in range(dip + 1))
        neeche = ghar if raah.at(ghar)[1] / H * 100 > first + 0.6 * (points[dip][1] - first) else raah.L[dip] + 0.01
    return {**{k: form[k] for k in ("part", "box", "chain_naam", "khamba") if k in form}, "raah": [[round(x, 2), round(y, 2)] for x, y in points], "ghar": round(ghar, 4), "neeche": round(neeche, 4),
            "chain": [round(max(s0, neeche), 4), round(max(s0, min(s1, raah.paas(*form["chain"][-1]) + 0.01)), 4)], "choti2": round(s1, 4)}


def for_player(form: dict, sentences: list) -> dict:
    """A shot of the film player: the run bent to the voice. ``sentences``: with "text", "dur", "after" and, where known, when the voice says each word."""
    raah, lines, t = Raah(form["raah"]), [], 0.0
    for s in sentences:
        long, text = float(s["dur"]), s["text"]
        def kab(w, text=text, long=long, a=t):
            at = str(text).lower().find(str(w).lower())
            return None if at < 0 else a + min(long - 0.2, text.when(at, long) if hasattr(text, "when") else at / max(1, len(str(text))) * long)
        lines.append({"bol": str(text), "a": t, "b": t + long, "kab": kab})
        t += long + float(s.get("after") if s.get("after") is not None else 0.45)
    got = kaho(raah, lines, form["ghar"], (form["chain"][0], form["choti2"]), form.get("neeche"))
    naam = [[n, x, y, round(at, 2), round(r["b"] + 0.3, 2)] for n, x, y in form.get("naam") or [] for r in lines[:1] if (at := r["kab"](n)) is not None]
    return {**form, **got, "naam": naam, "L": [round(x, 4) for x in raah.L]}


def jaanch(form: dict) -> list:
    """The run read back: does the thing stay on its way, does it never leap, does it come back when nothing pulls it, does it reach the higher peak when the motor runs?"""
    out, rows = [], form["rows"]
    fast = max([abs(b[1] - a[1]) / max(1e-6, b[0] - a[0]) for a, b in zip(rows, rows[1:])] or [0.0])
    if fast > 1.6:
        out.append(f"it leaps: {fast:.1f} widths a second")
    if any(k[2] == "band" for k in form["likha"]):
        a, b, _ = next(k for k in form["likha"] if k[2] == "band")
        free = [s for t, s in rows if a <= t <= b]
        if free and max(free) > form["choti2"] - 0.02:
            out.append("with the motor off it gets over the higher peak")
        if free and max(free) < form.get("neeche", form["ghar"]) + 0.03:
            out.append("with the motor off it does not climb the second hill at all, so nothing is seen to come back")
    if form["motor"] and rows[-1][1] < form["chain"][1] - 0.03:
        out.append("with the motor on it does not come to the second peak")
    return out


def zameen(picture) -> str:
    """The colour of the ground at the picture's foot: what is shown under it where the picture is moved up from the written line."""
    from PIL import Image
    im = (picture if isinstance(picture, Image.Image) else Image.open(picture)).convert("RGB")
    row = im.crop((0, int(im.height * 0.97), im.width, im.height)).resize((1, 1), Image.BOX).getpixel((0, 0))
    return "#%02x%02x%02x" % row


def apply(film: dict, maps: dict, picture) -> list:
    """Every shot whose world is a thing on a way with a pull on it is run by energy: its form gets ``patri``, and what the maker had the thing do is left out. ``picture``: a world's picture (a path) or None. The shots' ids."""
    norm = lambda x: re.sub(r"[^a-z0-9]+", " ", str(x or "").lower()).strip()
    worlds, done = {norm(k): v for k, v in (maps.get("worlds") or {}).items()}, []
    for shot in film.get("shots") or []:
        world = worlds.get(norm(shot.get("place")))
        if not world or shot.get("ghatna"):
            continue
        said = [str(s.get("roman") or "") for s in shot.get("sentences") or []]
        form = pehchano(world, said)
        if not form:
            continue
        path = picture(world)
        try:
            form = taiyaar(form, path)
        except Exception:                            # no picture to read, or nothing found on it: the map's own points carry it
            form = taiyaar(form, None)
        if path:
            form["zameen"] = zameen(path)
        its = next(p for p in world["parts"] if p["id"] == form["part"])
        # what the peak stands for in the lesson ("doosri choti = PS I ka acceptor"): a plate in the hill under the peak, once it has been pulled up there
        peak = Raah(form["raah"]).at(form["choti2"])
        form["mel"] = next((str(p.get("label")) for s in shot.get("sentences") or [] for p in s.get("pins") or [] if " = " in str(p.get("label")) and math.hypot(float(p.get("x", 0)) / 100 - peak[0], float(p.get("y", 0)) / 100 * H - peak[1]) < 0.06), "")
        # the first peak bears its name when the voice says it (the second one has what it stands for)
        top = min((p for p in form["raah"] if p[0] < Raah(form["raah"]).at(form["ghar"])[0] * 100 + 8), key=lambda p: p[1])
        form["naam"] = [[str(n), round(top[0], 2), round(top[1], 2)] for n, p in (world.get("at") or {}).items() if p and not isinstance(p[0], (list, tuple)) and math.hypot(p[0] - top[0], (p[1] - top[1]) * H) < 3
                        and norm(n) not in (norm(its.get("name")), norm(its["id"])) and any(norm(n) in norm(x) for x in said)][:1]
        shot["patri"] = form
        visual = shot.setdefault("visual", {})
        visual["parts"] = [p for p in visual.get("parts") or [] if p.get("id") == form["part"]] or [{"id": its["id"], "name": its.get("name") or "", "looks": its.get("looks") or "", "seen": "side", "state": 0}]
        for s in shot.get("sentences") or []:
            for gone in ("acts", "moves", "arrows", "pins", "names", "focus", "effects", "reacts", "cycles", "grows", "fuses"):
                if s.get(gone):
                    s[gone] = []
            s["zoom"] = {"x": 50, "y": 50, "scale": 1.0}
        shot.pop("dive", None)
        shot.pop("frame", None)
        shot["whole"] = True
        done.append(shot.get("id"))
    return done
