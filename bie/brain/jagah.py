"""Jagah: where things go on the screen (part 6, step 4: one placement engine).

Navin, 12 December 2026, 09:41, on what he expects of it: "screen ke space mein har cheej properly placed ho khichdi na pake
is tarike se optimised ho, baat khi ki ho rahi ho aur cheej khi ho aisa na ho"; the faults he named were of that kind:
"gubare ke andar bhi h plus bol diye aur bahar bhi dikh rahe" (job k12, L7) and "stroma mein kam h plus ho jaate hai aur
h plus ikkathe wahi hote dikh rahe" (b6c, L12). 10:13: "cheejen ek dusre par na chadhein ... koi hissa dhak jaaye koi
visual dhak jaaye" (nothing piled on another, no part of the picture hidden).

Three rules, one place for each:
1. the place is true: what the line puts in a place ends inside it, what leaves a place leaves it, what may not reach a
   place never does (``claims``: what each line says of where its things are, read from its chhaya);
2. nothing hides another: a mark (icon, bubble, cloud) never stands on a moving thing or on a word, and no word or mark
   covers a small part of the picture that is not its own (a protein, a gate);
3. no heap: two moving things never lie one on the other.

This module reads the claims and judges a screen against the three rules (``judge``: boxes in screen pixels, as
``tools/film_look.py`` records them). The writer's own placing consults the same rules (``chhaya_film``)."""
from __future__ import annotations

import re

from bie.brain import imtihaan, sawaal_banao  # noqa: F401  (sawaal_banao: INSIDE)
from bie.brain.chhaya_film import actor, bare, norm

WORDS = r"((?:[\w⁺()+-]+\s+){0,3}?[\w⁺()+-]+)"
NEVER = re.compile(WORDS + r"\s+tak\s+(?:koi\s+(?:bhi\s+)?)?(?:na|nahi)\s+pahunch")
LEAVES = re.compile(WORDS + r"\s+se\s+(?:[\w⁺+-]+\s+){0,2}(?:nikal|nikl|chhoot|utha|bahar\s+ja)")
EMPTIES = re.compile(WORDS + r"\s+(?:ko\s+)?(?:[\w⁺+-]+\s+){0,3}(?:khaali|virale)")
INTO = re.compile(WORDS + r"\s+(?:mein|ke\s+andar|ke\s+beech)\b")
IN_VERB = re.compile(r"\b(jama|bhar|badh|aa(?:ye|yein|en|ta|te|ti)?\b|chhoot|chhod\s+aa|laut|bheed|paida|ban|gin|pahunch|"
                     r"ruk|baith|ikatth|ikath|toot|chhod)")
NO = re.compile(r"\b(na|nahi|nahin|koi\s+na)\b")
NOT_PLACES = {"kam", "zyada", "kam wali taraf", "zyada wali taraf", "upar", "usme", "andar", "paani"}
NOT_MOVERS = {"H2O", "water", "light", "dot"}   # a stream, a ray: no sprite to stand in a place
TINY, PAD = 0.5, 3.0     # a part under this share is taken this much wider all round (picture percent)
SMALL_PART = (0.15, 6.0)          # a part of the picture is small (a protein, a gate) at this share of the picture (%)
PART_COVER = 0.35                 # a word or a mark hides a small part when it lies on this share of it
ENGINE_COVER = 0.10               # ... and the engine keeps a card or a bubble it places under this share (its boxes are
                                  # estimates of what the player draws)
MARK_ON_THING = 0.50              # a mark stands on a moving thing when this share of the thing is under it
MARK_ON_WORD = 0.30               # ... on a word, when this share of the word is under it
HEAP = 0.50                       # two moving things lie one on the other at this share of the smaller
LONG_S = 1.0                      # a hiding counts when it lasts this long in a line (film_faults.HIDDEN_S)


def _loose(name: str) -> str:
    """A place's name as a pattern that takes its Hinglish forms: "gubbara" also "gubbare", "ka beech" also "ke beech"."""
    out = []
    for w in norm(name).split():
        if w in ("ka", "ke", "ki"):
            out.append(r"k[aei]")
        elif len(w) >= 4 and w[-1] in "aeiou":
            out.append(re.escape(w[:-1]) + r"[aeiou]n?")
        else:
            out.append(re.escape(w))
    return r"(?<![\w])" + r"\s+".join(out) + r"(?![\w])"


def _place(world: dict, words: str, road: bool = False) -> str | None:
    """The area a few words name: the longest of the eyes' areas of the line's world whose name the words hold, in any
    of its Hinglish forms (never a relative word like "kam", never a kit thing, at most 60 % of the picture)."""
    low, best = norm(words), None
    for k, a in (world.get("areas") or {}).items():
        if actor(k) or norm(k) in NOT_PLACES or not 0.2 <= float((a or {}).get("share") or 0) <= 60 \
                or re.fullmatch(r"[\d\s.]+", norm(k)):        # a number on a scale is a mark, not a place
            continue
        for w in {k, bare(k)}:
            # a short name (FNR, PQ, PC) only as a whole word of a short phrase (a road's stop), never inside a sentence
            short = road and len(norm(w)) < 4 and len(low.split()) <= 3 and re.search(r"(?<!\w)" + re.escape(norm(w)) + r"(?!\w)", low)
            if (len(norm(w)) >= 4 and re.search(_loose(w), low) or short) and (best is None or len(norm(w)) > len(best[1])):
                best = (k, norm(w))
    return best[0] if best else None


