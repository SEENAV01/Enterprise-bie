"""A small picture in each box of a board of boxes (1 January 2027; NIYAM TG-227).

A tree of kinds, a life cycle, a loop in which one thing raises or lowers the next, a chain of causes: BIE draws them as boxes with arrows (``shaakha``), and a box held only a word. "Gametophyte", "prothallus", "renin" are words that a learner meets
there for the first time, and a word does not show what it names. Of Biology's 270 showable ideas 24 wait for just this: a ring or a tree whose boxes show the thing itself.

- ``kaunse``: the boxes of a heading's boards, over all its films; the same word is the same picture everywhere.
- ``poochho`` / ``parkho``: the writer says of each whether it can be seen at all ("band stomata": yes; "karan": no), and what is in its picture.
- ``patte`` / ``hukm``: six of them are ordered as one picture, in three columns and two rows on one plain ground: 24 small pictures are four orders, not 24.
- ``kaato``: each is cut from that ground by code, which also tells what is wrong with it (nothing there, cut off by its place's edge, more than one thing).
- ``dekho``: one look that does not know which is which: it must find each description at its own place.
- ``lagao``: on a film's boards each box gets its picture and the room for it (``shaakha.chitra_lagao``, card ``naap.dabba``: "chitra"). A box that is still a question ("?") shows none.

A picture that does not come right leaves its box with its word, as before. No subject is known here."""
from __future__ import annotations

import hashlib
import io
import re

from . import shaakha
from .chhaya_film import norm
from .manch import _label

SCHEMA = "bie.dabbe-chitra/1"
EK_PATTE = 6                                      # small pictures in one order: three columns, two rows
SABSE = 24                                        # of one heading at the most
NAAP = 360                                        # how many dots wide and high each is when it is cut
NISHAN = "dabba:"                                 # how a picture is named on a film's page
JAGAH = ("top left", "top middle", "top right", "bottom left", "bottom middle", "bottom right")

POOCHHO = """You are BIE's writer. In the films of heading {title} some worlds are boards of boxes with arrows between them: one thing leads to the next, or is a kind of it. Each box holds a word. Below are the boxes, each with what is said while it is
there. Beside its word a box can show one small picture of the very thing the word names. Say for each whether it can, and what is in the picture. Open no other file.

- A picture is for what can be SEEN as one thing: an organism, an organ, a cell, a structure, a machine, a vessel, a state of such a thing (a shut pore, a drooping leaf, a full bladder), a person doing one act. A place is shown as one small block of its ground
  with what stands on it, like a piece cut out of it.
- Not for a word that names a number, a rule, a reason, a time, a name of a group with no typical member, or a thing that looks like nothing ("rate", "cause", "energy"): there a picture would only be a decoration, or false. Say so: {{"naam": "...", "nahi": "<why, a few words>"}}.
  For a group of living things or objects one typical member stands for it: say which, by its common name and its species.
- "hai": what is seen, English, 8 to 40 words: the thing by its true shape, its colour, from which side, how much of it, and what tells it from the other boxes of its board at a glance. One thing alone, whole, with nothing round it. No words, letters, numbers, arrows or signs in it;
  no molecules as dots. Nothing that only an expert could tell from its neighbour.
- Boxes of one board that are states or stages of ONE thing show that same thing from the same side: say it in the same words each time, and then what is different.

THE BOXES:
{dabbe}

Write {work}/dabbe.json: {{"dabbe": [{{"naam": "<the box's word, as written here>", "hai": "..."}}, {{"naam": "...", "nahi": "..."}}]}}, one for each. Then reply DONE."""
PHIR = """BIE's code read {work}/dabbe.json and found this; correct the file, change nothing else, then reply DONE:
{problems}"""

HUKM = """{kitne} separate small pictures on ONE plain flat ground of a single even colour, {rang}, laid out in three equal columns and two equal rows. No lines, frames, boxes or shadows between them: only the same even ground everywhere. In each place one thing alone, whole, in the
middle of its place, as large as fits with a clear strip of the plain ground all round it; nothing reaches into another place. Photoreal and true in shape and colour, the same soft daylight on all, no shadow on the ground.
{rows}
No text, letters, numbers, labels, arrows or logos anywhere."""
GROUND = ("pale blue-grey (#D5DEE4)", "pale warm grey (#DDD6CC)")          # the second when a thing was lost in the first


