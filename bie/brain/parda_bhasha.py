"""What is read on the screen, in the language of the screen (Navin, 1 January 2027: "meri aawaj ke sath production, instant dubbing ke sath, screen notes mein text english mein"; NIYAM TG-214).

The voice is his, in Hinglish; what is written on the picture is English: the names of things and places, the words beside them, the boxes, the board's questions, the big words. The line under the film has been English since November. A film is made as before, with
the words of its form, for these are what code finds its things and its voice's words by; when its page is written, each text that is read is put into the screen's language from one list ("kosh": {as the form has it: as it is read}), the last thing that happens to it.
So the same film can be read in any language: another list, and nothing else. Who writes the list is the form's own writer, asked once for all films of a heading (``poochho``, ``parkho``); what a film has that is not in it stays as it was, and is named (``lagao``)."""
from __future__ import annotations

import re

MAAN = ("naam", "neeche", "neeche2", "p1", "p2", "p3", "p4", "p5", "p6", "p7", "p8")      # a card's words
DUNIYA = ("naam", "card", "mel", "enz_naam")                                            # a told world's
CHINH = re.compile(r"[⟦⟧⟪⟫]")                                                           # what lights a piece of a written line
SHABD = re.compile(r"(?i)[a-zà-ž]{3,}|^(?:se|ka|ke|ki|ko|hi|to|do|ab|na|ya|is|us)$")      # a word of three letters, or one of the small ones of Hindi: "20 m (A se)"
SIRF_CHINH = re.compile(r"^(?=.*[₀-₉0-9⁺⁻])(?:[A-Z][a-z]?[₀-₉0-9⁺⁻+−-]*)+$|^[A-Z0-9₀-₉⁺⁻+−-]{2,5}$")      # a formula or a sign: CO₂, NADP⁺, ATP; a longer word in capitals is a word


AAGE = re.compile(r"^\s*(?:→\s*)?")                                                        # a link of a chain, which comes as it is said, brings its arrow with it: no part of its words


def _saaf(text) -> str:
    return AAGE.sub("", " ".join(CHINH.sub("", str(text)).split()))


DHAARA = re.compile(r"^Dhaara:\s*(.*?)(\s*·\s*\d+)?$")                                       # a told world's shot carries its world's name so


class _Do:
    """A card's smaller line that code has broken in two because it is long: read, and put into the other language, as one."""
    def __init__(self, maan: dict):
        self.maan = maan

    def __getitem__(self, _):
        return f"{self.maan.get('neeche') or ''} {self.maan.get('neeche2') or ''}".strip()

    def __setitem__(self, _, text: str):
        words, first = text.split(), ""
        if len(text) > 20:
            while words and len(first) + len(words[0]) <= (len(text) + 1) // 2 + 1:
                first = f"{first} {words.pop(0)}".strip()
        self.maan["neeche"], self.maan["neeche2"] = (first, " ".join(words)) if first else (text, "")


SUI = {"kam": "low", "zyada": "high"}


