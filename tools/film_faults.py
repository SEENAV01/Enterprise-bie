"""The galti-suchi's detectors: faults seen in BIE's films that no check named (padav 1 of design v2, Navin's yes of
4 December 2026, 13:28: "Haan, shuru karo").

Each fault was seen in a real film and is caught here by code, so it cannot come back unseen:
- a copy left behind: a part moves off its place and the place still shows it (Codex test 1 of 11.6.3c, line 40: the
  passenger stayed on the water as the boat crossed; film A's first build, line 42: PQ);
- a carrier gone back: a part that carries a rider (a move ``by`` it, rule E3) goes back to its place about two seconds
  after the trip, while a later line of the same shot points at where it left the rider (Codex test 2, lines 40-41: the
  boat was back at the left jetty while "Sawaari = H+" pointed at empty water);
- words on words: two words on the screen cover each other (Codex test 1, line 19: the NADPH equation on
  "Plastoquinone PQH2");
- a moving thing hidden under words: something the line moves stays under a word for a second or more (Codex test 2,
  line 38: the electron and H+ under "Inner side");
- moves with no motion: the form moves something on a line, yet the screen hardly changes for most of it;
- a stroke through a word: an arrow or a line of the form runs through a word that stands on the screen (job b2,
  continued on 11 December 2026, L30-L33: the band's arrow through its own title "Electrochemical Potential Gradient");
- a word that stands out too little from what lies right around its letters (k18, L37: the H+ counter, pale gold on
  the gold lumen, about 2:1; the Visual Communication Design course, 16 December 2026): a problem in ``film_look``
  under 3:1 (Navin's card, 16 December 2026, once the player's counts stood on their own dark card).

The film checks that were already there stay where they are (text outside the frame or under the subtitle, a still
screen, a see-through part in ``film_look``; word cards, molecules in a museum look in ``film_check``; a spin that is not
round in ``film_build``). The functions here are pure: ``film_look`` gives them what it records on each step (boxes in
screen pixels: [x, y, w, h]) and ``film_check`` gives them the form.
"""
from __future__ import annotations

import math
import re

COVER = 0.30          # two words whose overlap is this share of the smaller one cover each other
HIDDEN = 0.50         # a moving thing this much under a word is hidden by it
HIDDEN_S = 1.0        # ... for this long in one line
COPY_DIFF = 15.0      # change at a part's place (largest colour change, 0-255), before and after it left, below
                      # which it is still drawn there (a copy measured 9.9; emptied places 25.9 and up)
COPY_MIN_AREA = 900   # parts smaller than this many screen pixels are not judged (a dot's place is mostly its background)
NEAR = 8.0            # percent of the frame: a later pin or sketch this close to a carrier's drop point points at it
STILL_SHARE = 5       # a line whose screen moved on fewer than this percent of its frames (the golden's ball tries and
                      # comes back in 1 s of a 10 s line, 10 %: a short move is still a move) ...
STILL_MOVES_S = 2.5   # ... and stood still this long, while its form moves something, did not show the move


def _area(b) -> float:
    return max(0.0, float(b[2])) * max(0.0, float(b[3]))


def _inter(a, b) -> float:
    w = min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0])
    h = min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1])
    return w * h if w > 0 and h > 0 else 0.0


def covering_words(words: list) -> list:
    """Pairs of words that cover each other: ``words`` is [[text, x, y, w, h], ...] for one moment. A word inside the
    same word (a label and its own box) is not a pair; empty texts are skipped."""
    out = []
    shown = [w for w in words if str(w[0]).strip() and _area(w[1:5]) > 0]
    for i in range(len(shown)):
        for j in range(i + 1, len(shown)):
            a, b = shown[i], shown[j]
            if str(a[0]).strip() == str(b[0]).strip():
                continue
            small = min(_area(a[1:5]), _area(b[1:5]))
            if small and _inter(a[1:5], b[1:5]) / small >= COVER:
                out.append(tuple(sorted((str(a[0]).strip()[:40], str(b[0]).strip()[:40]))))
    return sorted(set(out))


STROKE_CORE = (0.12, 0.2)   # a stroke counts as through a word when it crosses the word's box less this share at each side
                            # (across, down): one touching its edge or its first letter's tail is not through it


