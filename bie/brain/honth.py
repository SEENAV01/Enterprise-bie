"""A face that speaks with the voice: lips from the words themselves, eyes that feel and blink (``bie.honth/1``, 1 January 2027; NIYAM TG-226).

Navin (1 January 2027, 12:12): "asli acting ni but halki fulki barrekiyan lip synchronisation smile hasna aankh meechna ... confusion dikhana (bhav na sahi but use dekhne ke baad aisa feel to ho ki ab wo confuse hai ya chowk raha hai". BIE has had eight heads of each of its puppets since 30 December, for its
games: as he is, speaking, his mouth wide, glad, sad, troubled, astonished, his eyes shut. They lie on one another to a hair, so a face is two halves that are chosen apart (``jodo``): the eyes of one and the mouth of another. Troubled eyes over a speaking mouth is a doubt being asked. Nothing new is painted for it.

When the mouth is open comes from the line the voice reads. A line of Hindi is written as it sounds: each letter is a syllable, आ opens the mouth wide, इ a little, प ब म shut it. So the syllables, each as long as it is said, are laid over the time in which the voice is heard (``aawaaz``: its loudness; where it is silent
the mouth is shut), and no AI and no other program is needed (``shakal``). Another language of such a script needs nothing new. Of a person who lives or has lived BIE makes no speaking face."""
from __future__ import annotations

import math

BAND, AADHA, KHULA = "band", "aadha", "khula"
MUH = {BAND: "aam", AADHA: "bol", KHULA: "gol"}                 # the head whose mouth it is (``jeeti.CHEHRE``)
AANKH = ("aam", "khush", "udaas", "pareshan", "hairan")          # the heads whose eyes can be worn; "band" shuts them
SWAR = {"आ": (KHULA, 1.4), "ऐ": (KHULA, 1.2), "औ": (KHULA, 1.2), "ओ": (KHULA, 1.1), "ऑ": (KHULA, 1.1), "ए": (AADHA, 1.1), "ई": (AADHA, 1.1), "ऊ": (AADHA, 1.1), "इ": (AADHA, 0.7), "उ": (AADHA, 0.7), "अ": (AADHA, 0.8), "ऋ": (AADHA, 0.8)}
MATRA = dict(zip("ाैौोॉेीूिुृ", "आऐऔओऑएईऊइउऋ"))
MILTE = set("पफबभम")                                             # said with the lips together
CHHOTA = 0.07                                                     # seconds: a mouth does not change faster
PALAK, HAR = 0.12, 3.4                                            # a blink, and about how often


def akshar(text: str) -> list:
    """The syllables of a line as [(the mouth's shape, its length)]: lengths are shares, not seconds. A rest stands for each mark."""
    out, i, t = [], 0, str(text or "")
    while i < len(t):
        c = t[i]
        if c in SWAR:
            out.append(SWAR[c])
        elif "\u0915" <= c <= "\u0939" or "\u0958" <= c <= "\u095f":
            if c in MILTE:
                out.append((BAND, 0.35))
            j = i + 1 + (i + 1 < len(t) and t[i + 1] == "\u093c")
            nxt = t[j] if j < len(t) else ""
            if nxt == "\u094d":                                   # no vowel: it runs into the next
                out.append((AADHA, 0.3))
                i = j
            elif nxt in MATRA:
                out.append(SWAR[MATRA[nxt]])
                i = j
            else:
                last = j >= len(t) or not ("\u0900" <= t[j] <= "\u097f")      # the last letter's own "a" is not said: कम, not कमा
                out.append((AADHA, 0.3) if last and out and i and "\u0900" <= t[i - 1] <= "\u097f" else SWAR["अ"])
                i = j - 1
        elif c.isalnum():
            out.append((AADHA, 0.7))
        elif c in "।,;:?!—–.…":
            out.append((BAND, 1.6))
        i += 1
    return out


def bole(aawaaz: list, har: float, kam: float = 0.12) -> list:
    """The stretches in which a voice is heard, [(from, to)] in seconds, of its loudness ``aawaaz`` (one number each ``har`` seconds): a gap of less than an eighth of a second is no rest."""
    top = sorted(aawaaz)[int(len(aawaaz) * 0.95)] if aawaaz else 0
    out: list = []
    for i, v in enumerate(aawaaz):
        if top and v > kam * top:
            if out and i * har - out[-1][1] < 0.125:
                out[-1][1] = (i + 1) * har
            else:
                out.append([i * har, (i + 1) * har])
    return [(round(a, 3), round(b, 3)) for a, b in out if b - a >= 0.05]