def jagahen(data: dict):
    """Every place of a film (its form, or the data of its page) where a text is read: (the holder, its key)."""
    def har(x, keys):
        if isinstance(x, dict):
            for k in keys:
                if isinstance(x.get(k), str) and x[k].strip():
                    yield x, k

    def card(maan):
        if str(maan.get("neeche2") or "").strip():
            yield _Do(maan), "neeche"
            yield from har(maan, [k for k in MAAN if not k.startswith("neeche")])
        else:
            yield from har(maan, MAAN)

    def duniya(x):
        if isinstance(x, dict):
            yield from har(x, DUNIYA)
            for k, v in x.items():
                if k not in ("runs", "kahani", "boli", "roop", "shuru"):
                    yield from duniya(v)
        elif isinstance(x, list):
            for v in x:
                yield from duniya(v)
    yield from har(data, ("title",))
    for shot in data.get("shots") or []:
        yield from har(shot, ("title", "place"))
        for k in ("split",):
            yield from har(shot.get(k) or {}, ("left", "right"))
        for row in shot.get("table") or []:
            yield from har(row, ("left", "right"))
        if isinstance(shot.get("path"), list):
            for i, x in enumerate(shot["path"]):
                if isinstance(x, str) and x.strip():
                    yield shot["path"], i
        for t in [*(shot.get("vastu") or []), *(shot.get("kona") or [])]:
            yield from card(t.get("maan") or {})
        yield from duniya((shot.get("ghatna") or {}).get("g") or {})
        told = (shot.get("ghatna") or {}).get("film") or {}
        for row in told.get("shabd") or [] if isinstance(told.get("shabd"), list) else []:      # [from, to, the words that stand over the world then]
            if isinstance(row, list) and len(row) > 2 and isinstance(row[2], str) and row[2].strip():
                yield row, 2
        if isinstance(told.get("naye_naam"), dict):
            yield from har(told["naye_naam"], list(told["naye_naam"]))
        for s in shot.get("sentences") or []:
            for name in ("pins", "moves", "grows", "fuses", "cycles", "reacts"):
                for x in s.get(name) or []:
                    yield from har(x, ("label", "t"))
                    for y in x.get("inputs") or []:
                        yield from har(y, ("came",))
            for g in (s.get("count") or {}).get("groups") or [] if isinstance(s.get("count"), dict) else []:
                yield from har(g, ("label",))
            for name in ("sketch", "words"):
                for x in s.get(name) or []:
                    yield from har(x, ("text",))
                    if isinstance(x.get("tukde"), list):
                        for i, y in enumerate(x["tukde"]):
                            if isinstance(y, str) and y.strip():
                                yield x["tukde"], i
            for x in s.get("hote") or []:                   # the names under the round glass (bie/brain/anu_sheesha.py)
                for y in (x.get("sheesha") or {}).get("kunji") or []:
                    yield from har(y, ("naam",))
            for name in ("badlo", "ungli"):
                for x in s.get(name) or []:
                    yield from card(x.get("maan") or {})
            yield from har(s.get("ask") or {}, ("q",))
            for k in ("add", "drop"):
                row = (s.get("board") or {}).get(k)
                if isinstance(row, list):
                    for i, x in enumerate(row):
                        if isinstance(x, str) and x.strip():
                            yield row, i


def padha(text) -> bool:
    """Whether a text has words to be put into another language: a number, a formula, a sign has none."""
    return any(not SIRF_CHINH.match(w) for w in re.split(r"[\s/(),:;.=+×→?!“”\"'|]+", _saaf(text)) if SHABD.search(w))


def texts(data: dict) -> list:
    """All the texts of a film that are read and have words, each once, in the order they come."""
    return list(dict.fromkeys(DHAARA.sub(r"\1", _saaf(x[k])) for x, k in jagahen(data) if padha(x[k])))


def form_ke(shots: list = (), karo: dict | None = None, parchi=(), duniya=()) -> list:
    """The texts that a film will have, before there is a page: of the shots code has written, of its measuring worlds (``soch_karo``: their things and what the lines write), of the worlds that are told (their slips), and the names of its worlds."""
    karo = karo or {}
    own = {"shots": [*shots, *({"vastu": d.get("cheezein") or []} for d in (karo.get("duniya") or {}).values() if isinstance(d, dict)),
                     *({"ghatna": {"g": p}} for p in parchi), *({"place": str(w)} for w in duniya)]}
    lines = [e for es in (karo.get("lines") or {}).values() if isinstance(es, list) for e in es if isinstance(e, dict)]
    own["shots"].append({"sentences": [{"badlo": [{"maan": dict(e["maan"])} for e in lines if isinstance(e.get("maan"), dict)], "sketch": [{"text": e[k]} for e in lines for k in ("likho", "bada", "soch", "sawaal", "bole", "paimana", "sau") if isinstance(e.get(k), str)]}]})
    return texts(own)


def _nishaan(text: str, naya: str) -> str:
    """The new text with the lit pieces of the old one lit in it, where they stand in it too."""
    for a, b in (("⟦", "⟧"), ("⟪", "⟫")):
        for piece in re.findall(re.escape(a) + "(.*?)" + re.escape(b), text):
            if piece and naya.count(piece) == 1:
                naya = naya.replace(piece, a + piece + b)
    return naya


