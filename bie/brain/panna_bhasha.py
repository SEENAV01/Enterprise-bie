"""The notes' page in the language of the screen (Navin, 1 January 2027, 11:01: "screen notes mein text english mein"; NIYAM TG-214): what ``parda_bhasha`` does for a film's page, for a page of ``kitab_panna``.

The page is made with the form's own words, for by these a sentence finds its moment of the film; when it is made, every text on it is put into English from one list, and the page's own words (its buttons and the heads of its boxes) from code's. Nothing is made
again and nothing else on the page changes: a sentence keeps its moment, its touch and its step. What the list does not hold stays as it was, and is named."""
from __future__ import annotations

import json
import re

from . import parda_bhasha as pb

SIR = {"Aisa kyun?": "Why so?", "Yahan log atakte hain": "Where people slip"}                       # the heads that the page's maker writes (kitab_panna.panna_soch)
# the page's own words, as they stand in kitab_panna.html between their marks: {what stands there: what stands there then}
KHOL = {"'seedhi baat':'Seedhi baat'": "'seedhi baat':'The point'", "'chitra':'Dekho'": "'chitra':'Look'", "'khud chalao':'Khud chalao'": "'khud chalao':'Run it yourself'", "'andar jao':'Andar jao'": "'andar jao':'Go inside'",
        "'kadam':'Kadam dar kadam'": "'kadam':'Step by step'", "'tulna':'Aamne-saamne'": "'tulna':'Side by side'", "'samay patti':'Samay ke kram mein'": "'samay patti':'In order of time'", "'naksha':'Naqshe par'": "'naksha':'On the map'",
        "'doubt':'Ek sawaal'": "'doubt':'A question'", "'exam':'Exam mein'": "'exam':'In the exam'", "'Chala kar dekho'": "'Run it and see'", "'Kadam chala kar dekho'": "'Run the steps'", "'↻ Phir yahi kadam baar-baar.'": "'↻ The same steps, again and again.'",
        "'Khud jaancho'": "'Check yourself'", "'Aisa kyun lagta hai: '": "'Why it seems so: '", "'Asal mein'": "'In truth'", "'Agar yeh sach hota'": "'If this were true'", "'Wapas padhne par'": "'Back to reading'", "'Andar jao: '": "'Go inside: '",
        "'Yeh kahan hai?'": "'Where is this?'", "'Kiske baare mein?'": "'About what?'", "'Phir dekho'": "'See it again'", "'Band karo'": "'Close'", ">Chhuo aur poochho<": ">Touch and ask<", '"Pichhli baat"': '"Before"', '"Agli baat"': '"Next"'}
BAAR = re.compile(r"^(?:aur\s+)?(?:yeh|yahi)?\s*(?:sab\s+)?baar[- ]baar\.?$", re.I)                # the page says this in its own words
HAAL = re.compile(r'(<script type="application/json" id="data">)(.*?)(</script>)', re.S)


def jagahen(data: dict):
    """Every place of the page's data where a text is read: (the holder, its key)."""
    def har(x, *keys):
        for k in keys:
            if isinstance(x, dict) and isinstance(x.get(k), str) and x[k].strip():
                yield x, k
    p = data.get("panna") or {}
    yield from har(p, "heading")
    for r in p.get("rows") or []:
        yield from har(r, "q", "shart", "lagta", "kyun", *(() if BAAR.match(str(r.get("baad") or "").strip()) else ("baad",)))
        if r.get("kism") in ("shuru", "jaanch") or r.get("kism") == "card" and len(str(r.get("naam") or "")) > 14:      # a box's head is its kind; a question's is the question, and a card of the old notes has a title of its own
            yield from har(r, "naam")
        for q in [*(r.get("lines") or []), *(r.get("jawab") or [])]:
            yield from har(q, "text")
        yield from har(r.get("aur") or {}, "q")
        for q in (r.get("aur") or {}).get("lines") or []:
            yield from har(q, "text")
    g = data.get("ghatna") or {}
    pooch = g.get("pooch") or {}
    for q in pooch.get("sawaal") or []:
        yield from har(q, "q", "a")
    if isinstance(pooch.get("naam"), dict):
        yield from har(pooch["naam"], *list(pooch["naam"]))
    for x in pooch.get("duniyaen") or []:
        yield from har(x, "tag")
    told = [g, *(g.get("aur") or []), *(pooch.get("duniyaen") or []), *(pooch.get("aur") or []), *(y for x in (g.get("galat") or {}).values() if isinstance(x, dict) for y in x.values() if isinstance(y, dict))]
    yield from pb.jagahen({"shots": [{"ghatna": {"g": x.get("khel") or {}, "film": x.get("film") or {}}} for x in told if isinstance(x, dict)]})
    drawn = data.get("films") or []                                     # what code draws here as in the film: the words of its cards, as they stand and as they change
    yield from pb.jagahen({"shots": [{"vastu": things} for f in drawn for things in (f.get("duniya") or {}).values()] + [{"sentences": [{"badlo": x.get("badlo") or []} for f in drawn for x in f.get("lines") or []]}]})


def naam(data: dict) -> list:
    """The names that stand on the page's pictures: a sentence finds the part it lights by them, so they are kept, and another word is written in their place."""
    return list(dict.fromkeys(h["naam"] for d in (data.get("panna") or {}).get("drishya") or [] for h in d.get("hisse") or [] if h.get("naam")))


