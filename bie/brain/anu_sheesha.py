"""The round glass: what the molecules do, seen from so near that they are molecules (2 January 2027, 22:05; NIYAM TG-268).

Navin of eight actions in which the grains lay on the thing itself: of the rust "jaise laal cheentiyan aake baith gayi", of the sugar "samajh nahi aata". A molecule on a nail is as large as an ant there, and a white dot that leaves a
white cube tells nothing of why it leaves. Where the grains are bound in something solid, they are shown in a glass held over the place where it happens, and there the cause is seen: ice whose rows tremble ever more until one after
the other comes loose, sugar out of which water pulls one molecule after the other and goes away with it, iron to which oxygen comes.

What goes on in the glass is worked out and not drawn: each particle has a place and a speed, is pushed by heat, pushes away what comes too near and holds what is near (Langevin dynamics in the plane, after Lennard-Jones). Its number never
changes. What is bound is held at its place in the rows until its time comes; those times are the change of the picture itself. What becomes solid is the same run backwards.

``chalao(naam, ...)`` gives {"n", "fps", "jagah": base64 of 16-bit numbers, "roop": [the kind of each], "badal": [[which, second, kind]], "bandh": [[one, other]], "chhoot": [second of each], "kunji": [[kind, name]]}.
Lengths are in radii of the glass, y downwards. Nothing (None) without NumPy.
"""
from __future__ import annotations

import base64
import re

FPS, KADAM = 15, 6                # moments that are kept in a second, and steps of the working out between two of them
MOTA = {"H2O": .062, "cheeni": .125, "thos": .105, "Na": .07, "Cl": .105, "Fe": .1, "zang": .1, "O2": .075, "O": .055, "dana": .075}      # how near another may come (half the distance at which they touch)
NAMAK = re.compile(r"(?i)\b(?:namak|salt|sodium chloride|nacl)\b")
CHEENI = re.compile(r"(?i)\b(?:cheeni|sugar|glucose|sucrose|misri|shakkar|chini)\b")
LOHA = re.compile(r"(?i)\b(?:loh\w*|iron|keel|steel|chhad|nail)\b")


def _chale(x, kaun, chhoot, T: float, *, jagah=None, taap=None, bhar=None, pakad=None, farsh: float = 9.0, khinch=None, seed: int = 7, garmi=None):
    """The positions at every kept moment: (moments, n, 2). ``chhoot``: until when each is held at its place ``jagah`` (never let go: inf; never held: -1); ``taap``: how hard heat pushes the free ones; ``bhar``: their weight;
    ``pakad(i, j, t)``: how much two near each other hold each other; ``khinch(t)``: a force of its own on each; ``garmi(t)``: how much those in the rows tremble."""
    import numpy as np
    rng, n = np.random.default_rng(seed), len(x)
    r = np.array([MOTA[k] for k in kaun])
    s = (r[:, None] + r[None]) * 1.0
    dt, x, v = 1 / (FPS * KADAM), np.array(x, float), np.zeros((n, 2))
    taap, bhar = np.full(n, .05 if taap is None else taap), np.zeros(n) if bhar is None else np.broadcast_to(bhar, n)
    jagah, out, y = np.array(x if jagah is None else jagah, float), [], np.eye(n, dtype=bool)
    for k in range(int(T * FPS) * KADAM + 1):
        t = k * dt
        if k % KADAM == 0:
            out.append(x.copy())
        held = t < chhoot
        d = x[:, None] - x[None]
        far = np.sqrt((d ** 2).sum(2)) + y
        u = d / far[..., None]
        push = np.where(far < s, 60 * (1 - far / s), 0.0)
        if pakad is not None:
            near = (far > s) & (far < 1.55 * s)
            push -= np.where(near, pakad(t) * np.sin(np.pi * (far - s) / (.55 * s)), 0)
        push[y] = 0
        f = (push[..., None] * u).sum(1)
        f[:, 1] += bhar * ~held
        if khinch is not None:
            f += khinch(t, x)
        out_by = np.sqrt((x ** 2).sum(1))
        f -= np.where(out_by + r > 1.0, 90 * (out_by + r - 1.0), 0)[:, None] * x / (out_by[:, None] + 1e-6)
        f[:, 1] -= np.where(x[:, 1] + r > farsh, 120 * (x[:, 1] + r - farsh), 0)
        v += (f - 5.0 * v) * dt + rng.normal(0, 1, (n, 2)) * np.sqrt(2 * 5.0 * taap * dt)[:, None]
        x = x + v * dt
        if held.any():                                # in the rows: it trembles round its place, and no more
            hil = (.006 if garmi is None else garmi(t)) * np.ones(n)
            w = 9 + 5 * ((np.arange(n) * .618) % 1)
            x[held] = (jagah + hil[:, None] * np.stack([np.sin(w * t + np.arange(n) * 2.4), np.cos(.87 * w * t + np.arange(n) * 1.7)], 1))[held]
            v[held] = 0
    return np.array(out)