def _things_in(clause: str) -> list:
    out = []
    for w in re.findall(r"[\w⁺⁻+-]+", clause):
        a = actor(w)
        if a and a not in NOT_MOVERS and a not in out:
            out.append(a)
    return out


def claims(chhaya: dict, maps: dict) -> list[dict]:
    """What each line says of where its things are: [{"line", "world", "what", "area", "how"}] with ``how`` "in" (its
    things end inside the area: "lumen mein jama", "gubbare ke andar", a road's last stop), "never" ("stroma tak koi na
    pahunche") or "leaves" ("matrix se nikal kar", "stroma ko khaali"). Read from the line's dekhna, badlaav and raasta,
    clause by clause; a clause that names no thing speaks of the line's one moving thing."""
    worlds = {norm(k): (k, v) for k, v in ((maps or {}).get("worlds") or {}).items()}
    out = []

    def add(row, name, what, area, how):
        claim = {"line": int(row["n"]), "world": name, "what": what, "area": area, "how": how}
        if area and bare(area) != bare(what) and claim not in out:
            out.append(claim)
    for row in chhaya.get("lines") or []:
        name, world = worlds.get(norm(row.get("duniya"))) or ("", {})
        if not world:
            continue
        things = [a for a in (actor(c) for c in row.get("cheezein") or []) if a and a not in NOT_MOVERS]
        text = str(row.get("dekhna") or "") + ";" + str(row.get("badlaav") or "")
        for clause in re.split(r"[;,]", text):
            low = norm(clause)
            whats = _things_in(clause) or (things[:1] if len(things) == 1 else [])
            for what in whats:
                for pattern, how in ((NEVER, "never"), (LEAVES, "leaves"), (EMPTIES, "leaves")):
                    for m in pattern.finditer(low):
                        add(row, name, what, _place(world, m.group(1)), how)
                if NO.search(low) or not IN_VERB.search(low):
                    continue
                for m in INTO.finditer(low):
                    if m.group(0).rstrip().endswith("andar") and not _place(world, m.group(1)):
                        # "gubbare ke andar" where the eyes outlined the balloon's inside under the line's own name for
                        # that space ("Lumen" among its cheezein): the space the line names
                        area = next((_place(world, c) for c in row.get("cheezein") or []
                                     if sawaal_banao.INSIDE.search(norm(c)) and _place(world, c)), None)
                        if area:
                            add(row, name, what, area, "in")
                        continue
                    if m.group(0).rstrip().endswith("beech"):     # "dono membrane ke beech": the space between, not the membrane
                        area = _place(world, m.group(0))
                        area = area if area and re.search(r"(?i)beech|intermembrane", area) else next(
                            (k for k in world.get("areas") or {} if re.search(r"(?i)intermembrane", k)), None)
                    else:
                        area = _place(world, m.group(1))
                    if area and not any(c["line"] == int(row["n"]) and c["area"] == area and c["how"] == "leaves"
                                        for c in out):
                        add(row, name, what, area, "in")
        # a road's last stop is where its thing ends ("matrix → ETS → intermembrane space"; "lumen → parat → wapas lumen")
        # (only for the thing the line's own words move; a stop "tak" is an edge it reaches, not a place it enters)
        if str(row.get("kriya") or "") in ("aana-jaana", "le jaana") and len(things) == 1 \
                and things[0] in _things_in(text):
            for leg in str(row.get("raasta") or "").split(";"):
                stops = [x.strip() for x in leg.split("→") if x.strip()]
                if len(stops) >= 2 and not re.search(r"\btak\b", norm(stops[-1])):
                    add(row, name, things[0], _place(world, stops[-1], road=True), "in")
    # a line that fills two places at once ("baayein lumen mein, daayein do membranes ke beech"): what ends in one of
    # them is not a miss of the other
    for c in out:
        both = [d["area"] for d in out if d["line"] == c["line"] and d["how"] == "in" == c["how"]
                and d["what"] == c["what"] and d["area"] != c["area"]]
        if both:
            c["with"] = both
    return sorted(out, key=lambda c: (c["line"], c["how"], c["area"], c["what"]))


# -- the screen -------------------------------------------------------------------------------------------------------
def to_screen(poly: list, world_box: list) -> list:
    """An area's outline (percent of the picture) in screen pixels, from the picture's box on the screen [x, y, w, h]."""
    x, y, w, h = world_box
    return [(x + float(p[0]) / 100 * w, y + float(p[1]) / 100 * h) for p in poly]