def kaunse(forms: dict, texts: dict) -> dict:
    """{a word's key: {"naam", "neeche", "dabbe": [{"film", "world", "naam"}], "bol": [lines]}}: the boxes of the boards that ``shaakha`` lays, over all films of a heading. ``forms``: {film: its soch form}; ``texts``: {film: its lines}."""
    out: dict = {}
    for film, form in forms.items():
        for world, things in (form.get("saamaan") or {}).items():
            boxes = [x for x in things if isinstance(x, dict) and x.get("card") == shaakha.DABBA]
            if len(boxes) < 2 or any(not isinstance(x, dict) or x.get("card") not in (shaakha.DABBA, shaakha.KADI) for x in things):
                continue
            names = {x["naam"] for x in things}
            rows = [r for r in form.get("lines") or [] if any(p.get("cheez") in names for p in r.get("pal") or [])]
            if not shaakha.kadiyan(rows, things):
                continue
            for x in boxes:
                word = str((x.get("maan") or {}).get("naam") or "").strip()
                if word in ("", "?"):                                 # its word comes later, or never: its name in the list says what it is
                    word = re.sub(r"(?i)\s*\b(?:ka|ki|wala|wali)?\s*(?:dabba|khaana|box|card)\b", "", str(x["naam"])).strip()
                key = norm(word)
                if len(key) < 2:
                    continue
                one = out.setdefault(key, {"naam": word, "neeche": str((x.get("maan") or {}).get("neeche") or ""), "dabbe": [], "bol": []})
                one["dabbe"].append({"film": film, "world": world, "naam": x["naam"]})
                for r in rows:
                    n = int(r["n"])
                    if any(p.get("cheez") == x["naam"] for p in r.get("pal") or []) and 0 < n <= len(texts.get(film) or []) and texts[film][n - 1] not in one["bol"]:
                        one["bol"].append(texts[film][n - 1])
    return dict(list(out.items())[:SABSE])


def poochho(want: dict, title: str, work) -> str:
    boards: dict = {}
    for key, one in want.items():
        d = one["dabbe"][0]
        boards.setdefault((d["film"], d["world"]), []).append(one)
    rows = []
    for (_, world), ones in boards.items():
        rows.append(f"Board \"{world}\":")
        rows += [f"- {o['naam']}" + (f" ({o['neeche']})" if o["neeche"] else "") + ": " + " / ".join(o["bol"][:4]) for o in ones]
    return POOCHHO.format(title=title, work=work, dabbe="\n".join(rows))


def parkho(got, want: dict) -> tuple:
    """({key: {"hai"} or {"nahi"}}, [what is wrong in the answer])."""
    out, bad = {}, []
    rows = got.get("dabbe") if isinstance(got, dict) else None
    for row in rows if isinstance(rows, list) else []:
        key = norm(row.get("naam")) if isinstance(row, dict) else ""
        if key not in want:
            bad.append(f"{str(row.get('naam') if isinstance(row, dict) else row)[:60]}: no box of the list")
        elif row.get("nahi"):
            out[key] = {"nahi": str(row["nahi"])[:160]}
        elif not 5 <= len(str(row.get("hai") or "").split()) <= 60:
            bad.append(f"{row['naam']}: \"hai\" has {len(str(row.get('hai') or '').split())} words; 8 to 40 are asked for")
        else:
            out[key] = {"hai": " ".join(str(row["hai"]).split())}
    said: dict = {}
    for key, row in out.items():
        if row.get("hai") and said.setdefault(row["hai"].lower(), key) != key:
            bad.append(f"{want[key]['naam']}: the same picture as {want[said[row['hai'].lower()]]['naam']}: what is different is not said")
    bad += [f"{o['naam']}: nothing is said of it" for k, o in want.items() if k not in out and not any(b.startswith(f"{o['naam']}: ") for b in bad)]
    return out, bad


def pid(naam: str, taken=()) -> str:
    """A name for its file."""
    base = re.sub(r"[^a-z0-9]+", "-", norm(naam)).strip("-")[:32] or "dabba"
    out, k = base, 2
    while out in taken:
        out, k = f"{base}-{k}", k + 1
    return out