def _kataar(step: float, khali: bool = False, tedha: float = 0.0):
    """Places in rows over the whole glass: close by each other, or with an open place in every ring of six (ice)."""
    import numpy as np
    out = []
    for j in range(-14, 15):
        for i in range(-14, 15):
            if khali and (i - j) % 3 == 2:
                continue
            out.append((step * (i + .5 * j), step * .866 * j))
    p = np.array(out)
    c, s = np.cos(tedha), np.sin(tedha)
    return p @ np.array([[c, -s], [s, c]])


def _bikhro(n: int, andar, door: float, seed: int):
    """``n`` places at random where ``andar(x, y)``, none nearer to another than ``door`` as far as that goes."""
    import numpy as np
    rng, out = np.random.default_rng(seed), []
    for k in range(60000):
        q = rng.uniform(-1, 1, 2)
        if andar(*q) and all((q[0] - o[0]) ** 2 + (q[1] - o[1]) ** 2 > (door * (1 - k / 90000)) ** 2 for o in out):
            out.append(q)
            if len(out) == n:
                break
    return np.array(out).reshape(-1, 2)


def _kram(key, shuru: float, ant: float):
    """The time of each, one after the other, by ``key``: the smallest first."""
    import numpy as np
    when = np.empty(len(key))
    when[np.argsort(key)] = shuru + (ant - shuru) * (np.arange(len(key)) + .5) / max(1, len(key))
    return when


def _pighal(T: float, shuru: float, ant: float) -> dict:
    """Ice: rows with open rings; they tremble more and more, and come loose from the free side; what is loose runs down and lies close by each other at the foot."""
    import numpy as np
    b = .152
    p = _kataar(b, True, .12)
    rim, foot = .42, .6
    p = p[(np.hypot(*p.T) < .93) & (p[:, 0] < rim) & (p[:, 1] < foot - .02)]
    rng = np.random.default_rng(3)
    free = np.minimum(rim - p[:, 0], 1.5 * (foot - p[:, 1]))
    tr = _kram(free + rng.normal(0, .05, len(p)), shuru, ant)
    hot = lambda t: np.clip(.006 + .03 * np.clip(1 - (tr - t) / 1.3, 0, 1) + .012 * max(0.0, min(1.0, (t - shuru + .8) / (ant - shuru))), 0, .042)
    way = _chale(p, ["H2O"] * len(p), tr, T, jagah=p, taap=.1, bhar=3.2, pakad=lambda t: 5.5 * ((t > tr)[:, None] & (t > tr)[None]), farsh=foot + .1, garmi=hot)
    near = np.sqrt(((p[:, None] - p[None]) ** 2).sum(2))
    return {"way": way, "kaun": ["H2O"] * len(p), "chhoot": tr, "bandh": [[int(i), int(j)] for i, j in zip(*np.where((near < 1.1 * b) & (near > 0))) if i < j], "farsh": foot + .1}