def inside(poly: list, p, edge: float = 0.0) -> bool:
    """Whether a point lies inside an outline (even-odd), or within ``edge`` pixels of it."""
    x, y, got = float(p[0]), float(p[1]), False
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i - 1], poly[i]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / ((y2 - y1) or 1e-9) + x1:
            got = not got
    if got or edge <= 0:
        return got
    return any(_seg_dist(p, poly[i - 1], poly[i]) <= edge for i in range(len(poly)))


def _seg_dist(p, a, b) -> float:
    ax, ay, bx, by = a[0], a[1], b[0], b[1]
    dx, dy = bx - ax, by - ay
    t = max(0.0, min(1.0, ((p[0] - ax) * dx + (p[1] - ay) * dy) / ((dx * dx + dy * dy) or 1e-9)))
    return ((p[0] - ax - t * dx) ** 2 + (p[1] - ay - t * dy) ** 2) ** 0.5


def poly_area(poly: list) -> float:
    return abs(sum(poly[i - 1][0] * poly[i][1] - poly[i][0] * poly[i - 1][1] for i in range(len(poly)))) / 2


def _area(b) -> float:
    return max(0.0, float(b[2])) * max(0.0, float(b[3]))


def _inter(a, b) -> float:
    w = min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0])
    h = min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1])
    return w * h if w > 0 and h > 0 else 0.0


def _core(box, share: float = 1 / 3):
    x, y, w, h = box
    return [x + w * (1 - share) / 2, y + h * (1 - share) / 2, w * share, h * share]


def _centre(box):
    return (box[0] + box[2] / 2, box[1] + box[3] / 2)


def covered(box, poly: list, n: int = 12) -> float:
    """How much of an outline a box lies on, in the outline's own units of area: the outline sampled on an n x n grid
    over its own extent (a small part, a turbine's hub, is sampled as finely as a big one; the box's own grid missed
    b2's turbine under the lower water's name)."""
    xs, ys = [q[0] for q in poly], [q[1] for q in poly]
    x0, y0, x1, y1 = min(xs), min(ys), max(xs), max(ys)
    pts = [(x0 + (i + .5) * (x1 - x0) / n, y0 + (j + .5) * (y1 - y0) / n) for i in range(n) for j in range(n)]
    pts = [q for q in pts if inside(poly, q)]
    if not pts:
        return 0.0
    hit = sum(1 for q in pts if box[0] <= q[0] <= box[0] + box[2] and box[1] <= q[1] <= box[1] + box[3])
    return poly_area(poly) * hit / len(pts)


def _own(word: str, name: str, world: dict = None) -> bool:
    """A word that names the part (or the part a word names): one shares a word of four letters or more with the other,
    or the eyes outlined the place the word names as that very part (b2's "pH ki patti", outlined as its own cell 7)."""
    a, b = set(re.findall(r"\w{4,}", bare(word))), set(re.findall(r"\w{4,}", bare(name)))
    if bool(a & b) or norm(word) in norm(name) or norm(name) in norm(word):
        return True
    if world:
        mine = imtihaan._area(world, _place(world, word) or "")
        theirs = imtihaan._area(world, name)
        if len(mine) >= 3 and len(theirs) >= 3:
            box = lambda p: (min(q[0] for q in p), min(q[1] for q in p), max(q[0] for q in p), max(q[1] for q in p))
            return all(abs(u - v) <= 1.0 for u, v in zip(box(mine), box(theirs)))
    return False


def small_parts(world: dict) -> dict:
    """The small parts of a world's picture (a protein, a gate): {name: outline}, spaces and kit things left out."""
    out = {}
    for k, a in (world.get("areas") or {}).items():
        share = float((a or {}).get("share") or 0)
        if actor(k) or norm(k) in NOT_PLACES or not SMALL_PART[0] <= share <= SMALL_PART[1] \
                or sawaal_banao.INSIDE.search(k) or len((a or {}).get("poly") or []) < 3:
            continue
        poly = a["poly"]
        if share < TINY:            # the eyes outlined only its middle (b2's turbine: its hub, 0.2 %): its whole is wider
            xs, ys = [q[0] for q in poly], [q[1] for q in poly]
            poly = [[min(xs) - PAD, min(ys) - PAD], [max(xs) + PAD, min(ys) - PAD], [max(xs) + PAD, max(ys) + PAD],
                    [min(xs) - PAD, max(ys) + PAD]]
        out[k] = poly
    return out