def suchi(want: dict, got: dict, before: dict | None = None) -> dict:
    """dabbe.json: {"schema", "chitra": [{"id", "naam", "hai"}], "kis": {film: {world: {box: id}}}, "nahi": {word: why}}. ``before``: that of an earlier run; a word that says the same keeps its picture's name."""
    out, old = {"schema": SCHEMA, "chitra": [], "kis": {}, "nahi": {}}, {(norm(c["naam"]), c["hai"]): c["id"] for c in (before or {}).get("chitra") or []}
    taken = set(old.values())
    for key, one in want.items():
        row = got.get(key) or {}
        if row.get("nahi"):
            out["nahi"][one["naam"]] = row["nahi"]
        if not row.get("hai"):
            continue
        i = old.get((key, row["hai"])) or pid(one["naam"], taken)
        taken.add(i)
        out["chitra"].append({"id": i, "naam": one["naam"], "hai": row["hai"]})
        for d in one["dabbe"]:
            out["kis"].setdefault(d["film"], {}).setdefault(d["world"], {})[d["naam"]] = i
    return out


# ---- the order, and what is cut from it -------------------------------------------------------------------------------------------
def patte(chitra: list) -> list:
    """The small pictures, six to an order; those of one list stay together."""
    return [chitra[i:i + EK_PATTE] for i in range(0, len(chitra), EK_PATTE)]


def hukm(ones: list, baar: int = 0) -> str:
    rows = [f"- {JAGAH[j].capitalize()}: {ones[j]['hai'].rstrip('.')}." if j < len(ones) else f"- {JAGAH[j].capitalize()}: only the plain ground, empty." for j in range(EK_PATTE)]
    return HUKM.format(kitne={1: "One", 2: "Two", 3: "Three", 4: "Four", 5: "Five", 6: "Six"}[len(ones)], rang=GROUND[baar % len(GROUND)], rows="\n".join(rows))


def _tukde(mask) -> tuple:
    """The joined pieces of a mask: (the picture of their numbers, [each one's box as two slices], [how many dots each has]). Needs no scipy: the gates' machine has none (1 January 2027)."""
    import numpy as np
    lab, n = _label(mask)
    if not n:
        return lab, [], []
    ys, xs = np.nonzero(lab)
    of, low, high = lab[ys, xs] - 1, np.full((n, 2), mask.size, int), np.full((n, 2), -1, int)
    for k, v in enumerate((ys, xs)):
        np.minimum.at(low[:, k], of, v)
        np.maximum.at(high[:, k], of, v)
    return lab, [(slice(int(a[0]), int(b[0]) + 1), slice(int(a[1]), int(b[1]) + 1)) for a, b in zip(low, high)], np.bincount(of, minlength=n).tolist()


def _saaf(mask):
    """A mask without its specks: what is thinner than three dots goes (an opening by a cross)."""
    import numpy as np

    def paas(m, every: bool):
        p = np.pad(m, 1)                                                     # outside the picture there is nothing, as scipy has it
        near = (p[1:-1, 1:-1], p[:-2, 1:-1], p[2:, 1:-1], p[1:-1, :-2], p[1:-1, 2:])
        return np.logical_and.reduce(near) if every else np.logical_or.reduce(near)
    return paas(paas(mask, True), False)


def _alag(far, least: float):
    """The pieces of a mask that are large enough to be a thing, the largest first: [(share of the picture, its box, its number)], and the picture of numbers."""
    lab, boxes, sizes = _tukde(far)
    got = [(float(s) / far.size, b, k) for k, (s, b) in enumerate(zip(sizes, boxes), 1)]
    return sorted((q for q in got if q[0] >= least), key=lambda q: -q[0]), lab