def _ghul(T: float, shuru: float, ant: float, cheez: str) -> dict:
    """What dissolves: its molecules in rows in one corner, water all round and among each other; water gathers round one after the other at the free side, pulls it out and goes away with it, until they are everywhere alike."""
    import numpy as np
    ions = bool(NAMAK.search(cheez))
    big = "Cl" if ions else "cheeni" if CHEENI.search(cheez) else "thos"
    step = .178 if ions else 2.02 * MOTA[big]
    p = np.array([(i * step, j * step) for i in range(-9, 10) for j in range(-9, 10)]) if ions else _kataar(step, False, .08)
    a = np.array([.3, .36])                            # the block lies below on the left
    q = p - a * 0
    keep = (np.hypot(*q.T) < .9) & (q[:, 0] < -.02) & (q[:, 1] > -.06)
    parity = np.array([(i + j) % 2 for i in range(-9, 10) for j in range(-9, 10)]) if ions else np.zeros(len(p), int)
    p, parity = q[keep], parity[keep]
    kinds = [("Na" if o else "Cl") if ions else big for o in parity]
    m = len(p)
    rng = np.random.default_rng(5)
    tr = _kram(np.minimum(-.02 - p[:, 0], p[:, 1] + .06) + rng.normal(0, .03, m), shuru, ant)
    block = lambda x, y: x < .1 and y > -.18
    water = _bikhro(92 if ions else 84, lambda x, y: np.hypot(x, y) < .93 and not block(x, y), .125, 11)
    goes = _bikhro(m, lambda x, y: np.hypot(x, y) < .84, 1.5 / np.sqrt(m), 29)
    left, order = list(range(m)), np.full(m, -1)
    for i in np.argsort(tr):                           # the first go farthest
        k = max(left, key=lambda k: np.hypot(*(goes[k] - p[i])) if len(left) > m / 2 else -np.hypot(*(goes[k] - p[i])))
        order[i] = k
        left.remove(k)
    goes, n = goes[order], m + len(water)
    solute, when = np.arange(n) < m, np.r_[tr, np.full(n - m, -1.0)]

    def hold(t):
        ready = np.zeros(n)
        ready[:m] = np.where(t > tr - .7, 8.5, .8)      # water clings to what is about to go, and to what has gone
        w = np.where(solute[:, None] & ~solute[None], ready[:, None], np.where(~solute[:, None] & solute[None], ready[None], np.where(~solute[:, None] & ~solute[None], .5, 0)))
        return w

    def pull(t, x):
        f = np.zeros((n, 2))
        go = np.clip((t - tr) / .8, 0, 1)
        d = goes - x[:m]
        f[:m] = 13.0 * go[:, None] * d / np.maximum(.35, np.hypot(*d.T))[:, None]
        return f
    start = np.vstack([p, water])
    way = _chale(start, kinds + ["H2O"] * len(water), when, T, jagah=start, taap=np.where(solute, .03, .13), pakad=hold, khinch=pull, garmi=lambda t: np.r_[np.where(t > tr - .7, .016, .005), np.zeros(n - m)])
    return {"way": way, "kaun": kinds + ["H2O"] * len(water), "chhoot": when, "bandh": []}


def _zang(T: float, shuru: float, ant: float, cheez: str) -> dict:
    """Iron in close rows, damp air over it: an oxygen molecule comes to it, parts in two, and each atom stays between atoms of iron, which are rust from then on."""
    import numpy as np
    step = .2
    p = _kataar(step)
    top = .06
    p = p[(np.hypot(*p.T) < 1.02) & (p[:, 1] > top)]
    rng, m = np.random.default_rng(9), len(p)
    deep = np.round((p[:, 1] - p[:, 1].min()) / (step * .866)).astype(int)
    seats = np.array([(x + step / 2, y - step * .3) for (x, y), d in zip(p, deep) if d < 3 and np.hypot(x + step / 2, y - step * .3) < .93])      # between the atoms, row after row
    k = len(seats) // 2
    seats = seats[np.lexsort((np.abs(seats[:, 0] - .2), np.round(seats[:, 1], 2)))][:2 * k]
    come = np.repeat(shuru + .5 + (ant - shuru - .5) * (np.arange(k) + .5) / k, 2)
    extra, wet = 5, 13
    air = _bikhro(k + extra + wet, lambda x, y: np.hypot(x, y) < .9 and y < -.08, .2, 21)
    n, steps = m + 2 * (k + extra) + wet, int(T * FPS) + 1
    way, t = np.zeros((steps, n, 2)), np.arange(steps) / FPS
    hil = .006
    for i in range(m):
        way[:, i] = p[i] + hil * np.stack([np.sin(11 * t + i * 2.4), np.cos(10 * t + i * 1.7)], 1)
    roam = _chale(air, ["O2"] * (k + extra) + ["H2O"] * wet, np.full(len(air), -1.0), T, taap=.16, farsh=top - .1, seed=4)
    bond = .05
    for j in range(k + extra):
        w = (1.5 + .8 * (j % 3)) * t + j
        arm = bond * np.stack([np.cos(w), np.sin(w)], 1)
        for h, sign in ((0, 1), (1, -1)):
            i = m + 2 * j + h
            way[:, i] = roam[:, j] + sign * arm
            if j < k:
                e, land = seats[2 * j + h], come[2 * j]
                f = np.clip((t - land + .55) / .55, 0, 1)
                f = (f * f * (3 - 2 * f))[:, None]
                near = (seats[2 * j] + seats[2 * j + 1]) / 2 + [0, -.1]
                first, then = np.clip(f / .6, 0, 1), np.clip((f - .6) / .4, 0, 1)
                here = way[:, i] * (1 - first) + (near + sign * arm) * first
                way[:, i] = here * (1 - then) + (e + hil * np.stack([np.sin(9 * t + i), np.cos(8 * t + i)], 1)) * then
    way[:, m + 2 * (k + extra):] = roam[:, k + extra:]
    change = []
    for i in range(m):
        d = np.hypot(*(seats - p[i]).T)
        if d.min() < step * .75:
            change.append([i, round(float(come[int(np.argmin(np.where(d < step * .75, come, 99)))]), 2), "zang"])
    return {"way": way, "kaun": ["Fe"] * m + ["O"] * (2 * (k + extra)) + ["H2O"] * wet, "badal": change, "bandh": [[m + 2 * j, m + 2 * j + 1] for j in range(k + extra)],
            "chhoot": np.r_[np.full(m, 1e3), np.repeat(np.r_[come[::2], np.full(extra, 1e3)], 2), np.full(wet, -1.0)], "jodi": True}