def judge_moment(see: dict, world: dict) -> dict:
    """One moment's hidings: {"marks_on_things": [(mark, mover)], "marks_on_words": [(mark, word)], "parts_hidden":
    [(word or mark, part)], "heaps": [(mover, mover)]}."""
    # a ring or a lens is an outline round a thing: it marks, it hides nothing
    marks = [k for k in see.get("marks") or [] if k[1] not in ("ring", "lens", "measure")]
    words, movers = see.get("words") or [], see.get("movers") or []
    out = {"marks_on_things": [], "marks_on_words": [], "parts_hidden": [], "heaps": []}
    for m in movers:
        core = _core(m[1:5])
        if not _area(core):
            continue
        for k in marks:
            if _inter(core, k[2:6]) / _area(core) >= MARK_ON_THING:
                out["marks_on_things"].append((f"{k[1]}:{k[0]}", m[0]))
    for w in words:
        if not _area(w[1:5]):
            continue
        for k in marks:
            if k[1] in ("bubble", "cloud") and _inter(w[1:5], k[2:6]) >= 0.9 * _area(w[1:5]):
                continue                    # a bubble's or a cloud's own words, inside it
            if _inter(w[1:5], k[2:6]) / _area(w[1:5]) >= MARK_ON_WORD:
                out["marks_on_words"].append((f"{k[1]}:{k[0]}", str(w[0])[:40]))
    wb = see.get("world") or [0, 0, 0, 0]
    if wb[2] and wb[3]:
        for name, poly in small_parts(world).items():
            sp = to_screen(poly, wb)
            size = poly_area(sp)
            if size < 40:
                continue
            for label, box in [(str(w[0])[:40], w[1:5]) for w in words] + [(f"{k[1]}:{k[0]}", k[2:6]) for k in marks]:
                if _own(label.split(":")[-1], name, world):
                    continue
                if covered(box, sp) / size >= PART_COVER:
                    out["parts_hidden"].append((label, name))
    cores = [(m[0], _core(m[1:5])) for m in movers]
    for i in range(len(cores)):
        for j in range(i + 1, len(cores)):
            a, b = cores[i][1], cores[j][1]
            small, big = sorted((_area(a), _area(b)))
            # a small thing on one four times its size rides on it (electrons on NADP⁺): that is carrying, not a heap
            if small and big <= 4 * small and _inter(a, b) / small >= HEAP:
                out["heaps"].append(tuple(sorted((cores[i][0], cores[j][0]))))
    return {k: sorted(set(v)) for k, v in out.items()}


def lasting(moments: list, step_s: float, key: str) -> list:
    """The pairs of one kind that last ``LONG_S`` or more in a row in a line: [(pair, seconds, first second)]."""
    run, best, first = {}, {}, {}
    for t, got in moments:
        now = set(got.get(key) or [])
        for k in list(run):
            if k not in now:
                del run[k]
        for k in now:
            if k not in run:
                first.setdefault(k, t)
            run[k] = run.get(k, 0.0) + step_s
            best[k] = max(best.get(k, 0.0), run[k])
    return sorted(((k, round(s, 1), first[k]) for k, s in best.items() if s + 1e-6 >= LONG_S), key=lambda x: -x[1])


def place_faults(claim: dict, world: dict, steps: list, start_pt: float) -> list[str]:
    """A claim judged on the screen at its line's end (and, for "never", all through the line): the line's own moving
    things of the claim's kind (born in this line), their centres against the area's outline."""
    poly = imtihaan._area(world, claim["area"])
    if len(poly) < 3 or not steps:
        return []
    others = [imtihaan._area(world, a) for a in claim.get("with") or []]

    def mine(see):
        # the line's own things of this kind that go somewhere once (not a flow that loops, a crowd that mills about or
        # a trip held to go again and again: where those stand at a moment is anywhere on their road)
        kinds = see.get("kinds") or {}
        out = []
        for m in see.get("movers") or []:
            k = list(kinds.get(str(m[0])) or kinds.get(m[0]) or ["", 0, 0]) + [0, 0]
            if k[0] == claim["what"] and float(k[1]) >= start_pt - 1 and not k[2]:
                out.append(m)
        return out
    faults = []
    if claim["how"] == "never":
        worst = 0
        for st in steps:
            see = st.get("see") or {}
            sp = to_screen(poly, see.get("world") or [0, 0, 1, 1])
            worst = max(worst, sum(1 for m in mine(see) if inside(sp, _centre(_core(m[1:5])))))
        if worst:
            faults.append(f"{worst} {claim['what']} reach {claim['area']}, where the line says none comes")
        return faults
    # the line's last moment with all its things of this kind still on the screen (a line's very last steps may already
    # be the cut to the next shot, with nothing on it)
    counts = [len(mine(st.get("see") or {})) for st in steps]
    most = max(counts) if counts else 0
    if not most:
        return []
    last = steps[max(i for i, c in enumerate(counts) if c == most)].get("see") or {}
    wb = last.get("world") or [0, 0, 1, 1]
    sp = to_screen(poly, wb)
    sides = [to_screen(op, wb) for op in others if len(op) >= 3]
    got = [_centre(_core(m[1:5])) for m in mine(last)]
    if claim["how"] == "in":
        if claim.get("with") and min(claim["with"]) < claim["area"]:
            return []                    # a line that fills two places is judged once, on both together
        got = [c for c in got if not any(inside(o, c, edge=max(6.0, 0.025 * wb[2])) for o in sides)]
        # a small part (a protein) is reached, not entered: a thing at its edge is at it
        share = float(((world.get("areas") or {}).get(claim["area"]) or {}).get("share") or 100)
        reach = 6 if share > SMALL_PART[1] else max(6.0, 0.025 * wb[2])
        out = [c for c in got if not inside(sp, c, edge=reach)]
        if got and out:
            where = " or ".join([claim["area"]] + list(claim.get("with") or []))
            faults.append(f"{len(out)} of {len(got)} {claim['what']} end outside {where}, where the line puts them")
    elif claim["how"] == "leaves":
        stay = [c for c in got if inside(sp, c)]
        if stay:
            faults.append(f"{len(stay)} {claim['what']} stay in {claim['area']}, which the line empties")
    return faults