def lagao(data: dict, kosh: dict, english: dict | None = None) -> dict:
    """The film's data with what is read put into the screen's language, in place: {"badle": how many texts, "bina": [those with words that the list does not hold]}. ``english``: the lines' own English, by their text: a question that is a whole line is read as the
    line under it. A card's word that was measured before it was changed is measured again by the card."""
    known = {**{_saaf(k): str(v) for k, v in (english or {}).items() if v}, **{_saaf(k): str(v) for k, v in (kosh or {}).items() if str(v).strip()}}
    done, bina, naye = 0, [], {x.lower() for v in known.values() for x in (v, *v.split(" = "))}      # what has been put there already
    for shot in data.get("shots") or []:                 # the two ends of a dial, which its card brings with it: "kam" and "zyada" stood on every gauge of an English screen
        for t in [*(shot.get("vastu") or []), *(shot.get("kona") or [])]:
            maan = t.get("maan") or {}
            for k, naya in SUI.items():
                if str(maan.get(k) or "") == k:
                    maan[k], done = naya, done + 1
    for x, k in list(jagahen(data)):
        text = str(x[k])
        told = DHAARA.match(_saaf(text))
        mool = told.group(1) if told else _saaf(text)
        naya = known.get(mool)
        if naya is None:
            if padha(text) and mool not in bina and mool.lower() not in naye:
                bina.append(mool)
            continue
        if told:
            naya = f"Dhaara: {naya}{told.group(2) or ''}"                 # its page knows such a shot by this word
        if naya == _saaf(text):
            continue
        lead, tail = AAGE.match(text).group(0), text[len(text.rstrip()):]
        naya = lead + (_nishaan(text, naya) if CHINH.search(text) else naya) + tail
        x[k] = naya.upper() if text.isupper() and len(text) > 3 else naya
        if k == "naam" and isinstance(x, dict) and "naam_w" in x:
            x["naam_w"] = 0
        done += 1
    return {"badle": done, "bina": bina}


def page_par(page: str, kosh: dict) -> tuple:
    """(a built film's page with what is read on it put into the screen's language, what ``lagao`` says of it): in a second, and nothing is built again. So is a finished film given another language of the screen."""
    import json
    at = re.search(r"\bconst F\s*=\s*", page)
    if not at:
        return page, {"badle": 0, "bina": []}
    data, end = json.JSONDecoder().raw_decode(page[at.end():])
    if not isinstance(data, dict):
        return page, {"badle": 0, "bina": []}
    said = lagao(data, kosh, {str(s.get("text")): str(s.get("en") or "") for sh in data.get("shots") or [] for s in sh.get("sentences") or []})
    return page[:at.end()] + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + page[at.end() + end:], said


POOCHHO = """You are BIE's writer. These texts are read on the screen in the films of heading {title}: names of things and places, words beside them, lines of a board, short questions. The voice stays as it is, in Hinglish; the screen is English. Write each in English,
as a good textbook figure would have it.

- Short: no longer than what stands here, or a word more; it has the same place on the picture. No full stop.
- Names of science as the book has them (guard cells, water stress); numbers, units, formulas, signs, letters of an equation exactly as they stand.
- A word that is explained by another keeps both: "stoma = muh" is "stoma = mouth"; a book's word explained by an everyday one: "wilt = murjhaana" is "wilt = droop".
- A text that is English already is given back as it is. The same thing has the same name everywhere.

{texts}

Write {work}/parda.json: {{"<the text as it stands here>": "<its English>"}}, one entry for each. Then reply DONE."""
PHIR = """BIE's code read {work}/parda.json and found this; correct the file, change nothing else, then reply DONE:
{problems}"""
ANK = re.compile(r"\d+(?:\.\d+)?")


def poochho(rows: list, title: str, work) -> str:
    return POOCHHO.format(title=title, work=work, texts="\n".join(f"- {x}" for x in rows))


def parkho(got, rows: list) -> tuple:
    """({text: its English}, [what is wrong]): a text that was forgotten, one whose numbers are others, one that no longer has room."""
    out, bad = {}, []
    got = {_saaf(k): " ".join(str(v).split()) for k, v in got.items()} if isinstance(got, dict) else {}
    for x in rows:
        new = got.get(x)
        if not new:
            bad.append(f"{x!r}: no English is given")
        elif sorted(ANK.findall(x)) != sorted(ANK.findall(new)):
            bad.append(f"{x!r}: {new!r} has other numbers")
        elif len(new) > max(18, 1.6 * len(x)):
            bad.append(f"{x!r}: {new!r} is too long for its place")
        else:
            out[x] = new.rstrip(".") if not x.endswith(".") else new
    return out, bad