def _ulta(r: dict, T: float) -> dict:
    """The same run backwards: what was pulled out comes and takes its place in the rows."""
    import numpy as np
    return {**r, "way": r["way"][::-1], "chhoot": np.where(r["chhoot"] < 0, -1, T - r["chhoot"]), "ulta": 1}


def chalao(naam: str, cheez: str, T: float, shuru: float, ant: float) -> dict | None:
    """What goes on in the glass while ``cheez`` does ``naam`` (a family of ``do_ghar.PARIVAAR``): over ``T`` seconds, from ``shuru`` to ``ant``. None where no glass is called for."""
    try:
        import numpy as np
    except ImportError:
        return None
    paani = not CHEENI.search(cheez) and not NAMAK.search(cheez)
    T, shuru, ant = round(float(T), 2), float(shuru), float(ant)
    if naam == "pighalna":
        got, kunji = _pighal(T, shuru, ant), [["H2O", "paani ka molecule"]]
    elif naam == "jamna" and paani:
        got, kunji = _ulta(_pighal(T, T - ant, T - shuru), T), [["H2O", "paani ka molecule"]]
    elif naam in ("ghulna", "crystal"):
        got = _ghul(T, shuru, ant, cheez) if naam == "ghulna" else _ulta(_ghul(T, T - ant, T - shuru, cheez), T)
        kunji = [["Na", "sodium ion"], ["Cl", "chloride ion"], ["H2O", "paani"]] if NAMAK.search(cheez) else [["cheeni" if CHEENI.search(cheez) else "thos", f"{cheez[:1].lower() + cheez[1:]} ka molecule"], ["H2O", "paani ka molecule"]]
    elif naam == "zang":
        got, kunji = _zang(T, shuru, ant, cheez), [["Fe", "lohe ka atom"], ["O", "oxygen"], ["H2O", "paani"], ["zang", "zang"]]
    else:
        return None
    way = np.clip(np.round((got["way"] + 1.2) / 2.4 * 65535), 0, 65535).astype("<u2")
    return {"n": way.shape[1], "fps": FPS, "jagah": base64.b64encode(way.tobytes()).decode(), "roop": got["kaun"], "badal": got.get("badal") or [], "bandh": got["bandh"],
            "chhoot": [round(float(min(c, 999)), 2) for c in got["chhoot"]], "kunji": [{"k": k, "naam": n} for k, n in kunji], **{k: got[k] for k in ("farsh", "ulta", "jodi") if got.get(k)}, **({"garm": [round(shuru - .8, 2), round(ant, 2), *([1] if naam == "jamna" else [])]} if naam in ("pighalna", "jamna") else {})}