def names_off(film: dict, maps: dict) -> list[str]:
    """A name that points away from what it names (the form, not the screen): a pin whose label names one of the eyes'
    areas of its world while its point lies outside that area ("baat kahin ki ho rahi ho aur cheej kahin")."""
    worlds = (maps or {}).get("worlds") or {}
    out, n = [], 0
    for shot in film.get("shots") or []:
        world = worlds.get(shot.get("place") or "") or {}
        for s in shot.get("sentences") or []:
            n += 1
            for pin in s.get("pins") or []:
                label = str(pin.get("label") or "")
                area = _place(world, label) if label else None
                poly = imtihaan._area(world, area) if area else []
                if len(poly) >= 3 and not inside(poly, (float(pin["x"]), float(pin["y"])), edge=2.0):
                    out.append(f"line {n} ({shot.get('id')}): the name '{label}' points outside {area}")
    return out


# -- the engine: one pass over a written film (chhaya_film.write) ------------------------------------------------------
GAP = 3.4              # two things' centres at least this far apart (picture percent): an H⁺ drawn for a phone is about
                       # 3 across on the screen (b2's L33: three pushed H⁺ 3 apart lay one on the other)
BUBBLE_H = 4.2 / 0.5625   # a bubble's body is 4.2 high in the player's units (y × 0.5625): in picture percent
BUBBLE_TRIES = ((14, -14), (-14, -14), (16, 12), (-16, 12), (0, -18), (0, 16), (22, 0), (-22, 0), (10, -22), (-10, -22),
                (24, -10), (-24, -10), (8, 20), (-8, 20))


EDGE_IN = 2.0          # a thing that ends in a place ends this far inside its edge: a thing drawn for a phone is about
                       # 2 across and wanders a little as it stands (k18's L16: an H⁺ 1 inside the lumen's edge stood on
                       # the membrane on the screen)


def _depth(poly: list) -> float:
    """How deep inside a place a thing that ends there should stand: ``EDGE_IN``, or 0.6 of the place's own greatest
    depth in a thin one (the band between two membranes is about 2 across)."""
    from bie.brain.chhaya_film import _edge, spots_in
    deepest = max((_edge(poly, q) for q in spots_in(poly, 40, reach=200)), default=0.0)
    return min(EDGE_IN, 0.6 * deepest)


NEAR = 8.0             # a thing is moved at most this far to stand deeper in its place (never across the picture)


def _free_spot(poly: list, near, taken: list, gap: float = GAP, reach: float = 60.0):
    """The nearest point well inside an outline (``_depth`` from its edge where it is that wide, else just inside) at
    least ``gap`` from every taken point, within ``reach`` of ``near``, or None."""
    from bie.brain.chhaya_film import _edge, spots_in
    pool = [q for q in spots_in(poly, 30, near=list(near), reach=reach)
            if ((q[0] - near[0]) ** 2 + (q[1] - near[1]) ** 2) ** 0.5 <= reach]
    need = _depth(poly)
    for group in ([q for q in pool if _edge(poly, q) >= need], pool):
        ok = [q for q in group if all(((q[0] - t[0]) ** 2 + (q[1] - t[1]) ** 2) ** 0.5 >= gap for t in taken)]
        if ok:
            return min(ok, key=lambda q: (q[0] - near[0]) ** 2 + (q[1] - near[1]) ** 2)
    return None


def _out_of(poly: list, start, end):
    """A point just outside an outline on the way from start to end, past where the road leaves it (or straight out
    across its nearest edge when the road has no way)."""
    from bie.brain.chhaya_film import _clip, in_poly
    dx, dy = end[0] - start[0], end[1] - start[1]
    d = (dx * dx + dy * dy) ** 0.5
    ways = [(dx / d, dy / d)] if d > 1e-6 else []
    ways += [(0, -1), (0, 1), (-1, 0), (1, 0)]
    for ux, uy in ways:
        for k in range(1, 101):
            q = [end[0] + ux * k, end[1] + uy * k]
            if not (0 <= q[0] <= 100 and 0 <= q[1] <= BAND_LIMIT):
                break
            if not in_poly(poly, q):
                return [_clip(q[0] + ux * 2), _clip(q[1] + uy * 2, 4, BAND_LIMIT)]
    return None