def dikhte(data: dict) -> list:
    """Of these names, those that a sentence of the page lights."""
    p = data.get("panna") or {}
    lit = {n for r in p.get("rows") or [] for q in [*(r.get("lines") or []), *((r.get("aur") or {}).get("lines") or [])] for n in q.get("hisse") or []}
    return [n for n in naam(data) if n in lit]


def texts(data: dict) -> list:
    """All that is read on the page and has words, each once, in the order it is read."""
    return list(dict.fromkeys(pb._saaf(t) for t in [*(x[k] for x, k in jagahen(data)), *dikhte(data)] if pb.padha(t)))


def lagao(data: dict, kosh: dict) -> dict:
    """The page's data in the screen's language, in place: {"badle", "bina"} (``parda_bhasha.lagao``)."""
    known = {pb._saaf(k): str(v) for k, v in (kosh or {}).items() if str(v).strip()}
    done, bina, naye = 0, [], {v.lower() for v in known.values()}

    def naya(text):
        nonlocal done
        mool = pb._saaf(text)
        if mool in known:
            done += known[mool] != mool
            return pb._nishaan(text, known[mool]) if pb.CHINH.search(text) else known[mool]
        if pb.padha(text) and mool.lower() not in naye and mool not in bina:
            bina.append(mool)
        return None
    for x, k in list(jagahen(data)):
        if (new := naya(str(x[k]))) is not None:
            x[k] = new
            if k == "naam" and isinstance(x, dict) and "naam_w" in x:      # its card measures the new word itself
                x["naam_w"] = 0
    p = data.get("panna") or {}
    for r in p.get("rows") or []:
        r["naam"] = SIR.get(r.get("naam"), r.get("naam"))
    p["parda"] = {n: new for n in dikhte(data) if (new := naya(n)) is not None and new != n}
    return {"badle": done, "bina": bina}


def padho(page: str) -> dict:
    """The data of a page."""
    at = HAAL.search(page)
    return json.loads(at.group(2)) if at else {}


def page_par(page: str, kosh: dict) -> tuple:
    """(the page in the screen's language, what ``lagao`` says of it). A page whose list is empty stays as it is, with its own words too."""
    at, data = HAAL.search(page), padho(page)
    if not data or not kosh:
        return page, {"badle": 0, "bina": texts(data) if data else []}
    said = lagao(data, kosh)
    head, tail = page[:at.start(2)], page[at.end(2):]
    for was, new in KHOL.items():
        tail, head = tail.replace(was, new), head.replace(was, new)
    title = str((data.get("panna") or {}).get("heading") or "")
    if title:
        head = re.sub(r"<title>.*?</title>", lambda _: "<title>" + title.replace("&", "&amp;").replace("<", "&lt;") + "</title>", head, count=1, flags=re.S)
    return head + json.dumps(data, ensure_ascii=False).replace("<", "\\u003c") + tail, said


POOCHHO = """You are BIE's writer. Below are the notes of {title}, as they stand on their page, in the order they are read: short heads, sentences, questions and their answers, and names on the pictures. They are in Hinglish; the page is to be in English, for a learner of
a Hindi-medium school: plain everyday English, short words, the book's own terms kept (guard cells, redox potential). Write each in English.

- One entry for each text, and nothing left out of it: what is said, on what condition, which way, how much. Nothing is added. Numbers, units, formulas and signs exactly as they stand.
- The pieces of one box stand here one after another and are read as one text: each piece stays a piece, and together they read well.
- Of a length with what stands here. A text that is a list or a table keeps every one of its marks ( | : ; → ) in their places.
- A question stays a question. "Jaal:" is "Trap:". A name on a picture stays short, and is the same wherever it comes.
- A text that is English already is given back as it is.

{texts}

Write {work}/parda.json: {{"<the text as it stands here>": "<its English>"}}, one entry for each. Open no other file. Then reply DONE."""
PHIR = pb.PHIR
NISHAAN = ("|", "→", ";")


def poochho(rows: list, title: str, work) -> str:
    return POOCHHO.format(title=title, work=work, texts="\n".join(f"- {x}" for x in rows))


def parkho(got, rows: list) -> tuple:
    """({text: its English}, [what is wrong]): forgotten, with other numbers or marks, a question that is none any more, or much longer than what stood there."""
    out, bad = {}, []
    got = {pb._saaf(k): " ".join(str(v).split()) for k, v in got.items()} if isinstance(got, dict) else {}
    for x in rows:
        new = got.get(x)
        if not new:
            bad.append(f"{x[:80]!r}: no English is given")
        elif sorted(pb.ANK.findall(x)) != sorted(pb.ANK.findall(new)):
            bad.append(f"{x[:80]!r}: {new[:80]!r} has other numbers")
        elif "|" in x and any(x.count(c) != new.count(c) for c in NISHAAN):
            bad.append(f"{x[:80]!r}: a table whose marks ( | → ; ) are not those that stood there")
        elif x.endswith("?") != new.endswith("?"):
            bad.append(f"{x[:80]!r}: " + ("it is a question" if x.endswith("?") else "it is no question"))
        elif len(new) > max(24, 1.9 * len(x)):
            bad.append(f"{x[:80]!r}: {new[:80]!r} is much longer")
        else:
            out[x] = new
    return out, bad