def kaato(picture, kitne: int) -> tuple:
    """({place: the thing alone on no ground, an RGBA picture ``NAAP`` wide and high}, {place: what is wrong}) of one order with ``kitne`` things in it. The ground is the colour that the whole picture's rim has; what is not it is the thing, with the holes that the
    ground shows through left open."""
    import numpy as np
    from PIL import Image, ImageFilter
    im = picture.convert("RGB")
    if im.width > 1600:
        im = im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS)
    a = np.asarray(im, dtype=np.float32)
    h, w, _ = a.shape
    bins = (a[::3, ::3] // 8).astype(int).reshape(-1, 3)                     # the ground is the commonest colour; the rim may be a line that was asked not to be there
    codes = bins[:, 0] * 1024 + bins[:, 1] * 32 + bins[:, 2]
    top = np.bincount(codes).argmax()
    ground = np.median(a[::3, ::3].reshape(-1, 3)[codes == top], axis=0)
    off = np.abs(a[::3, ::3].reshape(-1, 3) - ground).max(axis=1)
    if (off < 14).mean() < 0.22:
        return {}, {j: "the ground is not one plain even colour" for j in range(kitne)}
    noise = float(np.percentile(off[off < 14], 90))
    far = np.abs(a - ground).max(axis=2)
    body = _saaf(far > max(12.0, noise + 6))
    for axis, n, most in ((1, w, 3), (0, h, 2)):                              # a line drawn between two places is no thing
        for k in range(0, most + 1):
            at = k * n // most
            strip = slice(max(0, at - n // 60), min(n, at + n // 60 + 1))
            for q in range(strip.start, strip.stop):
                line = body[:, q] if axis else body[q]
                if line.mean() > 0.8:
                    line[:] = False
    # what is nearly the ground's colour and does not reach the ground is the thing's own (the white of an egg)
    lab, holes, _ = _tukde(~body)
    outer = {int(v) for v in np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])) if v}
    same = far < max(7.0, noise + 2)
    for k, box in enumerate(holes, 1):
        if k in outer:
            continue
        mine = lab[box] == k
        if mine.mean() and not (mine.sum() > 60 and same[box][mine].mean() > 0.92):      # a real hole shows the ground itself; anything else is the thing's own light part
            body[box] |= mine
    out, bad = {}, {}
    pieces, lab = _alag(body, 0.0004)
    home: dict = {}
    for piece in pieces:
        box = piece[1]
        cy, cx = (box[0].start + box[0].stop) / 2 / h, (box[1].start + box[1].stop) / 2 / w
        home.setdefault((0 if cy < .5 else 1) * 3 + min(2, int(cx * 3)), []).append(piece)
    for j in range(kitne):
        mine = home.get(j) or []
        if not mine or mine[0][0] < 0.006:
            bad[j] = "nothing stands there"
            continue
        big = [q for q in mine if q[0] >= 0.12 * mine[0][0]]
        y0, y1, x0, x1 = min(q[1][0].start for q in big), max(q[1][0].stop for q in big), min(q[1][1].start for q in big), max(q[1][1].stop for q in big)
        row, col = divmod(j, 3)
        over = max(x0 * -1 + col * w / 3, x1 - (col + 1) * w / 3, y0 * -1 + row * h / 2, y1 - (row + 1) * h / 2) / (w / 3)
        if over > 0.12 or x0 < 2 or y0 < 2 or x1 > w - 2 or y1 > h - 2:
            bad[j] = "it is cut off, or reaches into the place beside it"
            continue
        if len(big) > 6:
            bad[j] = f"{len(big)} separate things stand there, where one alone was asked for"
            continue
        keep = np.isin(lab, [k for _, b, k in mine if b[0].start >= y0 and b[0].stop <= y1 and b[1].start >= x0 and b[1].stop <= x1])
        soft = Image.fromarray((keep * 255).astype("uint8")).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
        # at the rim the thing's colour is mixed with the ground's: it is taken out again
        al = np.asarray(soft, dtype=np.float32)[..., None] / 255
        clean = np.clip(np.where(al > 0.02, (a - ground * (1 - al)) / np.maximum(al, 0.02), a), 0, 255)
        whole = Image.fromarray(np.dstack([clean, al[..., 0] * 255]).astype("uint8"), "RGBA").crop((x0, y0, x1, y1))
        side = max(whole.size)
        box = Image.new("RGBA", (side, side), (0, 0, 0, 0))
        box.paste(whole, ((side - whole.width) // 2, (side - whole.height) // 2))
        out[j] = box.resize((NAAP, NAAP), Image.LANCZOS)
    return out, bad


def andhera(image) -> float:
    """How much of a cut picture would be lost on a box's dark ground: the share of it that is nearly as dark (0 to 1)."""
    import numpy as np
    a = np.asarray(image.convert("RGBA"), dtype=np.float32)
    on = a[..., 3] > 128
    return float((a[..., :3].max(axis=2)[on] < 52).mean()) if on.any() else 1.0


def webp(image) -> bytes:
    buffer = io.BytesIO()
    image.save(buffer, "WEBP", quality=82, method=6)
    return buffer.getvalue()


NAZAR = {"type": "object", "additionalProperties": False, "required": ["places"], "properties": {"places": {"type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["place", "letter", "wrong"], "properties": {
    "place": {"type": "string", "enum": list(JAGAH)}, "letter": {"type": "string"}, "wrong": {"type": "string"}}}}}}