def shakal(text: str, dur: float, bolta: list | None = None) -> list:
    """[(at which second, the mouth's shape)] of a line that is said in ``dur`` seconds; ``bolta``: where the voice is heard (``bole``). It begins and ends shut."""
    parts, heard = akshar(text), bolta or [(0.0, dur)]
    whole, units = sum(b - a for a, b in heard), sum(n for s, n in parts) or 1.0
    if bolta:                                                     # where the voice rests is known: the marks take no time of their own
        parts = [(s, n) for s, n in parts if not (s == BAND and n > 1)]
        units = sum(n for _, n in parts) or 1.0

    def kab(share: float) -> float:
        left = share * whole
        for a, b in heard:
            if left <= b - a + 1e-9:
                return a + left
            left -= b - a
        return heard[-1][1]
    marks, at = [(0.0, BAND)], 0.0
    for s, n in parts:
        marks.append((kab(at / units), s))
        at += n
    for a, b in heard:
        marks.append((b, BAND))
    marks.sort(key=lambda q: q[0])
    runs = [[t, s, (marks[i + 1][0] if i + 1 < len(marks) else max(dur, t))] for i, (t, s) in enumerate(marks)]
    out: list = []
    for t, s, end in runs:
        least = 0.05 if s == BAND else CHHOTA
        if out and (s == out[-1][1] or end - t < least):          # the same again, or too short to be seen: the shape before it stays
            out[-1][2] = end
        elif end > t or not out:
            if out and out[-1][2] - out[-1][0] < 0.05:            # and one that had no time of its own gives its place away
                out[-1][1:] = [s, end]
            else:
                out.append([t, s, end])
    out = [q for i, q in enumerate(out) if not i or q[1] != out[i - 1][1]]
    if out[0][1] != BAND:
        out[0][0] = 0.05
        out.insert(0, [0.0, BAND, 0.05])
    if out[-1][1] != BAND and out[-1][2] - 0.05 > out[-1][0]:
        out.append([out[-1][2] - 0.05, BAND, out[-1][2]])
    return [(round(t, 3), s) for t, s, _ in out]


def palken(dur: float, beej: int = 0) -> list:
    """When the eyes blink in ``dur`` seconds: [(from, to)], never twice at one distance, and the same every time the film runs."""
    out, t = [], 0.9 + 0.7 * ((beej * 0.618) % 1)
    while t + PALAK < dur:
        out.append((round(t, 2), round(t + PALAK, 2)))
        t += HAR * (0.7 + 0.6 * ((math.sin(len(out) * 12.9898 + beej * 78.233) * 43758.5453) % 1))
    return out


def jodo(muh, aankh, kata: float = 0.56, naram: float = 0.05):
    """One head of two: the mouth's half of the one and the eyes' half of the other (pictures of one size, laid on each other), joined softly across the nose at ``kata`` of its height."""
    import numpy as np
    from PIL import Image
    low, high = np.asarray(muh.convert("RGBA")).astype(float), np.asarray(aankh.convert("RGBA")).astype(float)
    if low.shape != high.shape:
        raise ValueError("the two heads are of one size")
    y = np.arange(low.shape[0])[:, None, None] / low.shape[0]
    m = np.clip((y - kata) / naram + 0.5, 0, 1)
    return Image.fromarray((high * (1 - m) + low * m + 0.5).clip(0, 255).astype("uint8"), "RGBA")


def milao(heads: dict) -> dict:
    """The heads of one person laid on the first to a hair: each is moved by the few dots that make its hair and its ear, which no feeling moves, lie on those of the first."""
    import numpy as np
    from PIL import Image
    first = next(iter(heads.values()))
    base = np.asarray(first.convert("RGBA")).astype(float)
    h, w = base.shape[:2]
    part = (slice(h // 7, h * 4 // 5), slice(w // 20, w * 11 // 20))
    out = {}
    for name, im in heads.items():
        a = np.asarray(im.convert("RGBA")).astype(float)
        best = min(((float(np.abs(np.roll(np.roll(a, dy, 0), dx, 1)[part] - base[part]).mean()), dx, dy) for dx in range(-6, 7) for dy in range(-3, 4)), key=lambda q: q[0])
        out[name] = Image.fromarray(np.roll(np.roll(a, best[2], 0), best[1], 1).astype("uint8"), "RGBA")
    return out