def strokes_through_words(words: list, groups: list, strokes: list) -> list:
    """(word, stroke) pairs where an arrow or a line runs through a word at one moment: ``words`` as for
    ``covering_words``, ``groups`` the sketch each word belongs to ("" for none, aligned with ``words``), ``strokes``
    [[sketch id, [[x, y], ...]], ...] in screen pixels, points along each drawn stroke. A word of the stroke's own sketch
    (an arrow's label) is not counted."""
    out = set()
    for (text, x, y, w, h), group in zip(words, groups or [""] * len(words)):
        if not str(text).strip() or w <= 0 or h <= 0:
            continue
        x0, x1 = x + w * STROKE_CORE[0], x + w * (1 - STROKE_CORE[0])
        y0, y1 = y + h * STROKE_CORE[1], y + h * (1 - STROKE_CORE[1])
        for sid, pts in strokes:
            if group and str(sid) == str(group):
                continue
            pts = [q for q in pts if isinstance(q, (list, tuple)) and len(q) >= 2]
            for (ax, ay), (bx, by) in zip(pts, pts[1:]):
                steps = max(1, int(math.hypot(bx - ax, by - ay) / 2))
                if any(x0 <= ax + (bx - ax) * k / steps <= x1 and y0 <= ay + (by - ay) * k / steps <= y1
                       for k in range(steps + 1)):
                    out.add((str(text).strip()[:40], str(sid)))
                    break
    return sorted(out)


def _core(box, share: float = 1 / 3):
    """The middle of a sprite's box: a moving sprite's box holds its glow and its tail, the thing itself is the middle
    third (an electron of Codex test 2, line 38: a 125 px box, a 40 px ball)."""
    x, y, w, h = box
    return [x + w * (1 - share) / 2, y + h * (1 - share) / 2, w * share, h * share]


def hidden_movers(words: list, movers: list) -> list:
    """(word, mover) pairs where a moving thing is mostly under a word at one moment; ``movers`` is
    [[move index, x, y, w, h], ...]."""
    out = []
    for m in movers:
        box = _core(m[1:5])
        if not _area(box):
            continue
        for w in words:
            if str(w[0]).strip() and _inter(box, w[1:5]) / _area(box) >= HIDDEN:
                out.append((str(w[0]).strip()[:40], m[0]))
    return sorted(set(out))


# the name of a place (a side, a bank, a region): it belongs to the place and stays there; on a moving thing it reads as
# that thing's name (Codex test 2, lines 37-39: "Inner side" written on the electron and PQ as they arrived)
PLACE_WORDS = re.compile(r"(?i)\b(side|lumen|stroma|matrix|bank|kinara|kinare|region|zone|space|cytoplasm|outside|inside|"
                         r"andar|bahar|upar|neeche|north|south|east|west|uttar|dakshin|purab|paschim|ocean|sea|desert|"
                         r"plateau|plain|valley|layer|atmosphere|crust|mantle|core)\b")


def place_on_movers(words: list, movers: list, parts: list) -> list:
    """Place names lying on a moving thing at one moment: a word naming a place (``PLACE_WORDS``) over the middle of a
    moving sprite, or over a cut part away from its home. Returns the place words."""
    things = [_core(m[1:5]) for m in movers]
    for pid, op, now, home in parts:
        shift = max(abs(now[0] - home[0]) / max(1.0, home[2]), abs(now[1] - home[1]) / max(1.0, home[3]))
        if op >= 0.2 and shift >= 0.1:
            things.append(now)
    out = set()
    for w in words:
        text = str(w[0]).strip()
        if not PLACE_WORDS.search(text):
            continue
        for t in things:
            hit = _inter(t, w[1:5])
            if hit and hit / max(1.0, min(_area(t), _area(w[1:5]))) >= COVER:
                out.add(text[:40])
    return sorted(out)


def hidden_long(steps: list, step_s: float) -> list:
    """The words that hide a moving thing (or sit on one) for ``HIDDEN_S`` or more in a row: ``steps`` is one line's
    list of hidden_movers results (pairs) or place_on_movers results (words), one per step of ``step_s`` seconds.
    Returns [(word, seconds)], longest first."""
    run, best = {}, {}
    for pairs in steps:
        now = set(pairs)
        for key in list(run):
            if key not in now:
                del run[key]
        for key in now:
            run[key] = run.get(key, 0.0) + step_s
            best[key] = max(best.get(key, 0.0), run[key])
    words = {}
    for key, s in best.items():
        word = key[0] if isinstance(key, tuple) else key
        if s + 1e-6 >= HIDDEN_S:
            words[word] = max(words.get(word, 0.0), s)
    return sorted(((w, round(s, 1)) for w, s in words.items()), key=lambda x: -x[1])