DEKHO = """The attached picture holds small separate pictures in three columns and two rows. Below are descriptions, in no order. For each of these places say which description fits what you see there, by its letter; "none" when none does, or when it would fit another as well:
{places}.
wrong: one short line when the thing there is false in itself as science or as an object (a part too many, doubled, fused, of another kind, written words on it), or when it is not one whole thing; else empty.
{rows}"""


def dekho(client, model: str, path, ones: list) -> dict:
    """{place: what is wrong} of one order, by a look that is not told which is which."""
    import vm_studio
    from .studio import parse
    order = sorted(range(len(ones)), key=lambda j: hashlib.sha1(ones[j]["hai"].encode()).hexdigest())
    letter = {"ABCDEF"[k]: j for k, j in enumerate(order)}
    said = DEKHO.format(places=", ".join(JAGAH[:len(ones)]), rows="\n".join(f"{c}: {ones[j]['hai']}" for c, j in letter.items()))
    got = parse(client.chat(model=model, messages=[{"role": "user", "content": [{"type": "text", "text": said}, vm_studio.vision_part(path)]}], schema=NAZAR).get("content", "")) or {}
    bad = {j: "it was not recognised as what it is" for j in range(len(ones))}
    for q in got.get("places") or []:
        j = JAGAH.index(q["place"]) if isinstance(q, dict) and q.get("place") in JAGAH else 9
        if j >= len(ones):
            continue
        as_ = letter.get(str(q.get("letter") or "").strip().upper()[:1]) if str(q.get("letter") or "").strip().lower() != "none" else None
        if as_ == j:
            bad.pop(j, None)
        elif as_ is not None:
            bad[j] = f"it looks like something else: {ones[as_]['hai'][:120]}"
        if re.search(r"\w", str(q.get("wrong") or "")) and as_ == j:
            bad[j] = str(q["wrong"]).strip()[:200]
    return bad


# ---- on a film's boards -----------------------------------------------------------------------------------------------------------
def lagao(karo: dict, kis: dict, hain) -> dict:
    """{world: how many of its boxes have a picture now} of a film's fixed form, in place. ``kis``: {world: {box: picture's id}} of this film (``suchi``); ``hain``: the ids that were drawn."""
    out = {}
    for world, spec in (karo.get("duniya") or {}).items():
        mine = {b: NISHAN + i for b, i in (next((v for w, v in (kis or {}).items() if norm(w) == norm(world)), None) or {}).items() if i in hain}
        n = shaakha.chitra_lagao(spec, mine) if mine else 0
        for own in (karo.get("lines") or {}).values() if n else ():             # a smaller line that was in two halves is one: the card breaks it where it fits
            for e in own:
                if e.get("badlo") in mine and (e.get("maan") or {}).get("neeche2"):
                    e["maan"] = {**e["maan"], "neeche": f"{e['maan'].get('neeche') or ''} {e['maan']['neeche2']}".strip(), "neeche2": ""}
        if n:
            out[world] = n
    return out


def srcs(things: list) -> list:
    """The small pictures these things are drawn with, by their names on the page."""
    return list(dict.fromkeys(str(x["maan"]["chitra"]) for x in things if x.get("card") == shaakha.DABBA and (x.get("maan") or {}).get("chitra")))
