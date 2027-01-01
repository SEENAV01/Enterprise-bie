"""The tutor's layer on a film: stop it, touch a thing, ask; be shown; and go on from where it stood (``bie.tutor/1``, 1 January 2027; NIYAM TG-224).

Navin wants the live tutor in the first book ("Pehli kitab se hi chahiye", 1 January 2027, 13:26). What is settled about it: the film itself never changes, the tutor is a layer of its own over it; what is right is for code to say, an AI only explains; and the order of building of 16 December: first what costs
nothing, by touch, from what BIE knows of the film already; then a register of doubts and the matching of a learner's own words; an AI last, and only when its money is agreed on.

This is that first part. Everything in it was made, and read by the second reader, for the notes: every KYUN with the layer under it, every wrong thought with what is so, each on the line of the film it belongs to. Here it is laid out by the things a learner can touch. What the film tells much later is not told
before; an answer can be seen in the film itself, on the line that showed it; and a thing of which BIE has no answer says so. No AI is asked, and no subject is known."""
from __future__ import annotations

import html as _html
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCHEMA = "bie.tutor/1"
JS = HERE / "tutor.js"
NISHAN = "<!--bie-tutor-->"
AAGE = 3                                   # a question whose line comes within so many lines may be asked already
KITNI = 7                                  # so many things stand on the panel, those of the line first


def _shabd(text) -> str:
    return " ".join(re.findall(r"[\w₀-₉⁺⁻]+", str(text or "").lower()))


def _bola(naam: str, text: str) -> bool:
    """Whether a text speaks of a thing by its name, in any of its forms: "guard cell ki deewar", "paudhe par", "pattiyon ka"."""
    n, t = _shabd(naam), f" {_shabd(text)} "
    forms = [n, n + "s", *([n[:-1]] if n.endswith("s") else []), *([n[:-1] + "e", n[:-1] + "on"] if n.endswith("a") else []), *([n + "yan", n + "yon", n + "yaan"] if n.endswith("i") else [])]
    return bool(n) and any(f" {f} " in t for f in forms)


def _chhua(names: list, lines: list, *texts) -> bool:
    return any(h in names for q in lines for h in q.get("hisse") or []) or any(_bola(n, t) for n in names for t in texts)


def _lines(row: dict) -> list:
    return [str(q["text"]).strip() for q in row.get("lines") or [] if str(q.get("text") or "").strip()]