BAND_LIMIT = 81.0


def card_box(x: float, y: float, label: str) -> tuple:
    """Where the player draws a name's card for a pin at (x, y), in picture percent (x0, y0, x1, y1): above its point,
    to its right left of x 62 and to its left beyond, as large as part 6's phone-readable words make it (measured on b2's
    page of 12 December 2026: "Thylakoid membrane" 19.7 wide from 6.5 to 1.5 above its point; "neeche ka paani = stroma"
    25.2 wide). ``chhaya_film.pin_label_box`` is the measure of job b3, before the words grew."""
    w = 1.05 * len(label) + 1.0
    return (x - 4 - w, y - 7.2, x - 4, y - 1.3) if x >= 62 else (x + 1, y - 7.2, x + 1 + w, y - 1.3)


def _middle(points: list):
    """The point half way along a road (by length)."""
    segs = [((points[i + 1][0] - points[i][0]) ** 2 + (points[i + 1][1] - points[i][1]) ** 2) ** 0.5
            for i in range(len(points) - 1)]
    half, walked = sum(segs) / 2, 0.0
    for i, d in enumerate(segs):
        if walked + d >= half and d > 0:
            f = (half - walked) / d
            return [points[i][0] + (points[i + 1][0] - points[i][0]) * f, points[i][1] + (points[i + 1][1] - points[i][1]) * f]
        walked += d
    return list(points[-1])