# the screens a child may watch on (Navin, 9 December 2026, 12:42: "bacha kaise bhi dekhe tv par dekhe tab par dekhe
# laptop par dekhe phone par ... portrait mein dekhe har hisab ke liye cheeje honi chahiye"): the 16:9 film's width on that
# screen and how far the eye is from it, in millimetres. A size is judged as the angle it makes at the eye (arcminutes), so
# one bar holds on every screen; a phone held upright shows the 16:9 film smallest (about half the angle of the others).
SCREENS = {"phone_upright": (68.0, 300.0), "phone_sideways": (140.0, 300.0), "laptop": (300.0, 600.0),
           "tv": (1100.0, 3000.0)}
THING_ARCMIN = 40.0   # the thing a line acts on (a molecule, an ion, an electron): about 3.5 mm on a phone 30 cm away.
                      # Navin called the water small in Claude's demo v2 of 11.6.3b (11:40): it made about 24' upright
WORD_ARCMIN = 24.0    # a word's box (a name card, a big word): about 2 mm high upright, easy to read at 30 cm
LETTERS = {"phone_upright": 1.78}   # an upright phone plays the film's own upright page (tall.html, and its MP4), whose
                      # letters are 1.78 times as large beside the picture as in the 16:9 frame measured here. Measured on
                      # that page at 390 x 844 (12.6b, 24 December 2026): the smallest name is 15 px high, 30'
WORD_HELD = 2         # a word counts once it stays this many steps (a word flying past is not judged)


def arcmin(px: float, screen: str, view_px: float = 1280.0) -> float:
    """The angle at the eye, in arcminutes, of ``px`` pixels of a ``view_px``-wide 16:9 frame shown on ``screen``."""
    width_mm, eye_mm = SCREENS[screen]
    return 2 * math.degrees(math.atan(px / view_px * width_mm / 2 / eye_mm)) * 60