def kis_line(said: str, texts: dict) -> int:
    """The line of a film that a question and its answer belong to, by the words they share; a word of few lines counts for more. 0 when none fits."""
    of = {n: set(_shabd(t).split()) for n, t in texts.items()}
    words = {w for w in _shabd(said).split() if len(w) > 2 or not w.isascii()}
    weigh = {w: 1 / k for w in words if 0 < (k := sum(w in ws for ws in of.values())) <= max(3, len(of) // 4)}
    score = {n: sum(v for w, v in weigh.items() if w in ws) for n, ws in of.items()}
    best = max(score, key=lambda n: (score[n], -n), default=0)
    return best if best and score[best] >= 0.5 else 0


def sawaal(rows: list, asli: list | None = None, texts: dict | None = None) -> list:
    """The questions of a page of notes: [{"id", "kism", "q", "a": [sentences], "n": its line, "aur"?: {"q", "a"}, "lagta"?}]; "n" is 0 when its line is not known. ``asli``: the same rows in the words of the form, by which a thing is found when the page is in another language."""
    out = []
    for i, r in enumerate(rows):
        bare = (asli or rows)[i]
        if r["kism"] == "kyun" and r.get("q") and _lines(r):
            one = {"kism": "kyun", "q": r["q"], "a": _lines(r)}
            aur = r.get("aur") or {}
            if aur.get("q") and _lines(aur):
                one["aur"] = {"q": aur["q"], "a": _lines(aur)}
            said = [bare.get("q"), *_lines(bare)]
        elif r["kism"] == "galat" and len(_lines(r)) > 1:
            one = {"kism": "galat", "q": _lines(r)[0], "a": _lines(r)[1:], **({"lagta": r["lagta"]} if r.get("lagta") else {})}
            said = _lines(bare)
        elif r["kism"] == "card" and len(_lines(r)) > 1 and len(_lines(bare)) > 1 and _lines(bare)[0].endswith("?"):      # a doubt of the notes: "Cyclic mein O₂ kyun nahi? ..."
            one, said = {"kism": "doubt", "q": _lines(r)[0], "a": _lines(r)[1:]}, _lines(bare)
        else:
            continue
        out.append({"id": f"s{len(out) + 1}", **one, "n": int(r.get("line") or 0) or kis_line(" ".join(said), texts or {}), "_said": said, "_lines": bare.get("lines") or []})
    return out


def banao(film: dict, maps: dict, where: dict, rows: list, *, asli: list | None = None, kosh: dict | None = None, shak: list = (), badlav: dict | None = None) -> dict:
    """What the layer knows of one film. ``shak``: the doubts that were written and read for it beforehand (``bie.shak/1``), each with its thing and its line. ``where``: {line: its world}; ``rows``: the rows of its notes, as they are read; ``asli``: the same as the form has them; ``kosh``: names in the screen's language."""
    kosh, texts = kosh or {}, {}
    n = 0
    for shot in film.get("shots") or []:
        for s in shot.get("sentences") or []:
            n += 1
            texts[n] = str(s.get("roman") or s.get("text") or "")
    asked = [q for q in sawaal(rows, asli, texts) if q["n"]]
    for m in shak:
        asked.append({"id": f"s{len(asked) + 1}", "kism": str(m.get("kism") or "kyun"), "q": m.get("q_en") or m["q"], "a": [m.get("a_en") or m["a"]], "n": int(m["n"]), "_said": [m["q"]], "_lines": [{"hisse": [m.get("cheez")]}]})
    things, kahan = [], {}
    placed = {v["naam"] for shot in film.get("shots", []) for v in shot.get("vastu") or [] if v.get("card")}
    mapped = {spot for m in (maps or {}).get("worlds", {}).values() for spot in m.get("at", {})}
    for key, c in (film.get("cheezein") or {}).items():
        names = [x for x in c.get("names") or [] if str(x).strip()]
        # A drawn thing with an identity and geometry is touchable even on a diagram.
        drawn = next((a for a in names if a in placed and a in mapped), None)
        # a box, a meter, a thought's cloud: nothing that a learner asks about by its name
        if not names or (key.startswith("abstract.") and not drawn):
            continue
        lines = sorted({int(x) for x in c.get("lines") or []} | {n for n, t in texts.items() if any(_bola(x, t) for x in names)})
        mine = [q["id"] for q in asked if _chhua(names, q["_lines"], *q["_said"])]
        if lines:
            things.append({"id": key, "naam": str(kosh.get(names[0]) or names[0]), "lines": lines, "sawaal": mine})
            if drawn:
                things[-1]["vastu"] = drawn
            for world, m in ((maps or {}).get("worlds") or {}).items():
                for spot, at in (m.get("at") or {}).items():
                    if at and any(_shabd(spot) == _shabd(a) for a in names):
                        box = ((m.get("areas") or {}).get(spot) or {}).get("box")
                        many = at if isinstance(at[0], (list, tuple)) else [at]                    # two pores on one leaf: each can be touched
                        boxes = [[round(float(v), 1) for v in ((box if box and len(many) == 1 else None) or (x - 5, y - 7, x + 5, y + 7))] for x, y in many]
                        kahan.setdefault(world, {})[key] = boxes[0] if len(boxes) == 1 else boxes
    of = {i: [c["id"] for c in things if i in c["sawaal"]] for i in (q["id"] for q in asked)}
    names = {key: " ".join([*(c.get("names") or []), *(str(kosh.get(x) or "") for x in c.get("names") or [])]) for key, c in (film.get("cheezein") or {}).items()}
    for q in asked:
        said = str((q.pop("_said") or [""])[0] or "")
        q["milan"] = _shabd(" ".join([q["q"], said if said != q["q"] else "", *(names[c] for c in of[q["id"]][:3])]))      # by these words a question typed by a learner finds it, in the voice's language and the screen's
        q.pop("_lines")
    if badlav:
        for x in badlav["things"]:
            thing = next((c for c in things if c["id"] == x["id"]), None)
            if thing is None:
                thing = {"id": x["id"], "lines": x["lines"], "sawaal": []}
                things.append(thing)
            thing["naam"] = x["label"]
    return {**({"badlav": badlav} if badlav else {}), "schema": SCHEMA, "cheez": things, "sawaal": asked, "kahan": kahan, "duniya": {str(k): v for k, v in sorted(where.items())}, "kitni": KITNI, "aage": AAGE}


def page_par(page: str, data: dict) -> str:
    """A film's page with the layer laid over it; the film under it stays as it was, letter for letter. A page that has the layer gets the new one."""
    if NISHAN in page:
        a = page.index(NISHAN)
        page = page[:a] + page[page.index(NISHAN, a + 1) + len(NISHAN):]
    at = page.rindex("</body>") if "</body>" in page else len(page)
    js = JS.read_text(encoding="utf-8")
    if data.get("badlav"):
        js = "\n".join((HERE / f).read_text(encoding="utf-8") for f in ("tutor_samajh.js", "tutor_badlav.js")) + "\n" + js
    layer = f'{NISHAN}<script type="application/json" id="bie-tutor">{json.dumps(data, ensure_ascii=False).replace("<", chr(92) + "u003c")}</script><script>{js}</script>{NISHAN}'
    return page[:at] + layer + page[at:]


def bina(page: str) -> str:
    """The page without the layer."""
    if NISHAN not in page:
        return page
    a = page.index(NISHAN)
    return page[:a] + page[page.index(NISHAN, a + 1) + len(NISHAN):]


def kitna(data: dict) -> dict:
    """What a run's summary says: how many things can be touched, how many have a question, how many questions there are, and the lines on which a learner who stops finds nothing but "once more"."""
    lines = len(data["duniya"])
    with_q = {n for n in range(1, lines + 1) for c in data["cheez"] if n in c["lines"] and any(q["id"] in c["sawaal"] and q["n"] <= n + AAGE for q in data["sawaal"])}
    return {"cheez": len(data["cheez"]), "poochhe": sum(1 for c in data["cheez"] if c["sawaal"]), "sawaal": len(data["sawaal"]), "lines": lines, "khaali_lines": [n for n in range(1, lines + 1) if n not in with_q]}


def padho(page: str) -> dict:
    """The layer's data of a page; {} when it has none."""
    m = re.search(r'<script type="application/json" id="bie-tutor">(.*?)</script>', page, re.S)
    return json.loads(_html.unescape(m.group(1)) if "&quot;" in m.group(1)[:40] else m.group(1)) if m else {}


def main(argv=None) -> int:
    import sys
    page, data, out = (argv if argv is not None else sys.argv[1:])[:3]
    Path(out).write_text(page_par(Path(page).read_text(encoding="utf-8"), json.loads(Path(data).read_text(encoding="utf-8"))), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