def _through(points: list, box) -> bool:
    """Whether a drawn road (an arrow, a line) crosses a box (x, y, w, h), sampled every half percent."""
    for a, b in zip(points, points[1:]):
        d = max(1, int(((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5 / 0.5))
        for k in range(d + 1):
            x, y = a[0] + (b[0] - a[0]) * k / d, a[1] + (b[1] - a[1]) * k / d
            if box[0] <= x <= box[0] + box[2] and box[1] <= y <= box[1] + box[3]:
                return True
    return False


def _bubble_box(at, text: str):
    w = max(6.0, len(text) * 1.05 + 2.4)
    return [at[0] - w / 2, at[1] - BUBBLE_H / 2, w, BUBBLE_H]


def settle(shots: list, chhaya: dict, maps: dict) -> list[str]:
    """The placement engine's pass over a written film, line by line, with the three rules (this module's doc): the
    line's things end where its words put them (and leave the places it empties); no two things lie one on the other
    (ends and shared starts spread apart); a name points inside what it names; a bubble keeps off the picture's small
    parts and off the things. Returns what it moved, one note each."""
    from bie.brain.chhaya_film import _clip, _edge, in_poly, spots_in
    worlds = {norm(k): v for k, v in ((maps or {}).get("worlds") or {}).items()}
    said = claims(chhaya, maps)
    notes, n = [], 0
    for shot in shots:
        world = worlds.get(norm(shot.get("place") or "")) or {}
        parts = small_parts(world)
        staying = []                                     # where things that stay on stand, line after line in a shot
        strokes = {}                                     # the arrows and lines standing on the picture, by id
        for s in shot.get("sentences") or []:
            n += 1
            for u in s.get("unsketch") or []:
                strokes.pop(u.get("id"), None)
            for x in s.get("sketch") or []:
                if x.get("kind") in ("arrow", "line") and len(x.get("points") or []) >= 2:
                    strokes[x.get("id")] = x["points"]
            mine = [c for c in said if c["line"] == n]
            moves = [m for m in s.get("moves") or [] if not m.get("loop") and not m.get("by") and not m.get("crowd")
                     and len(m.get("points") or []) >= 2 and int(m.get("count") or 1) == 1]
            # 1 the place is true
            for c in mine:
                poly = imtihaan._area(world, c["area"])
                if len(poly) < 3 or float(((world.get("areas") or {}).get(c["area"]) or {}).get("share") or 0) \
                        <= SMALL_PART[1]:
                    continue                             # a small part (a protein) is reached at its own point, not filled
                elsewhere = [imtihaan._area(world, a) for a in c.get("with") or []]
                for m in moves:
                    if m.get("what") != c["what"]:
                        continue
                    to = norm(m.get("to") or "")
                    if to and to not in norm(c["area"]) and norm(c["area"]) not in to:
                        continue                         # the line sends this one elsewhere by name ("FNR")
                    end = m["points"][-1]
                    inside_ = in_poly(poly, end)
                    deep = inside_ and _edge(poly, end) >= _depth(poly) - 1e-6
                    # a line that fills two places ("baayein lumen mein, daayein do membranes ke beech"): a thing that
                    # ends nearer the other place (or on its edge) is that place's, and is left to it (job k7's L14: three
                    # H⁺ on the thin band's edge were pulled into the lumen)
                    here = 0.0 if inside_ else _edge(poly, end)
                    theirs = [0.0 if in_poly(e, end) else _edge(e, end) for e in elsewhere if len(e) >= 3]
                    if c["how"] == "in" and not deep and not any(d < max(1.5, here) for d in theirs):
                        taken = [q["points"][-1] for q in moves if q is not m] + staying
                        # one already inside goes only a little deeper, and only when there is room close by
                        got = _free_spot(poly, end, taken, reach=NEAR) if inside_ else _free_spot(poly, end, taken)
                        if got and inside_ and _edge(poly, got) <= _edge(poly, end) + 0.3:
                            got = None
                        if got:
                            m["points"][-1] = [round(got[0], 1), round(got[1], 1)]
                            notes.append(f"L{n}: {c['what']} ends inside {c['area']} ({end} -> {m['points'][-1]})")
                    elif c["how"] == "leaves" and in_poly(poly, end) and not any(
                            d["how"] == "in" and d["what"] == c["what"] and len(imtihaan._area(world, d["area"])) >= 3
                            and in_poly(imtihaan._area(world, d["area"]), end) for d in mine):
                        # (one that ends where the same line puts it is where it should be: "matrix se nikal kar dono
                        # membrane ke beech", when the eyes' matrix outline holds the band too)
                        got = _out_of(poly, m["points"][0], end)
                        if got:
                            m["points"][-1] = got
                            notes.append(f"L{n}: {c['what']} leaves {c['area']} ({end} -> {got})")
            # 2 no heap: ends a little apart (inside the same place when they stand in one), shared starts side by side;
            # a move that starts where a staying thing stands is that thing moving on (b2's L33: the lumen's H⁺ pushed)
            for m in moves:
                a0 = m["points"][0]
                staying = [t for t in staying if ((a0[0] - t[0]) ** 2 + (a0[1] - t[1]) ** 2) ** 0.5 >= 0.6]
            ends = []
            for m in moves:
                end = m["points"][-1]
                a0 = m["points"][0]
                if ((end[0] - a0[0]) ** 2 + (end[1] - a0[1]) ** 2) ** 0.5 < 0.6:
                    # a round trip (out and back, a push): it ends where it stood, so the whole trip moves aside
                    if any(((end[0] - t[0]) ** 2 + (end[1] - t[1]) ** 2) ** 0.5 < GAP for t in ends + staying):
                        for k in range(1, 7):
                            dx = GAP * ((k + 1) // 2) * (1 if k % 2 else -1)
                            q = [_clip(end[0] + dx), end[1]]
                            if all(((q[0] - t[0]) ** 2 + (q[1] - t[1]) ** 2) ** 0.5 >= GAP for t in ends + staying):
                                m["points"] = [[_clip(p[0] + dx), p[1]] for p in m["points"]]
                                notes.append(f"L{n}: {m.get('what')} pushed beside the others, not on them")
                                break
                    ends.append(m["points"][-1])
                    continue
                if any(((end[0] - t[0]) ** 2 + (end[1] - t[1]) ** 2) ** 0.5 < GAP for t in ends + staying):
                    home = next((imtihaan._area(world, k) for k, a in (world.get("areas") or {}).items()
                                 if sawaal_banao.INSIDE.search(k) and len(a.get("poly") or []) >= 3
                                 and in_poly(a["poly"], end)), [])
                    got = _free_spot(home, end, ends + staying) if home else None
                    # a thing in a place stays in it: where the place has no room left, it stands a little close rather
                    # than outside (job k7's L14: an H⁺ of the thin band between the membranes was put below it)
                    if not got and not home:
                        for dx, dy in ((GAP, 0), (-GAP, 0), (0, GAP), (0, -GAP), (GAP, GAP), (-GAP, GAP), (GAP, -GAP),
                                       (-GAP, -GAP), (2 * GAP, 0), (-2 * GAP, 0)):
                            q = [_clip(end[0] + dx), _clip(end[1] + dy, 4, BAND_LIMIT)]
                            if all(((q[0] - t[0]) ** 2 + (q[1] - t[1]) ** 2) ** 0.5 >= GAP for t in ends + staying):
                                got = q
                                break
                    if got:
                        notes.append(f"L{n}: {m.get('what')} ends apart ({end} -> {got})")
                        m["points"][-1] = [round(got[0], 1), round(got[1], 1)]
                ends.append(m["points"][-1])
            starts = []
            for m in moves:
                a, b = m["points"][0], m["points"][-1]
                mid = _middle(m["points"])
                # twins: two of a kind that set off from one place together and keep together half way (b2's L2: two
                # electrons on one road read as one); ones that part soon are a crowd leaving a source
                twin = next((t for t in starts if t[0] == m.get("what") and ((a[0] - t[1][0]) ** 2 + (a[1] - t[1][1]) ** 2)
                             ** 0.5 < GAP and abs(float(m.get("ms") or 0) - t[2]) < 900
                             and ((mid[0] - t[3][0]) ** 2 + (mid[1] - t[3][1]) ** 2) ** 0.5 < GAP), None)
                if twin:
                    d = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5 or 1.0
                    side = [-(b[1] - a[1]) / d * GAP, (b[0] - a[0]) / d * GAP]
                    m["points"] = [[_clip(p[0] + side[0]), _clip(p[1] + side[1], 4, BAND_LIMIT)]
                                   for p in m["points"][:-1]] + [m["points"][-1]]
                    notes.append(f"L{n}: two {m.get('what')} set off side by side, not one on the other")
                starts.append((m.get("what"), m["points"][0], float(m.get("ms") or 0), _middle(m["points"])))
            # 3 a name points inside what it names
            for pin in s.get("pins") or []:
                label = str(pin.get("label") or "")
                area = _place(world, label.split("=")[0]) if label else None
                poly = imtihaan._area(world, area) if area else []
                if len(poly) >= 3 and float((world.get("areas") or {}).get(area, {}).get("share") or 0) <= 40 \
                        and not inside(poly, (float(pin["x"]), float(pin["y"])), edge=2.0):
                    got = _free_spot(poly, (float(pin["x"]), float(pin["y"])), [], gap=0)
                    if got:
                        notes.append(f"L{n}: the name '{label}' points inside {area}")
                        pin["x"], pin["y"] = round(got[0], 1), round(got[1], 1)
            # ... and its card keeps off the picture's small parts (b2's L13: the lower water's name, once it pointed into
            # the water, lay on the turbine; L27: "pH ki patti" on the scale's 7)
            for pin in s.get("pins") or []:
                if pin.get("card") or pin.get("bubble") or not pin.get("label"):
                    continue
                label = str(pin["label"])

                def hides(x, y, fit=False):
                    x0, y0, x1, y1 = card_box(x, y, label)
                    if fit and (x0 < 1 or x1 > 99 or y0 < 2 or y1 > BAND_LIMIT):
                        return True                  # a new place must hold the whole card
                    box = [x0, y0, x1 - x0, y1 - y0]
                    return any(covered(box, poly) / max(1e-6, poly_area(poly)) >= ENGINE_COVER
                               for name, poly in parts.items() if not _own(label, name, world))
                x, y = float(pin["x"]), float(pin["y"])
                if not hides(x, y):
                    continue
                area = _place(world, label.split("=")[0])
                own = imtihaan._area(world, area) if area else []
                if len(own) >= 3 and float(((world.get("areas") or {}).get(area) or {}).get("share") or 0) <= 40:
                    tries = sorted(spots_in(own, 40, near=[x, y], reach=80),
                                   key=lambda q: (q[0] - x) ** 2 + (q[1] - y) ** 2)
                else:
                    tries = [[x + dx, y + dy] for r in (3, 6, 9) for dx, dy in ((0, r), (0, -r), (r, 0), (-r, 0),
                                                                                 (r, r), (-r, r), (r, -r), (-r, -r))]
                got = next((q for q in tries if not hides(q[0], q[1], fit=True)), None)
                if got:
                    notes.append(f"L{n}: the name '{label}' keeps off the picture's parts ({[x, y]} -> {got})")
                    pin["x"], pin["y"] = round(got[0], 1), round(got[1], 1)
            # 4 a bubble keeps off the picture's small parts and the things
            things = [m["points"][-1] for m in s.get("moves") or [] if len(m.get("points") or []) >= 2] + staying
            for x in s.get("sketch") or []:
                if x.get("kind") != "bubble" or len(x.get("points") or []) < 2 or not str(x.get("id") or "").startswith("bhaav"):
                    continue      # a feeling's bubble only: a person's bubble stands by its speaker (bubble_at; cf5r's L15)
                mouth, at = x["points"][0], x["points"][1]

                def clear(c):
                    box = _bubble_box(c, str(x.get("text") or ""))
                    if box[0] < 1 or box[0] + box[2] > 99 or box[1] < 2 or box[1] + box[3] > BAND_LIMIT - 1:
                        return False
                    if any(covered(box, poly) / max(1e-6, poly_area(poly)) >= ENGINE_COVER for poly in parts.values()):
                        return False
                    if any(box[0] - 1 <= t[0] <= box[0] + box[2] + 1 and box[1] - 1 <= t[1] <= box[1] + box[3] + 1
                           for t in things):
                        return False
                    # nor under an arrow or a line that stands there (k18's L13: the ETS bracket through "I'm free!")
                    return not any(_through(pts, box) for pts in strokes.values())
                if clear(at):
                    continue
                way = 1 if mouth[0] < 60 else -1
                for dx, dy in BUBBLE_TRIES:
                    c = [round(mouth[0] + way * dx, 1), round(mouth[1] + dy, 1)]
                    if clear(c):
                        notes.append(f"L{n}: the bubble '{x.get('text')}' moved off a part ({at} -> {c})")
                        x["points"][1] = c
                        break
            staying += [m["points"][-1] for m in moves if m.get("stay")]
    return notes