def screen_sizes(steps: list, view_px: float = 1280.0) -> dict:
    """How big one line looks on every screen. ``steps`` is the line's list of what film_look saw on each step: ``things``
    (the boxes of every moving sprite and every reacting molecule in view) and ``words`` ([text, x, y, w, h]). The line's
    thing is the largest thing on the screen, taken at its middle (median) over the steps that show one; its word is the
    smallest word that stays ``WORD_HELD`` steps, taken at its own median height. The frame is the film's stage, whose
    width each step gives (``stage``: [x, y, w, h]; the page's margins are not the film), else ``view_px``. Returns the
    pixels and, per screen, the arcminutes; None where the line shows no thing or no word."""
    widths = sorted(s["stage"][2] for s in steps if s.get("stage") and s["stage"][2] > 0)
    view_px = widths[len(widths) // 2] if widths else view_px
    told = lambda s: [[0, 0, *b[1:3]] for b in (s.get("gawah") or {}).get("cheez") or [] if b[0] >= TOLD_IN and s["gawah"].get("f", 9) - s["gawah"].get("a", 0) >= TOLD_REST]      # what goes in a told world is drawn on a canvas; judged once the eye has come to rest
    paas = TOLD_CLOSE if any(told(s) for s in steps) and not any(s.get("things") for s in steps) else {}
    largest = sorted(max(max(b[2], b[3]) for b in [*(s.get("things") or []), *told(s)]) for s in steps if s.get("things") or told(s))
    heights = {}
    for s in steps:
        if (s.get("gawah") or {}).get("akshar"):
            heights.setdefault("the smallest name", []).append(s["gawah"]["akshar"])
        for w in s.get("words") or []:
            heights.setdefault(w[0], []).append(w[4])
    held = [sorted(h)[len(h) // 2] for h in heights.values() if len(h) >= WORD_HELD]
    thing = largest[len(largest) // 2] if largest else None
    word = min(held) if held else None
    return {"thing_px": thing, "word_px": word, "frame_px": view_px,
            "screens": {name: {"thing": None if thing is None else round(arcmin(thing * paas.get(name, 1), name, view_px), 1),
                               "word": None if word is None else round(arcmin(word * LETTERS.get(name, 1), name, view_px), 1)}
                        for name in SCREENS}}


TOLD_IN = 0.75            # of what a line tells of, at least this much lies in the picture once the eye has come to rest
TOLD_REST = 1.6           # s after which the eye has come to rest on a new thing (its way is 97 % done)
TOLD_CLOSE = {"phone_upright": 1.7}      # an upright phone shows what a told world tells of a second time, close by, at least so much larger (studio_player.html: CLOSE_MIN)
CUT = 2.0                 # % of a world's picture that may be cut away to fill its frame


def _bolte(text: str) -> list:
    return re.findall(r"[^\W_]+[⁺⁻]*", str(text or "").lower())


def told_unseen(steps: list, bol: str | None = None) -> list:
    """What a line of a told world names and the picture does not show, with the sound off. ``bol``: the line as it is spoken: only a name that is said has to stand there (the seat through which a thing passes is seen, and bears none). ``steps``: film_look's ``gawah`` of each step of the line ({"f", "a": since when this is told of, "kaun": [[key, name, share in the picture, is its name
    there, width, height, "ghar"?]]}). A thing is judged once the eye has come to rest on it, by its best moment: what was told of in passing is not. Returns the faults in words."""
    best, named_ = {}, set()
    for s in steps:
        named_ |= {row[0] for row in s.get("kaun") or [] if row[3]}      # a name counts whenever it stood there: it comes with its word, and the word may be the line's last
        for row in s.get("kaun") or [] if s.get("f", 0) - s.get("a", 0) >= TOLD_REST else []:
            key = (row[0], len(row) > 6)
            best[key] = [row[1], max(row[2], best[key][1] if key in best else 0), row[0]]
    out, said = [], None if bol is None else _bolte(bol)
    kaha = lambda name: said is None or bool(n := _bolte(name)) and any(said[i:i + len(n)] == n for i in range(len(said)))
    for (_, ghar), (name, share, key) in best.items():
        if share < TOLD_IN:
            out.append(f"'{name}' is told of, and {'the part it lies in is cut off' if ghar else 'it is not in the picture'}: {share:.0%} of it is seen")
        elif key not in named_ and kaha(name):
            out.append(f"'{name}' is told of, and its name stands nowhere in the picture")
    return list(dict.fromkeys(out))


JHALAK = 1.0              # s: a name that stands for less than this and goes is not read, and what bore it is not understood (H₂O at the breaking molecule, 11.7.2 b: 0.8 s, the place where Navin was most lost when he watched it without sound, 31 December 2026)


def jhalak(steps: list, step_s: float) -> list:
    """The names that come on a canvas and are gone before they can be read: [(name, how long it stood, at which step it came)]. ``steps``: the names written at each step of one shot (None: no canvas then). A name that stands at the shot's first or last step is cut off by
    the shot and not by itself; one that only counts on ("2 × CO₂", "3 × CO₂"), or gets the sign of its state ("P700", "P700*", "P700⁺"), is one name."""
    ek = lambda name: re.sub(r"[²³⁴]?[⁺⁻]$|\*+$", "", re.sub(r"\d+(?:[.,]\d+)?", "#", str(name)))
    out, since, last = [], {}, {}
    if not any(s is not None for s in steps):
        return []
    pehla, ant = next((i for i, s in enumerate(steps) if s is not None), 0), next((i for i in range(len(steps) - 1, -1, -1) if steps[i] is not None), 0)
    for i in range(pehla, ant + 2):
        now = {ek(x): x for x in (steps[i] if i <= ant and steps[i] is not None else [])}
        for k in now:
            if k not in since or i - last[k][0] > 2:                      # a name under which another passed for a step has not gone
                since[k] = i
            last[k] = (i, now[k])
        for k in [k for k in since if i - last[k][0] == 2 or i == ant + 1]:
            long = (last[k][0] - since[k] + 1) * step_s
            if since[k] > pehla and last[k][0] < ant - 1 and long < JHALAK:
                out.append((last[k][1], round(long, 2), since[k]))
            del since[k]
    return sorted(out, key=lambda x: x[2])


def too_small(sizes: dict) -> list:
    """The screens on which a line's thing or word is under its bar: [(screen, "thing" | "word", arcminutes)]."""
    out = []
    for name, got in sizes["screens"].items():
        if got["thing"] is not None and got["thing"] < THING_ARCMIN:
            out.append((name, "thing", got["thing"]))
        if got["word"] is not None and got["word"] < WORD_ARCMIN:
            out.append((name, "word", got["word"]))
    return out


# a word must stand out from what lies behind it (promise 4, names right and readable; the Visual Communication Design
# course of the checklist, 16 December 2026). The ratio is WCAG 2's: (lighter + 0.05) / (darker + 0.05) of relative
# luminance, 1 for none, 21 for black on white; 3 is its floor for large text (every word on a BIE screen is a name card,
# a big word or a label, never a paragraph), 4.5 its floor for ordinary text
WORD_CONTRAST = 3.0
WORD_CONTRAST_GOOD = 4.5
CONTRAST_PAD = 0.15       # the word's box widened by this share of its height each side, so its ground is in the crop
CONTRAST_HELD = 2         # a word is judged once it stands on this many frames of its line (a second's half each): a
                          # word caught once, as a cut fades one picture into the next, is not (k13's L12, 0.3 s)


def _luminance(rgb):
    """Relative luminance (WCAG 2, sRGB) of an array of 0-255 RGB pixels."""
    import numpy as np
    c = np.asarray(rgb, dtype=np.float64) / 255.0
    c = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]


RING = (1, 3)             # the ground a letter is read against: the pixels 1 to 3 px around its ink (the first pixel
                          # out is half ink on a drawn edge); a dark halo or the word's own card is that ground


def ink_colour(css):
    """(r, g, b) of a computed CSS colour ("rgb(255, 255, 255)", "rgba(8, 26, 33, 0.9)"), or None (none, a gradient)."""
    m = re.match(r"rgba?\(\s*([\d.]+)[,\s]+([\d.]+)[,\s]+([\d.]+)", str(css or ""))
    return tuple(round(float(v)) for v in m.groups()) if m else None


def _grow(mask, r: int):
    """A mask widened by ``r`` pixels every way (a square)."""
    import numpy as np
    h, w = mask.shape
    out = np.zeros_like(mask)
    padded = np.pad(mask, r)
    for dy in range(2 * r + 1):
        for dx in range(2 * r + 1):
            out |= padded[dy:dy + h, dx:dx + w]
    return out


def word_contrast(crop, ink=None):
    """How well a word stands out from what lies right around its letters, from the screen's own pixels (what the child
    sees: a word's colour in the page says nothing of the picture behind it). ``crop`` is the word's box, a little
    widened, cut from the full-size frame (a PIL image); ``ink`` the letters' own colour from the page ((r, g, b) or a
    CSS colour), which says on which side of the ground the letters lie.

    The ground is the crop's border (outside the word); the ink is every pixel past the midpoint from the ground towards
    the ink's side, taken at its 80th percentile that way (a letter's edge pixels are half ink, half ground); what the
    ink is read against is the pixels ``RING`` around it, at their middle (median). So a dark halo round light letters,
    or the word's own dark card, counts as their ground, as the eye reads it: white letters on a yellow picture are weak
    (about 2:1), the same letters with a dark edge are not. Without ``ink`` the crop's pixels split in two (Otsu) and the
    smaller group is the ink. Returns the WCAG ratio (1 to 21), or None for a crop too small to judge. Measured on words
    drawn at known ratios from 2 to 12, 18 to 44 px high, light on dark and dark on light, saved as the film's frames are
    (JPEG 85, 1280x720): within 8 % of the true ratio; on frames saved at half size the ratio read up to 40 % low, so
    the measure runs on the full frame."""
    import numpy as np
    lum = _luminance(crop.convert("RGB"))
    if lum.shape[0] < 6 or lum.shape[1] < 6:
        return None
    if float(lum.max() - lum.min()) < 1e-4:
        return 1.0
    border = np.concatenate([lum[:2].ravel(), lum[-2:].ravel(), lum[:, :2].ravel(), lum[:, -2:].ravel()])
    ground = float(np.median(border))
    rgb = ink_colour(ink) if isinstance(ink, str) else ink
    if rgb is not None:
        fill = float(_luminance(np.array([[rgb]], dtype=np.float64))[0, 0])
        light = fill > ground
        cut = ((fill + 0.05) * (ground + 0.05)) ** 0.5 - 0.05       # the midpoint, as ratios go
        mask = lum >= cut if light else lum <= cut
    else:
        hist, edges = np.histogram(lum, bins=64)
        w, mids = hist.astype(np.float64), (edges[:-1] + edges[1:]) / 2
        best, cut = -1.0, None
        for i in range(1, 64):
            w0, w1 = w[:i].sum(), w[i:].sum()
            if w0 and w1:
                between = w0 * w1 * ((w[:i] * mids[:i]).sum() / w0 - (w[i:] * mids[i:]).sum() / w1) ** 2
                if between > best:
                    best, cut = between, edges[i]
        low = lum < cut
        mask = low if low.sum() <= (~low).sum() else ~low
        light = float(lum[mask].mean()) > float(lum[~mask].mean())
    if mask.sum() < 4:
        return 1.0
    ring = _grow(mask, RING[1]) & ~_grow(mask, RING[0])
    if ring.sum() < 4:
        return None
    k = float(np.percentile(lum[mask], 80 if light else 20))
    g = float(np.median(lum[ring]))
    return round((max(g, k) + 0.05) / (min(g, k) + 0.05), 2)


def contrast_box(box, frame_w: int, frame_h: int):
    """The crop of a word's box [x, y, w, h] for ``word_contrast``: widened by ``CONTRAST_PAD`` of its height, inside the
    frame; None when too little of it is on the screen."""
    x, y, w, h = (float(v) for v in box)
    pad = max(2.0, h * CONTRAST_PAD)
    x0, y0 = max(0, round(x - pad)), max(0, round(y - pad))
    x1, y1 = min(frame_w, round(x + w + pad)), min(frame_h, round(y + h + pad))
    return (x0, y0, x1, y1) if x1 - x0 >= 6 and y1 - y0 >= 6 else None


def weak_words(seen: list) -> list:
    """The words of one line that stand out too little: ``seen`` is [(word, ratio), ...] over the line's frames. A word
    is judged at its middle (median) ratio, so a word fading in or out is not judged on its faint frames, and only once
    it stands on ``CONTRAST_HELD`` frames. Returns [(word, ratio)] for words under ``WORD_CONTRAST_GOOD``, weakest
    first."""
    ratios = {}
    for word, ratio in seen:
        if ratio is not None:
            ratios.setdefault(word, []).append(ratio)
    out = [(w, sorted(r)[len(r) // 2]) for w, r in ratios.items() if len(r) >= CONTRAST_HELD]
    return sorted((x for x in out if x[1] < WORD_CONTRAST_GOOD), key=lambda x: x[1])


def moved_off(home, now, op: float) -> bool:
    """A part has left its place: its box no longer overlaps where it lay, or it has faded away."""
    return op < 0.2 or _inter(home, now) <= 0.1 * max(1.0, _area(home))


def copy_diff(before, after) -> float:
    """How much a place changed between two crops of it (PIL images): per pixel the largest change of red, green or
    blue (0-255; in grey an orange molecule on a pink membrane barely differs from the membrane), at 64 px wide and
    softened a little, the least over a shift of up to 3 px either way (a copy drawn a few pixels off its cut is still
    a copy: Codex test 1, line 40, the passenger sat 2-3 px higher)."""
    from PIL import ImageChops, ImageFilter, ImageStat
    w = 64
    h = max(8, round(w * before.height / max(1, before.width)))
    soft = lambda im: im.convert("RGB").resize((w, h), resample=2).filter(ImageFilter.GaussianBlur(1.2))
    a, b = soft(before), soft(after)
    inner = (4, 4, w - 4, h - 4)                       # the shifted edge (offset wraps around) is never counted
    best = 255.0
    for dx in range(-3, 4):
        for dy in range(-3, 4):
            r, g, bl = ImageChops.difference(a, ImageChops.offset(b, dx, dy)).crop(inner).split()
            best = min(best, ImageStat.Stat(ImageChops.lighter(ImageChops.lighter(r, g), bl)).mean[0])
    return best


def copies_left(track: list) -> list:
    """The parts whose place still shows them after they left it. ``track`` is the kept frames in order:
    [(image, world box, parts, shot)], parts as [[id, op, now box, home box], ...] in screen pixels. A part's place is
    cropped on the last frame of the same shot where it lay at home, and again on each frame where it has wholly left
    that place (its box no longer over it) or faded; the place barely changing means the part is still drawn there (a
    plate not filled under it, a cut smaller than the thing). The camera may move between the two: each crop is the
    place as that frame shows it. Measured on four films (4 December 2026): the passenger's copy changed 9.9; places
    truly emptied changed 25.9 (PQ, Codex test 1) to 51.5 (the boat). Not caught yet: a faint ghost left by a part that
    moved only part of its length (film A's first build, line 42). Returns [(part id, least change, first frame index)]."""
    at_home, found, shot_now = {}, {}, object()
    for index, (image, world, parts, shot) in enumerate(track):
        if shot != shot_now:
            at_home, shot_now = {}, shot
        for pid, op, now, home in parts:
            if _area(home) < COPY_MIN_AREA:
                continue
            box = (int(home[0]), int(home[1]), int(home[0] + home[2]), int(home[1] + home[3]))
            if box[0] < 0 or box[1] < 0 or box[2] > image.width or box[3] > image.height:
                continue                            # its place is partly off the screen: not judged
            shift = max(abs(now[0] - home[0]) / max(1.0, home[2]), abs(now[1] - home[1]) / max(1.0, home[3]))
            if shift < 0.02 and op >= 0.9:
                at_home[pid] = image.crop(box)
                continue
            if not moved_off(home, now, op) or pid not in at_home:
                continue                            # still over its place, or never seen at home in this shot
            diff = copy_diff(at_home[pid], image.crop(box))
            if diff < COPY_DIFF:
                key = (shot, pid)
                was = found.get(key)
                found[key] = (pid, min(was[1], round(diff, 1)) if was else round(diff, 1), was[2] if was else index)
    return sorted(found.values(), key=lambda x: x[2])


def _points_of(sentence: dict) -> list:
    """Where a line points on the picture: its pins and its sketches (rings, arrows, words), as (x, y, what). A move
    that starts where the rider was let go is the rider going on (film A of 11.6.3c: PQ lets the electron go and the
    next line takes the electron on to Cytochrome B6f), not a look at the empty spot, so moves are not counted."""
    out = []
    for p in sentence.get("pins") or []:
        if isinstance(p.get("x"), (int, float)) and isinstance(p.get("y"), (int, float)):
            out.append((float(p["x"]), float(p["y"]), str(p.get("label") or "a pin")))
    for s in sentence.get("sketch") or []:
        for pt in (s.get("points") or [])[:1]:
            if isinstance(pt, (list, tuple)) and len(pt) == 2:
                out.append((float(pt[0]), float(pt[1]), str(s.get("text") or s.get("on") or s.get("id") or "a sketch")))
    return out


def carrier_snaps(film: dict) -> list:
    """Carriers that go back to their place while the story still looks at where they left the rider (rule E3 in the
    player: the part grips, takes it along, lets it go and goes back to its place 0.65 s later, over 1.4 s). Right for
    a pump or an enzyme that works again; wrong for a boat whose passenger the next line points at."""
    out = []
    n = 0
    for shot in film.get("shots") or []:
        sentences = shot.get("sentences") or []
        first = n + 1
        for i, sentence in enumerate(sentences):
            for move in sentence.get("moves") or []:
                by, pts = str(move.get("by") or "").strip(), move.get("points") or []
                if not by or len(pts) < 2 or move.get("loop") or int(move.get("count") or 1) != 1:
                    continue
                end = pts[-1]
                hit = None
                for j in range(i + 1, len(sentences)):
                    for x, y, what in _points_of(sentences[j]):
                        if math.hypot(x - end[0], y - end[1]) <= NEAR:
                            hit = (first + j, x, y, what)
                            break
                    if hit:
                        break
                if hit:
                    out.append(f"line {first + i}: {by} carries the {move.get('what')} to ({end[0]:g}, {end[1]:g}) and "
                               f"then goes back to its place on its own about 2 s later (rule E3), but line {hit[0]} "
                               f"points at ({hit[1]:g}, {hit[2]:g}) beside that spot ({hit[3][:40]}): the picture there "
                               f"will be empty. If {by} should stay on the far side, give it its own act go toward "
                               f"({end[0]:g}, {end[1]:g}) instead of a move by it (a part that goes stays)")
        n += len(sentences)
    return out


def moves_unseen(film: dict, lines: list) -> list:
    """Lines whose form moves something (a move, or an act other than a glow, a stop or a crowd's nod) while the screen
    hardly changed: ``lines`` is film_look's lines (n, moving, still)."""
    moving_lines = set()
    n = 0
    for shot in film.get("shots") or []:
        for sentence in shot.get("sentences") or []:
            n += 1
            acts = [a for a in sentence.get("acts") or [] if a.get("do") not in ("glow", "stop", "loose")]
            if sentence.get("moves") or acts:
                moving_lines.add(n)
    out = []
    for line in lines:
        if line.get("n") in moving_lines and line.get("moving", 100) < STILL_SHARE and \
                line.get("still", 0) >= STILL_MOVES_S:
            out.append(f"line {line['n']} ({line.get('shot')}): the form moves something here, yet the screen moved on "
                       f"only {line.get('moving')} % of its frames and stood still {line.get('still')} s")
    return out


# --- the counting promise: what an equation on the screen (or in the script) writes must balance --------------------
# A written equation is a promise that nothing is made or lost: every atom and every charge on the left is on the right.
# Film A's second build (job cf3r, 11.6.3c line 7) wrote "H₂O → ½O₂ + H⁺" on the screen: one hydrogen and a charge
# short (the book: H₂O → ½O₂ + 2H⁺ + 2e⁻). The same promise holds in chemistry (2H₂ + O₂ → 2H₂O), in physics (a nuclear
# equation's mass and charge numbers) and in any subject that writes a reaction, so it is checked wherever one is written.
ELEMENTS = frozenset("""H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr
Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pt Au Hg Tl Pb Bi Po Rn Ra U Pu""".split())
# biology's named carriers, as units: a carrier's reduced form is the unit with its hydrogens; ATP is ADP with one Pi
# (the textbook's ADP + Pi → ATP, water left out as the book leaves it)
UNITS = {"NADP": {"NADP": 1}, "NAD": {"NAD": 1}, "FAD": {"FAD": 1}, "ADP": {"ADP": 1}, "Pi": {"Pi": 1}, "iP": {"Pi": 1},
         "ATP": {"ADP": 1, "Pi": 1}, "PQ": {"PQ": 1}}
_SUB = str.maketrans("₀₁₂₃₄₅₆₇₈₉⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻", "0123456789" "0123456789" "+-")
_ARROW = re.compile(r"\s*(?:->|→|⟶|—Light→|-+\[[^\]]*\]->|<=>|⇌)\s*")


def _species(token: str):
    """(coefficient, {unit: count}, charge) for one side's term, or None when it is not a species BIE can count."""
    t = token.strip().translate(_SUB).replace("½", "1/2 ").replace("^", "")
    t = re.sub(r"\[([^\]]+)\]", r"\1", t)                     # [CH₂O] is a unit of carbohydrate
    m = re.match(r"^(\d+/\d+|\d+)?\s*(.+)$", t)
    if not m:
        return None
    coef = m.group(1) or "1"
    coef = float(coef.split("/")[0]) / float(coef.split("/")[1]) if "/" in coef else float(coef)
    body = m.group(2).replace(" ", "")
    if body in ("e-", "e"):
        return coef, {}, -1
    charge = 0
    cm = re.search(r"(\d*)([+-])$", body)
    if cm and body not in ("+", "-"):
        charge = (int(cm.group(1)) if cm.group(1) else 1) * (1 if cm.group(2) == "+" else -1)
        body = body[:cm.start()]
    counts, i = {}, 0
    names = sorted(UNITS, key=len, reverse=True)
    while i < len(body):
        unit = next((u for u in names if body.startswith(u, i)), None)
        if unit:
            j = i + len(unit)
            n = re.match(r"\d+", body[j:])
            k = int(n.group(0)) if n else 1
            for key, v in UNITS[unit].items():
                counts[key] = counts.get(key, 0) + v * k
            i = j + (len(n.group(0)) if n else 0)
            continue
        em = re.match(r"([A-Z][a-z]?)(\d*)", body[i:])
        if not em or em.group(1) not in ELEMENTS:
            return None
        counts[em.group(1)] = counts.get(em.group(1), 0) + (int(em.group(2)) if em.group(2) else 1)
        i += len(em.group(0))
    return (coef, counts, charge) if counts or charge else None


def balance(text: str):
    """For one written equation: None when it cannot be counted (a word, an unknown name), else (atoms short or extra,
    charge left, charge right). Atoms are compared unit by unit; an empty dict means the atoms balance."""
    t = re.sub(r"\\ce\{(.*)\}", r"\1", text.strip())
    t = re.sub(r"->\[[^\]]*\](\[[^\]]*\])?", "->", t)
    parts = _ARROW.split(t)
    if len(parts) != 2:
        return None
    sides = []
    for side in parts:
        terms = [x for x in re.split(r"\s+\+\s+|\s*\+\s+(?=\d|[A-Z½\[])", side.strip()) if x.strip()]
        got = [_species(x) for x in terms]
        if not got or any(g is None for g in got):
            return None
        atoms, charge = {}, 0.0
        for coef, counts, q in got:
            for k, v in counts.items():
                atoms[k] = atoms.get(k, 0) + coef * v
            charge += coef * q
        sides.append((atoms, charge))
    (la, lq), (ra, rq) = sides
    diff = {k: round(ra.get(k, 0) - la.get(k, 0), 3) for k in set(la) | set(ra) if abs(ra.get(k, 0) - la.get(k, 0)) > 1e-6}
    return diff, round(lq, 3), round(rq, 3)


def written_equations(sentence: dict) -> list:
    """The equations a line writes on the screen: its formulas, and pins, sketch words and reaction labels with an arrow."""
    out = [str(s.get("text") or "") for s in sentence.get("sketch") or [] if s.get("kind") in ("formula", "text")]
    out += [str(p.get("label") or "") for p in sentence.get("pins") or []]
    out += [str(r.get("label") or "") for r in sentence.get("reacts") or []]
    return [t for t in out if _ARROW.search(t)]


def unbalanced(text: str) -> str:
    """'' when the equation balances or cannot be counted; else what is short, in words."""
    got = balance(text)
    if not got:
        return ""
    diff, lq, rq = got
    if not diff and abs(lq - rq) < 1e-6:
        return ""
    says = []
    for k, v in sorted(diff.items()):
        says.append(f"{abs(v):g} {k} {'more' if v > 0 else 'fewer'} on the right")
    if abs(lq - rq) > 1e-6:
        says.append(f"charge {lq:+g} on the left, {rq:+g} on the right")
    return "; ".join(says)


def equation_faults(film: dict) -> list:
    """Written equations that do not balance, line by line."""
    out, n = [], 0
    for shot in film.get("shots") or []:
        for sentence in shot.get("sentences") or []:
            n += 1
            for text in written_equations(sentence):
                why = unbalanced(text)
                if why:
                    out.append(f"line {n}: the screen writes {text!r}, which does not balance: {why}")
    return out
