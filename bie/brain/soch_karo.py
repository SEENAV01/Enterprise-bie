"""A film's measuring lines written in the fixed form (``bie.karo/1``) by code, from the soch: no AI is asked for them
(step 3 of the order Navin locked on 27 December 2026: the film form is written by code; promised on 4 December).

64 % of 2.2's 269 lines stand in worlds that only measure (a graph, a number line, a table, a board, an arrow), and until now
an AI typed each of them in the film form. The soch already says what happens on which word. What it lacked is small and is
now asked once per world: ``saamaan``, the things that stand there, each with BIE's card and how it stands at the start:

    "saamaan": {"Position-time graph": [
      {"naam": "Graph ke axes", "card": "naap.graph", "maan": {"x_se": 2, "x_tak": 6, "y_se": 0, "y_tak": 20, ...}},
      {"naam": "Curve", "card": "naap.vakra", "par": "Graph ke axes"},
      {"naam": "Chord P₁P₂", "card": "naap.jeeva", "par": "Graph ke axes", "maan": {"beech": 4, "gap": 2}},
      {"naam": "P₁", "card": "naap.bindu", "par": "Graph ke axes", "saath": "Chord P₁P₂", "kahan": "pehla"}]}

Whose motion it is comes from ``kiska`` (NIYAM TG-13). From there code reads the form's own words: "3.5 s se 4.5 s" is a
middle and a gap, "Chord Q₁Q₂" is that chord's, "100 guna zoom" a nearer window, "bade shabd CHORD" a big word, "✕" a cross
(``hilao``, ``bolta``); ``soch_film`` ties the numbers and ``naap_aankh`` reads the result back from its marks.

A line is done by code only when every moment of it became something on the screen and the eye has nothing to say. Every
other line is handed on by its number with the reason (``baaki``): a maker is asked for those lines and no more."""
from __future__ import annotations

import math
import re

from . import aatma, bal_film, ek_pal, kahe, kata_hissa, kiski, lewis_film, maang, naap_aankh, saamaan, sawaal, seedhi, shaakha, soch, soch_badal, soch_film, vastu, zameen

SCHEMA = "bie.karo/1"
RUKA = "code stopped on this world"      # code's own fault, not the form's: its lines go to a maker, and the writer is not asked about it
APNE = {"bal": bal_film, "lewis": lewis_film}      # what a world may hold in place of a list of things: a run of forces, a molecule's electrons. Each gives the world, its lines and what it could not read
CHORDS, FOLLOW = ("naap.jeeva",), ("naap.patti", "naap.tikona", "naap.bindu")
VALUE = {"naap.bindu": "maan", "naap.khadi": "maan", "naap.gaadi": "maan", "naap.nishan": "maan", "naap.meter": "maan", "naap.teer": "maan",
         "naap.leti": "maan", "naap.patti": "lambai", "naap.ghadi": "pal", "naap.ank": "maan"}
KHINCHE = {"naap.vakra": "se", "naap.tukde": "x1", "naap.kshetra": "se", "naap.raasta": "se"}      # what is drawn up to a moment ("tak"), and where it begins
SE_TAK = re.compile(r"(?<![\d.])([+−-]?\s?\d+(?:\.\d+)?)\s*(\D{0,9}?)\s+se\s+([+−-]?\s?\d+(?:\.\d+)?)\s*([^\d,;:]*)")      # "+3 se 0 m s⁻¹", "2 s se 3 s"
TUKDE = re.compile(r"(?i)(\d+)\s*(?:[a-z]+\s+)?(?:tukd|patti|strip|rectangle|hiss)")
BIG = re.compile(r"(?i)\bbade\s+shabd\s*:?\s+(?:mein\s*:?\s+)?([^,;.]{2,80})")
BADA = 24                          # the longest big word the film form takes
LABEL = re.compile(r"(?i)\b(?:label|likha)\s*:?\s*(?!\s*(?:aaye|hai|ho\b|jaaye|jaata|jaati|rahe))['‘“\"]?([^,;'’”\"]{1,40})")
PAAS_LIKHA = re.compile(r"(?i)\b(?:paas|par|upar|neeche|saath)\s+([^,;]*?)\s+likh(?:a|i|e|en)\b")
CARD = re.compile(r"(?i)\bcard(?:\s+(?:par|mein))?\s*:?\s+(?!ke\b|ka\b|ki\b)([^;]{2,60})")
QUOTED = re.compile(r"[‘'“\"]([^’'”\"]{1,40})[’'”\"]")
ZOOM = re.compile(r"(?i)(\d+(?:\.\d+)?)\s*guna\b")
BOTH = re.compile(r"(?i)\bdono\s+taraf\b")
DONO_SIRE = re.compile(r"(?i)\bdono\s+(?:sire|point|bindu|dot)\b")
WIDE = re.compile(r"(?i)(?:Δt|gap|interval)\s*=\s*(\d+(?:\.\d+)?)|(\d+(?:\.\d+)?)\s*[a-zA-Z]+\s+(?:wal[aei]|chaud[aei]|ka\s+interval|ki\s+(?:chhoti\s+)?patti)")
PAL = re.compile(r"(?i)\bt\s*=\s*(\d+(?:\.\d+)?)(?:\s*s)?\s+(?:par|wal)|(?<![\d.])(\d+(?:\.\d+)?)\s*s\s+(?:par\b|wal)")
NAAM = re.compile(r"(?<![A-Za-z])(?:[A-Za-z][₀-₉]+)|(?<=[₀-₉])[A-Z][₀-₉]+")      # a point's own name: P₁, T₂, the two of Q₁Q₂
RANG = {"narangi": "#ff9d3b", "orange": "#ff9d3b", "baingani": "purple", "purple": "purple", "hara": "green", "hari": "green", "hare": "green", "laal": "red",
        "neela": "cyan", "neeli": "cyan", "neele": "cyan", "peela": "gold", "peeli": "gold", "peele": "gold", "sunehri": "gold", "sunehra": "gold", "safed": "white"}
APNA = ("purple", "#ff9d3b", "green", "gold", "red", "white")      # for a line nobody gave a colour, when another on its graph has the same
SAID_RATIO = re.compile(r"(?<![\w/])(?:Δ[a-z]|d[a-z])/(?:Δ[a-z]|d[a-z])(?![\w/])")      # "Δx/Δt", "dx/dt"
SAID_OF = re.compile(r"(?<!\w)([a-zA-Z]\([^()]{1,6}\))\s*=")                               # "x(4.0) ="
SEEN = 0.02                        # of its scale: a bar or a gap thinner than this is not seen, so the scale comes nearer


def _palon(text) -> list:
    """The moments a phrase puts a thing at: "t = 0 par gola", "2.0 s wali aur 4.0 s wali jagah"."""
    return [a or b for a, b in PAL.findall(str(text or ""))]


def _refs(world: dict, naam: str) -> str:
    """The chord a thing goes with, or the thing itself when it is one."""
    if world[naam]["card"]["id"] in CHORDS:
        return naam
    return next((r[0] for x in world[naam]["jod"].values() for r in x["refs"] if world[r[0]]["card"]["id"] in CHORDS), "") or \
        str(world[naam].get("saath") or "")


def rango(films: list) -> dict:
    """The colour the form itself gives each thing ("baingani tangent", "narangi chord P₁P₂ chamke"): the one it says first. The
    whole heading's films are read together, so a tangent has one colour in all of them."""
    out: dict = {}
    for film in films:
        for row in film.get("lines") or []:
            for p in row.get("pal") or []:
                words = re.findall(r"[a-z]+", str(p.get("dikhe") or "").lower())
                found = [RANG[w] for w in words[:4] if w in RANG]
                if found and p.get("cheez") not in out and p.get("kriya") not in ("mitna",):
                    out[p["cheez"]] = found[0]
    return out


def _rangna(things: list, said: dict) -> list:
    """The lines on a graph in the form's own colours, and no two of them alike: a tangent of the curve's colour cannot be told
    from the curve it touches (2.2d line 13, 28 December 2026)."""
    out, used = [], {}
    for x in sorted(things, key=lambda x: ("naap.vakra", "naap.jeeva").index(x["card"]) if x.get("card") in ("naap.vakra", "naap.jeeva") else 9):
        if x.get("card") in ("naap.vakra", "naap.jeeva"):
            maan, there = dict(x.get("maan") or {}), used.setdefault(x.get("par"), set())
            c = said.get(x["naam"]) or maan.get("rang") or ("cyan" if x["card"] == "naap.vakra" else "gold")
            c = c if c not in there else next((k for k in APNA if k not in there), c)
            there.add(c)
            x = dict(x, maan=dict(maan, rang=c))
        out.append(x)
    return sorted(out, key=lambda x: [y["naam"] for y in things].index(x["naam"]))


def _kiska(world: dict, naam: str) -> str:
    """The line a triangle or an end stands on: its chord, or the straight line it is tied to."""
    return _refs(world, naam) or next((q[0] for x in world[naam]["jod"].values() for q in x["refs"]), "") or str(world[naam].get("kiska") or "")


def _named(world: dict, text: str, but: str = "") -> str:
    """The thing of this world that a piece of the form names ("Chord Q₁Q₂", "limit ka nishaan"), its longest name first."""
    plain = f" {sawaal._plain(text)} "
    for naam in sorted(world, key=len, reverse=True):
        if naam != but and f" {sawaal._plain(naam)} " in plain:
            return naam
    return ""


def _paimana(world: dict, naam: str) -> str:
    """What the scale a thing goes along measures: "x", "v" or "a" of a number line, "t" along a graph; "" for a ratio or an average
    (no moment of the motion stands there). A mark on a velocity's scale was put at a place in metres (2.3f line 10, 28 December 2026)."""
    par = world.get((world.get(naam) or {}).get("par") or "")
    if not par:
        return "x"
    if par["card"]["id"] == "naap.graph":
        return "t"
    name = str(par["maan"].get("naam") or "")
    return "" if re.search(r"(?i)[Δā]|average|ausat|dx/dt", name) else soch_film.kya_hai(name)


def _asked(text: str, model: dict | None, whose: str, kya: str = "x"):
    """What a phrase of the form asks of the motion: "t = 4 s wali jagah" is where it is then (on a velocity's scale, its velocity
    then: ``kya``), "3 s se 5 s wala average" the average between. None when it asks nothing."""
    from .saancha import gati
    if not model or whose not in (model.get("gati") or {}):
        return None
    times = [v for v, u in soch.numbers(text + " ") if u in ("s", "second", "seconds")]
    top = re.search(r"(?i)\bsabse\s+(oo?nch\w*|unch\w*|upar\w*|neech\w*|door)|\bucchtam\b|\bturning\s+point\b", text)
    try:
        if not times and kya == "x" and re.search(r"(?i)\bchhod\w*\s+ki\s+jagah|\bshuru\s+(?:ki|wali)\s+jagah|\bjahan\s+se\s+(?:chal|gir|phenk)", text):
            return soch_film.shuru_ki(model, whose)
        if top and not times and kya == "x":             # "sabse oonchi jagah": the farthest its motion takes it
            low = str(top.group(1) or "").lower().startswith("neech")
            ends = [float(sum(float(c) * t ** k for k, c in enumerate(poly))) for a, b, poly in soch_film.motions(model, whose) for t in
                    [float(a), float(b)] + ([-float(poly[1]) / (2 * float(poly[2]))] if len(poly) == 3 and float(poly[2]) and float(a) < -float(poly[1]) / (2 * float(poly[2])) < float(b) else [])]
            return min(ends) if low else max(ends)
        if len(times) == 1 and re.search(r"(?i)\bwali\s+jagah\b", text):
            return None if not kya else float(times[0]) if kya == "t" else float({"x": gati.x, "v": gati.v, "a": gati.a}[kya](model, whose, times[0]))
        if len(times) == 2 and re.search(r"(?i)\baverage\b", text):
            return float(gati.nikalo(model, {"ausat_a" if re.search(r"(?i)\bacceleration\b", text) else "ausat_v": whose, "t": times}))
        if len(times) == 1 and re.search(r"(?i)\b(?:velocity|speed)\b", text):
            return float(gati.v(model, whose, times[0]))
    except (KeyError, ValueError, ZeroDivisionError):
        return None
    return None


def _pehla(world: dict, naam: str) -> bool:
    """Whether an end of a chord is its first one: its place is the middle less half the gap."""
    return bool(re.search(r"-\s*r\d", world[naam]["jod"]["maan"]["e"]))


def kitna(one: dict):
    """A moment's ``tak``, said as a width when both ends of a chord are what moves: "dono sire P se chipke", 0.1 s."""
    tak = one.get("tak")
    whole = isinstance(tak, str) and DONO_SIRE.search(str(one.get("dikhe") or "")) and not WIDE.search(tak) and not BOTH.search(tak) and len(soch.numbers(tak + " ")) == 1
    return f"{tak} ka interval" if whole else tak


def sira(world: dict, naam: str, chord: str, text: str, qs: list, other: str) -> dict | None:
    """One end of a chord goes ("Q 3 s par") and the other stays where it is: the chord is as wide as they are apart then. Until 28
    December 2026 "4 second, phir 3, phir 2.5" was read as three widths, and both ends moved (2.3d line 18)."""
    maan = world[chord]["maan"]
    mid, half, first = float(maan["beech"]), float(maan["gap"]) / 2, _pehla(world, naam)
    fixed = mid + half if first else mid - half
    other = other or next((k for k, x in world.items() if k != naam and x["card"]["id"] == "naap.bindu" and _end(world, k) and _refs(world, k) == chord and
                           re.search(rf"(?<![\w₀-₉]){re.escape(str(x['maan'].get('naam') or '~').split(' ')[0])}(?![\w₀-₉])", text)), "")      # "P ke bahut paas" of the point named P
    if other and _refs(world, other) == chord and world[other]["card"]["id"] == "naap.bindu":      # to the other end itself, or near it
        if not re.search(r"(?i)\b(?:paas|kareeb|nazdeek)\b", text):
            return {"gap": 0, "beech": fixed}
        on = world[world[chord]["par"]]["maan"]
        near = min(half * 2, 0.04 * (float(on["x_tak"]) - float(on["x_se"])))
        return {"gap": round(near, 10), "beech": round(fixed - near / 2 if first else fixed + near / 2, 10)}
    if len(qs) != 1 or WIDE.search(text) or BOTH.search(text) or "Δ" in text:
        return None
    v = float(qs[0][0])
    gap = fixed - v if first else v - fixed
    return {"gap": round(gap, 10), "beech": round((v + fixed) / 2, 10)} if gap >= 0 else None


BATA = re.compile(r"([−-]?\d+(?:\.\d+)?)\s*([^\d÷=]*?)\s*(?:÷|\bbata\b|\s/\s)\s*([−-]?\d+(?:\.\d+)?)")


def bhaag_ke(text: str) -> dict:
    """The two numbers of a fraction a moment shows: "bhaag: 1 m s⁻¹ ÷ 1.5 m" is 1 over 1.5; {} when it shows none."""
    m = BATA.search(str(text or ""))
    up, down = (float(m.group(i).replace("−", "-")) for i in (1, 3)) if m else (0.0, 0.0)
    return {"upar": up, "neeche": down} if m and down else {}


MATRA = ((r"aadh[aei]\s+se\s+(?:upar|zyada|adhik)", 0.65), (r"aadh[aei]\s+se\s+(?:neeche|kam)", 0.35), (r"aadh[aei]|beech", 0.5), (r"bharpoor|poor[aei]|sabse\s+(?:zyada|tez|oonch\w*|upar)|max\w*|full", 0.95),
         (r"(?:bahut|aur)\s+(?:zyada|tez)", 0.9), (r"bahut\s+(?:kam|thod\w*|dheem\w*)|sabse\s+(?:kam|neeche)", 0.08), (r"khaali|zero|shunya|kuch\s+nahi", 0.0), (r"zyada|tez|adhik|oonch\w*", 0.8), (r"kam|thod\w*|halk\w*|dheem\w*|neech\w*", 0.22))


def matra(world: dict, naam: str, text: str) -> dict | None:
    """An amount said in words: "bharpoor", "aadhe se upar" on a meter that writes no number; "shuru" and "aakhir" of a graph's level axis. None
    when it is not one."""
    x, said = world[naam], str(text or "").lower()
    if x["card"]["id"] == "naap.meter" and not float(x["maan"].get("ank", 1)):
        lo, hi = float(x["maan"]["se"]), float(x["maan"]["tak"])
        how = next((v for rx, v in MATRA if re.search(rf"\b(?:{rx})\b", said)), None)
        return None if how is None else {"maan": round(lo + how * (hi - lo), 6)}
    on = world.get(x["par"]) or {}
    if x["card"]["id"] in ("naap.bindu", "naap.khadi") and on and on["card"]["id"] == "naap.graph":
        end = "x_se" if re.fullmatch(r"\s*(?:bilkul\s+)?shuru(?:aat)?(?:\s+(?:se|mein|par))?\s*", said) else "x_tak" if re.fullmatch(r"\s*(?:bilkul\s+)?(?:aakhir|ant)(?:\s+(?:tak|mein|par))?\s*", said) else ""
        return {"maan": float(on["maan"][end])} if end else None
    return None


def hilao(world: dict, naam: str, text: str, model: dict | None = None, whose: str = "", dikhe: str = "") -> dict | None:
    """What a moment's ``tak`` changes, in the card's own words: {"gap": 1, "beech": 4}, {"zoom": 100}, {"maan": 5}, or
    {"ban": "Tangent"} when the thing becomes another one. None when code cannot read it."""
    text = str(text or "").strip()
    if not text:
        return {}
    card, chord = world[naam]["card"]["id"], _refs(world, naam)
    if card == "naap.rekha" and re.search(r"(?i)\bnumber\s+line\b", text) and not soch.numbers(text + " "):      # "ramp ki number line": it is that
        return {}
    if card == seedhi.QAD:                               # "2 µm", "0.3 nm se 7 µm tak": a size is said in its unit and kept in metres
        size = seedhi.metre(text)
        return {"maan": size[-1]} if size and abs(size[-1] / max(float(world[naam]["maan"]["maan"]), 1e-13) - 1) > 0.02 else {}
    qs = soch.numbers(text + " ")
    if not qs and matra(world, naam, text) is not None:
        return matra(world, naam, text)
    if ZOOM.search(text) and card not in ("naap.patti",):
        near = [k for k, x in world.items() if x["par"] == (world[naam]["par"] or naam) and k != naam]
        stands = lambda k: bool(world[k]["maan"].get("dikhe"))
        at = _named(world, ZOOM.sub(" ", text), but=naam) or next((k for k in near if stands(k) and world[k]["card"]["id"] == "naap.bindu" and not _end(world, k)), "") or \
            next((k for show in (True, False) for k in near if "beech" in world[k]["maan"] and stands(k) == show), "")      # to the point that stands there, before any chord
        return dict({"zoom": float(ZOOM.search(text).group(1))}, **({"par": at} if at else {}))
    other = _named(world, text, but=naam)
    if not other and card in CHORDS and _named(world, text) == naam:       # "Tangent" up to "Tangent": another chord turns into it
        return {"aaya": naam}
    if card == "naap.bhaag" and bhaag_ke(text) and not world[naam]["jod"]:
        return bhaag_ke(text)
    if card == "naap.khambe" and len(qs) == 1:           # "teeno khambe ek saath 40 m tak": every one that has a name
        its = [c for i, c in enumerate("abcd", 1) if str(world[naam]["maan"].get(f"naam{i}") or "")]
        one_ = _kaunsa(str(dikhe or ""), "khamb", len(its))
        its = [its[one_ - 1]] if 0 < one_ <= len(its) else its
        return {c: float(qs[0][0]) for c in its} if its else None
    said = re.fullmatch(r"(?i)label\s*:\s*(\S.{0,22})", text)
    if said and "naam" in world[naam]["maan"]:           # "tak label: at": its name turns into that
        return {"naam": said.group(1).strip(" '’‘")}
    if card in (*KHINCHE, "naap.tikona", "naap.khadi", "naap.leti") and (re.search(r"(?i)\bpoor[aei]\b", text) and not chord and not (card == "naap.kshetra" and len(qs) > 1) or card in ("naap.khadi", "naap.leti") and re.search(r"(?i)\baxis\b", text)):      # "line ke neeche poora", "time axis": all of it
        return {}
    if card == "naap.tikona" and not chord and qs:       # "0 s se 2 s": as wide as it stands, or up to there
        wide = {round(float(world[naam]["maan"][k]), 6) for k in ("x1", "x2")}
        return {} if {round(float(v), 6) for v, _ in qs} <= wide else None
    if card == "naap.kshetra" and len(qs) > 1:           # "0 s se 4 s, 20 m/s tak": the moments are how far it goes, its height is its own line's
        axis = (re.findall(r"\(([^)]*)\)", str((world.get(world[naam]["par"]) or {"maan": {}})["maan"].get("x_naam") or "")) or [""])[-1]
        times = [float(v) for v, u in qs if u == axis]
        if len(times) == 2:
            return {k: v for k, v in zip(("se", "tak"), sorted(times)) if abs(v - float(world[naam]["maan"][k])) > 1e-9}
    if not other and card in ("naap.bindu", "naap.gaadi", "naap.nishan", "naap.teer", "naap.patti") and not qs:      # "A ki oonchai", "B tak": a mark by the letter that stands at it
        letter = re.match(r"([A-Z][₀-₉]?|[a-z][₀-₉])(?![\w₀-₉])", text)
        same = [k for k, x in world.items() if letter and k != naam and x["par"] == world[naam]["par"] and x["card"]["id"] in ("naap.nishan", "naap.bindu") and re.match(rf"{re.escape(letter.group(1))}(?![\w₀-₉])", str(x["maan"].get("naam") or ""))]
        other = same[0] if len(same) == 1 else ""
    if chord and card == "naap.bindu" and _end(world, naam):
        moved = sira(world, naam, chord, text, qs, other)
        if moved is not None:
            return moved
    if chord:
        if card in CHORDS and not float(world[naam]["maan"]["gap"]) and qs and not WIDE.search(text):      # a tangent touches at one moment: "t = 3 s se 4 s" is where it goes, never how wide it is (2.2f line 27)
            return {"beech": float(qs[0][0])} if len(qs) == 1 else None
        if card in CHORDS and len(qs) == 1 and re.search(r"(?i)^\s*t\s*=|\bwali\s+jagah\b", text):      # a moment is where it goes, never how wide it is
            return {"beech": float(qs[0][0])}
        if len(qs) == 2 and qs[0][1] == qs[1][1]:
            a, b = sorted(float(v) for v, _ in qs)
            return {"gap": round(b - a, 10), "beech": round((a + b) / 2, 10)}
        if len(qs) == 1:
            gap, kept = round(float(qs[0][0]) * (2 if BOTH.search(text) else 1), 10), world[chord].get("tika")
            return dict({"gap": gap}, **({"beech": round(kept[1] + (gap if kept[0] else -gap) / 2, 10)} if kept and not BOTH.search(text) else {}))      # one end was held while the other came: it is held still
        to = other and _refs(world, other)
        if to and to != chord:
            return {"ban": to} if card in CHORDS else {k: world[to]["maan"][k] for k in ("gap", "beech")}
        return {} if to == chord else None
    if card == "naap.kshetra" and len(qs) == 1 and str(world[naam]["maan"].get("ikai") or "~") == qs[0][1] and not chord:      # "triangle bhare, tak 40 m": all of it, when that is how much it is (2.4 l line 37)
        kul = vastu.env_of(world[naam]["card"], world[naam]["maan"], vastu._chain(world, world[naam])[3])["kul"]
        return {} if abs(abs(kul) - abs(float(qs[0][0]))) <= 0.005 * abs(kul) + 1e-9 else None
    if card == "naap.patti" and TUKDE.search(text):     # "3 tukde": cut in so many
        return {"tukde": min(20, int(TUKDE.search(text).group(1)))}
    span = SE_TAK.search(text) if card == "naap.patti" else None
    if span and (world.get(world[naam]["par"]) or {"card": {}})["card"].get("id") == "naap.rekha":      # a change on a scale: from one value to the other, whichever way
        a, b = (float(span.group(i).replace("−", "-").replace(" ", "")) for i in (1, 3))
        return {"shuru": a, "lambai": round(b - a, 10), **({"tukde": 1} if int(float(world[naam]["maan"].get("tukde") or 1)) > 1 and "tukd" not in f"{text} {dikhe}".lower() else {})} if a != b else None      # another stretch is whole again: "0.2 se 0.3 s" was read "5 × 0.02 s" (2.4 l line 29)
    if card == "naap.patti" and len(qs) == 2 and qs[0][1] == qs[1][1]:      # "3.5 s aur 4.5 s": from one to the other
        a, b = sorted(float(v) for v, _ in qs)
        return {"shuru": a, "lambai": round(b - a, 10)}
    if card in VALUE:
        prop = VALUE[card]
        scale = world.get(world[naam]["par"] or "", {}).get("maan") or {}
        side = HISSA.search(text)
        low = re.search(r"(?i)\b(nichl\w+|upri|uparwal\w+)\s+(?:sir|hiss)\w*", text)
        if low and not qs and "se" in scale and "tak" in scale:      # "ramp ka nichla sira": its lower end, on a line that counts upward
            lo, hi = float(scale["se"]), float(scale["tak"])
            up_ = not re.search(r"(?i)neeche\s*(?:\+|plus)", str(scale.get("naam") or ""))
            at = lo if (low.group(1).lower().startswith("nich")) == up_ else hi
            return {prop: round(at + (0.1 * (hi - lo) * (1 if at == lo else -1) if re.search(r"(?i)\bthoda\b", text) else 0), 10)}
        if side and not qs and "se" in scale and "tak" in scale:      # "sadak ka baayan hissa": a tenth of the way in from that end
            lo, hi = float(scale["se"]), float(scale["tak"])
            return {prop: round({"b": lo + 0.1 * (hi - lo), "d": hi - 0.1 * (hi - lo), "m": (lo + hi) / 2}[{"baa": "b", "daa": "d"}.get((side.group(1) or "beech").lower()[:3], "m")], 10)}
        own_kya = {"naap.ghadi": "t"}.get(card) or (soch_film.kya_hai(f"q ({world[naam]['maan'].get('ikai')})") if card in ("naap.teer", "naap.meter") and world[naam]["maan"].get("ikai") else "") or "x"      # "t = 2 s wali jagah" of a velocity's arrow: how long it is then, not where the car is (2.4k line 7)
        asked = _asked(text, model, whose, _paimana(world, naam) if card in ("naap.bindu", "naap.gaadi", "naap.nishan") else own_kya)
        if asked is not None:
            return {prop: asked}
        bare = soch.ank(text + " ") or ([(0, "")] if re.search(r"(?<!\d)0(?![\d.])", text) else [])
        own = (re.findall(r"\(([^)]*)\)", str(scale.get("x_naam") or scale.get("naam") or "")) or [world[naam]["maan"].get("ikai") or ""])[-1]
        if len(bare) > 1 and own:                       # "+3 m s⁻¹, t = 3 s": the one in the unit of the scale it goes along
            mine = [q for q in qs if q[1] == own]
            bare = mine if len(mine) == 1 else bare
        if card == "naap.leti" and other and world[other]["card"]["id"] == "naap.bindu" and world[other]["par"] == world[naam]["par"]:
            return {"tak": float(world[other]["maan"]["maan"])}      # "A se, daayein badhe": from under A, not down to 0 (2.4b line 16)
        if card == "naap.leti":                         # it stands at a height; "4 s tak", "T" is how far along it is drawn
            up = (re.findall(r"\(([^)]*)\)", str(scale.get("y_naam") or "")) or [""])[-1]
            along = (re.findall(r"\(([^)]*)\)", str(scale.get("x_naam") or "")) or [""])[-1]
            if len(qs) == 1 and qs[0][1] and qs[0][1] == along and along != up:
                return {"tak": float(qs[0][0])}
            if other and world[other]["card"]["id"] == "naap.khadi":
                return {"tak": float(world[other]["maan"]["maan"])}
        if len(bare) == 1:
            return {prop: float(bare[0][0])}
        if other and VALUE.get(world[other]["card"]["id"]):
            return {prop: world[other]["maan"][VALUE[world[other]["card"]["id"]]]}
    if card == "naap.kshetra" and TUKDE.search(text):   # "20 pattiyan": in so many strips
        return {"tukde": min(60, int(TUKDE.search(text).group(1)))}
    if card in KHINCHE:
        axis = (re.findall(r"\(([^)]*)\)", str((world.get(world[naam]["par"]) or {"maan": {}})["maan"].get("x_naam") or "")) or [""])[-1]
        times = [float(v) for v, u in qs if not axis or u == axis]
        lone = AKELA_ANK.fullmatch(text)
        if card != "naap.kshetra" and lone and not times and (not lone.group(2) or _wahi_ikai(lone.group(2), axis)):      # "7 hafte" on "samay (hafte)", "40 rupaye" on "daam (₹)", "12" on an axis with no unit: in the axis's own words
            return {"tak": float(lone.group(1).replace("−", "-"))}
        if other and world[other]["card"]["id"] in ("naap.khadi", "naap.bindu") and world[other]["par"] == world[naam]["par"]:      # "T": as far as the upright line of that name, or as the point ("Point B")
            return {"tak": float(world[other]["maan"]["maan"])}
        if len(times) == 1 and (len(qs) == 1 or axis):  # "v–t line, 5 s tak", "t = 1 s, speed 1 m s⁻¹": it is drawn up to there
            return {"tak": times[0]}
        if not qs and card == "naap.vakra" or len(qs) == 2 or re.fullmatch(r"[A-Za-z][₀-₉]?|aakhir|ant|sira", text):      # "curve, 2 s se 6 s", "T": it is drawn, whole
            return {}
    return None


AKELA_ANK = re.compile(r"\s*([-−]?\d+(?:\.\d+)?)\s*([^\d\s,;]*?)(?:\s+tak)?\s*")
RUPAYA = re.compile(r"(?i)₹|rs\.?|rupa\w*|rupee\w*")


def _wahi_ikai(said: str, axis: str) -> bool:
    """Whether a word after a number is its axis's unit, in whatever number or language it stands ("hafta" on "hafte", "rupaye" on "₹")."""
    a, b = said.strip().lower().rstrip("."), axis.strip().lower().rstrip(".")
    return bool(a and b) and (a == b or bool(RUPAYA.fullmatch(a) and RUPAYA.fullmatch(b)) or len(min(a, b, key=len)) >= 3 and a[:max(3, min(len(a), len(b)) - 1)] == b[:max(3, min(len(a), len(b)) - 1)])


def faasla(world: dict, naam: str, one: dict, model: dict | None, whose: str) -> dict | None:
    """An arrow in its own scale's unit is a change of place: from where it is said to begin to where it ends ("A se B", "100 m se 120
    m tak"). {"maan", and where its tail stands}; None when the moment does not say both ends."""
    thing = world[naam]
    par = world.get(thing["par"] or "") or {"card": {}, "maan": {}}
    if thing["card"]["id"] != "naap.teer" or par["card"].get("id") != "naap.rekha" or _dhuri_ikai(par["maan"].get("naam")) != str(thing["maan"].get("ikai") or "~"):
        return None
    if soch_film.wahi_naap(par["maan"].get("naam"), thing["maan"].get("naam")):      # the scale's own quantity: "se +3, tak +5" is what it becomes, not where it lies
        return None
    def jagah(text):
        got = hilao(dict(world, _={"card": {"id": "naap.nishan"}, "par": thing["par"], "jod": {}, "maan": {"maan": 0.0}}), "_", text, model, whose) if str(text or "").strip() else None
        return (got or {}).get("maan")
    a, b = jagah(one.get("se")), jagah(one.get("tak")) if not isinstance(one.get("tak"), dict) else None
    if a is None or b is None:
        span = SE_TAK.search(str(one.get("dikhe") or "")) if not one.get("tak") else None
        ends = re.search(r"(?<!\w)([A-Z][₀-₉]?)\s+se\s+([A-Z][₀-₉]?)(?:\s+(?:tak|ka|ki|ke)\b|\s*[,;]|$)", str(one.get("dikhe") or "")) if not one.get("tak") and not span else None
        a, b = [jagah(span.group(i)) for i in (1, 3)] if span else [next((float(x["maan"]["maan"]) for x in world.values() if x["par"] == thing["par"] and x["card"]["id"] in ("naap.nishan", "naap.bindu") and re.match(rf"{re.escape(ends.group(i))}(?![\w₀-₉])", str(x["maan"].get("naam") or ""))), None) for i in (1, 2)] if ends else (None, None)
    if a is None or b is None or a == b:
        return None
    return {"maan": round(float(b) - float(a), 10), "se_par": round(float(a), 10)}


def bolta(dikhe: str) -> list:
    """The words and signs a moment asks to be written, in the film form's verbs: [("bada", "CHORD"), ("likho", "average"),
    ("kaato", ""), ("theek", "")]."""
    out, text = [], str(dikhe or "")
    big = BIG.search(text)
    beside_ = re.search(r"\blabel\s+([^\s:,;]{1,8})\s*$", text)
    if big and beside_:                                  # "bade shabd: STOPPING DISTANCE, patti par label dₛ"
        out.append(("likho", beside_.group(1)))
    if big and len(big.group(1).strip()) > BADA:
        out.append(("lamba", big.group(1).strip()))
    elif big:
        out.append(("bada", re.sub(r"(?i)\s+(?:baithe|chamke|aaye|saath)\b.*$", "", big.group(1)).strip()))
    elif CARD.search(text) and not QUOTED.search(CARD.search(text).group(0)):
        out.append(("card", CARD.search(text).group(1).strip(" .'’‘")))
    elif re.search(r"(?i)\blabel\s*:\s*(\([^)]{1,30}\))", text):      # "label: (t, v)"
        out.append(("likho", re.search(r"(?i)\blabel\s*:\s*(\([^)]{1,30}\))", text).group(1)))
    elif LABEL.search(text) and not re.search(r"(?i)\blabel\b[^:;]*\bse\b[^:;]*\bban\b|\blabel\s+(?:\w+\s+)?(?:hil\w*|chamk\w*)\b", text):      # "20 m ka label halka hile": the label moves, it is not these words
        out.append(("likho", maang.suchi(LABEL.search(text).group(1).strip(), text[LABEL.search(text).end():].lstrip(" ,"))))
    elif PAAS_LIKHA.search(text) and _sirf_sutr(PAAS_LIKHA.search(text).group(1)):
        out.append(("likho", PAAS_LIKHA.search(text).group(1).strip()))
    ends = SIRE_PAR.search(text)
    if ends and _sirf_sutr(ends.group(2).strip(" .")):
        out.append(("likho", ends.group(2).strip(" .")))
    strip = re.search(r"(?i)\bpatti\s*:\s*([^;'‘’\"]{3,38}\?)", text)
    if strip and not out:                                # "sawaal-patti: dheemi ya tez? '?'"
        out.append(("likho", strip.group(1).strip()))
    if not any(k == "card" for k, _ in out):
        out += [("likho", q.strip()) for q in QUOTED.findall(text) if q.strip() and all(q.strip() not in w for _, w in out)]
    if "✕" in text:
        out.append(("kaato", ""))
    if "✓" in text:
        out.append(("theek", ""))
    return [(k, re.sub(r"(?i)^(?:(?:us)?ke\s+)?(?:neeche|upar|paas)\s*:\s*", "", w) if k == "likho" else w) for k, w in out]      # "label ke neeche: −9.8 × 5": where it stands is not a word of it


# the fields of a card that code sets: where a word stands, what is lit, how wide a thing is. The writer is not shown them: he guessed at them
# ("card ki fields ka matlab saaf nahi tha", his own words after 11.10.1, 29 December 2026)
CODE_KA = re.compile(r"hat_naam|bana|likha|(?:x_)?naam_(?:kahan|neeche|hat|hissa|w|dikhe)|ank_neeche|r_se|r_tak|roshan\w*|kata\w*|takhta|dhaaga|per|sire_par|thos|alag|raah|raah_x|kshan|naam_dum|naam_door|dum_door|kam|zyada|rang\d?|bada|mota|size|dikhe|jaali|aks|unchai|chaudai|lamba|p[2-8]|[abcd]|neeche2|naam[2-4]b?|naam1b|[xy][3-5]")
SAB_JAGAH = {"maan": "its value", "naam": "its name", "ikai": "its unit", "se": "the least", "tak": "the most, or up to where it is drawn", "kadam": "the step of its numbers", "ank": "1: its number is written, 0: not"}      # one meaning in every card


def card_suchi(course: str = "") -> str:
    """BIE's measuring cards in short, for the writer who lists a world's things: what each is, and each name it is set by with its meaning.
    A card of some subjects only (its ``vishay``: an orbital, a strip of light) is offered to a heading of those (1 January 2027)."""
    out = ["  In every card: " + "; ".join(f"{k} {v}" for k, v in SAB_JAGAH.items()) + ". Where words stand, how large a thing is and what glows is code's."]
    for card in vastu.film_cards().values():
        if card["id"].startswith("naap.") and not card.get("vishay") or aatma.subject_of(course) in (card.get("vishay") or ()):
            names = []
            for k, spec in (card.get("maan") or {}).items():
                if not CODE_KA.fullmatch(k):
                    kya, whole = str(spec["kya"]), bool(re.search(r"\([012]\)", str(spec["kya"])))      # a switch keeps what each of its numbers means
                    said = kya.split(";")[0].strip() if whole else re.split(r"[;(]|, so that|: \"", kya)[0].strip()
                    more = "; " + k[:-1] + "2 and so on" if k[-1] == "1" and k[:-1] + "2" in card["maan"] and CODE_KA.fullmatch(k[:-1] + "2") else ""
                    names.append(k if k in SAB_JAGAH else f"{k} ({said[:150 if whole else 70].rstrip()}{more})")
            out.append(f"  {card['id']}: {card['kya']}. maan: {', '.join(names)}" + (f". In tak: {kahe.bolo(card)}" if card.get("kahe") else ""))
    return "\n".join(out)


KISKI_CURVE = "a curve draws the motion of its kiska: say whose each curve is"
BINDU_DO = ": give its points in gati_aur, and name them for it in kiska"


def apna(soch_form: dict, world: str) -> tuple:
    """(the module that makes this world from its model, the model) where the form gives one (``APNE``), else (None, {})."""
    return next(((mod, got[world]) for key, mod in APNE.items() if isinstance(got := soch_form.get(key), dict) and got.get(world)), (None, {}))


def apne_problems(soch_form: dict, tags: dict) -> list:
    return [x for mod in APNE.values() for x in mod.problems(soch_form, tags)]


def saamaan_problems(soch_form: dict, tags: dict, model: dict | None) -> list:
    """What is missing or wrong in the things a film's measuring worlds are said to hold."""
    from .saancha import gati
    model = gati.jodo(model, soch_form.get("gati_aur"))[0]
    said = soch_form.get("saamaan")
    worlds = [d["naam"] for d in tags.get("duniya") or [] if d.get("scale") == "abstract"]
    where = {r.get("n"): r.get("duniya") for r in tags.get("lines") or []}
    soch_form = saamaan.saaf(soch_form, where, model, RANG)
    said = soch_form.get("saamaan")
    used: dict = {}
    for r in soch_form.get("lines") or []:
        for p in r.get("pal") or []:
            if where.get(r.get("n")) in worlds and not apna(soch_form, where[r["n"]])[0]:      # a world that forces move has its run, not a list
                used.setdefault(where[r["n"]], {}).setdefault(str(p.get("cheez")), None)
    if not used:
        return []
    if not isinstance(said, dict):
        return [f"saamaan: an object with the things of each measuring world: {', '.join(used)}"]
    out = [f"saamaan: {w} is missing" for w in used if w not in said]
    for w, things in said.items():
        if w not in used:
            continue
        cards = vastu.cards()
        apne = [x for x in things if isinstance(x, dict) and "kahe" in (cards.get(str(x.get("card") or "")) or {})]
        if apne:                                         # cards that bring their own words: they stand among themselves (bie/brain/kahe.py)
            if len(apne) < len(things):
                out.append(f"saamaan: {w}: {', '.join(str(x.get('naam')) for x in apne)} cannot stand with {', '.join(str(x.get('naam')) for x in things if x not in apne)}: give them a world of their own, with their lines")
                continue
            try:
                got = kahe.ek_duniya(w, things, [r for r in soch_form.get("lines") or [] if where.get(r.get("n")) == w])
                now = vastu.things(got["vastu"])
                out += [f"saamaan: {w}: {x} leaves the picture" for x in vastu.outside(now)]
            except (vastu.VastuError, KeyError, TypeError, ValueError, StopIteration, AttributeError) as exc:
                out.append(f"saamaan: {w}: {exc}")
            continue
        try:
            from .chhaya_film import off_the_model      # a table's rows and a curve against the heading's own motion
            for x in things:
                if x.get("card") == "naap.talika":
                    got, heads = x.get("maan") or {}, str((x.get("maan") or {}).get("naam") or "").split("|")
                    wide = max([len(heads)] + [len(str(got[k]).split("|")) for k in got if re.fullmatch(r"p\d", k)])
                    if len(heads) != wide or wide < 2:
                        out.append(f"saamaan: {w}: {x.get('naam')}: naam is the headings of its columns, one for each, parted by | (\"Δt | t₁ | Δx/Δt\"), and ikai their units (\"s | s | m/s\"); it has {wide} columns and naam gives {len(heads)}: {got.get('naam')!r}")
                on = next((y.get("card") for y in things if y.get("naam") == x.get("par")), "")
                if x.get("card") == "naap.nishan" and on != "naap.rekha":
                    out.append(f"saamaan: {w}: {x.get('naam')}: a mark (naap.nishan) stands on a number line, not on {x.get('par')!r}. For a point on a graph use naap.bindu; a thing no card shows (a hand, a lens, a person) is not listed: a maker draws that line")
            mine = _things(soch_form, kiski.malik([x for x in things if isinstance(x, dict)], [r for r in soch_form.get("lines") or [] if where.get(r.get("n")) == w], soch_form, model))
            world = vastu.things(soch_film.duniya(mine, model))
            for x in mine:                               # each thing against its own owner's motion, not against anybody's
                whose = x.get("gati")
                near = dict(model, gati={whose: model["gati"][whose]}) if model and whose in (model.get("gati") or {}) else model
                out += [f"saamaan: {w}: {y}" for y in off_the_model({x["naam"]: world[x["naam"]]}, near)]
        except KeyError as exc:
            out.append(f"saamaan: {w}: " + (KISKI_CURVE + ("" if model else BINDU_DO) if exc.args == ("gati",) else f"{exc} is missing"))
        except (TypeError, ValueError, StopIteration, AttributeError) as exc:
            out.append(f"saamaan: {w}: {exc}")
    return out


def _jawab(naam) -> str:
    """What the words on an area find: the number of "+12 m", the "uT" of "area = u × T = uT"; "" when they find nothing ("pattiyan", "4.5 m?")."""
    naam = str(naam or "").strip()
    m = re.search(r"(?<![\w.])[+−-]?(\d+(?:\.\d+)?)\s*[a-zA-Z²³⁻¹ /]*$", naam)
    return m.group(1) if m else naam.rsplit("=", 1)[1].strip() if "=" in naam and "?" not in naam else ""


def _bola_kab(key: str, text: str) -> str | None:
    """The words of the line by which it says what was found, None when it does not."""
    m = re.search(rf"(?<![\w.]){re.escape(key)}(?![\w²³]|\.\d)", text)
    return m.group(0) if m else None


SOCHTE = re.compile(r"(?i)\b(?:aksar|log|hum|kai)\b[^.;]*\b(?:sochte|samajhte|samajh\s+lete|maan\s+lete)\b")
SEEDHI = re.compile(r"(?i)\bseedhi\s+(?:\S+\s+)?(?:line|lakeer|rekha)\b")
SPEED, VELOCITY = re.compile(r"(?i)\b(?:speed|chaal|raftaar)\b"), re.compile(r"(?i)\bvelocit|\bveg\b")
SIZED = ("naap.graph", "naap.talika", "naap.board", "naap.rekha")


def _chhota(text: str, most: int) -> str:
    """A name in the room its card has: without what stands in brackets, then without what comes after "=", then cut at a word."""
    text = str(text).strip()
    for how in (r"\s*\([^)]*\)", r"\s*=.*$", r"\s*,.*$"):
        text = text if len(text) <= most else re.sub(how, "", text).strip()
    while len(text) > most and " " in text:
        text = text.rsplit(" ", 1)[0]
    return text[:most]


def _maan(x: dict) -> dict:
    """A listed thing's own settings, in the card's terms. A switch given as the number itself ("jawab": −1, the answer) is on, and a
    name longer than its place is shortened: one such slip used to stop every line of its world (15 worlds' lines of 2.3)."""
    spec, out = (vastu.cards().get(str(x.get("card"))) or {}).get("maan") or {}, {}
    for k, v in (x.get("maan") or {}).items():
        if k in ("hat_x", "hat_y", "size", "aks", *(("unchai", "chaudai") if x.get("card") in SIZED else ())):
            continue
        s = spec.get(k) or {}
        if k == "naam_hissa" or k == "naam_kahan" and x.get("card") == "naap.jeeva":      # where a name has room is code's to see
            continue
        if s.get("type") == "number" and s.get("min") == 0 and s.get("max") == 1 and isinstance(v, (int, float)) and not 0 <= v <= 1:
            v = 1
        elif s.get("type") == "text" and isinstance(v, str) and s.get("max") and len(v) > s["max"] and x.get("card") not in ("naap.board", "naap.talika"):
            v = v if k == "neeche" else _chhota(v, s["max"])
        out[k] = v
    if x.get("card") in CHORDS and "gap" not in out and re.search(r"(?i)\b(?:tangent|sparsh)", str(x.get("naam"))):
        out["gap"] = 0                                   # a tangent touches; the card's own chord is 2 wide
    own, name = VALUE.get(str(x.get("card"))), str(out.get("naam") or "")
    m = re.fullmatch(r"(.*?)\s*=\s*([+−-]?\d+(?:\.\d+)?)\s*(\D*)", name) if own and x.get("card") in ("naap.leti", "naap.teer", "naap.ank", "naap.patti") else None
    if m and abs(float(m.group(2).replace("−", "-")) - float(out.get(own, 0) or 0)) < 1e-9:      # "v = 0" with its number written after it: "v = 0 = 0 m/s"
        out["naam"] = m.group(1)
        out.setdefault("ikai", m.group(3).strip())
    if x.get("card") == "naap.tikona" and any(re.fullmatch(r"[+−-]?\d+(?:\.\d+)?\s*[a-zA-Z%°][^=]{0,8}", str(out.get(k) or "")) for k in ("aage_naam", "upar_naam")):      # "1 s = 1 s"
        out["ank"] = 0
    if x.get("card") == "naap.leti" and name and re.fullmatch(r"[+−-]?\d+(?:\.\d+)?\s*\D{0,8}", name) and abs(float(re.match(r"[+−-]?\d+(?:\.\d+)?", name).group(0).replace("−", "-")) - float(out.get("maan", 1e9) or 0)) < 1e-9:      # "−9.8 m/s² = −9.8 m/s²"
        out.update(naam=name, ank=0)
    if x.get("card") == "naap.patti" and name and re.sub(r"\s+", "", name) == f"{float(out.get('lambai', 0) or 0):g}{out.get('ikai') or ''}".replace(" ", "").replace("-", "−"):      # "25 m = 25 m"
        out["naam"] = ""
    if x.get("card") in ("naap.gaadi", "naap.bindu") and name.lower() in ("gaadi", "car", "gend", "ball"):      # it is seen to be one
        out["naam"] = ""
    given = [int(k[1]) for k, v in out.items() if re.fullmatch(r"p[1-8]", k) and str(v)]
    if given and x.get("card") == "naap.talika":        # four rows given and no number of rows: it has four, not the card's own three
        out["panktiyan"] = max(int(out.get("panktiyan") or 0), max(given))
    return out


SAB = re.compile(r"(?i)\b(?:chaaron?|teenon?|teen|donon?|sab|sabhi)\b(?!\s+(?:guna|baar)\b)")


GRAPH_KA = re.compile(r"(?i)(?<![\w₀-₉])([xva])\s*[-–]\s*t\s+(?:graph|curve|axes)")


def _kaunsa_graph(p: dict, here: list) -> list:
    """A moment of one graph whose words name another by its quantity: "a-t graph; khadi: a (m s⁻²)" where a v–t and an a–t graph stand is
    the a–t one (2.3j line 3 wrote "a-t graph" on the axes of v)."""
    its = lambda x: re.sub(r"^\W+", "", str((x.get("maan") or {}).get("y_naam") or ""))[:1].lower()
    graphs = [x for x in here if x.get("card") == "naap.graph"]
    mine = next((x for x in graphs if x.get("naam") == p.get("cheez")), None)
    said = {k.lower() for k in GRAPH_KA.findall(f"{p.get('shabd') or ''} {p.get('dikhe') or ''}")}
    if not mine or not said or its(mine) in said:
        return [p]
    meant = [x for x in graphs if its(x) in said]
    return [dict(p, cheez=meant[0]["naam"])] if len(meant) == 1 else [p]


def _bhai(p: dict, here: list) -> list:
    """A moment of one line of a graph whose words are of the others on it: "chhodi gend ... utarti line" of v–t line where Chhodi gend ki
    line stands too, "teeno parallel lines" of three (2.3j line 32). As it is when they name no other."""
    mine = next((x for x in here if x.get("naam") == p.get("cheez")), None)
    if mine and mine.get("card") == "naap.meter" and p.get("kriya") in ("dikhna", "chamakna", "bas dikhana", "mitna") and not p.get("tak"):      # "roshni aur CO₂ ke meter ubhrein": both of them (11.10.1a line 1)
        said = str(p.get("dikhe") or "").lower()
        own = lambda x: [w for w in re.findall(r"[^\W_]{2,}", str((x.get("maan") or {}).get("naam") or x.get("naam")).lower()) if w not in ("meter", "suui", "ka", "ki", "ke")]
        meant = [x for x in here if x.get("card") == "naap.meter" and own(x) and all(re.search(rf"(?<!\w){re.escape(w)}(?!\w)", said) for w in own(x))] if re.search(r"\bmeter\b", said) else []
        if mine in meant and len(meant) > 1:
            return [dict(p, cheez=x["naam"], kiska=p.get("kiska") if x is mine else None) for x in meant]
        return [p]
    if not mine or mine.get("card") not in kiski.VAKRA:
        return [p]
    kin = [x for x in here if x.get("card") in kiski.VAKRA and x.get("par") == mine.get("par")]
    text = sawaal._plain(f"{p.get('shabd') or ''} {p.get('dikhe') or ''}").split()
    def named(x):
        name = str((x.get("maan") or {}).get("naam") or "")
        if re.search(r"[+−=(]", name):                    # "bada + a" and "bada − a" are one name but for the sign
            return name in str(p.get("dikhe") or "")
        stems = [w[:4] for w in sawaal._plain(name).split() if w not in ("ka", "ki", "ke", "wali", "wala", "se")]
        return len(stems) > 1 and all(len(s) > 2 for s in stems) and all(any(w.startswith(s) for w in text) for s in stems)
    if len(kin) < 2:
        return [p]
    many = re.search(r"(?i)\b(dono|teeno|chaaron?)\b[^,;]{0,24}\bline", str(p.get("dikhe") or ""))
    meant = kin if many and GINTI[many.group(1).lower()[:4]] == len(kin) else [x for x in kin if named(x)]
    if not meant or [x["naam"] for x in meant] == [p["cheez"]]:
        return [p]
    bina = re.sub(r"(?i)[,;]?\s*\blabel\s*:.*$", "", str(p.get("dikhe") or ""))      # three lines are lit, and one label says it of all
    return [dict(p, cheez=x["naam"], kiska=p.get("kiska") if x is mine else None, dikhe=p.get("dikhe") if x is meant[-1] else bina) for x in meant]


def yahan_ka(p: dict, here: list, all_: dict, have: set, kiska: dict, pichhle: list = ()) -> list:
    """A moment that names a thing by another world's name, given to the things of this world it means: "v–t line ... (a) ke neeche: tez" where
    four lines (a) to (d) stand is Line (a); "chaaron graph" is all four. Borrowing the other world's line drew graph (d) while the voice
    spoke of (a) (2.3g lines 24 to 27). Its own thing, or one nothing here is like, is left as it is."""
    name = str(p.get("cheez"))
    if name in have:
        return _bhai(p, here)
    if name not in all_:
        return [p]
    card, text = all_[name][1].get("card"), f"{p.get('shabd') or ''} {p.get('dikhe') or ''}"
    kin = [x for x in here if x.get("card") == card or {x.get("card"), card} <= {"naap.vakra", "naap.tukde"}]
    if len(kin) < 2:                                     # one of its kind stands here under a name of its own: that is another thing
        return [p]
    label = lambda x: [w for w in (str((x.get("maan") or {}).get("naam") or ""), *re.findall(r"\([a-z0-9]\)", str(x.get("naam"))), re.sub(r"(?i)\s*\b(?:ke\s+)?(?:axes|graph|line|curve)\b", "", str(x.get("naam"))).strip()) if w]
    meant = [x for x in kin if any(re.search(rf"(?<![\w₀-₉]){re.escape(w)}(?![\w₀-₉])", text) for w in label(x))] or (kin if SAB.search(text) else []) or \
        [x for x in kin if p.get("kiska") and (x.get("kiska") or kiska.get(x.get("naam"))) == p["kiska"]]
    if not meant and (BIG.search(text) or maang.likhe(text) or "✕" in text):      # only words are to be written: they stand by one of them
        return [dict(p, cheez=next((k for k in pichhle if any(x["naam"] == k for x in kin)), kin[0]["naam"]), kriya="bas dikhana" if p.get("kriya") == "mitna" else p.get("kriya"))]
    return [dict(p, cheez=x["naam"]) for x in meant] or [dict(p, yahan_nahi=1)]


def durust(name: str, said: dict, rows: list, kiska: dict | None = None) -> tuple:
    """(the things of one world, its lines) with what a list by hand gets wrong put right where nothing has to be guessed:
    three marks with one name are three things, spoken of together or by the number that is said; a thing this world's lines speak
    of, or one stands on, that is listed only in another world of the film is here too."""
    out, group, all_, sab_ = [], {}, {}, {}
    for w in (name, *[w for w in said if w != name]):
        for x in said.get(w) or []:
            if isinstance(x, dict) and x.get("naam"):
                all_.setdefault(str(x["naam"]), (w, x))
                sab_.setdefault(str(x["naam"]), []).append((w, x))
    for x in said.get(name) or []:
        if not isinstance(x, dict):
            continue
        naam = str(x.get("naam") or "").replace(":", " ").strip()
        same = group.setdefault(naam, [])
        same.append(naam if not same else f"{naam} {len(same) + 1}")
        out.append(dict(x, naam=same[-1], **({"kaha": naam} if len(same) > 1 else {})))
    have = {x["naam"] for x in out}
    pichhle: dict = {}                                   # the ones of a kind that were spoken of last: words alone are written by them
    def bante(p, mude):
        if p.get("cheez") in mude and not GRAPH_KA.search(f"{p.get('shabd') or ''} {p.get('dikhe') or ''}"):
            p = dict(p, cheez=mude[p["cheez"]])
        turned = _kaunsa_graph(p, out)
        if turned[0].get("cheez") != p.get("cheez"):
            mude[p["cheez"]] = turned[0]["cheez"]
        got = [q for x in turned for q in yahan_ka(x, out, all_, have, kiska or {}, pichhle.get(str(p.get("cheez")), []))]
        if [q["cheez"] for q in got] != [p.get("cheez")]:
            pichhle[str(p.get("cheez"))] = [q["cheez"] for q in got if not q.get("yahan_nahi")]
        return got
    rows = [dict(r, pal=[q for mude in [{}] for p in r.get("pal") or [] for q in bante(p, mude)]) for r in rows]
    asked = [str(p.get("cheez")) for r in rows for p in r.get("pal") or [] if not p.get("yahan_nahi")]
    while True:                                          # what is spoken of here, and what it or another thing stands on
        need = next((c for c in [*asked, *[str(x.get(k)) for x in out for k in ("par", "saath") if x.get(k)]] if c not in have and c in all_), "")
        if not need:
            break
        whose = {p.get("kiska") for r in rows for p in r.get("pal") or [] if p.get("cheez") == need} - {None, ""}
        meant = next((x for _, x in sab_[need] if whose and ({x.get("kiska"), str((x.get("maan") or {}).get("naam") or "").strip().lower()} & whose)), all_[need][1])      # "Curve" of the car, not the first curve of that name
        out.append(dict(meant, naam=need))
        have.add(need)
    many = {k: v for k, v in group.items() if len(v) > 1}
    if not many:
        return out, rows
    values = {x["naam"]: {abs(float(v)) for v, _ in soch.ank(f"{(x.get('maan') or {}).get('naam') or ''} {(x.get('maan') or {}).get(VALUE.get(x.get('card'), ''), '')} ")} for x in out}
    def each(p):
        its = many.get(p.get("cheez"))
        if not its:
            return [p]
        qs = {abs(float(v)) for v, _ in soch.ank(f"{p.get('shabd') or ''} {p.get('dikhe') or ''} {p.get('tak') or ''} ")}
        return [dict(p, cheez=k) for k in ([k for k in its if values[k] & qs] if len(qs) == 1 or sum(bool(values[k] & qs) for k in its) > 1 or p.get("tak") else its) or its]
    return out, [dict(r, pal=[q for p in r.get("pal") or [] for q in each(p)]) for r in rows]


def kharab(soch_form: dict, things: list, model: dict | None) -> dict:
    """The listed things that no world can be drawn with: {name: why}. Each is found by leaving it out (with what stands on it), so
    that one thing's fault is that thing's, and every other line of its world is still drawn."""
    def build(these):
        try:
            vastu.things(soch_film.duniya(_things(soch_form, these), model))
        except (KeyError, TypeError, ValueError, StopIteration, AttributeError, IndexError) as exc:
            return KISKI_CURVE if isinstance(exc, KeyError) and exc.args == ("gati",) else f"{exc} is missing" if isinstance(exc, KeyError) else f"{exc}"
        return ""
    def without(these, naam):
        gone = {naam}
        while True:
            more = {x["naam"] for x in these if x["naam"] not in gone and ({x.get("par"), x.get("saath")} & gone)}
            if not more:
                return [x for x in these if x["naam"] not in gone]
            gone |= more
    out, left = {}, list(things)
    while left and len(out) < 8:
        why = build(left)
        if not why:
            break
        tries = sorted((len(left) - len(without(left, x["naam"])), i, x["naam"]) for i, x in enumerate(left))
        bad = next((naam for _, _, naam in tries if not build(without(left, naam))), "") or \
            next((naam for _, _, naam in tries if why.startswith(f"{naam}:")), "") or \
            next((naam for _, _, naam in tries if build(without(left, naam)) != why), tries[0][2])
        kept = without(left, bad)
        out.update({x["naam"]: why if x["naam"] == bad else f"it stands on {bad}, which cannot be drawn: {why}" for x in left if x not in kept})
        left = kept
    return out


def _things(soch_form: dict, things: list) -> list:
    """The soch's list in ``soch_film``'s words: whose motion a curve draws is what ``kiska`` says of its name."""
    owner = soch_form.get("kiska") or {}
    out = []
    for x in things:
        one = {k: v for k, v in x.items() if k not in ("kiska", "x", "y", "dx", "dy", "kaha", "gati_yahan")}      # where it stands and how big is code's: a place given by hand is not taken, and never an error sent back
        one["maan"] = _maan(x)
        if x.get("card") == "naap.patti" and x.get("saath"):
            one["alag"] = True
        whose = x["gati_yahan"] if "gati_yahan" in x else x.get("kiska") or owner.get(x.get("naam")) or owner.get(x.get("kaha")) or ""      # in this world (kiski.malik), before the whole film's word for the name
        if whose:
            one["gati"] = whose
        out.append(one)
    return out


def _whole_again(world: dict, naam: str, tak: dict, whole: dict) -> str:
    """The graph that must show all of itself again before this thing can stand on it, or ""."""
    par = world[naam]["par"]
    if par not in whole or "zoom" in tak:
        return ""
    now, start = world[par]["maan"], whole[par]
    wide = float(now["x_tak"]) - float(now["x_se"])
    if wide >= float(start["x_tak"]) - float(start["x_se"]) - 1e-9:
        return ""
    chord = _refs(world, naam)
    gap = tak.get("gap", float(world[chord]["maan"]["gap"]) if chord else 0)
    return par if gap > wide else ""


def _nearer(world: dict, naam: str, tak: dict) -> list:
    """A bar on a number line that would be too thin to see: the line comes nearer until it is a fifth of it, and says so by
    its own numbers. [(line, its new range)]."""
    thing = world[naam]
    par = thing["par"]
    if thing["card"]["id"] != "naap.patti" or not par or world[par]["card"]["id"] != "naap.rekha" or not tak.get("lambai"):
        return []
    line, long = world[par]["maan"], float(tak["lambai"])
    if long < 0 or long >= SEEN * (float(line["tak"]) - float(line["se"])) or float(line["se"]) != 0:
        return []
    return [(par, {"tak": round(long * 5, 10), "kadam": round(long, 10)})]


def _dhuri_ikai(name) -> str:
    """The unit a scale is written in; when its name has none ("x, farsh ki taraf +"), the unit its quantity is counted in."""
    return (re.findall(r"\(([^)]*)\)", str(name or "")) or [{"x": "m", "v": "m s⁻¹", "a": "m s⁻²"}.get(soch_film.kya_hai(str(name or "")) or "", "")])[-1]


def kahi(world: dict, naam: str, said: list) -> dict:
    """Where a thing stands by the words of its own moment, when no ``tak`` says it: "3 s se 5 s" and "Δt = 2 s" of a chord and its
    bar, "t = 4 s" of a line or a dot. Only numbers in its scale's own unit; {} when the words give none, or more than one."""
    card, chord = world[naam]["card"]["id"], _refs(world, naam)
    scale = world.get(world[chord or naam]["par"]) or {"maan": {}}
    if card in ("naap.teer", "naap.meter", "naap.ghadi", "naap.ank"):      # "10 m s⁻¹" said as the arrow comes: that is how long it comes (2.2f line 10)
        mine = "s" if card == "naap.ghadi" else str(world[naam]["maan"].get("ikai") or "")
        for text in said:
            qs = {float(v) for v, u in soch.numbers(f"{text or ''} ") if soch._same((v, u), (v, mine)) and u}
            if len(qs) == 1:
                v = qs.pop()
                return {VALUE[card]: v} if v != float(world[naam]["maan"][VALUE[card]]) and not (card == "naap.teer" and abs(v) == abs(float(world[naam]["maan"]["maan"]))) else {}
            if qs:
                return {}
        return {}
    unit = _dhuri_ikai(scale["maan"].get("x_naam") or scale["maan"].get("naam"))
    letter = re.match(r"\s*([A-Za-z])\s*(?:\(|$)", str(scale["maan"].get("naam") or ""))
    for text in said if letter and not chord and card in ("naap.bindu", "naap.gaadi", "naap.nishan") else []:      # "gend y = 0 par": where it stands on the line of y
        at = re.search(rf"(?<![\w₀-₉]){letter.group(1)}\s*=\s*([+−-]?\d+(?:\.\d+)?)(?:\s*{re.escape(unit)})?\s+par\b", str(text or ""))
        if at:
            return {VALUE[card]: float(at.group(1).replace("−", "-"))}
    for text in said:
        qs = list(dict.fromkeys(float(v) for v, u in soch.numbers(f"{text or ''} ") if u == unit))
        if not unit or not qs:
            continue
        if chord and card == "naap.bindu" and len(qs) == 1 and _end(world, naam):
            mid = float(world[chord]["maan"]["beech"])
            wide = round(2 * abs(mid - qs[0]), 10)
            return {"gap": wide} if wide and wide != float(world[chord]["maan"]["gap"]) else {}
        if chord and card in CHORDS and not float(world[chord]["maan"]["gap"]):
            return {"beech": qs[0]} if len(qs) == 1 and qs[0] != float(world[chord]["maan"]["beech"]) else {}
        if chord and card in (*CHORDS, "naap.patti"):
            if len(qs) == 2 and qs[0] != qs[1]:
                return {"gap": round(abs(qs[1] - qs[0]), 10), "beech": round(sum(qs) / 2, 10)}
            many = WIDE.search(str(text)) if world[chord]["maan"]["gap"] or card == "naap.patti" else None        # a tangent has no width
            return {"gap": float(many.group(1) or many.group(2))} if many else {}
        if not chord and card in ("naap.khadi", "naap.bindu", "naap.nishan", "naap.gaadi") and len(qs) == 1 and not SE_TAK.search(str(text)):      # "0 se 5 m tak nishaan" is where they all stand, not where this one is
            return {VALUE[card]: qs[0]}
        return {}
    return {}


def _end(world: dict, naam: str) -> bool:
    """A dot that is one end of its chord (its place follows the chord's gap)."""
    link = world[naam]["jod"].get("maan")
    return bool(link) and any(r[1] == "gap" for r in link["refs"])


def saaf(world: dict, rows: list, k: int, points: list) -> list:
    """What leaves as a new teaching point begins, or as the film comes back to this world: every thing that stands and that the
    point does not speak of, or lets in only later ("dikhna"). A curve and the scales stay; a road goes with its car."""
    n = int(rows[k]["n"])
    point = lambda i: points[i - 1] if 0 < i <= len(points) else ""
    if k and point(n) == point(int(rows[k - 1]["n"])) and int(rows[k - 1]["n"]) == n - 1:
        return []
    first: dict = {}
    for r in rows[k:]:
        if point(int(r["n"])) != point(n):
            break
        for p in r.get("pal") or []:
            first.setdefault(p.get("cheez"), p.get("kriya"))
    now = {p.get("cheez") for p in rows[k].get("pal") or []}
    soon = {p.get("cheez") for r in rows[k:k + LONG + 1] for p in r.get("pal") or []}
    first.update({c: "chamakna" for c, x in world.items() if x["card"]["id"] == "naap.talika" and c in soon})      # a table does not go for two lines and leave half the picture empty
    first.update({c: "dikhna" for c, x in world.items() if x["card"]["id"] in ("naap.patti", "naap.tikona") and x["par"] and c not in now
                  and world[x["par"]]["card"]["id"] == "naap.graph"})       # an interval's bar comes again when the interval is spoken of again
    stands = {c for c, x in world.items() if x["maan"].get("dikhe") and x["card"]["id"] in CHORDS and first.get(c, "dikhna") == "dikhna"}
    going = [c for c, x in world.items() if x["maan"].get("dikhe") and x["card"]["id"] not in ("naap.graph", "naap.vakra", "naap.rekha") and not _akela(world, c)      # "corner ban jaata hai" and the line it is a corner of (2.3j line 9)
             and (first.get(c, "dikhna") == "dikhna" and not (x["card"]["id"] not in ("naap.patti", "naap.tikona") and _refs(world, c) not in ("", c)
                                                              and first.get(_refs(world, c), "dikhna") != "dikhna")
                  or _refs(world, c) in stands)]
    if k and point(n) == point(int(rows[k - 1]["n"])) and n - int(rows[k - 1]["n"]) <= LONG:
        likhe_ = lambda c: next((str(p.get("tak")) for p in rows[k].get("pal") or [] if p.get("cheez") == c and p.get("tak")), "=")
        going = [c for c in going if not (c in now and x_adhura(world[c]) and "=" in likhe_(c))]      # a new list ("sirf constant a") is no working of it: the board is empty for that
    return going


def x_adhura(x: dict) -> bool:
    """A board whose last line is a law in letters alone: the numbers are still to be put into it. While the voice says in the world where each number comes from (y₀ = 45 m at B, v₀ = 0 there: 2.4 g line 44), the law waits, and its numbers come under it."""
    last = next((str(x["maan"].get(f"p{i}")) for i in range(8, 0, -1) if x["maan"].get(f"p{i}")), "") if x["card"]["id"] == "naap.board" else ""
    last = vastu.bina_chinh(last)
    return "=" in last and not re.search(r"\d", re.sub(r"(?<![\d.])\d(?=[A-Za-z(])", "", last)) and len(last) >= 5


BEECH_MEIN = re.compile(r"(?i)\bdono\s+(?:taraf|or)\b|\bcentred\b|\bke\s+(?:theek\s+)?beech\s+mein\b|\bka\s+beech\b")
GINTI = {"do": 2, "dono": 2, "teen": 3, "chaa": 4, "paan": 5, "chha": 6}
KITNE = re.compile(r"(?i)\b(do|dono|teeno?n?|chaar(?:on)?|paanch(?:on)?|chhah)\b[^,;]{0,24}\bnishaan\b")
HISSA = re.compile(r"(?i)\b(baay\w+|daay\w+|beech)\s+(?:ka\s+|wala\s+)?(?:hiss|sir|kinar)\w*|(?<=\bka )(beech)\s*$|(?<=\bke )(beech)\s+(?:mein|tak)\s*$")
TIK = re.compile(r"(?i)\btik(?:a|e|i|ta|te|ti|en|ein|kar)?\b")
LONG = 3
DASHED = re.compile(r"(?i)\b(dashed|tooti|leti|khadi)\s+(?:\w+\s+)?(?:line|lakeer|rekha)\w*")
PURANI = ("naap.board", "naap.patti", "naap.tikona", "naap.jeeva", "naap.bhaag", "naap.dabba", "naap.tukde", "naap.leti", "naap.khadi")


def _akela(world: dict, c: str) -> bool:
    """Whether a line of straight pieces is the only line of its graph: that graph's curve, not one more thing put on it."""
    return world[c]["card"]["id"] == "naap.tukde" and not any(k != c and x["par"] == world[c]["par"] and x["card"]["id"] in kiski.VAKRA for k, x in world.items())


JOD = re.compile(r"((?<![\w₀-₉])[A-Za-zΔ][A-Za-z]?[₀-₉]?(?:\s*[+−]\s*[A-Za-zΔ][A-Za-z]?[₀-₉]?)+)\s*=\s*[+−-]?\d+(?:\.\d+)?[^=,;:]{0,8}?\s*[+−]\s*\d+(?:\.\d+)?[^=,;:]{0,8}?\s*=\s*[+−-]?\d+(?:\.\d+)?(?:\s*(?:m/s²|m/s|km/h|km|cm|m|s)(?![\w/]))?")      # letters, their numbers, what they come to


def teer_kehta(world: dict, moves: list, note: dict) -> bool:
    """"20 m/s" beside an arrow that reads "v = 20 m/s", "10 m/s" while it runs down past ten: its own number says it, and says it at the arrow. Beside it the same words hung in the air where the arrow had been (2.4 g line 33)."""
    said = str(note.get("likho") or "")
    way = re.fullmatch(r"\s*([+−-])\s*([xyz])\s*", said)      # "− y" beside "v = −30 m/s" on the y axis: the arrow and its number say which way it is. A sign alone is what the line itself is about ("plus bhi ho sakta hai aur minus bhi", 2.4 a line 36: "+" was written and "−" was not)
    for k, x in world.items() if way else []:
        m, on = x["maan"], world.get(x["par"] or "", {"maan": {}})["maan"]
        if x["card"]["id"] == "naap.teer" and m.get("dikhe") and float(m.get("ank") or 0) and not m.get("bina_sign") and re.match(rf"\s*{way.group(2)}", str(on.get("naam") or "")) and (note.get("par") or k) == k:
            has = next((float(e["maan"]["maan"]) for e in reversed(moves) if e.get("badlo") == k and "maan" in (e.get("maan") or {})), float(m.get("maan") or 0))
            if has and (has < 0) == (way.group(1) != "+"):
                return True
    q = soch.numbers(f"{said} ")
    bare = re.fullmatch(r"\s*[+−-]?\d+(?:\.\d+)?\s*(\D.{0,10}?)\s*", said)      # the number and its unit, and no word more: "20 m (A se)" says from where
    if len(q) != 1 or not q[0][1] or not bare or soch.ikai(bare.group(1)) is None:
        return False
    for k, x in world.items():
        m = x["maan"]
        if x["card"]["id"] == "naap.teer" and m.get("dikhe") and float(m.get("ank") or 0) and m.get("naam") and m.get("ikai") and soch.ikai(q[0][1]) == soch.ikai(m["ikai"]) is not None:
            has = [float(e["maan"]["maan"]) for e in moves if e.get("badlo") == k and "maan" in (e.get("maan") or {})] + [float(m["maan"])]
            if min(has) - 1e-9 <= float(q[0][0]) <= max(has) + 1e-9 or abs(abs(has[-1]) - abs(float(q[0][0]))) < 1e-9:      # and "30 m/s" over an arrow that reads −30 m/s
                return True
    return False


def wahan_khada(world: dict, row: dict, owner: dict, model: dict | None) -> list:
    """What the form says stands at a mark ("B par ball ke saath koi teer nahi"), when it was last seen elsewhere and the line does not move it: [(the thing, the mark's value, the moment of its motion)]. The numbers of "B se C ke liye" are said with the ball at B; it lay on the ground (2.4 g
    line 44)."""
    out, moved = [], {p.get("cheez") for p in row.get("pal") or [] if p.get("tak") or p.get("kriya") == "aana-jaana"}
    for c, x in world.items():
        line = x["par"]
        if x["card"]["id"] not in ("naap.bindu", "naap.gaadi") or not x["chaal"] or c in moved or not line or world[line]["card"]["id"] != "naap.rekha" or not owner.get(c):
            continue
        names = [w for w in re.findall(r"[^\W\d_]{3,}", c) if w.lower() not in ("aur", "wali", "wala", "chitra", "photo", "point")]
        for m, y in world.items():
            name = str(y["maan"].get("naam") or "")
            if y["card"]["id"] != "naap.nishan" or y["par"] != line or not name or abs(float(y["maan"]["maan"]) - float(x["maan"]["maan"])) < 1e-9:
                continue
            who, at = "|".join(map(re.escape, names)), rf"(?<![\w₀-₉]){re.escape(name)}\s+par"
            if names and any(re.search(rf"{at}\s+(?:khad[ia]\s+|ruk[ia]\s+)?(?:{who})\b|\b(?:{who})\s+{at}\s+(?:ek\s+pal\s+)?(?:ruk|khad)", str(p.get("dikhe") or "")) for p in row.get("pal") or []):
                when = ek_pal.kab(model, owner[c], ek_pal.kya_padhta(world, c)[0] or "x", float(y["maan"]["maan"]), -1e9)
                if when is not None:
                    out.append((c, float(y["maan"]["maan"]), when))
                break
    return out


def abhi_chhupe(rows: list, k: int, texts: list) -> list:
    """The quantities that are not to be read yet: the form kept them off the screen (``maan`` with "screen": false) on this line or an earlier one, and no line since then has said them or shown them. Until 31 December 2026 a number was kept back on its own line only: "y − y₀ = 20 m" stood under
    the question "ball kitni oonchi jaayegi?" (2.4 g line 24), five lines before it was worked out."""
    held: list = []
    for r in rows[: k + 1]:
        n = int(r["n"])
        held = [h for h in held if not any(soch._same(h[0], q) for q in soch.numbers(" ".join(texts[h[1]: n]) + " "))]
        shown = [q for e in r.get("maan") or [] if e.get("screen") for q in soch.numbers(f"{e.get('likho') or ''} ")]
        held = [h for h in held if not any(soch._same(h[0], q) for q in shown)]
        held += [(q, n) for e in r.get("maan") or [] if e.get("screen") is False for q in soch.numbers(f"{e.get('likho') or ''} ")]
    return [q for q, _ in held]


def lakeerein(world: dict, seen: str) -> set:
    """The guide lines of a graph that a moment speaks of by their look: "jahan dashed line time axis ko chhoye", "dono dashed line ke milne par". The point is where they meet, and they had gone before it came (2.4 b lines 15 and 17)."""
    guide = {c for c, x in world.items() if x["card"]["id"] in ("naap.leti", "naap.khadi")}
    out: set = set()
    for word in {m.group(1).lower() for m in DASHED.finditer(seen)}:
        out |= {c for c in guide if world[c]["card"]["id"] == f"naap.{word}"} if word in ("leti", "khadi") else {c for c in guide if re.search(r"(?i)\b(?:dashed|tooti)", c)} or guide
    return out


def purani(world: dict, rows: list, k: int) -> list:
    """What nobody has spoken of for a while and nobody will soon: a working or a bar left standing pulls the eye from what is said."""
    follows = k and int(rows[k - 1]["n"]) == int(rows[k]["n"]) - 1
    def spoken(since):
        near = {p.get("cheez") for r in rows[since:k + LONG + 1] for p in r.get("pal") or []}
        near |= {c for r in rows[since:k + LONG + 1] for p in r.get("pal") or [] for c in lakeerein(world, str(p.get("dikhe") or ""))}
        return near | {_refs(world, c) for c in near if c in world} - {""}
    ahead, near = spoken(k), spoken(k - 1 if follows else k)       # what was written a line ago is still being read; a line that was drawn is seen
    return [c for c, x in world.items() if x["maan"].get("dikhe") and x["card"]["id"] in PURANI and not _akela(world, c) and not kata_hissa.tika_hai(world, c)
            and not {c, _refs(world, c), _kiska(world, c) if x["card"]["id"] == "naap.tikona" else c} & (near if x["card"]["id"] in ("naap.board", *CHORDS) else ahead) and k > 0]


def _jad(world: dict, naam: str) -> str:
    """The thing that stands by itself which this one stands on, or itself."""
    while world[naam]["par"]:
        naam = world[naam]["par"]
    return naam


def so_jao(world: dict, rows: list, k: int, text: str = "") -> dict:
    """The graphs and number lines nobody speaks of on this line or the next ones, while the voice is at another: each with what
    stands on it, {it: [its things that stand now]}. It leaves with all of them, and the other has the picture (2.2c's second
    graph stood beside the first for 25 lines after it was last spoken of)."""
    here = {_jad(world, p["cheez"]) for p in rows[k].get("pal") or [] if p.get("cheez") in world}
    near = {(_jad(world, p["cheez"]), i) for i, r in enumerate(rows[k:k + LONG + 1]) for p in r.get("pal") or [] if p.get("cheez") in world}
    out, line = {}, f" {sawaal._plain(text)} "
    kahi_gayi = {_jad(world, c) for c, x in world.items() if x["par"] and x["maan"].get("dikhe") and x["card"]["id"] == "naap.gaadi" and f" {sawaal._plain(c)} " in line}      # "kis pal gaadi kahan thi": the car the voice names stays
    saath_ = {k for k, x in world.items() if x["card"]["id"] == "naap.graph" and any(_bina_ank(q) == _bina_ank(k) != k and any((q, i) in near for i in range(2)) for q, y in world.items() if y["card"]["id"] == "naap.graph")}      # (a) of a figure of four does not go while (c) and (d) are spoken of
    for c, x in world.items():
        if _jad(world, c) in saath_:
            continue
        far = 2 if world[_jad(world, c)]["card"]["id"] == "naap.rekha" else LONG      # a road or a number line is beside the picture, not the picture: it goes sooner than a graph
        if x["maan"].get("dikhe") and here and not any((_jad(world, c), i) in near for i in range(far + 1)) and _jad(world, c) not in kahi_gayi and world[_jad(world, c)]["card"]["id"] not in PURANI:
            out.setdefault(_jad(world, c), []).append(c)
    return out


def _bola_naam(world: dict, naam: str, text: str) -> str:
    """The name a dot carries, when the voice says it as a word of its own ("curve ko P ke paas"); ""."""
    own = str(world[naam]["maan"].get("naam") or world[naam].get("apna") or "")
    if not re.fullmatch(r"[A-Z][₀-₉'′]?|[A-Za-z][₀-₉]+", own):      # P, P₁, t₁: a sign; "velocity" is a word of the language
        return ""
    return own if own and re.search(rf"(?<![\w₀-₉]){re.escape(own)}(?![\w₀-₉])", text) else ""


AAM = re.compile(r"(?i)\b(?:har|kisi(?:\s+bhi)?|koi\s+bhi)\s+(?:[^\W\d]+\s+)?(?:interval|pal|time|jagah|point|cheez|Δt)\b")      # a line about any of them, not about one
SIRE_PAR = re.compile(r"(?i)\b(baayein|daayein|pehle|doosre|aakhri)\s+sire\s+par\s+(\S.*)$")


def aam_baat(row: dict, text: str) -> bool:
    """A line that speaks of every interval, or of any moment: no number of its own, and its form gives none and asks for none."""
    own = " ".join(f"{p.get('tak') or ''} {p.get('dikhe') or ''}" for p in row.get("pal") or [])
    return bool(AAM.search(text)) and not soch.numbers(text + " ") and not soch.numbers(own + " ") and "number" not in own.lower()


def kahe_number(soch_form: dict, texts: list, n: int) -> list:
    """Every number the voice or the form has given up to a line: what may stand written there."""
    words = list(texts[:n])
    for r in soch_form.get("lines") or []:
        if int(r["n"]) <= n:
            words += [str(p.get(k) or "") for p in r.get("pal") or [] for k in ("shabd", "dikhe", "tak", "se", "chuna")]
            words += [str(m.get("likho") or "") for m in r.get("maan") or [] if m.get("screen") is not False]
    zero = any(re.search(r"(?i)\bzero\b|(?<![\d.])0(?![\d.])", w) for w in words)
    return sorted({abs(float(v)) for w in words for v, _ in soch.ank(f"{w} ")} | ({0.0} if zero else set()))


PANKTI = re.compile(r"(?i)^\s*(?:uske\s+)?(?:[a-z-]*patti|pankti(?:\s+shuru)?|nay[ai]\s+(?:line|pankti)|line|board|upar|neeche|aage|jawab)\s*(?:par\s*|ke\s+aage\s*|label\s*)?:?\s+(.+?)(?:\s*;\s*ruk\w*)?\s*$")


def badhte_jao(world: dict, pal: list) -> list:
    """The moments of a line whose later one gives a board's whole line ("ā = (1 − 2)/(2 − 1) = −1") and whose earlier ones say a
    piece of it ("upar: 1 − 2", "neeche: 2 − 1"): it is written as it is said, up to the end of that piece, and then whole."""
    out = []
    for i, p in enumerate(pal):
        board = p.get("cheez") in world and world[p["cheez"]]["card"]["id"] == "naap.board"
        whole = next((str(q["tak"]) for q in pal[i + 1:] if q.get("cheez") == p.get("cheez") and q.get("tak")), "") if board and not p.get("tak") else ""
        seen = str(p.get("dikhe") or "")
        said = [m.group(1) for m in [PANKTI.match(seen)] if m] + [re.sub(r"(?i)\s+likh\w*(?:\s+ja\w+|\s+aa\w+)?\s*$", "", seen), seen.split(",")[0]]
        for piece in said if whole else []:
            bits = re.findall(r"\S", piece.strip(" .'’‘"))
            m = re.search(r"\s*".join(map(re.escape, bits)), whole) if len(bits) > 1 or bits and bits[0].isdigit() or bits and p.get("dikhe") != piece else None
            if m and re.search(r"[=\d()/×−+]|[₀-₉]", piece):
                end = m.end()
                while whole[:end].count("(") > whole[:end].count(")") and ")" in whole[end:]:
                    end = whole.index(")", end) + 1
                p = dict(p, tak=whole[:end].rstrip(" ,"), kriya="dikhna", dikhe="")
                break
        out.append(p)
    return out


def khol_do(world: dict, pal: list, text: str) -> list:
    """The moments of a line with those opened that hold several on their own words: "Δt = 2.0 s, 1.0 s, 0.5 s, 0.1 s aur 0.01 s" is
    a bar that steps through each number as it is said; "doosra t₁, teesra t₂ chamke" is one column and then the other."""
    out = []
    for p in pal:
        card = world[p["cheez"]]["card"]["id"] if p.get("cheez") in world else ""
        want = soch.numbers(f"{p.get('tak') or ''} ")
        if card in ("naap.patti", *CHORDS) and p.get("kriya") == "roop badalna" and len(want) == 1:
            said = [(m.group(0), float(m.group(1))) for m in re.finditer(rf"(\d+(?:\.\d+)?)\s*{re.escape(want[0][1])}(?![\w/])", text)]
            at = next((i for i, (w, _) in enumerate(said) if w in str(p.get("shabd"))), -1)
            steps = said[at:] if at >= 0 else []
            values = [v for _, v in steps]
            if len(steps) > 2 and values[-1] == float(want[0][0]) and (values == sorted(values) or values == sorted(values, reverse=True)):
                out += [dict(p, shabd=p["shabd"] if i == 0 else w, tak=f"Δt = {w}", dikhe=p.get("dikhe") if i == 0 else "") for i, (w, _) in enumerate(steps)]
                continue
        steps = [(a, b) for a, b in JODE.findall(str(p.get("dikhe") or ""))] if card == "naap.ank" and not p.get("tak") else []
        if len(steps) == 2 and not re.search(r"(?i)\bsaath", str(p.get("dikhe"))) and all(w in str(p.get("shabd")) for w, _ in steps):      # "v₁ = +2, 2 s par v₂ = +1": one, and at its own word the other
            out += [dict(p, shabd=w, tak={"naam": w, "maan": float(v.replace("−", "-").replace("+", ""))}, dikhe="", kriya="dikhna" if i == 0 else "ginna") for i, (w, v) in enumerate(steps)]
            continue
        named_t = JODE.findall(str(p.get("dikhe") or "")) if card == "naap.ghadi" and not p.get("tak") else []
        if len(named_t) == 2 and all(w in str(p.get("shabd")) for w, _ in named_t):      # "ghadi par t₁ = 1 s, t₂ = 2 s"
            out += [dict(p, shabd=w, tak={"naam": w, "pal": float(v.replace("−", "-").replace("+", ""))}, dikhe="", kriya="dikhna" if i == 0 else "ginna") for i, (w, v) in enumerate(named_t)]
            continue
        both = [f"{float(v):.10g} {u}" for v, u in soch.numbers(f"{p.get('dikhe') or ''} ") if u == "s"] if card == "naap.ghadi" and not p.get("tak") else []
        parts = re.split(r"\s+aur\s+", str(p.get("shabd") or ""))
        base = lambda k: re.sub(r"\s+\(?(?:[A-Z]|[a-d]|\d)\)?$", "", k)
        kin = [k for k, x in world.items() if card == "naap.ghadi" and x["card"]["id"] == card and base(k) == base(str(p.get("cheez")))]
        if len(both) == 2 and len(kin) == 2 and SAB.search(str(p.get("dikhe") or "")):      # "dono ghadiyaan: 6 s aur 3 s": each its own
            out += [dict(p, cheez=k, tak=t, dikhe="") for k, t in zip(kin, both)]
            continue
        if len(both) == 2 and len(parts) == 2:           # "t₁ aur t₂" of a clock: 1 s, and then 2 s
            out += [dict(p, shabd=w, tak=t, dikhe="", kriya=p.get("kriya") if i == 0 else "ginna") for i, (w, t) in enumerate(zip(parts, both))]
            continue
        if card == "naap.talika" and p.get("kriya") == "chamakna":
            heads = _heads(world[p["cheez"]]["maan"])
            alone = lambda h, t: re.search(rf"(?<![\w(/]){re.escape(h)}(?![\w/)])", str(t or ""))      # t₁, and not the one in x(t₁)
            named = [h for h in heads if alone(h, p.get("dikhe")) and alone(h, p.get("shabd"))]
            if len(named) > 1:
                out += [dict(p, shabd=h, dikhe=f"{h} column chamke") for h in named]
                continue
        out.append(p)
    return out


JODE = re.compile(r"([a-zA-Z][₀-₉]+)\s*=\s*([+−-]?\d+(?:\.\d+)?)")      # "v₁ = +2"
NAHI = re.compile(r"(?i)\b(?:nahi|na|bina|bagair|mit\w*|hat\w*|gayab|jaisa|jaisi|alag|pichhl\w+|jagah)\b")


def _apni_ikai(world: dict, k: str) -> str:
    """The unit a thing's own value is in: seconds of a clock, metres of a dot on a line in metres; "" when it names none."""
    x = world[k]
    on = (world.get(x["par"]) or {"maan": {}})["maan"]
    name = on.get("naam") if "x_naam" not in on else on["y_naam" if x["card"]["id"] == "naap.leti" else "x_naam"]
    return "s" if x["card"]["id"] == "naap.ghadi" else str(x["maan"].get("ikai") or "") if x["card"]["id"] in ("naap.ank", "naap.meter", "naap.teer") else (re.findall(r"\(([^)]*)\)", str(name or "")) or [""])[-1]


def saath_laao(world: dict, pal: list) -> list:
    """The moments of a line with the other listed things that a moment's own words show: "gend chhooti, ghadi chalu" of the ball is
    the clock's moment too, at the value said beside its name. Until 28 December 2026 such a line was only sent back."""
    said, out = set(), []
    for p in pal:
        out.append(p)
        said.add(p.get("cheez"))
        if p.get("cheez") not in world or p.get("kriya") == "mitna":
            continue
        for part in re.split(r"[,;]|\s+aur\s+", str(p.get("dikhe") or "")):
            plain = f" {sawaal._plain(part)} "
            for k in sorted(world, key=len, reverse=True):
                x, qs = world[k], soch.numbers(f"{part} ")
                jagah_ = bool(re.search(rf" {re.escape(sawaal._plain(k))} (?:ke |ki )?(?:paas|upar|neeche|saath|par|peeche|aage) ", plain))      # "gend ke paas: v = +2 m s⁻¹": where the words stand, not what goes to 2 (2.3c line 4 took the ball to 2 m and the clock to 5.24 s)
                mine = _apni_ikai(world, k)
                goes = len(qs) == 1 and qs[0][1] and x["card"]["id"] in VALUE and k != p.get("cheez") and not jagah_ and (not mine or soch._same(qs[0], (qs[0][0], mine)))      # "ghadi 2 s, speed 2 m s⁻¹" of the speed: the clock goes to 2 s, though it stands there already
                if (k in said or x["maan"].get("dikhe")) and not (goes and k not in {q.get("cheez") for q in pal}) or len(k) < 3 or f" {sawaal._plain(k)} " not in plain or NAHI.search(part) or x["card"]["id"] in ("naap.board", "naap.talika"):
                    continue
                said.add(k)
                out.append({"shabd": p["shabd"], "cheez": k, "kriya": "dikhna", "dikhe": "" if jagah_ else part.strip(), **({"tak": f"{float(qs[0][0]):.10g} {qs[0][1]}"} if goes else {})})
                span = SE_TAK.search(part) if x["card"]["id"] in VALUE and not goes else None
                if span and len(qs) == 2:                # "ghadi 1 s se 2 s"
                    out[-1].update(kriya="aana-jaana", se=f"{float(qs[0][0]):.10g} {qs[0][1]}", tak=f"{float(qs[1][0]):.10g} {qs[1][1]}", dikhe="")
        for noun, card in SAATHI_KA.items():
            m = re.search(rf"(?i)\b{noun}\b(?!-)", str(p.get("dikhe") or ""))
            its = [k for k, x in world.items() if x["card"]["id"] == card]
            if not m or world[p["cheez"]]["card"]["id"] == card or len(its) != 1 or its[0] in said | {q.get("cheez") for q in pal} or world[its[0]]["maan"].get("dikhe") or NAHI.search(str(p.get("dikhe"))):
                continue
            part = next(q for q in re.split(r"[,;]|\s+aur\s+", str(p["dikhe"])) if re.search(rf"(?i)\b{noun}\b", q))
            unit = _apni_ikai(world, its[0])
            qs = [q for q in soch.numbers(f"{part} ") if unit and soch._same(q, (q[0], unit))] or ([(0.0, unit)] if unit and re.search(r"(?<![\d.])0\s+par\b", part) else [])
            said.add(its[0])
            out.append({"shabd": p["shabd"], "cheez": its[0], "kriya": "dikhna", "dikhe": "", **({"tak": f"{float(qs[0][0]):.10g} {unit}"} if len(qs) == 1 and card in VALUE else {})})
        for noun, v, unit in re.findall(r"(?i)\b(teer|patti)\s+([+−-]?\d+(?:\.\d+)?)\s*(m/s²|m/s|km|cm|m|s)(?![\w/])(?!\s+se\b)", str(p.get("dikhe") or "")):      # "teer 100 m se 120 m tak" is no arrow of 100 m
            its = [k for k, x in world.items() if x["card"]["id"] == {"teer": "naap.teer", "patti": "naap.patti"}[noun.lower()] and _apni_ikai(world, k) == unit or x["card"]["id"] == "naap.patti" and noun.lower() == "patti" and str(x["maan"].get("ikai")) == unit]
            if len(its) == 1 and len(set(_palon(p.get("dikhe")))) < 2:      # "1 s par teer 10 m/s, 2 s par 0": what it is on the way, not where it goes
                own_ = {"maan": float(v.replace("−", "-"))} if noun.lower() == "teer" else {"lambai": float(v.replace("−", "-"))}
                if its[0] == p.get("cheez"):
                    out[-1] = dict(p, tak=own_, dikhe="")
                else:
                    out.append({"shabd": p["shabd"], "cheez": its[0], "kriya": "dikhna", "tak": own_, "dikhe": ""})
        clocks = [k for k, x in world.items() if x["card"]["id"] == "naap.ghadi"]
        when = {v for v, u in soch.numbers(f"{p.get('dikhe') or ''} ") if u == "s"}
        if len(clocks) == 1 and clocks[0] not in said | {q.get("cheez") for q in pal} and len(when) == 1 and re.search(r"(?i)\bs\s+mein\b", str(p.get("dikhe") or "")) and world[p["cheez"]]["card"]["id"] == "naap.ank":      # "1 s mein v −3 se −2": the clock beside it goes that second
            said.add(clocks[0])
            out.append({"shabd": p["shabd"], "cheez": clocks[0], "kriya": "aana-jaana", "se": "0 s", "tak": f"{float(next(iter(when))):.10g} s", "dikhe": ""})
    return out


SAATHI_KA = {"ghadi": "naap.ghadi", "gaadi": "naap.gaadi", "patti": "naap.patti", "speedometer": "naap.meter"}


def pattiyan(world: dict, p: dict, text: str) -> list:
    """The bars of one number line spoken of together: "chaar pattiyan ek-ek karke: 10 m, 20 m, 34 m, 50 m" is each on its own number,
    "pehli aur aakhri patti chamkein" those two, "pattiyon ke sire" all of them."""
    its, seen = world.get(p.get("cheez")) or {"card": {}}, str(p.get("dikhe") or "")
    if its["card"].get("id") != "naap.patti" or its["jod"] or re.search(r" gap \d+$", str(p.get("cheez"))) or p.get("kriya") == "mitna":
        return [p]
    bars = [k for k, x in world.items() if x["card"]["id"] == "naap.patti" and x["par"] == its["par"] and not x["jod"] and not re.search(r" gap \d+$", k)]
    if len(bars) < 2 or not re.search(r"(?i)\bpatti(?:yan|yaan|yon)?\b", seen):
        return [p]
    unit = str(its["maan"].get("ikai") or "")
    said = [abs(float(v)) for v, u in soch.numbers(f"{seen} ") if u == unit]
    by = {v: k for v in dict.fromkeys(said) for k in bars if abs(abs(float(world[k]["maan"]["lambai"])) - v) < 1e-9}
    one = {k: v for k, v in p.items() if k not in ("tak", "se")}
    if len(set(by.values())) > 1 and len(by) == len(set(said)):
        word = lambda v: next((w for w in (f"{v:g} {unit}", f"{v:g}") if soch_film.soch_place(str(p.get("shabd")), w) >= 0), p.get("shabd"))
        return [dict(one, cheez=k, shabd=word(v), kriya="dikhna" if p.get("kriya") in ("ginna", "bharna-khaali", "judna") else p.get("kriya"), dikhe="") for v, k in by.items()]
    beside = re.search(rf"(\d+(?:\.\d+)?)\s*{re.escape(unit)}\s+wali\s+patti", seen) if unit else None
    other = next((k for k in bars if beside and k != p["cheez"] and abs(abs(float(world[k]["maan"]["lambai"])) - float(beside.group(1))) < 1e-9), "")
    if other:                                            # "40 m wali patti ka chautha hissa": that one stands beside it
        return [dict(one, cheez=other, kriya="dikhna", dikhe=""), p]
    picks = [_kaunsa(m.group(0) + " patti", "patti", len(bars)) for m in re.finditer(rf"(?i)\b(?:{'|'.join(KRAM)}|aakhri)\w*", seen)]
    chosen = [bars[i - 1] for i in dict.fromkeys(picks) if 0 < i <= len(bars)]
    if len(chosen) < 2 and re.search(r"(?i)\bpatti(?:yan|yaan|yon)\b", seen) and p.get("kriya") in ("chamakna", "bas dikhana"):
        chosen = [k for k in bars if world[k]["maan"].get("dikhe")]
    return [dict(one, cheez=k, dikhe=seen if i == len(chosen) - 1 else "") for i, k in enumerate(chosen)] if len(chosen) > 1 else [p]


def dabbe(world: dict, pal: list, text: str) -> list:
    """"paanchon dabbe ek-ek karke apne shabd par chamkein" is each box on its own word; "v₀, v aur a ke dabbe bharein" those three."""
    out, sab_ = [], re.compile(r"(?i)\b(paanch(?:on)?|chaar(?:on)?|teen(?:on?)?|saar[ei]|sab(?:hi)?)\s+(?:dabb|khaan)\w*")
    for p in pal:
        seen = str(p.get("dikhe") or "")
        boxes = {k: str(x["maan"].get("naam") or "") or k.split(" ")[0] for k, x in world.items() if x["card"]["id"] == "naap.dabba"}
        many = re.search(r"(?i)\b(?:dabbe|dabbon|khaane|khaanon)\b", seen) and p.get("cheez") in boxes and len(boxes) > 1 and p.get("kriya") != "mitna"
        kind = world[p["cheez"]] if p.get("cheez") in world else None
        if kind and kind["card"]["id"] in ("naap.bindu", "naap.nishan") and p.get("kriya") in ("dikhna", "chamakna", "judna", "bas dikhana") and not p.get("tak") and seen.count(",") > 1:      # "1, 3, 5, 7 ek-ek karke chamkein" of the dots that carry those numbers
            boxes = {k: str(x["maan"].get("naam") or "") for k, x in world.items() if x["card"]["id"] == kind["card"]["id"] and x["par"] == kind["par"] and str(x["maan"].get("naam") or "")}
            many = len(boxes) > 1
        named = [k for k, w in boxes.items() if many and w and re.search(rf"(?<![\w₀-₉]){re.escape(w)}(?![\w₀-₉])", f"{seen} {p.get('shabd')}")]
        if many and kind and kind["card"]["id"] == "naap.dabba" and sab_.search(seen) and maang.GINTI.get(sab_.search(seen).group(1).lower(), len(boxes)) == len(boxes):      # "paanchon khaanon se": every one, though a letter of the line is the name of two
            named = list(boxes)
        named = named or ([k for k in boxes] if many and maang.ginti(seen) and maang.ginti(seen)[0][0] == len(boxes) else [])
        if len(named) < 2:
            out.append(p)
            continue
        for k in sorted(named, key=lambda k: soch_film.soch_place(text, boxes[k]) if re.search(rf"(?<![\w₀-₉]){re.escape(boxes[k])}(?![\w₀-₉])", str(p.get("shabd"))) else 0):
            own = re.search(rf"(?<![\w₀-₉]){re.escape(boxes[k])}(?![\w₀-₉])", str(p.get("shabd") or ""))
            out.append({**{q: v for q, v in p.items() if q not in ("tak", "se")}, "cheez": k, "shabd": boxes[k] if own else p.get("shabd"), "kriya": ("chamakna" if world[k]["maan"].get("dikhe") else "dikhna") if p.get("kriya") in ("ginna", "bharna-khaali") else p.get("kriya"), "dikhe": ""})
        its_label = re.search(r"(?i)\blabel\s*:\s*([^,;]{2,40})\s*$", seen)
        if its_label:                                    # "1, 3, 5 ek saath chamkein, label: odd numbers": said of all, and written once
            out[-1]["dikhe"] = its_label.group(0)
    return [q for p in out for q in pattiyan(world, p, text)]


DOOSRA = re.compile(r"(?i)^(?:doosr[aie]|dusr[aie])\s+")


def _bina_ank(k: str) -> str:
    """A thing's name without its letter: "Ghadi A" and "Ghadi B" are both a "Ghadi"."""
    return re.sub(r"\s+\(?(?:[A-Z]|[a-d]|\d)\)?$", "", k)


def saathi(world: dict, name: str, one: dict) -> tuple:
    """(the thing that is meant, the others that come with it) when one name stands for two things of a kind on one scale: "zero se −v₀ aur −v
    tak ke teer" is the arrow named −v₀ and the one named −v; "doosri taraf ... daayein tangent" is the second tangent."""
    text = f"{one.get('shabd') or ''} {one.get('dikhe') or ''}"
    kin = [k for k, x in world.items() if k != name and x["par"] == world[name]["par"] and not x["maan"].get("dikhe") and not re.search(r" gap \d+$", k) and
           (DOOSRA.sub("", k).lower() == name.lower() or k.lower().startswith(f"{name.lower()} "))]
    two = next((k for k in kin if DOOSRA.search(k)), "")
    base = _bina_ank
    dots = world[name]["card"]["id"] in ("naap.bindu", "naap.nishan") and not re.search(rf"(?i)\b(?:chaaron?|teenon?|teen|donon?|sab|sabhi)\s+(?:\S+\s+)?(?:points?|bindu|dots?|nishaan|sire?|gole|{re.escape(base(name))})\b", text)      # "base dono saath badhein" of B is not of A, C and O (2.4b line 33)
    if base(name) != name and SAB.search(text) and not dots and not re.search(r" gap \d+$", name):          # "dono ghadiyaan": Ghadi A and Ghadi B
        return name, [k for k, x in world.items() if k != name and x["par"] == world[name]["par"] and x["card"] is world[name]["card"] and base(k) == base(name)]
    if world[name]["card"]["id"] == "naap.dabba" and not DOOSRA.search(name) and world[name]["maan"].get("dikhe") and re.search(r"(?i)\bdoosr\w+\s+(?:dabb\w*|card|box)", text):      # "doosra dabba: distance = poora raasta": the other box, not this one written over (2.3h line 8)
        rest = [k for k, x in world.items() if k != name and x["card"]["id"] == "naap.dabba"]
        return next((k for k in rest if not world[k]["maan"].get("dikhe")), rest[0] if rest else name), []
    if world[name]["card"]["id"] == "naap.kshetra" and re.search(r"(?i)\b(?:dono|sab|saare|teeno)\s+(?:hiss\w*|area|rectangle)", text):
        return name, [k for k, x in world.items() if k != name and x["card"]["id"] == "naap.kshetra" and x["par"] == world[name]["par"] and x["maan"].get("dikhe")]
    if world[name]["card"]["id"] == "naap.kshetra":      # "+12 aur −6 chamkein": the area that comes to 6 too
        kul = lambda k: abs(vastu.env_of(world[k]["card"], world[k]["maan"], vastu._chain(world, world[k])[3])["kul"])
        qs = {abs(float(v)) for v, _ in soch.ank(f"{one.get('dikhe') or ''} ")}
        return name, [k for k, x in world.items() if k != name and x["card"]["id"] == "naap.kshetra" and x["par"] == world[name]["par"] and any(q and abs(kul(k) - q) < 1e-6 for q in qs)] if one.get("kriya") in ("chamakna", "bas dikhana") else []
    if two and world[name]["maan"].get("dikhe") and re.search(r"(?i)\b(?:doosr\w+|daayein|agl[aie])\b", text) and not re.search(r"(?i)\bdono\b", text):
        return two, []
    if world[name]["card"]["id"] == "naap.patti" and "+" in str(one.get("shabd") or "") and one.get("kriya") != "mitna":      # "4 + 40 = 44 m": both bars stand there while they are added (2.4 l line 35: the bar of the 40 m had gone)
        parts = {float(v) for v in re.findall(r"\d+(?:\.\d+)?", str(one["shabd"]))}
        long_ = lambda k: round(abs(float(world[k]["maan"]["lambai"])), 6)
        kin += [k for k, x in world.items() if k not in kin and k != name and x["card"]["id"] == "naap.patti" and x["par"] == world[name]["par"] and long_(k) in parts and long_(name) in parts and long_(k) != long_(name)]
        return name, [k for k in kin if long_(k) in parts]
    if world[name]["card"]["id"] in ("naap.bindu", "naap.nishan", "naap.teer") and one.get("kriya") in ("dikhna", "chamakna", "bas dikhana", "judna"):      # "v₀ aur v ke bindu" is two dots, and the form gives the moment to the first of them (2.4 c line 16: the last velocity was nowhere, and its middle was looked for)
        naam_ = lambda k: re.escape(str(world[k]["maan"].get("naam") or "~"))
        kin += [k for k, x in world.items() if k not in kin and k != name and x["card"] is world[name]["card"] and x["par"] == world[name]["par"] and
                any(re.search(rf"(?<![\w₀-₉|]){p}\s+aur\s+{q}\s+ke\s+(?:dono\s+)?(?:bindu|points?|dots?|nishaan|teer)\b", text) for p, q in ((naam_(name), naam_(k)), (naam_(k), naam_(name))))]
    said = lambda k: (lambda w: w and re.search(rf"(?<![\w₀-₉|]){re.escape(w)}(?![\w₀-₉])", text))(str(world[k]["maan"].get("naam") or ""))
    return name, [k for k in kin if said(k) or k == two and re.search(r"(?i)\b(?:do|dono)\b", text)] if one.get("kriya") != "mitna" else []


LENS = re.compile(r"(?i)\b(?:lens|magnif\w*|aavardhak)\b")


def paas_jao(world: dict, rows: list, k: int) -> list:
    """The moments of a line that says "zoom karte jao" when a line after it says how far ("100 guna zoom"): this one goes the
    first part of that way (the root of it), to the thing it names. A lens the form asks for is that going nearer: where it
    stops is ringed. The row's moments as they are, when it is no such line (2.2d line 12)."""
    row = rows[k]
    pal = [p for p in row.get("pal") or []]
    far = next((float(ZOOM.search(str(p["tak"])).group(1)) for r in rows[k + 1:k + 3] for p in r.get("pal") or [] if ZOOM.search(str(p.get("tak") or ""))), 0)
    near = next((p for p in pal if not p.get("tak") and p.get("cheez") in world and re.search(r"(?i)\bzoom\b", f"{p.get('shabd')} {p.get('dikhe')}")
                 and p.get("kriya") != "mitna"), None)
    if not near or far < 4 or any(ZOOM.search(str(p.get("tak") or "")) for p in pal):
        return pal
    dot = lambda p: next((c for c, x in world.items() if x["card"]["id"] == "naap.bindu" and _bola_naam(world, c, f"{p.get('shabd')} {p.get('dikhe')}")), "")
    times = float(f"{far ** 0.5:.1g}")
    out = []
    for p in pal:
        if p is near:
            p = dict(p, kriya="roop badalna", tak={"zoom": times, **({"par": dot(p)} if dot(p) else {})})
        elif LENS.search(str(p.get("cheez"))) and dot(p):
            p = dict(p, cheez=dot(p), kriya="chamakna")
        out.append(p)
    return out


GOL = re.compile(r"(?i)\bgol\b|\bsmooth\b|\bcurve\s+ban\w*|\bmudt\w+|\bdhalaan\b|\bdheere\s+(?:se\s+)?(?:ut[ar]|badal|gir|ghat|badh|chadh)\w*")
NUKILA = re.compile(r"(?i)\bkink\b|\bnukil\w*|\bsharp\b|\btez\s+dhaar")


def gol_kone(world: dict, pal: list) -> list:
    """A line with a corner or a step that is to become round ("corner gol ho jaaye", "kadam 1 se 0 tak dheere utre"): it bends there, a tenth of the graph wide, its sharp way stays faint behind it, and the dot that named
    the corner goes. Where it is round already, that bend is lit; when the sharp one is spoken of again, it is sharp again (2.3 j lines 16 to 25: a corner stood under the word SMOOTH)."""
    def lakeer(c):
        return c in world and world[c]["card"]["id"] == "naap.tukde" and bool(world[c]["par"]) and int(float(world[c]["maan"].get("kone") or 0)) > 2
    def mod(c):                                          # where it bends, and how wide
        at = [q for q in soch_film._kone({**world[c]["maan"], "gol": 0})]
        on = world[world[c]["par"]]["maan"]
        far = [b[0] - a[0] for a, b in zip(at, at[1:]) if b[0] > a[0]]
        return sorted({q[0] for q in at[1:-1]}), round(min(0.1 * (float(on["x_tak"]) - float(on["x_se"])), 0.45 * min(far or [0])), 4), at[-1][0]
    out, gol = [], {c: float(x["maan"].get("gol") or 0) for c, x in world.items() if lakeer(c)}
    for p in pal:
        c, says = p.get("cheez"), f"{p.get('dikhe') or ''} {p.get('tak') if isinstance(p.get('tak'), str) else ''}"
        if lakeer(c) and p.get("kriya") != "mitna" and GOL.search(says) and not NUKILA.search(says):
            at, wide, end = mod(c)
            if at and wide > 0:
                if gol[c]:                               # round already: the bend is what is meant
                    out.append({**{k: v for k, v in p.items() if k not in ("tak", "se")}, "kriya": "chamakna", "tak": {"r_se": round(at[0] - gol[c], 4), "r_tak": round(at[0] + gol[c], 4), "roshan": 1}})
                    continue
                gol[c] = wide
                out += [{"shabd": p.get("shabd"), "cheez": k, "kriya": "mitna"} for k, x in world.items() if x["par"] == world[c]["par"] and x["card"]["id"] == "naap.bindu" and (x["maan"].get("dikhe") or any(q.get("cheez") == k for q in out)) and any(abs(float(x["maan"]["maan"]) - a) < 1e-6 for a in at)]
                out.append({**{k: v for k, v in p.items() if k != "se"}, "kriya": "roop badalna", "tak": {"gol": wide, "tak": end}})
                continue
        if c in world and world[c]["card"]["id"] == "naap.bindu" and p.get("kriya") != "mitna":      # the corner itself is pointed at: then it is one
            for k in [k for k, g in gol.items() if g and world[k]["par"] == world[c]["par"] and any(abs(float(world[c]["maan"]["maan"]) - a) < 1e-6 for a in mod(k)[0])]:
                gol[k] = 0
                out.append({"shabd": p.get("shabd"), "cheez": k, "kriya": "roop badalna", "tak": {"gol": 0}})
        out.append(p)
    return out


SCALE_BADLA = re.compile(r"(?i)\b(?:axis|axes|scale)\b[^;]*\b(?:khinch|phail|chaud|sikud|sikod|badl|guna)\w*")


def scale_badle(world: dict, pal: list, khinchi: set) -> list:
    """"Graph ka scale badlo toh angle badal jaata hai, par velocity wahi": the axis along is drawn in, its numbers as they were: the line stands steeper and no value on it has changed.
    It is the graph that the line spoken of stands on. ``khinchi`` keeps it: as the next line begins it is as wide as it was."""
    out = []
    for p in pal:
        c = p.get("cheez")
        if c in world and world[c]["card"]["id"] == "naap.graph" and p.get("kriya") == "roop badalna" and SCALE_BADLA.search(f"{p.get('dikhe') or ''} ; {p.get('tak') if isinstance(p.get('tak'), str) else ''} ; {p.get('shabd') or ''}"):
            on = {world[q["cheez"]]["par"] for q in pal if q.get("cheez") in world and world[q["cheez"]]["card"]["id"] in kiski.VAKRA}
            c = next(iter(on)) if len(on) == 1 and c not in on else c
            khinchi.add(c)
            p = {**{k: v for k, v in p.items() if k not in ("tak", "se")}, "cheez": c, "tak": {"khinch": 0.55}}
        out.append(p)
    return out


def naam_pehle(world: dict, pal: list, text: str) -> list:
    """An arrow listed as "a = −g", with its number, that first comes under the label "g": it has that name alone, and its whole name and number when a line says them. "a = −g = −9.8 m/s²" stood there
    while the voice only said that gravity is always downward, and nothing was left to come when it drew that from it (2.4 i lines 3 and 4)."""
    out = []
    for p in pal:
        c = p.get("cheez")
        if c not in world or world[c]["card"]["id"] != "naap.teer" or p.get("kriya") in ("mitna", "aana-jaana"):
            out.append(p)
            continue
        label, m = maang.likhe(str(p.get("dikhe") or "")).strip(), world[c]["maan"]
        own, later = str(m.get("naam") or ""), world[c].get("poora_naam")
        said = any(abs(abs(v) - abs(float(m["maan"]))) < 1e-9 for v, _ in soch.numbers(f"{text} "))
        if not later and not m.get("dikhe") and "=" in own and float(m.get("ank") or 0) and not said and re.fullmatch(r"[^\W\d_][₀-₉]?", label) and re.search(rf"(?<!\w){re.escape(label)}(?!\w)", own):
            world[c]["poora_naam"] = {"naam": own, "ank": 1}
            p = dict(p, tak=dict(p["tak"] if isinstance(p.get("tak"), dict) else {}, naam=label, ank=0))
        elif later and (said or "=" in label):
            p = dict(p, kriya="chamakna", tak=world[c].pop("poora_naam"))
        out.append(p)
    return out


KONA = re.compile(r"(?i)\b(?:corner|kink|nukil\w*|kona|kone|mod)\b")
HISSE = re.compile(r"(?i)(?<![\w.₀-₉])(\d+(?:\.\d+)?|[a-z][₀-₉]+|[PQT])\s*(?:s\s+)?se\s+(\d+(?:\.\d+)?|[a-z][₀-₉]+|[PQT])\s*(?:s\s+)?(?:ka|tak\s+ka|wala)\s+hiss\w*")
IS_PAAR = re.compile(r"(?<![\w.₀-₉])(\d+(?:\.\d+)?|[a-zA-Z][₀-₉]+|[A-Z])\s*(?:(?!se\b|ke\b)[^\s\d,;]{1,10}\s+)?(?:(se)\s+[Pp]ehle|ke\s+([Bb]aad))\b")
CHAAL_KA = (("tika", r"samtal|sapaat|plateau|tik[ai]\s+hu[ai]"), ("chadhta", r"chadht\w+|badht\w+|upar\s+jaata"), ("girta", r"girt\w+|ghatt\w+|utart\w+|neeche\s+jaata"))      # "samtal hissa", "girta hissa": by how the line goes there


def _chaal_ka(at, lo: float, hi: float, text: str) -> tuple | None:
    """The one stretch of a curve that is level, rises or falls, as the words say it; None when it has no such stretch or two."""
    how = next((k for k, rx in CHAAL_KA if re.search(rf"(?i)\b(?:{rx})\s+(?:\S+\s+)?hiss", text)), "")
    if not how:
        return None
    n = 240
    xs = [lo + (hi - lo) * i / n for i in range(n + 1)]
    ys = [at(x) for x in xs]
    small = 2e-3 * max(max(ys) - min(ys), 1e-9)
    kind = ["tika" if abs(b - a) <= small else "chadhta" if b > a else "girta" for a, b in zip(ys, ys[1:])]
    runs, i = [], 0
    while i < n:
        j = i
        while j < n and kind[j] == kind[i]:
            j += 1
        if kind[i] == how and j - i > n * 0.06:
            runs.append((xs[i], xs[j]))
        i = j
    return runs[0] if len(runs) == 1 else None


AADHA = re.compile(r"(?i)\b(baay\w+|pehl\w+|shuru\s+ka|daay\w+|aakhri|doosr\w+)\s+hiss")


RAASTE_KA = re.compile(r"(?i)\b([A-Z][₀-₉'′]?)(?:\s+ki\s+(?:oonchai|unchai|height|jagah))?\s+se\s+([A-Z][₀-₉'′]?)(?:\s+ki\s+(?:oonchai|unchai|height|jagah))?\s+(?:tak\s+)?(?:(?:ka|ki|ke|wala|wale|wali)\s+)?(?:hiss\w+|tukd\w+)")


def _raaste_ka_hissa(world: dict, naam: str, text: str) -> tuple | None:
    """The part of a way that a moment means, from which moment to which: "A se B ka hissa" is from A up to B, "B se A ki oonchai ka hissa" from
    the top to A's height again, "A se C ka hissa" from the last time it is at A. None when its two ends are not marks of its line."""
    m, par, knots = RAASTE_KA.search(text), world[naam]["par"], (world[naam].get("taar") or {}).get("ty")
    if not m or not par or not knots or world[par]["card"]["id"] != "naap.rekha":
        return None
    high = [next((float(x["maan"]["maan"]) for x in world.values() if x["par"] == par and x["card"]["id"] in ("naap.nishan", "naap.bindu") and str(x["maan"].get("naam") or "").strip() == w), None) for w in m.groups()]
    if None in high:
        return None
    ways = [(b - a, a, b) for a in vastu.kab(knots, high[0]) for b in vastu.kab(knots, high[1]) if b - a > 1e-6]
    return (round(min(ways)[1], 6), round(min(ways)[2], 6)) if ways else None


def raaste_ki_baat(world: dict, pal: list) -> list:
    """A moment on another thing that also speaks of a part of the way ("A ki oonchai ki lakeer chamke; A se C ka hissa alag rang, label: 1 s aur"):
    that part is a moment of the way, on the same word, with its own words; they had stood by the mark A (2.4 h line 9)."""
    out = []
    for one in pal:
        bits = [b.strip() for b in str(one.get("dikhe") or "").split(";")]
        mine = [b for b in bits if RAASTE_KA.search(b)]
        way = next((k for k, x in world.items() if x["card"]["id"] == "naap.raasta" and one.get("cheez") in world and x["par"] and x["par"] in (world[one["cheez"]]["par"], one["cheez"])), "")
        if not (len(mine) == 1 and len(bits) > 1 and way and way != one.get("cheez") and _raaste_ka_hissa(world, way, mine[0])):
            out.append(one)
            continue
        out += [dict(one, dikhe="; ".join(b for b in bits if b != mine[0])), {"shabd": one.get("shabd"), "cheez": way, "kriya": "chamakna", "dikhe": mine[0]}]
    return out


def _hissa(world: dict, naam: str, text: str) -> tuple | None:
    """The part of a drawn line that a moment means, (from, to) along its graph: "0 se t₁ ka hissa", "t₁ ke baad", "daayan hissa". A name is the
    value of the dot or the dashed line that carries it on that graph; None when no part is named, or it is nowhere."""
    maan, par = world[naam]["maan"], world[naam]["par"]
    if not par:
        return None
    if world[naam]["card"]["id"] == "naap.raasta":
        return _raaste_ka_hissa(world, naam, text)
    kone = soch_film._kone(maan) if world[naam]["card"]["id"] == "naap.tukde" else []
    lo, hi = (kone[0][0], min(kone[-1][0], float(maan["tak"]))) if kone else (float(maan["se"]), float(maan["tak"]))
    def at(word):
        if re.fullmatch(r"\d+(?:\.\d+)?", word):
            return float(word)
        return next((float(x["maan"]["maan"]) for x in world.values() if x["par"] == par and x["card"]["id"] in ("naap.bindu", "naap.khadi") and str(x["maan"].get("naam") or "").split(" ")[0] == word), None)
    m, one, half = HISSE.search(text), IS_PAAR.search(text), AADHA.search(text)
    line_at = vastu.taar(world[naam]["taar"]["ty"]) if maan.get("dhaaga") else None
    chaal = _chaal_ka(line_at, lo, hi, text) if line_at and not m else None
    if chaal:
        return round(chaal[0], 6), round(chaal[1], 6)
    if m:
        a, b = at(m.group(1)), at(m.group(2))
    elif one:
        mid = at(one.group(1))
        a, b = (lo, mid) if one.group(2) else (mid, hi)
    elif half:
        y = vastu.taar(world[naam]["taar"]["ty"]) if maan.get("dhaaga") else (lambda t: sum(float(maan[k]) * t ** i for i, k in enumerate("abcd"))) if not kone else (lambda t: next((p[1] + (q[1] - p[1]) * (t - p[0]) / (q[0] - p[0]) for p, q in zip(kone, kone[1:]) if p[0] <= t <= q[0] and q[0] > p[0]), 0.0))
        steps = [lo + (hi - lo) * i / 400 for i in range(401)]
        cut = next((t for s, t in zip(steps, steps[1:]) if y(s) * y(t) < 0 or y(t) == 0 and lo < t < hi), (lo + hi) / 2)      # its two parts are over and under the axis, or its two halves
        own = str(maan.get("naam") or "")
        if own and re.search(rf"{re.escape(own)}\s*(?:,|aur\b)", text[:half.start()]):      # "(b) aur (d) ka pehla hissa": all of (b), the first part of (d)
            return None
        a, b = (lo, cut) if re.match(r"(?i)baay|pehl|shuru", half.group(1)) else (cut, hi)
    else:
        return None
    if a is None or b is None or not lo - 1e-9 <= a < b <= hi + 1e-9 or b - a > 0.98 * (hi - lo):
        return None
    return round(a, 10), round(b, 10)


def jhuka(maan: dict, dikhe: str, listed: dict) -> dict:
    """How a straight line lies by the form's own word: "seedhi horizontal line", "neeche girti", "upar chadhti". {} when it already
    lies so, or nothing is said ("jo badalta hi nahi" stood under a rising line, 2.2e line 24). ``listed``: how steep it is."""
    a, b = float(maan["y1"]), float(maan["y2"])
    if re.search(r"(?i)\bhorizontal\b|\bleti\b", dikhe):
        return {} if a == b else {"y1": (a + b) / 2, "y2": (a + b) / 2}
    down, up = re.search(r"(?i)\bneeche\s+(?:gir|jaat|utar)", dikhe), re.search(r"(?i)\bupar\s+(?:chadh|jaat|uth)", dikhe)
    low, high = sorted((float(listed["y1"]), float(listed["y2"])))
    if down and not up and a <= b:
        return {"y1": high, "y2": low}
    if up and not down and a >= b:
        return {"y1": low, "y2": high}
    return {}


PAL_PAR = re.compile(r"(?i)\bt\s*=\s*(\d+(?:\.\d+)?)(?:\s*s)?\s+(?:par|ka|ke|ki)\b|(?<![\d.])(\d+(?:\.\d+)?)\s*s\s+(?:par|ka|ke|ki)\b")      # "t = 0 par", "5 s par"
CHINH_PAR = re.compile(r"(?<![\w₀-₉])(t\s*=\s*\d+(?:\.\d+)?\s*(?:s\s+)?par|t\s+par|aakhri\s+(?:point|sire)\s+par|ant\s+par)\s+([−-]?[a-zA-Z][₀-₉]*)(?![\w₀-₉])")
POINT_KA = re.compile(r"(?i)(?<![\d.])(\d+(?:\.\d+)?)\s*([a-zA-Z][^\s,]*(?:\s[a-zA-Z]⁻[¹²])?)?\s+(?:par\s+|wala\s+|ka\s+)(?:ka\s+|ek\s+)?(?:[a-z]+\s+)?(?:point|nishaan|gola|bindu)\b")


def _us_par(line: dict, v: float, unit: str, cheezein: list) -> tuple | None:
    """Where on a curve or a straight line the point is that the form names by its moment ("2 s ka point") or, on a straight line,
    by its height ("15 ka nishaan"): (along, up or None when the curve gives it). None when the line does not go there."""
    axes = next((x.get("maan") or {} for x in cheezein if x["naam"] == line.get("par")), {})
    ikai = (re.findall(r"\(([^)]*)\)", str(axes.get("x_naam") or "")) or [""])[-1]
    inside = lambda q, end: end + "_se" in axes and float(axes[end + "_se"]) <= q <= float(axes[end + "_tak"])
    maan = line.get("maan") or {}
    if line["card"] == "naap.vakra":
        return (v, None) if inside(v, "x") and unit in ("", ikai) else None
    if int(maan.get("kone") or 0) != 2:
        return None
    x1, y1, x2, y2 = (float(maan[k]) for k in ("x1", "y1", "x2", "y2"))
    if unit == ikai and min(x1, x2) <= v <= max(x1, x2) and x1 != x2:
        return v, y1 + (y2 - y1) * (v - x1) / (x2 - x1)
    return (x1 + (x2 - x1) * (v - y1) / (y2 - y1), v) if y1 != y2 and unit != ikai and min(y1, y2) <= v <= max(y1, y2) else None


SIRE_CHINH = re.compile(r"(?i)\b(daayein|baayein)\s+(?:sire\s+par\s+)?[‘'“\"]([^’'”\"]{1,12})[’'”\"]")
BAAYEIN, DAAYEIN = re.compile(r"(?i)\b(?:baayein|baayen|palat\s*kar|ult[aei])\b"), re.compile(r"(?i)\b(?:daayein|daayen|seedha)\b")
TEER_GAYAB = re.compile(r"(?i)\b(?:teer|sab|poora|bhi|lambaai)\b[^,;]*\b(?:gayab|mit|hat|chala)|\bkuch\s+na\s+bach")
SIGN = re.compile(r"(?i)\bsign\b|[‘'“\"][−+-][’'”\"]")
ANG = re.compile(r"(?i)\bsign\b|[‘'“\"][−+-][’'”\"]|\bnumber\s+bach|\blabel\b")


def _ulti(model: dict | None, whose: str) -> bool | None:
    """Whether this thing goes the other way (its velocity below zero), by the heading's own motion; None when that is not known."""
    from .saancha import gati
    try:
        first = gati.tukde(model or {}, whose)[0]
        v = float(gati.v(model, whose, first[0]) or gati.v(model, whose, first[1]))
        return v < 0 if v else None
    except (KeyError, IndexError, TypeError, ValueError, ZeroDivisionError):
        return None


def teer_kaise(world: dict, name: str, one: dict, act: str, tak: dict, model: dict | None = None, whose: str = "") -> tuple:
    """(the arrow that is meant, what changes on it, [what is wrong]): its way by the moment's own words. "teer palat kar baayein"
    is the arrow listed the other way when there is one, or this one turned; taking away a sign or a number is not taking away the arrow."""
    seen, left = str(one.get("dikhe") or ""), lambda k: float(world[k]["maan"]["maan"]) < 0
    ways = lambda to_left: next((k for k, x in world.items() if k != name and x["card"]["id"] == "naap.teer" and x["par"] == world[name]["par"] and str(x["maan"].get("ikai")) == str(world[name]["maan"].get("ikai")) and float(x["maan"]["maan"]) and left(k) == to_left), "")      # "v teer lamba hota" is never the arrow of a (2.3g line 22)
    way = _ulti(model, whose) if one.get("kiska") else None
    if way is not None and not BAAYEIN.search(seen) and not DAAYEIN.search(seen) and float(world[name]["maan"]["maan"]) and left(name) != way and ways(way):
        name = ways(way)                                # the arrow of the one that goes back ("kiska": "minus") is the one listed that way
    if act == "mitna" and SIGN.search(seen) and not TEER_GAYAB.search(seen):      # speed = |v|: the sign goes, the arrow and its way stay
        own = str(world[name]["maan"].get("naam") or "")
        return name, {"bina_sign": 1, **({"naam": f"|{own}|"} if own and "|" not in own else {})}, []
    if act == "mitna":
        return name, {}, [f"{seen!r} takes away a part of {name}, not the arrow: write what stands after it"] if ANG.search(seen) and not TEER_GAYAB.search(seen) else []
    want = {True: bool(BAAYEIN.search(seen)), False: bool(DAAYEIN.search(seen))}
    if want[True] and want[False] and not ways(not left(name)):
        return name, {}, [f"an arrow each way is asked for ({seen!r}) and one is listed: list the other too"]
    if re.search(r"(?i)\bkoi\s+teer\s+nahi\b", seen) and (want[True] or want[False]):
        return name, {}, [f"{seen!r} asks for arrows and for none at once: say each on its own word"]
    if want[True] == want[False] or int(float(world[name]["maan"].get("disha") or 0)) % 180:      # nothing said, both said, or it does not lie level
        return name, {}, []
    to_left = want[True]
    if tak.get("maan") and (float(tak["maan"]) < 0) == to_left:      # "tak −2 m s⁻¹, palat kar": this very arrow turns, whichever other one points that way now (2.3d line 40)
        return name, {}, []
    if left(name) == to_left and float(world[name]["maan"]["maan"]):
        return name, {}, []
    if ways(to_left):
        return ways(to_left), {}, []
    now = abs(float(tak.get("maan", world[name]["maan"]["maan"])))
    return name, ({"maan": -now if to_left else now} if now else {}), [] if now else [f"{name} has no length yet: say how long it is"]


def dono_teer(world: dict, name: str, one: dict) -> list:
    """The other listed arrows on the same line, when the form asks for two or three at once ("do teer, ek daayein, ek baayein")."""
    seen = str(one.get("dikhe") or "")
    many = re.search(r"(?i)\b(do|dono|teen|teeno)\s+(?:\w+\s+)?teer\b", seen) or BAAYEIN.search(seen) and DAAYEIN.search(seen) and re.search("(do)", "do")
    told = [k for k, x in world.items() if k != name and x["card"]["id"] == "naap.teer" and x["par"] == world[name]["par"] and not x["maan"].get("dikhe") and x["maan"].get("naam")
            and re.search(rf"(?<![\w₀-₉]){re.escape(str(x['maan']['naam']))}\s+aur\s+\S+\s+ke\s+(?:do\w*\s+)?teer|aur\s+{re.escape(str(x['maan']['naam']))}\s+ke\s+(?:do\w*\s+)?teer", seen)]
    if told:
        return told
    return [k for k, x in world.items() if many and k != name and x["card"]["id"] == "naap.teer" and x["par"] == world[name]["par"] and not x["maan"].get("dikhe")][:GINTI[many.group(1).lower()[:4]] - 1] if many else []


def _ikai_guna(a: str, b: str) -> str:
    """The unit of an area on a graph: "m s⁻¹" up and "s" along are metres."""
    for power, less in (("⁻¹", ""), ("⁻²", "⁻¹")):
        if b and re.search(rf"\s*{re.escape(b)}{power}$", a):
            return re.sub(rf"\s*{re.escape(b)}{power}$", f" {b}{less}" if less else "", a).strip()
    return f"{a} {b}".strip()


def _khand(cheezein: list, rows: list) -> dict:
    """{an area's name: (from, to)}: the stretch in which the line over it is one straight piece, or one curve on one side of the axis. An area
    that the form fills past its stretch gets another one for the rest, unless one is listed; a number that was typed as its name
    ("+12 m") is worked out instead, so that it is never said over a part of it, or over more."""
    out: dict = {}
    for x in [x for x in cheezein if x.get("card") == "naap.kshetra"]:
        x["maan"] = maan = dict(x.get("maan") or {})
        axes = next((y.get("maan") or {} for y in cheezein if y["naam"] == x.get("par")), {})
        line = next((y for y in cheezein if y.get("par") == x.get("par") and y.get("card") in kiski.VAKRA), None)
        hi, lo = float(axes.get("x_tak", 1e6)), float(maan.get("se") or 0)
        ends = [hi]
        if line and line["card"] == "naap.tukde":
            points = soch_film._kone(line.get("maan") or {})
            ends += [p[0] for p in points if p[0] > lo + 1e-9] + [a[0] - a[1] * (b[0] - a[0]) / (b[1] - a[1]) for a, b in zip(points, points[1:]) if a[1] * b[1] < 0]
        out[x["naam"]] = (lo, min(e for e in ends if e > lo + 1e-9) if any(e > lo + 1e-9 for e in ends) else hi)
        m = re.fullmatch(r"\s*([+−-]?)\s*(\d+(?:\.\d+)?)\s*([^\d?]*)", str(maan.get("naam") or ""))
        if m and m.group(3).strip():
            maan.update(naam="", ank=1, ikai=m.group(3).strip(), plus=int(m.group(1) == "+"))
        else:
            unit = lambda k: (re.findall(r"\(([^)]*)\)", str(axes.get(k) or "")) or [""])[-1]
            maan["ikai"] = maan.get("ikai") or _ikai_guna(unit("y_naam"), unit("x_naam"))
        most = max([float(v) for r in rows for p in r.get("pal") or [] if p.get("cheez") == x["naam"] for v, _ in soch.numbers(f"{p.get('tak') or ''} ")] + [0.0])
        rest = [y for y in cheezein if y.get("card") == "naap.kshetra" and y is not x and y.get("par") == x.get("par") and float((y.get("maan") or {}).get("se") or 0) >= out[x["naam"]][1] - 1e-9]
        whole = float(maan.get("tak") or 0)
        if line and (most > out[x["naam"]][1] + 1e-9 and most <= hi or out[x["naam"]][1] + 1e-9 < whole <= hi) and not rest:
            below = line["card"] != "naap.tukde" or soch_film._seedha(soch_film._kone(line.get("maan") or {}), out[x["naam"]][1] + 1e-6)[0] + soch_film._seedha(soch_film._kone(line.get("maan") or {}), out[x["naam"]][1] + 1e-6)[1] * (out[x["naam"]][1] + 1e-3) < 0
            more = {**x, "naam": f"{x['naam']} aage", "maan": dict(maan, se=out[x["naam"]][1], tak=out[x["naam"]][1], **({"rang": "red"} if below else {}))}
            maan["tak"] = min(whole or out[x["naam"]][1], out[x["naam"]][1]) if whole > out[x["naam"]][1] else maan.get("tak", 4)
            cheezein.append(more)
            later = [e for e in ends if e > out[x["naam"]][1] + 1e-9]
            out[more["naam"]] = (out[x["naam"]][1], min(later) if later else hi)
    return out


def bekaar(world: dict, row: dict, text: str) -> list:
    """A slope's triangle on a line that no longer measures: neither it nor its chord nor a slope is spoken of."""
    said = {p.get("cheez") for p in row.get("pal") or []}
    return [c for c, x in world.items() if x["card"]["id"] == "naap.tikona" and x["maan"].get("dikhe") and c not in said
            and not (_kiska(world, c) in said and re.search(r"(?i)slope|velocity|Δ[xt]|dhal", text))]


def saath_rakho(world: dict, row: dict, moments: list) -> tuple:
    """A bar under a graph says the width of the chord that stands there: (moments that take it along with its chord, [bars that
    leave]). Line 7 of 2.2d drew a chord 0.1 s wide over a bar that said 0.5 s; line 14 a chord of 2 s over 0.01 s."""
    along, leave = [], []
    said = {p.get("cheez") for p in row.get("pal") or []}
    for c, x in world.items():
        if x["card"]["id"] != "naap.patti" or not x["maan"].get("dikhe") or c in said or "lambai" in x["jod"] or not x.get("saath"):
            continue
        stand = {k: y["maan"] for k, y in world.items() if y["card"]["id"] in CHORDS and y["par"] == x["par"] and y["maan"].get("dikhe")}
        long = float(x["maan"]["lambai"])
        if any(abs(float(m["gap"]) - long) < 1e-9 for m in stand.values()) or not stand and any(k in said for k in (x["saath"],)):
            continue
        moved = next((p for p in reversed(moments) if _refs(world, p["cheez"]) in stand and float(stand[_refs(world, p["cheez"])]["gap"]) > 0), None)
        if moved:
            m = stand[_refs(world, moved["cheez"])]
            along.append({"shabd": moved["shabd"], "cheez": c, "kriya": "roop badalna",
                          "tak": {"shuru": round(float(m["beech"]) - float(m["gap"]) / 2, 10), "lambai": float(m["gap"])}})
        else:
            leave.append(c)
    return along, leave


def one_tak(world: dict, name: str, one: dict, model: dict | None) -> dict:
    """How far a line is drawn on the moment that names a point of it: {"tak": 2.0}."""
    got = hilao(world, name, kitna(one), model) if one.get("tak") else {}
    return {"tak": got["tak"]} if got and "tak" in got and got["tak"] != world[name]["maan"].get("tak") else {}


def _jawab_wale(world: dict, row: dict, model: dict | None, owner: dict) -> set:
    """The numbers and meters on the screen that give this line's own answer ("6 m s⁻¹" under the second ramp, on the line that asks for it)."""
    from .saancha import gati
    out = set()
    for m in row.get("maan") or [] if model else []:
        if isinstance(m.get("puch"), dict) and m.get("screen") is not False:
            try:
                want = gati.nikalo(model, m["puch"])
            except (KeyError, ValueError, TypeError, ZeroDivisionError):
                continue
            of = {w for v in m["puch"].values() for w in (v if isinstance(v, list) else [v]) if isinstance(w, str)}
            out |= {k for k, x in world.items() if x["card"]["id"] in ("naap.ank", "naap.meter") and x["maan"].get("dikhe") and owner.get(k) in of and want is not None and abs(float(x["maan"]["maan"]) - float(want)) < 1e-6}
    return out


SLOPE_ANK = re.compile(r"(?i)\b(?:ank|slope)\s*:?\s*=?\s*([+−-]?\d+(?:\.\d+)?)\s*((?:m|km|cm)\s?(?:s|h)⁻[¹²])")
JODA = re.compile(r"[+−-]?\s*\d+(?:\.\d+)?(?:\s*[a-zA-Z]+)?(?:\s*[+−-]\s*\d+(?:\.\d+)?(?:\s*[a-zA-Z]+)?)+")


def _dhalaan(world: dict, name: str) -> float | None:
    """The slope a triangle or a chord has where it stands now, read from its marks."""
    if not world[name]["par"]:
        return None
    seen = naap_aankh.padho({k: dict(x, maan=dict(x["maan"], dikhe=1)) if k in (name, world[name]["par"]) else x for k, x in world.items()}).get(name) or {}
    kone = seen.get("kone") or []
    if len(kone) == 3 and abs(kone[-1][0] - kone[0][0]) > 1e-9:
        return (kone[-1][1] - kone[0][1]) / (kone[-1][0] - kone[0][0])
    return seen.get("dhalaan")


DHALAAN = re.compile(r"(?i)\b(plus|minus|positive|negative|zero)\s+slope\b|\bslope\b((?:(?!\b(?:acceleration|velocity|displacement|a|v)\b)[^.;])*)")      # after "slope", up to where another quantity is spoken of
DHALAAN_CHINH = re.compile(r"(?i)\b(plus|minus|positive|negative|zero)\b(?!\s+\d)")


def dhalaan_ulta(world: dict, row: dict, moments: list, thi: dict) -> list:
    """A line that says "shuru mein slope minus, phir zero, phir plus" of a tangent that has no such slope anywhere it goes on that line.
    ``thi``: where each tangent stood when the line began."""
    out = []
    for c in dict.fromkeys(p.get("cheez") for p in row.get("pal") or [] if p.get("cheez") in world and world[p["cheez"]]["card"]["id"] in CHORDS):
        said = {kiski.CHINH[q.lower()] for p in row["pal"] if p.get("cheez") == c and p.get("kriya") != "mitna" for m in DHALAAN.finditer(f"{p.get('shabd') or ''}; {p.get('dikhe') or ''}") for q in ([m.group(1)] if m.group(1) else DHALAAN_CHINH.findall(m.group(2)))}
        way = [*([thi[c]] if c in thi else []), *[float(p["tak"]["beech"]) for p in moments if p["cheez"] == c and "beech" in (p.get("tak") or {})]] or [float(world[c]["maan"]["beech"])]
        if not said:
            continue
        lo, hi = min(way), max(way)
        got = [s for s in (_dhalaan(dict(world, **{c: dict(world[c], maan=dict(world[c]["maan"], beech=lo + (hi - lo) * i / 8))}), c) for i in range(9 if hi > lo else 1)) if s is not None]
        near = 0.02 * max(map(abs, got), default=0)
        there = {1 for s in got if s > near} | {-1 for s in got if s < -near} | ({0} if any(abs(s) <= near for s in got) or got and min(got) < 0 < max(got) else set())
        out += [f"{c}: slope {({1: 'plus', -1: 'minus', 0: 'zero'})[w]} is spoken of and it has none on this line: say whose curve it stands on, or add a motion that has it (gati_aur)" for w in sorted(said - there)] if got else []
    return out


def jod(world: dict, name: str, one: dict, aur: list) -> str | None:
    """The sum a moment counts up to, as it is written: "+12 − 6 = 6 m", "12 + 6 = 18 m". Its parts are what the moment shows, or the areas
    and bars that stand there; "" when another moment of the line writes it, None when no parts of it come to that number."""
    qs = soch.numbers(f"{one.get('tak') or ''} ")
    if len(qs) != 1:
        return None
    total, unit, seen = float(qs[0][0]), qs[0][1], str(one.get("dikhe") or "")
    fmt = lambda v: f"{v:.10g}".replace("-", "−")
    told = JODA.search(seen)
    parts = [float(re.sub(r"\s+", "", v).replace("−", "-")) for v in re.findall(r"[+−-]?\s*\d+(?:\.\d+)?", told.group())] if told else []
    if not parts:
        parts = [float(v) for v, u in soch.numbers(seen + " ") if u == unit]
    if len(parts) < 2:
        kin = [k for k, x in world.items() if x["card"]["id"] == world[name]["card"]["id"] and x["par"] == world[name]["par"] and x["maan"].get("dikhe")] if world[name]["par"] else []
        parts = [v[0] for k in kin for v in [[q for _, q in naap_aankh.said(naap_aankh._marks(world, k))]] if len(v) == 1]
    if len(parts) < 2:
        return None
    if abs(sum(parts) - total) > 1e-6 and abs(sum(abs(p) for p in parts) - total) < 1e-6:
        parts = [abs(p) for p in parts]
    if abs(sum(parts) - total) > 1e-6:
        return None
    line = fmt(parts[0]) + "".join(f" {'−' if p < 0 else '+'} {fmt(abs(p))}" for p in parts[1:]) + f" = {fmt(total)} {unit}"
    return "" if any(_kuchh(line.split(" = ")[0]) in _kuchh(p.get("dikhe")) for p in aur) else line


def _khidki(world: dict, rekha: str, moments: list, paas: bool, whole: dict, begin: str) -> tuple:
    """(the moment that sets a number line's window as a line of the script begins or None, what is wrong or ""). ``paas``: a dot moves on it
    by less than an eye sees, so the line comes nearer, round every place its dots take on this line ("ek pal pehle plus, ek pal baad minus" on
    a scale from −3 to 3), and its own numbers say so. On the next line that moves a dot on it, or lets one be seen outside, it is whole again."""
    on = [k for k, x in world.items() if x["par"] == rekha and x["card"]["id"] in ("naap.bindu", "naap.nishan", "naap.gaadi")]
    at = [float(p["tak"]["maan"]) for p in moments if p["cheez"] in on and p["kriya"] != "mitna" and "maan" in (p.get("tak") or {})]
    stand = [float(world[k]["maan"]["maan"]) for k in on if world[k]["maan"].get("dikhe")]
    now, full = world[rekha]["maan"], {k: whole[k] for k in ("se", "tak", "kadam")}
    if paas:
        new = _paas_rekha(min(at + stand), max(at + stand))
        if not new:
            return None, "hardly moves on one word and goes far on another: a line comes nearer for one of the two, never for both"
    elif any(k in on or k == rekha for k in (p["cheez"] for p in moments)) and any(not float(now["se"]) - 1e-9 <= v <= float(now["tak"]) + 1e-9 for v in at + stand):
        new = full
    else:
        return None, ""
    if all(abs(float(now[k]) - float(v)) < 1e-12 for k, v in new.items()):
        return None, ""
    vastu.change(world, rekha, new)
    return {"shabd": begin, "cheez": rekha, "kriya": "roop badalna", "tak": new}, ""


def _paas_rekha(a: float, b: float) -> dict:
    """The window of a number line in which a small way from ``a`` to ``b`` is seen: its ends, on even steps, with numbers the line can
    print; {} when there is none."""
    far = abs(a - b)
    if not far:
        return {}
    for step in (m * 10.0 ** p for p in range(math.floor(math.log10(far)) - 1, math.floor(math.log10(far)) + 2) for m in (1, 2, 5)):
        lo, hi = math.floor(min(a, b) / step + 1e-6) - 1, math.ceil(max(a, b) / step - 1e-6) + 1
        if hi - lo <= 6 and all(abs(round(k * step, 4) - k * step) < 1e-9 and len(f"{round(k * step, 4):g}") <= 7 for k in range(lo, hi + 1)):      # the line prints four decimals
            return {"se": round(lo * step, 12), "tak": round(hi * step, 12), "kadam": round(step, 12)}
    return {}


def _sutra(seen: str) -> list:
    """The formulas a moment shows as they are: "area = u × T", "= 3 × 4", "(+3 m s⁻¹) × 4 s = +12 m"; none where something happens."""
    out = [x.strip(" .") for x in re.split(r"[;,]", seen)]
    return [x for x in out if "=" in x and 3 <= len(x) <= 40 and not maang.CHALE.search(x) and not re.search(r"(?i)\b(?:par|ka|ki|ke|mein|se|wala|wali|paas)\b", x) and ":" not in x]


def _naya_vakya(text: str, a: int, b: int) -> str:
    """The first two words of the clause that begins between two places of a line ("ulti direction"); "" when none begins there."""
    for m in re.finditer(r"[;,.:?!]\s+(\S+\s+[^\s;,.:?!]+)", str(text)):
        words = sawaal._plain(m.group(1))
        if a <= soch_film.soch_place(text, words) < b and words:
            return words
    return ""


def _apna_tukda(text: str, pal: list, word: str) -> str:
    """The part of a line that is said from a moment's word to the next moment's."""
    at = sorted({soch_film.soch_place(text, p.get("shabd")) for p in pal})
    mine = soch_film.soch_place(text, word)
    later = [a for a in at if a > mine]
    plain = sawaal._plain(text)
    start = 0 if at and mine == at[0] else mine
    cut = plain[start: later[0] if later else None]
    return re.sub(r"\s+", " ", cut)


def _heads(maan: dict) -> list:
    """A table's headings, each whole, though it stands in two lines."""
    one, two = (str(maan.get(k) or "").split("|") for k in ("naam", "naam2"))
    return [f"{h.strip()} {two[i].strip() if i < len(two) else ''}".strip() for i, h in enumerate(one)]


def _kuchh(text) -> str:
    return re.sub(r"[\s+]", "", str(text or "")).lower()


def _padha(world: dict, name: str, words: str) -> bool:
    """Whether these words are written on a thing already, or say no more than the number at its mark ("0.5 m" at the mark that reads 0.5)."""
    x = world[name]
    if not x["maan"].get("dikhe") or not _kuchh(words):
        return False
    seen = [_kuchh(g["text"]) for g in naap_aankh._marks(world, name) if g["kind"] == "text"]
    qs = soch.numbers(f"{words} ")
    bare = _kuchh(f"{float(qs[0][0]):.10g}") if len(qs) == 1 and re.fullmatch(r"\s*[+−-]?\d+(?:\.\d+)?\s*\D*", words) and x["card"]["id"] in ("naap.nishan", "naap.bindu") else ""
    ends = len(qs) == 1 and qs[0][1] and re.fullmatch(r"\s*[+−-]?\d+(?:\.\d+)?\s*\S+\s*", words) and any(q.endswith("=" + _kuchh(words)) for q in seen)      # "20 m" by an arrow that reads "y − y₀ = 20 m"
    return _kuchh(words) in seen or bool(ends) or bool(bare) and bare in seen or "=" in words and any(_kuchh(words) in q for q in seen)      # "= uT" of an area that reads "area = u × T = uT"


def _naam_ka_maan(world: dict, graph: str, naam: str, rows: list) -> float | None:
    """The value a letter has on a graph: of the dot or the dashed line that carries it, or of what the form draws "up to" it."""
    for x in world.values():
        if x["par"] == graph and x["card"]["id"] in ("naap.bindu", "naap.khadi") and str(x["maan"].get("naam") or "").split(" ")[0] == naam:
            return float(x["maan"]["maan"])
    for r in rows:
        for p in r.get("pal") or []:
            x = world.get(p.get("cheez"))
            if x and x["par"] == graph and x["card"]["id"] in KHINCHE and re.fullmatch(rf"(?:t\s*=\s*)?{re.escape(naam)}", str(p.get("tak") or "").strip()):
                return float(x["maan"][KHINCHE[x["card"]["id"]]])
    return None


def _naya_dabba(thing: dict, said: str) -> dict:
    """What a box says from now on: "distance = poora raasta" is the word and its meaning. {} when it says so already."""
    word, _, under = said.partition("=")
    word, under = word.strip(), under.strip()
    have = " ".join(str(thing["maan"].get(k) or "") for k in ("naam", "neeche", "neeche2"))
    bits = maang._bits(said)
    if not under or len(word) > 40 or bits and sum(b in have.lower() for b in bits) >= 0.6 * len(bits):
        return {}
    new = {"naam": word, "neeche": under, "neeche2": "", "naam_w": 0}
    return {**new, **soch_film.dabba_me({**thing["maan"], **new}, max(28.0, float(thing["maan"]["chaudai"])))}


SAB_KE_UPAR = re.compile(r"(?i)\b(?:dono|donon|teeno|teenon|chaaro\w*|sab|sabhi|saare)\s+(?:\w+\s+)?ke\s+upar\b")
DHURI = {"x axis": 1, "y axis": 2}


def dhuri_jale(world: dict, mine: list, text: str) -> None:
    """The axis that is spoken of glows from end to end. It had a ring at one end, which lay on the "0" and on the axis's name, and under "axis par 1 aur 2 ke nishaan" the whole graph was lit (2.4 i lines 23, 24, 28 and 32)."""
    first = str((re.findall(r"[\w₀-₉']+", text) or [""])[0])
    for g in [k for k, x in world.items() if x["card"]["id"] == "naap.graph"]:
        said: dict = {}                                  # {word: the axes that glow on it}
        for e in [e for e in mine if e.get("chamke") in [f"{g}: {a}" for a in DHURI]]:
            said.setdefault(str(e.get("shabd") or ""), set()).add(DHURI[e["chamke"].partition(": ")[2]])
            mine.remove(e)
        was = int(float(world[g]["maan"].get("dhuri") or 0))
        if was and not (said and min(said, key=lambda w: soch_film.soch_place(text, w)) == first):
            mine.insert(0, {"badlo": g, "maan": {"dhuri": 0}, "shabd": first})      # what glowed on the line before is only an axis again
            was = 0
        for word in sorted(said, key=lambda w: soch_film.soch_place(text, w)):
            if sum(said[word]) != was:
                was = sum(said[word])
                mine.append({"badlo": g, "maan": {"dhuri": was}, "shabd": word})
        vastu.change(world, g, {"dhuri": was})


def kshetra_me(world: dict, p: dict, word: str = "") -> str:
    """Where a word of an area under a graph stands: by its height, by its base, or in it. "height 20 m/s" stood over the whole graph and "triangle ke beech bada '?'" under the axis (2.4 c lines 4, 5 and 7)."""
    said_ = str(p.get("dekha") or "")
    at = said_.find(word) if word else -1
    before = re.split(r"[,;]", said_[:at])[-1] if at > 0 else ""      # "patti ki height aur width par '?', beech mein '= metre?'": each word is where its own part of it says (2.4 b line 3)
    seen, on = re.split(r"[:=]", before if re.search(r"[A-Za-z]{3}", re.sub(r"(?i)\blabel\b", "", before)) else said_)[0], (world.get(world[p["cheez"]]["par"] or "") or {"maan": {}})["maan"]      # "area = lambai × chaudai" is no place
    axis = lambda k: re.escape(re.split(r"\s*\(", str(on.get(k) or "").strip())[0] or "~")
    of_it = word if word else next((w for k, w in p.get("likhna") or [] if k == "likho"), "")
    for text in (seen, str(p.get("shabd") or "") if soch.numbers(f"{of_it} ") and "=" not in of_it else ""):      # "height 20 m/s", and the label is "20 m/s"; "area = lambai × chaudai" is of the area
        side = re.search(rf"(?i)\b(?:(?P<khadi>khadi|oonchai|height|{axis('y_naam')}\s+axis\s+par)|(?P<leti>leti|chaudai|base|time\s+axis\s+par|{axis('x_naam')}\s+axis\s+par))\b", text)
        if side and not re.search(r"(?i)\barea\b", text):
            return ": khadi" if side.group("khadi") else ": leti"
    its = soch.ikai(str(world[p["cheez"]]["maan"].get("ikai") or ""))
    how_much = any(k == "likho" and len(q := soch.numbers(f"{w} ")) == 1 and "=" not in w and its and soch.ikai(re.sub(r"^\s*[+−-]?[\d.]+\s*", "", w).strip()) == its for k, w in p.get("likhna") or [])      # "label: 40 m" of an area that is counted in metres: how much it is
    return ": beech" if how_much or re.search(r"(?i)\b(?:andar|beech|beecho)\b", seen) else ""


def _kahan_likhe(world: dict, p: dict) -> str:
    """The other thing a label is to stand by: "t₁ ke neeche label: 3 s" of the line is at the dot t₁. "" when the moment's own thing is meant."""
    before = re.split(r"(?i)\blabel\b|:", str(p.get("dekha") or ""))[0]
    if world[p["cheez"]]["card"]["id"] == "naap.patti" and re.search(r"(?i)\bnaap\s+ki\b", before):      # "zameen se A par khadi ball tak naap ki lakeer, label: y": y is the measure's name, not A's
        return ""
    for k, x in world.items():
        own = str(x["maan"].get("naam") or "")
        if k != p["cheez"] and x["maan"].get("dikhe") and x["card"]["id"] in ("naap.bindu", "naap.khadi", "naap.nishan") and re.fullmatch(r"[A-Z][₀-₉'′]?|[A-Za-z][₀-₉]+", own) \
                and re.search(rf"(?<![\w₀-₉]){re.escape(own)}(?![\w₀-₉])\s+(?:ke|par|ki)\b", before):
            return k
    return ""


NISHAAN_KA = re.compile(r"(?i)(?<![\d.])([+−-]?\d+(?:\.\d+)?)\s*(?:[a-z]+\s+)?(?:ka|par|ke)\s+(?:[a-z]+\s+)?nishaan\b")


def _kaunsa_nishaan(world: dict, line: str, on_it: list, seen: str, voice: str = "") -> str:
    """Which mark of a number line a moment speaks of: the one at the number it says; the line itself when none stands there, or one that has a name which has not been said yet ("zameen par 0 ka nishaan" in the line on the origin was the mark A at 25 m;
    C, at 0, is brought in six lines later: 2.4 g). With no number, the first one."""
    marks = [k for k in on_it if world[k]["card"]["id"] == "naap.nishan"]
    said = NISHAAN_KA.search(seen)
    if not said or not marks:
        return (marks or on_it)[0]
    at = float(said.group(1).replace("−", "-"))
    there = [k for k in marks if abs(float(world[k]["maan"].get("maan") or 0) - at) < 1e-6]
    known = lambda k: world[k]["maan"].get("dikhe") or not (own := str(world[k]["maan"].get("naam") or "").strip()) or re.search(rf"(?<![\w₀-₉]){re.escape(own)}(?![\w₀-₉])", f"{seen} {voice}")
    return next((k for k in there if known(k)), line)


def _rekha_ka_ank(maan: dict, likhna: list) -> float | None:
    """The place on a number line that a label itself names: "44 m" on a line in metres is at 44 (2.4 l line 35: it stood at the line's middle)."""
    unit = (re.findall(r"\(([^)]*)\)", str(maan.get("naam") or "")) or [""])[-1]
    said = [soch.numbers(f"{w} ") for k, w in likhna if k == "likho" and re.fullmatch(r"\s*[+−-]?\d+(?:\.\d+)?\s*\S{1,8}\s*", str(w))]
    at = float(said[0][0][0]) if len(likhna) == 1 and said and len(said[0]) == 1 and unit and said[0][0][1] == unit else None
    return at if at is not None and min(float(maan["se"]), float(maan["tak"])) <= at <= max(float(maan["se"]), float(maan["tak"])) else None


REKHA_JAGAH = ((r"\b(?:zameen|origin|zero|mool)\b(?!\s+se\b)|(?<![\d.])0\s+(?:ka|par|ke)\b", ": 0"), (r"\+\s*wal[ai]\b|(?<!\bse )\bupar\b|\bdaayein\b|\bpositive\b", ": daayan sira"), (r"[−-]\s*wal[ai]\b|\bneeche\b|\bbaayein\b|\bnegative\b", ": baayan sira"))


def _rekha_par(world: dict, p: dict) -> tuple | None:
    """A label that the form gives to a number line: (what is still to be written, on which thing, at which place of it), or None when it does not say where. "zameen par 0 ka nishaan, label: origin" is at the line's nought: until 31 December 2026 every such word
    stood by the line's first mark, and "origin" was read at 25 m (2.4 g line 3). The line's own name is on it already ("poori lambi line chamke, label: y (m)"), and what is measured on it has its name by the bar that measures it."""
    line, seen = p["cheez"], str(p.get("dekha") or "")
    own, bar = str(world[line]["maan"].get("naam") or ""), f"{line} ka naap"
    before = re.split(r"(?i)\blabel\b", seen)[0]
    mine = {_kuchh(own), _kuchh(re.sub(r"\s*\([^)]*\)\s*$", "", own))} - {""}
    if bar in world and world[bar]["maan"].get("dikhe") and re.search(r"(?i)\bnaap", before):
        return p["likhna"], bar, ""
    signs = {("−" if float(x["maan"].get("maan") or 0) < 0 else "+") for x in world.values() if x["card"]["id"] == "naap.teer" and x["par"] == line and x["maan"].get("dikhe") and x["maan"].get("ank") and not x["maan"].get("bina_sign")} if re.search(r"(?i)\bteer\b[^;]*$", before) else set()
    left = [(k, w) for k, w in p["likhna"] if not (k == "likho" and (_kuchh(w) in mine or str(w).strip().replace("-", "−") in signs))]      # "teer usse ulta, isliye label: −": the arrow in sight says "a = −10 m/s²" itself, and a lone sign stood in the air (2.4 g line 15)
    if len(left) < len(p["likhna"]) and not left:
        return left, line, ""
    if not re.search(r"(?i)\blabel\b", seen):
        return None
    low, high = sorted((float(world[line]["maan"].get("se", 0)), float(world[line]["maan"].get("tak", 10))))
    place = next((at for word, at in REKHA_JAGAH if re.search(rf"(?i){word}", before)), "")
    return (left, line, place) if place and (place != ": 0" or low - 1e-9 <= 0 <= high + 1e-9) else None


def ek_hi(world: dict, row: dict, gaye: set) -> list:
    """One line stands on a graph at a time, unless the voice names two: the chord this line does not speak of goes when another
    is spoken of, and one that had left and came back only to be compared leaves again."""
    said = {_refs(world, p.get("cheez")) for p in row.get("pal") or [] if p.get("cheez") in world} - {""}
    said |= {p["cheez"] for p in row.get("pal") or [] if p.get("cheez") in world and world[p["cheez"]]["card"]["id"] in CHORDS}
    stand = [c for c, x in world.items() if x["card"]["id"] in CHORDS and x["maan"].get("dikhe") and c not in said]
    out = [c for c in stand if c in gaye or any(world[s]["par"] == world[c]["par"] for s in said if s in world)]
    # the chord that is about to turn into another one is spoken of, though not by its name
    turn = any(str(p.get("tak") or "") and _named(world, str(p.get("tak"))) == p.get("cheez") for p in row.get("pal") or [] if p.get("cheez") in world)
    out = [] if turn and len(stand) == 1 else out
    return out + [k for k in world if k not in out and world[k]["maan"].get("dikhe") and _refs(world, k) in out and world[k]["card"]["id"] != "naap.patti"]


AXIS = (("mool", r"\bcorner\b|\borigin\b|\bmool\s+bindu"), ("x axis", r"horizontal|baayein se daayein|time ka axis|time axis|daayein jaane"), ("y axis", r"vertical|neeche se upar|position ka axis|upar jaane"))


def saath_saath(spec: dict, got: dict, rows: list, sab: bool = False) -> list:
    """For each line the things that stand by themselves in the picture together at any time of it (a graph with its curve is
    one, by the graph's name; with ``sab`` each thing by its own). What leaves as the line begins is not among them."""
    world, out = vastu.things(spec), []
    def root(k):
        while world[k]["par"] and not sab:
            k = world[k]["par"]
        return k
    for row in rows:
        entries, seen = got.get(str(row["n"])) or [], None
        for i, e in enumerate(entries):
            if e.get("badlo") and e.get("maan"):
                vastu.change(world, e["badlo"], e["maan"])
            if i + 1 == len(entries) or entries[i + 1].get("shabd") != e.get("shabd"):
                seen = (seen or frozenset()) | {root(k) for k, x in world.items() if x["maan"].get("dikhe")}
        out.append(seen if seen is not None else frozenset(root(k) for k, x in world.items() if x["maan"].get("dikhe")))
    return out


def unchaiyan(spec: dict, got: dict, rows: list) -> list:
    """For each line from what height to what height each bar and each arrow between two heights goes on its upright number line: {thing: (from, to)}, over all that it is on that line."""
    world, out = vastu.things(spec), []
    def ab(x):
        m = x["maan"]
        if x["card"]["id"] == "naap.patti":
            a, b = float(m.get("shuru") or 0), float(m.get("shuru") or 0) + float(m.get("lambai") or 0)
        elif x["card"]["id"] == "naap.teer" and "se_par" in m and not m.get("sire_par"):
            a, b = float(m.get("se_par") or 0), float(m.get("se_par") or 0) + float(m.get("maan") or 0)
        else:
            return None
        return min(a, b), max(a, b)
    for row in rows:
        here: dict = {}
        def dekho():
            for k, x in world.items():
                if x["maan"].get("dikhe") and (q := ab(x)):
                    here[k] = (min(q[0], here[k][0]), max(q[1], here[k][1])) if k in here else q
        for e in got.get(str(row["n"])) or []:
            if e.get("badlo") and e.get("maan"):
                vastu.change(world, e["badlo"], e["maan"])
                dekho()
        dekho()
        out.append(here)
    return out


def ek_duniya(naam: str, things: list, rows: list, texts: list, soch_form: dict, model: dict | None, points: list = ()) -> dict:
    """One measuring world: {"vastu", "n": {line: entries}, "baaki": {line: [why]}}. It is walked twice: once to know which
    things ever stand together, and then with the picture set for those alone."""
    things, rows = durust(naam, dict(soch_form.get("saamaan") or {}, **{naam: things}), rows, soch_form.get("kiska"))
    things = kiski.malik(things, rows, soch_form, model)
    things, rows = kiski.do_malik(things, rows, model)
    chhoda = kharab(soch_form, things, model)
    things = [x for x in things if x["naam"] not in chhoda]
    if not things:
        return {"vastu": {"tasveer": "neela", "cheezein": []}, "n": {}, "baaki": {int(r["n"]): list(dict.fromkeys(f"{k}: {v}" for k, v in chhoda.items())) for r in rows}}
    got = _ek_duniya(naam, things, rows, texts, soch_form, model, points)
    if sum(not x.get("par") for x in got["vastu"]["cheezein"]) > 1 or any(soch_film.khadi(x) for x in got["vastu"]["cheezein"]):
        got = _ek_duniya(naam, things, rows, texts, soch_form, model, points, saath_saath(got["vastu"], got["n"], rows), saath_saath(got["vastu"], got["n"], rows, True), unchaiyan(got["vastu"], got["n"], rows))
    for n, why in got["baaki"].items():                  # a thing that was left out: why, and not that it is not there
        got["baaki"][n] = list(dict.fromkeys(next((f"{k}: {v}" for k, v in chhoda.items() if w.endswith(f": {k} is not among this world's things")), w) for w in why))
    return got


def _ek_duniya(naam: str, things: list, rows: list, texts: list, soch_form: dict, model: dict | None, points: list = (), needs: list | None = None, sab: list | None = None, hadd: list = ()) -> dict:
    points_ka: dict = {}
    khinchi: set = set()                                 # the graphs whose axis a line has drawn in
    naye = {x["naam"]: x["jaisa"] for x in things if x.get("jaisa")}      # a second thing's curve, and the one whose place it takes
    cheezein, whole_table, tikone = _rangna(soch_film.seedhe(soch_film.raaste_par(_things(soch_form, things), model), model), soch_form.get("rang") or rango([soch_form])), {}, {}
    rekhaen = {x["naam"] for x in cheezein if x.get("card") == "naap.rekha"}
    cheezein = [x for x in cheezein if x.get("card") != "naap.nishan" or x.get("par") in rekhaen]      # a hand or a lens listed as a mark on a graph: no card shows it, and its lines go to a maker
    cheezein = kata_hissa.pehchano(cheezein, rows)
    naapi = {p.get("cheez") for r in rows for p in r.get("pal") or [] if p.get("kriya") == "naapna"}
    for x in cheezein:                                   # a triangle listed by itself is the one of the line that is measured on its graph
        on = [y["naam"] for y in cheezein if y.get("par") == x.get("par") and y.get("card") in (*CHORDS, "naap.vakra", "naap.tukde") and y["naam"] in naapi]
        if len(on) > 1 and x.get("card") == "naap.tikona":      # two curves are measured on this graph: it is of the one its corners lie on
            m_, ax_ = x.get("maan") or {}, next((y.get("maan") or {} for y in cheezein if y["naam"] == x.get("par")), {})
            def par_hai(y):
                line_ = kiski._of(model, y.get("gati") or "", soch_film.kya_hai(ax_.get("y_naam")))
                return bool(line_) and all(any(a - 1e-9 <= float(m_[f"x{i}"]) <= b + 1e-9 and abs(kiski._at(q, float(m_[f"x{i}"])) - float(m_[f"y{i}"])) < 1e-3 * (1 + abs(float(m_[f"y{i}"]))) for a, b, q in line_) for i in (1, 2))
            on = [y["naam"] for y in cheezein if y["naam"] in on and {"x1", "x2", "y1", "y2"} <= set(m_) and par_hai(y)] or on
        if x.get("card") == "naap.tikona" and not x.get("saath") and len(on) == 1:
            line_ = next(y for y in cheezein if y["naam"] == on[0])
            own_, kone_ = x.get("maan") or {}, line_.get("maan") or {}
            on_it = line_["card"] == "naap.tukde" and {"x1", "x2", "y1", "y2"} <= set(own_) and {"x1", "x2", "y1", "y2"} <= set(kone_) and \
                all(abs((float(own_[f"y{i}"]) - float(kone_["y1"])) * (float(kone_["x2"]) - float(kone_["x1"])) - (float(own_[f"x{i}"]) - float(kone_["x1"])) * (float(kone_["y2"]) - float(kone_["y1"]))) < 1e-6 for i in (1, 2))
            if line_["card"] == "naap.vakra" or on_it:
                tikone[on[0]] = x["naam"]                # it stands at its own numbers, on the curve or on the straight line
            else:
                x["saath"] = on[0]
    for c in [x["naam"] for x in cheezein if x.get("card") in CHORDS or x.get("card") == "naap.tukde" and int((x.get("maan") or {}).get("kone") or 0) == 2]:      # a slope that is measured has its triangle, listed or not
        if any(p.get("cheez") == c and p.get("kriya") == "naapna" for r in rows for p in r.get("pal") or []) and \
                c not in tikone and not any(x.get("card") == "naap.tikona" and x.get("saath") == c for x in cheezein):
            whose = next(x for x in cheezein if x["naam"] == c)
            cheezein.append({"naam": f"Tikona {c}", "card": "naap.tikona", "par": whose["par"], "saath": c})
            for y in [y["naam"] for y in cheezein if y.get("card") == whose["card"] and y.get("par") == whose.get("par") and DOOSRA.sub("", y["naam"]).lower() == c.lower() and y["naam"] != c]:
                cheezein.append({"naam": f"Tikona {y}", "card": "naap.tikona", "par": whose["par"], "saath": y})
    lines_of = {}
    for x in cheezein:                                   # a board given whole opens line by line, as the voice says them
        if x.get("card") == "naap.board":
            x["maan"] = dict(x.get("maan") or {})
            got = x.get("likhe") or [str(x["maan"].get(f"p{i}") or "") for i in range(1, 9)]
            if any(got) and not x["maan"].get("dikhe"):
                lines_of[x["naam"]] = got
                x["lambi"] = max(map(len, got))
                x["maan"].update({f"p{i}": "" for i in range(1, 9) if x["maan"].get(f"p{i}")})
                x["maan"]["panktiyan"] = min(5, max(2, min(int(x["maan"].get("panktiyan") or 3), sum(map(bool, got)))))
    for x in cheezein:                                   # a table that comes empty opens box by box; one that stands already is full
        first = next((p.get("kriya") for r in rows for p in r.get("pal") or [] if p.get("cheez") == x["naam"]), "")
        if x.get("card") == "naap.talika":
            x["maan"] = dict(x["maan"])
            whole_table[x["naam"]] = [str(x["maan"].get(f"p{i}") or "") for i in range(1, int(x["maan"].get("panktiyan", 3)) + 1)]
            if first in ("dikhna", "ginna", "bharna-khaali", "likhna", "judna"):
                x["maan"].update({f"p{i + 1}": "" for i in range(len(whole_table[x["naam"]]))})
            else:                                        # "agli row mein kya aayega?": a row the form brings on a later line is not there before it (2.2e line 3: the answer stood under the question)
                for text in [f"{p.get('shabd')} {p.get('dikhe')} " for r in rows for p in r.get("pal") or [] if p.get("cheez") == x["naam"] and re.search(r"(?i)\b(?:nayi|naya|agli)\s+(?:row|line)\b", str(p.get("dikhe") or ""))]:
                    said = [float(v) for v, _ in soch.ank(text)]
                    for i, row in enumerate(whole_table[x["naam"]]):
                        head = row.split("|")[0].strip().replace("−", "-")
                        if re.fullmatch(r"-?\d+(?:\.\d+)?", head) and any(abs(float(head) - v) < 1e-9 for v in said):
                            x["maan"][f"p{i + 1}"] = ""
    for x in cheezein:                                   # a board holds what one teaching point writes on it: no formula leaves while it is still spoken of
        if x.get("card") == "naap.board":
            most, here, was = 0, 0, None
            for r in rows:
                point = points[int(r["n"]) - 1] if 0 < int(r["n"]) <= len(points) else ""
                here = here if point == was else 0
                was = point
                here += sum(len(_likha(p, bolta(p.get("dikhe")))) for p in r.get("pal") or [] if p.get("cheez") == x["naam"] and p.get("kriya") not in ("chamakna", "bas dikhana", "naapna", "mitna"))
                most = max(most, here)
            x["maan"] = dict(x.get("maan") or {})
            graphs = {y["naam"] for y in cheezein if y.get("card") == "naap.graph"}
            narrow = bool(graphs) if needs is None else any(x["naam"] in a and a & graphs for a in needs)      # beside a graph it has a narrow column, and five lines there cannot be read
            x["maan"]["panktiyan"] = max(int(x["maan"].get("panktiyan") or 3), min(3 if narrow else 5, most))
    khand = _khand(cheezein, rows)                       # how far each area goes under one straight piece, or on one side of the axis
    for x in cheezein:
        if x.get("card") == "naap.teer":                 # every length it will have, so that the longest one has room
            x["lambaiyan"] = [float(q) for r in rows for p in r.get("pal") or [] if p.get("cheez") == x["naam"] for k in ("tak", "se", "shabd", "dikhe") for q, u in soch.numbers(f"{p.get(k) or ''} ") if u == (x.get("maan") or {}).get("ikai")]
    likhe_: dict = {}
    for r in rows:                                       # "t = 0 par zero ke upar point, label: v₀": a dot of that line there, with that name
        for p in r.get("pal") or []:
            on = next((x for x in cheezein if x["naam"] == p.get("cheez") and x.get("card") in ("naap.vakra", "naap.tukde")), None)
            seen = str(p.get("dikhe") or "")
            word = next((w for k, w in bolta(seen) if k == "likho"), "") or maang.likhe(seen) if on and p.get("kriya") != "mitna" else ""
            sign = CHINH_PAR.search(seen) if on and not word and p.get("kriya") != "mitna" else None      # "t = 0 par v₀", "t par −v"
            word = sign.group(2) if sign else word
            m = PAL_PAR.search(seen.split(word)[0]) if word and len(word) <= 16 else None
            last_ = [float(v) for v, u in soch.numbers(f"{p.get('tak') or ''} ") if u == "s"] if sign and not m else []
            at = _us_par(on, float(m.group(1) or m.group(2)) if m else last_[0], "", cheezein) if m or last_ else None
            if at and not any(x.get("card") == "naap.bindu" and x.get("par") == on["par"] and re.search(rf"(?<![\w₀-₉]){re.escape(str((x.get('maan') or {}).get('naam') or '~'))}(?![\w₀-₉])", seen.split(word)[0]) for x in cheezein):
                name = f"{on['naam']} {word}".replace(":", " ")
                if not any(x["naam"] == name for x in cheezein):
                    cheezein.append({"naam": name, "card": "naap.bindu", "par": on["par"], "maan": {"maan": at[0], **({"uncha": at[1]} if at[1] is not None else {}), "naam": word}})
                points_ka[id(p)], likhe_[id(p)] = name, word
    for r in rows:                                       # "graph par 2 s ka point chamke": a dot of that curve there, listed or not
        for p in r.get("pal") or []:
            on = next((x for x in cheezein if x["naam"] == p.get("cheez") and x.get("card") in ("naap.vakra", "naap.tukde")), None)
            m = POINT_KA.search(str(p.get("dikhe") or "")) if on and p.get("kriya") != "mitna" and id(p) not in points_ka else None
            at = _us_par(on, float(m.group(1)), m.group(2) or "", cheezein) if m else None
            if at:
                name = f"{on['naam']} ka {m.group(1)}"
                if not any(x["naam"] == name for x in cheezein):
                    cheezein.append({"naam": name, "card": "naap.bindu", "par": on["par"], "maan": {"maan": at[0], **({"uncha": at[1]} if at[1] is not None else {}), "naam": ""}})
                points_ka[id(p)] = name
    for x in [x for x in cheezein if x.get("card") == "naap.rekha"]:      # what goes along a number line is a dot on it, listed or not
        goes = any(p.get("cheez") == x["naam"] and p.get("kriya") == "aana-jaana" for r in rows for p in r.get("pal") or [])
        if goes and not any(y.get("par") == x["naam"] and y.get("card") == "naap.bindu" for y in cheezein):
            first = next((hilao({"_": {"card": {"id": "naap.bindu"}, "par": "", "jod": {}, "maan": {}}}, "_", p.get("se")) for r in rows for p in r.get("pal") or []
                          if p.get("cheez") == x["naam"] and p.get("se")), None) or {}
            cheezein.append({"naam": f"{x['naam']} ka number", "card": "naap.bindu", "par": x["naam"], "maan": {"maan": first.get("maan", float(x["maan"]["tak"])), "ank": 1}})
    def head(these):
        """BIE's question card, or big words, have the picture's head on the lines that have one."""
        asks = any("?" in texts[int(r["n"]) - 1] for r in these)
        big = any(BIG.search(str(p.get("dikhe") or "")) for r in these for p in r.get("pal") or [])
        return vastu.ASK_FOOT * vastu.HIGH / 100 + 0.4 if asks else 7 if big else 1.5
    khade_hain = zameen.kahan(cheezein, None, model, False)
    zamin = soch_film.JAGAH if khade_hain else "neela"      # a real place will stand behind its line, which is as large then as the picture lets it be
    if needs is None:
        spec, seats = soch_film.duniya(cheezein, model, [], zamin, upar=head(rows)), {}
    else:
        point = [points[int(r["n"]) - 1] if 0 < int(r["n"]) <= len(points) else "" for r in rows]
        cuts = [c for c in soch_film.mandal(needs, [i for i in range(1, len(rows)) if point[i] != point[i - 1]], {x["naam"]: x["card"] for x in cheezein}) if c[2]]
        spec, set_ = soch_film.baithao(cheezein, model, [(c[2], head(rows[c[0]:c[1]])) for c in cuts], zamin, sab=[frozenset().union(*(sab[k] for k in range(c[0], c[1]))) for c in cuts] if sab else (), har=[[sab[k] for k in range(c[0], c[1])] for c in cuts] if sab else (), hadd=[[hadd[k] for k in range(c[0], c[1])] for c in cuts] if hadd else ())
        seats = {next((int(r["n"]) for r in rows[c[0]:c[1]] if r.get("pal")), 0): s for c, s in zip(cuts, set_)}
    world = vastu.things(spec)                          # it goes along with the lines only to read names and the last values
    owner = {x["naam"]: x.get("gati") or "" for x in cheezein}
    for line, tri in tikone.items():
        world[tri]["kiska"] = line
    first_maan = {k: dict(x["maan"]) for k, x in world.items()}
    for k, v in {**whole_table, **lines_of}.items():
        world[k]["poora"] = v
    for k in [k for k, x in world.items() if x["card"]["id"] == "naap.board"]:      # a board called by the very equation that is worked out on it says the answer before the first step (2.3 e lines 37 to 39)
        v = list(lines_of.get(k) or []) + [str(p.get("tak") or "") for r in rows for p in r.get("pal") or [] if p.get("cheez") == k]
        if _kuchh(world[k]["maan"].get("naam")) and any(_kuchh(q) == _kuchh(world[k]["maan"]["naam"]) for q in v[1:]):
            world[k]["maan"]["naam"] = first_maan[k]["naam"] = ""
            next(x for x in spec["cheezein"] if x["naam"] == k)["maan"]["naam"] = ""
    baaki: dict = {}
    ready, hatao, gaye, soye, dekhe, abhi = [], {}, set(), {}, set(), {}
    ank_tha, asli_naam, v0_tha, ruka_naam = {}, {}, {}, {}
    poora_tak = {}                                       # how far each curve can be drawn: as far as its thing's motion goes
    for x in cheezein:
        if x.get("card") in kiski.VAKRA and x["naam"] in world:
            pieces = kiski._of(model, x.get("gati") or "", "x")
            poora_tak[x["naam"]] = soch_film._kone(world[x["naam"]]["maan"])[-1][0] if x["card"] == "naap.tukde" else pieces[-1][1] if pieces else 1e6
    laaye = {}                                           # the line on which the form itself brings each curve
    for r in rows:
        for p in r.get("pal") or []:
            if p.get("cheez") in world and world[p["cheez"]]["card"]["id"] in kiski.VAKRA and p.get("kriya") in ("dikhna", "judna", "likhna", "aana-jaana", "roop badalna"):
                laaye.setdefault(p["cheez"], int(r["n"]))
    chords = {k: {p: float(x["maan"][p]) for p in ("gap", "beech")} for k, x in world.items() if x["card"]["id"] in CHORDS}
    for x in [x for x in things if x["naam"] in world]:      # a bar that goes by itself still belongs to an interval
        world[x["naam"]]["saath"] = x.get("saath") if x.get("card") == "naap.patti" else ""
    whole = {k: dict(x["maan"]) for k, x in world.items() if x["card"]["id"] == "naap.graph"}
    for at_row, row in enumerate(rows):
        n, moments, paas_ko, bhare, khaali_ho = int(row["n"]), [], set(), {}, []
        the_ = {c for c, x in world.items() if x["maan"].get("dikhe")}      # what is seen as the line begins
        thi_ = {c: float(x["maan"]["beech"]) for c, x in world.items() if x["card"]["id"] in CHORDS and x["maan"].get("dikhe")}
        why = baaki.setdefault(n, [])
        gone = saaf(world, rows, at_row, list(points))
        gone += [k for k in ek_hi(world, row, gaye) if k not in gone]
        gone += [k for k in purani(world, rows, at_row) + bekaar(world, row, texts[n - 1]) if k not in gone]
        for jad, its in so_jao(world, rows, at_row, texts[n - 1]).items():
            soye[jad] = [c for c in its if world[c]["card"]["id"] == "naap.vakra"]
            gone += [k for k in its if k not in gone]
        bare = {p.get("cheez") for p in row.get("pal") or [] if re.search(r"(?i)\bkhaali\s+graph\b", str(p.get("dikhe") or ""))}
        gone += [k for k, x in world.items() if x["par"] in bare and x["maan"].get("dikhe") and k not in {p.get("cheez") for p in row.get("pal") or []}]      # "upar khaali graph"
        for c in [k for k, x in world.items() if x["par"] in bare and x["card"]["id"] == "naap.vakra"]:
            dekhe.discard(c)
            laaye[c] = next((int(r["n"]) for r in rows[at_row:] for p in r.get("pal") or [] if p.get("cheez") == c), 0)
        teer = [p.get("cheez") for p in row.get("pal") or [] if p.get("cheez") in world and world[p["cheez"]]["card"]["id"] == "naap.teer"]
        both = " ".join(str(p.get("dikhe") or "") for p in row.get("pal") or [] if p.get("cheez") in teer)
        kept = {teer_kaise(world, p["cheez"], p, "", {}, model, soch.malik(soch_form, p) or owner.get(p["cheez"], ""))[0] for p in row.get("pal") or [] if p.get("cheez") in teer} | set(teer)
        kept |= {k for k, x in world.items() if x["card"]["id"] == "naap.teer" and x["maan"].get("naam") and re.search(rf"(?<![\w₀-₉]){re.escape(str(x['maan']['naam']))}\s*(?:aur|,|ke\s+teer|teer)", both)}      # "a aur v ke teer ek taraf": both
        kept |= {k for k, x in world.items() if x["card"]["id"] == "naap.teer" and re.search(r"(?i)\bdono\b", texts[n - 1])}      # "Dono ek direction mein hon": the two that stand there
        gone += [k for k, x in world.items() if teer and x["card"]["id"] == "naap.teer" and x["maan"].get("dikhe") and k not in kept and k not in gone and not re.search(r"(?i)\bdono?\b", both)]      # one arrow of two is spoken of: the other goes
        gone = [k for k in dict.fromkeys(gone) if not (world[k]["card"]["id"] == "naap.bindu" and _bola_naam(world, k, texts[n - 1]))]
        rahe_ = _jawab_wale(world, row, model, owner)
        apne_ = {q.get("cheez") for q in dabbe(world, [p for p in row.get("pal") or [] if p.get("cheez") in world], texts[n - 1]) if q.get("kriya") != "mitna"} - {p.get("cheez") for p in row.get("pal") or []}      # "v₀, v aur a ke dabbe": the line names all three, though it is said of one
        apne_ |= {k for p in row.get("pal") or [] if p.get("cheez") in world and world[p["cheez"]]["card"]["id"] == "naap.patti" and "+" in str(p.get("shabd") or "") for k in saathi(world, p["cheez"], p)[1]}      # the bars that are added stay while they are
        gone = [k for k in gone if k not in apne_]
        jode_ = lambda k: [q for q, x in world.items() if q != k and x["card"] is world[k]["card"] and _bina_ank(q) == _bina_ank(k) != k and x["maan"].get("dikhe")]
        gone = [k for k in gone if k not in rahe_ and not any(q in rahe_ or q not in gone for q in jode_(k))]      # "Ghadi A" and "Ghadi B" are looked at together: they leave together (2.3c line 19)
        gone += [k for k in world if world[k]["maan"].get("dikhe") and k not in gone and k not in {p.get("cheez") for p in row.get("pal") or []} and
                 any({k, q} <= {a, b, *[n for n, o in naye.items() if o == b]} and q != k for a, b in naye.items() for q in {p.get("cheez") for p in row.get("pal") or []})]      # one thing's curve makes room for the other's, unless the line names both
        gone += [k for k, x in world.items() if x["par"] in gone and x["maan"].get("dikhe") and k not in gone]      # what stands on a graph goes with it
        for c, seat, when in wahan_khada(world, row, owner, model) if texts[n - 1].split() else []:
            moments.append({"shabd": str(texts[n - 1].split()[0]).strip(".,;:?!'’‘"), "cheez": c, "kriya": "dikhna", "tak": {"maan": seat}, "t": when})
            vastu.change(world, c, {"maan": seat, "dikhe": 1})
        named = {p.get("cheez") for p in row.get("pal") or [] if p.get("cheez") in world}
        for c in [c for c in named if world[c]["card"]["id"] == "naap.tukde"]:      # another motion's line: the car's curve makes room for it
            gone += [k for k, x in world.items() if x["card"]["id"] == "naap.vakra" and x["par"] == world[c]["par"] and x["maan"].get("dikhe") and k not in named | set(gone)]
        lead = str(texts[n - 1].split()[0]).strip(".,;:?!'’‘") if any(p.get("cheez") in world for p in row.get("pal") or []) else ""      # what leaves is gone as the line begins
        for c in gone if lead else []:
            vastu.change(world, c, {"dikhe": 0})
        hatao[n] = (lead, gone if lead else [])
        aam = aam_baat(row, texts[n - 1])
        for k, x in world.items() if "?" not in texts[n - 1] else ():      # "v = ?" was the question of the line before: now the arrow says its number again
            if x["card"]["id"] == "naap.teer" and x["maan"].get("dikhe") and str(x["maan"].get("naam")).endswith(" = ?") and texts[n - 1].split():
                back_ = {"naam": str(x["maan"]["naam"])[:-4], "ank": 1}
                moments.append({"shabd": str(texts[n - 1].split()[0]).strip(".,;:?!'’‘"), "cheez": k, "kriya": "roop badalna", "tak": back_})
                vastu.change(world, k, back_)
        for k in [k for k in khinchi if k in world and texts[n - 1].split()]:      # the graph that was drawn in on the line before is as wide as it was
            moments.append({"shabd": str(texts[n - 1].split()[0]).strip(".,;:?!'’‘"), "cheez": k, "kriya": "roop badalna", "tak": {"khinch": 1}, **({} if world[k]["maan"].get("dikhe") else {"chhupa": 1})})
            vastu.change(world, k, {"khinch": 1})
            khinchi.discard(k)
        pal_, kata_nahi = kata_hissa.chalo(world, paas_jao(world, rows, at_row))
        why += kata_nahi
        for one in table_ke_number(world, khol_do(world, dabbe(world, saath_laao(world, badhte_jao(world, raaste_ki_baat(world, gol_kone(world, scale_badle(world, naam_pehle(world, pal_, texts[n - 1]), khinchi))))), texts[n - 1]), texts[n - 1]), texts[n - 1]):
            name, word, act = one.get("cheez"), one.get("shabd"), one.get("kriya")
            if name in bhare and act != "bharna-khaali" and not one.get("tak"):      # "us par '−'" of the part below the axis that has just filled, not of the first one (2.3h line 31)
                name, one = bhare[name], dict(one, cheez=bhare[name])
            if id(one) in points_ka and points_ka[id(one)] in world:      # its own dot is there, and it is what lights
                one_ = one
                one = dict(one, cheez=points_ka[id(one)], tak=None, se=None, kriya="chamakna", kiska=None, **({"dikhe": ""} if id(one) in likhe_ else {}))
                if name in world and not world[name]["maan"].get("dikhe") or name in world and one_tak(world, name, one_, model):
                    far_ = one_tak(world, name, one_, model)
                    moments.append({"shabd": word, "cheez": name, "kriya": "dikhna", **({"tak": far_} if far_ else {})})
                    vastu.change(world, name, dict(far_, dikhe=1))
                name, act = one["cheez"], "chamakna"
                moments.append({"shabd": word, "cheez": name, "kriya": "dikhna"})
                vastu.change(world, name, {"dikhe": 1})
            if one.get("apne_aap"):                      # a number of the row that is being filled, said by the voice and by no moment
                more = _apni_row(world[name], float(one["apne_aap"]), int(one.get("row") or 0), str(one.get("ikai") or "")) if world[name]["maan"].get("dikhe") else {}
                if more and one.get("khaana"):           # a column that is read down is lit, not the one before it
                    more = dict(more, roshan_k=one["khaana"], roshan_p=0)
                if more:
                    moments.append({"shabd": word, "cheez": name, "kriya": "dikhna", "tak": more})
                    vastu.change(world, name, more)
                continue
            if name not in world:
                why.append(f"{word!r}: {name} is not among this world's things")
                continue
            if act == "mitna" and not world[name]["maan"].get("dikhe") and not any(x["maan"].get("dikhe") for x in world.values()) and world[name]["card"]["id"] in ("naap.dabba", "naap.nishan", "naap.bindu", "naap.patti", "naap.teer"):      # "isme t hai hi nahi" on an empty picture: all of them stand there, and then that one goes
                begin_ = str(texts[n - 1].split()[0]).strip(".,;:?!'’‘")
                for k in [k for k, x in world.items() if x["card"]["id"] == world[name]["card"]["id"] and x["par"] == world[name]["par"]]:
                    moments.append({"shabd": begin_, "cheez": k, "kriya": "dikhna"})
                    vastu.change(world, k, {"dikhe": 1})
            if act == "mitna" and world[name]["card"]["id"] not in ("naap.board", "naap.talika", "naap.teer") and "✕" in str(one.get("dikhe") or "") and QUOTED.search(str(one.get("dikhe") or "")):
                act, one = "bas dikhana", dict(one, kriya="bas dikhana")      # "'deceleration = minus' par ✕, woh mit jaaye": the words go, not the line they stand by
            name, more = saathi(world, name, one)
            jodi = list(more)
            for k in jodi:
                moments.append({"shabd": word, "cheez": k, "kriya": "dikhna"})
                vastu.change(world, k, {"dikhe": 1})
            whose = one.get("kiska") or owner.get(name) or soch.malik(soch_form, one) or ""
            words = bolta(one.get("dikhe"))
            said_ = maang.likhe(str(one.get("dikhe") or "")) if world[name]["card"]["id"] not in ("naap.board", "naap.talika", "naap.bhaag") and act != "mitna" and not any(k in ("likho", "card", "bada", "lamba") for k, _ in words) else ""
            if world[name]["card"]["id"] == "naap.dabba" and act != "mitna":      # "card: m s⁻² = metre per second square": the box is that card (2.3c line 25 wrote it beside "average: ausat")
                likha_ = next((w for k, w in words if k == "card" and "=" in w), "")
                said_, words = likha_ or said_, [q for q in words if q[1] != likha_] if likha_ else words
            if said_ and world[name]["card"]["id"] == "naap.dabba":      # "dabba: distance = poora raasta": the box says that now
                new = _naya_dabba(world[name], said_)
                if new:
                    moments.append({"shabd": word, "cheez": name, "kriya": "dikhna", "tak": new})
                    vastu.change(world, name, dict(new, dikhe=1))
                    continue
            elif said_ and not _padha(world, name, said_):
                words.append(("likho", said_[:40]) if len(said_) <= 40 else ("lamba", said_))
            if world[name]["card"]["id"] == "naap.dabba":  # what its box says already is not a big word, or a card, beside it
                have_ = " ".join(str(world[name]["maan"].get(k) or "") for k in ("naam", "neeche", "neeche2")).lower()
                words = [(k, w) for k, w in words if not (maang._bits(w) and sum(b in have_ for b in maang._bits(w)) >= 0.8 * len(maang._bits(w)))]
            if world[name]["card"]["id"] not in ("naap.board", "naap.talika") and act != "mitna" and not words:
                words += [("likho", f) for f in _sutra(str(one.get("dikhe") or "")) if not _padha(world, name, f)]
            box_aaya = False
            for k, w in list(words):                         # the big word is on a box of this world: that box comes
                box_ = next((c for c, x in world.items() if k in ("bada", "lamba") and c != name and x["card"]["id"] == "naap.dabba" and _kuchh(first_maan[c]["naam"]) == _kuchh(w)), "")
                if box_:
                    words, box_aaya = [q for q in words if q != (k, w)], True
                    moments.append({"shabd": word, "cheez": box_, "kriya": "dikhna"})
                    vastu.change(world, box_, {"dikhe": 1})
            if box_aaya and not words and act in ("dikhna", "bas dikhana") and not one.get("tak") and world[name]["maan"].get("dikhe"):      # the box is what comes on this word; the line it was asked of has nothing to do
                continue
            for k, w in words:
                if k == "lamba" and world[name]["card"]["id"] == "naap.board" and _pool(world[name], one, words, [], texts[n - 1]):
                    continue                             # its board has it in full
                if k == "lamba":
                    why.append(f"{word!r}: {w!r} is too long for {'a big word' if BIG.search(str(one.get('dikhe') or '')) else 'a label'} ({len(w)} letters, at most {BADA if BIG.search(str(one.get('dikhe') or '')) else 40}): put it on a board, or give its short form")
            if world[name]["card"]["id"] != "naap.board":
                words = [w for w in words if w[0] != "lamba"]
            card = world[name]["card"]["id"]
            line = name if card == "naap.rekha" else world[name]["par"] if card == "naap.bindu" else ""
            mark = next((k for k, x in world.items() if line and world[line]["card"]["id"] == "naap.rekha" and x["par"] == line and x["card"]["id"] == "naap.nishan"), "")
            if mark and not one.get("tak") and TIK.search(f"{word} {one.get('dikhe')}"):      # "number line par number tike": it comes to rest at the mark
                act, one = "aana-jaana", dict(one, tak=mark, kriya="aana-jaana")
            on_it = [k for k, x in world.items() if x["par"] == name and x["card"]["id"] in ("naap.nishan", "naap.bindu")] if card == "naap.rekha" else []
            many = KITNE.search(str(one.get("dikhe") or "")) if card == "naap.rekha" else None
            if many and GINTI[many.group(1).lower()[:4]] > len(on_it):
                why.append(f"{word!r}: {GINTI[many.group(1).lower()[:4]]} marks are asked for on {name} and {len(on_it)} are listed: list each mark (naap.nishan)")
            if card == "naap.rekha" and act in ("chamakna", "dikhna") and re.search(r"(?i)\bnishaan\b", str(one.get("dikhe") or "")) and not re.search(r"(?i)\bhar\s+\w+\s+(?:par\s+)?(?:ek\s+)?nishaan", str(one.get("dikhe") or "")) and on_it:      # "har metre ek nishaan": the line's own marks
                name = _kaunsa_nishaan(world, name, on_it, str(one.get("dikhe") or ""), texts[n - 1])      # "3.84 ka nishaan chamke": the mark, not the line
                card = world[name]["card"]["id"]
            if card == "naap.rekha" and act == "aana-jaana":       # what goes along a number line is the dot on it
                name = next((k for k, x in world.items() if x["par"] == name and x["card"]["id"] == "naap.bindu"), name)
                card = world[name]["card"]["id"]
            if card in ("naap.board", "naap.talika") and act == "mitna" and not one.get("tak") and re.search(r"(?i)\b(?:card|board|table|sab|poora)\b", str(one.get("dikhe") or "")):
                if world[name]["maan"].get("dikhe"):
                    moments.append({"shabd": word, "cheez": name, "kriya": "mitna", "dekha": one.get("dikhe")})
                    vastu.change(world, name, {"dikhe": 0})
                else:
                    why.append(f"{word!r}: {name} is to go and it is not on the screen")
                continue
            if card in ("naap.board", "naap.talika"):
                if card == "naap.board" and re.search(r"\bp\d\b", str(one.get("dikhe") or "")):      # "p3 aur p4 saath chamkein": the lines of the form's own list, wherever they stand now
                    one = dict(one, dikhe=re.sub(r"\bp(\d)\b", lambda m: (dict(enumerate(world[name].get("poora") or [], 1)).get(int(m.group(1))) or m.group(0)), str(one["dikhe"])))
                tak = _board(world[name], one, words, texts[n - 1]) if card == "naap.board" else _khaane(world[name], one, texts[n - 1])
                if card == "naap.board" and tak:         # "v = v₀ + at ✕": crossed words have their sign before them, on a board too (TG-173)
                    tak = {k: re.sub(r"^([^✕✓]*[^\s✕✓])\s*✕$", r"✕ \1", v) if isinstance(v, str) and re.fullmatch(r"p\d", k) else v for k, v in tak.items()}
                kata_shabd = card == "naap.talika" and any(k == "kaato" for k, _ in words) and any(k == "likho" for k, _ in words)      # "'constant' par ✕" over a table: the words are crossed beside it
                label_ = maang.likhe(str(one.get("dikhe") or "")) if card == "naap.talika" and tak is None and act != "mitna" and world[name]["maan"].get("dikhe") else ""
                if label_ and len(label_) <= 40:         # "uske paas naam: y₀"
                    tak, kata_shabd, words = {}, True, words + ([("likho", label_)] if ("likho", label_) not in words else [])
                if tak is None and card == "naap.talika" and (any(k == "bada" for k, _ in words) or kata_shabd):
                    tak = {}
                if tak is None:
                    why.append(f"{word!r}: say in tak {'the very line that is written' if card == 'naap.board' else 'which box, row or column is meant'} on {name}, not {one.get('dikhe')!r}")
                    continue
                if card == "naap.board" and any(k == "kaato" for k, _ in words) and any(k.startswith("kata") or isinstance(v, str) and vastu.CHINH["halka"][0] in v for k, v in (tak or {}).items()):      # "−1 s par ✕, woh kat jaaye": that piece fades where it stands
                    words = [w for w in words if w[0] != "kaato"]      # and no cross lies over the whole board
                elif card == "naap.board" and any(k == "kaato" for k, _ in words):
                    why.append(f"{word!r}: which line of {name} is crossed out is not said")
                if card == "naap.talika":
                    m = re.search(r"(?i)\blabel\s*:\s*([^,;]{1,40})", str(one.get("dikhe") or ""))
                    sums = re.findall(r"\d+(?:\.\d+)?\s*[×÷]\s*(?:\d+(?:\.\d+)?|\([^)]{1,16}\))", str(one.get("dikhe") or ""))      # "khaane ke paas 0.08 × 27"
                    kata_shabd = kata_shabd or bool(m or sums)
                    words = words + [("likho", q) for q in ([m.group(1).strip()] if m else []) + sums if ("likho", q) not in words]
                beside = [("likho", w) for k, w in words if k == "likho" and ("✕" in str(one.get("dikhe")) or w == "?" or card == "naap.talika")] + [w for w in words if w[0] == "kaato"] if card == "naap.board" and not any(k[0] == "p" and vastu.bina_chinh(v) != vastu.bina_chinh(world[name]["maan"][k]) for k, v in (tak or {}).items()) or kata_shabd else []
                said_l = maang.likhe(str(one.get("dikhe") or "")) if card == "naap.board" and act != "mitna" and (tak or {}).keys() != {"dikhe"} else ""
                if said_l and any(k in ("bada", "lamba") and sawaal._plain(w) == sawaal._plain(said_l) for k, w in words) or said_l and not maang._bits(said_l) or said_l and any(sawaal._plain(said_l).replace(" ", "") in sawaal._plain(str(v)).replace(" ", "") for v in {**world[name]["maan"], **tak}.values() if isinstance(v, str)):
                    said_l = ""
                if said_l and not SUTR.search(said_l) or said_l and one.get("tak"):      # the line comes, and these words stand beside it
                    beside = [("likho", said_l[:40])]
                elif card == "naap.board" and act == "chamakna" and "roshan_p" in (tak or {}) and re.search(r"(?i)\blabel\s*:", str(one.get("dikhe") or "")):
                    beside = [w for w in words if w[0] == "likho"]      # "ā ki lakeer chamke, label: average"
                if beside and why and "which line of" in why[-1]:
                    why.pop()                            # the words are crossed, beside the card
                words = [w for w in words if w[0] in ("bada",)] + beside
                moments.append(dict({"shabd": word, "cheez": name, "kriya": "dikhna" if tak else act, "dekha": one.get("dikhe")}, **({"tak": tak} if tak else {})))
                vastu.change(world, name, dict(tak, dikhe=1))
                for k, w in words:
                    moments[-1].setdefault("likhna", []).append((k, w))
                continue
            chhupe = abhi_chhupe(rows, at_row, texts)
            badla_ = faasla(world, name, one, model, whose) if card == "naap.teer" and act != "mitna" else None
            if card == "naap.patti" and act != "mitna" and not isinstance(one.get("tak"), dict) and not _refs(world, name) and world[world[name]["par"]]["card"]["id"] == "naap.rekha":
                own_ = _dhuri_ikai(world[world[name]["par"]]["maan"].get("naam"))
                ends_ = [[float(v) for v, u in soch.numbers(f"{one.get(k) or ''} ") if u == own_] for k in ("se", "tak")]
                if own_ and all(len(q) == 1 for q in ends_) and ends_[0][0] and ends_[0] != ends_[1]:      # "se 4 m, tak 44 m": 40 m long, from 4 (2.4l line 34 drew 44)
                    on_ = world[world[name]["par"]]["maan"]
                    place_ = float(on_["se"]) <= ends_[1][0] <= float(on_["tak"])      # "se 100 m, tak 20 m" on a scale from 90: 20 m long, no place on it (2.4a line 37)
                    badla_ = {"shuru": ends_[0][0], "lambai": round(ends_[1][0] - (ends_[0][0] if place_ else 0), 10)}
            tak = one.get("tak") if isinstance(one.get("tak"), dict) else badla_ if badla_ else hilao(world, name, kitna(one), model, whose, str(one.get("dikhe") or ""))
            if card == "naap.patti" and tak in (None, {}) and act in ("dikhna", "roop badalna") and int(float(world[name]["maan"].get("tukde") or 1)) == 1 and re.search(r"(?i)\bbarabar\s+(?:\w+\s+)?tukd\w*\s+mein\s+(?:ka|ban)t", str(one.get("dikhe") or "")) and world.get(world[name]["par"] or ""):      # "barabar tukdon mein kati": at every mark of its line (2.4 j line 6)
                many_ = float(world[name]["maan"]["lambai"]) / float(world[world[name]["par"]]["maan"].get("kadam") or 1e9)
                tak = {"tukde": round(many_)} if 1.5 < many_ <= 20 and abs(many_ - round(many_)) < 1e-6 else tak
            free = not _refs(world, name) and card in ("naap.bindu", "naap.gaadi", "naap.khadi")
            if card == "naap.khambe" and act != "mitna" and tak is not None:      # "teen khaali khambe": nothing is known of them, not nought
                bare_ = bool(re.search(r"(?i)\bkhaali\b", str(one.get("dikhe") or ""))) and not any(k in tak for k in "abcd")
                if bare_ == bool(world[name]["maan"]["ank"]) and (bare_ or any(k in tak for k in "abcd")):
                    tak = dict(tak, ank=0 if bare_ else 1)
            if card == seedhi.QAD and act != "mitna" and float(world[name]["maan"]["guna_se"]) and seedhi.guna(one):
                tak = dict(tak or {}, bana=1)
            if tak == {} and card == "naap.bhaag" and act != "mitna" and not world[name]["jod"]:
                tak = bhaag_ke(f"{one.get('dikhe') or ''}")
            if card == "naap.dabba" and act != "mitna":     # "khaali dabba": its word comes when the voice says it
                box_ = {k: first_maan[name][k] for k in ("naam", "neeche", "neeche2")}
                empty_ = bool(re.search(r"(?i)\bkhaali\s+dabb", str(one.get("dikhe") or "")))
                if empty_ or not world[name]["maan"]["naam"]:
                    tak = dict(tak or {}, **{k: "" if empty_ else v for k, v in box_.items()})
            if tak is not None and card == "naap.kshetra" and act == "naapna" and re.search(r"(?i)\b(?:axis|base|height|bhuja|oonchai|chaudai|lambai|naap)\b", str(one.get("dikhe") or "")) and not re.search(r"(?i)\barea\b", f"{one.get('shabd')} {one.get('dikhe')}"):
                act = "chamakna"                         # its base or its height, with its own words: the area is not told yet (2.4c line 4)
            if tak is not None and card == "naap.kshetra" and act in ("ginna", "naapna") and not soch_film.nishani(world[world[name]["par"]]["maan"]):      # its area is counted: the number is worked out and written
                tak = dict(tak, ank=1, naam="")
            if tak == {} and card in CHORDS and act in ("chamakna", "bas dikhana") and not float(world[name]["maan"]["gap"]):      # "9 s ki chapti tangent": it is the one at 9 s
                at = {v for v, u in soch.numbers(f"{one.get('dikhe') or ''} ") if u == "s"}
                tak = {"beech": float(next(iter(at)))} if len(at) == 1 and float(next(iter(at))) != float(world[name]["maan"]["beech"]) else tak
            if tak == {} and free and act != "mitna" and len(set(_palon(one.get("dikhe")))) > 1:
                why.append(f"{word!r}: {name} is asked for at two moments at once ({one.get('dikhe')!r})")
                continue
            if tak == {} and free and act == "dikhna" and re.search(r"(?i)\bhar\s+(?:pal|second|sec|baar|jagah)\b", str(one.get("dikhe") or "")):      # "har pal graph par ek point": one dot is not a row of them
                why.append(f"{word!r}: many of {name} are asked for ({one.get('dikhe')!r}) and one is listed: list each, with its own kahan")
                continue
            if tak == {} and free and act in ("dikhna", "chamakna", "bas dikhana"):       # "t = 0 par gola": where it is then
                at = next((v for v in (_asked(f"{m} s wali jagah", model, whose, _paimana(world, name)) for m in _palon(one.get("dikhe"))) if v is not None), None)
                scale = world[world[name]["par"]]["card"]["id"] if world[name]["par"] else ""
                tak = {VALUE[card]: at} if at is not None and scale == "naap.rekha" else kahi(world, name, [one.get("dikhe")])
            if tak == {} and aam and card == "naap.patti" and "shuru" in first_maan[name] and world[name]["maan"].get("dikhe") and \
                    float(world[name]["maan"]["lambai"]) < float(first_maan[name]["lambai"]):
                tak = {k: first_maan[name][k] for k in ("shuru", "lambai")}      # any interval: one wide enough to see its two ends
            if tak == {} and card == "naap.tukde" and int(world[name]["maan"].get("kone") or 0) == 2:
                tak = jhuka(world[name]["maan"], str(one.get("dikhe") or ""), first_maan[name])
            if tak == {} and not ("✕" in str(one.get("dikhe") or "") and card in ("naap.ghadi", "naap.meter")) and (act in ("dikhna", "naapna", "judna") or card in ("naap.teer", "naap.meter", "naap.ghadi", "naap.ank") and act in ("chamakna", "bas dikhana")):      # "Δt = 2 s" said as the bar comes: that is how wide it comes
                tak = kahi(world, name, [one.get("shabd"), one.get("dikhe")])
            if tak == {} and card == "naap.raasta" and act != "mitna" and re.search(r"(?i)\bpoora\b", str(one.get("dikhe") or "")) and float(first_maan[name].get("tak") or 0) > float(world[name]["maan"].get("tak") or 0):      # "poora raasta ek rang mein": all of its way
                tak = {"tak": first_maan[name]["tak"]}
            part_ = _hissa(world, name, f"{one.get('shabd') or ''}; {one.get('dikhe') or ''}") if card in (*kiski.VAKRA, "naap.raasta") and not one.get("tak") and act in ("chamakna", "dikhna", "bas dikhana") and not re.search(r"(?i)\b(?:khul|bikhar|gol)\w*", str(one.get("dikhe") or "")) else None
            if part_:                                    # "0 se t₁ ka hissa chamke, patti: +x direction": that part glows, and the words stand by it (2.3g line 6)
                tak, act = {"r_se": part_[0], "r_tak": part_[1]}, "chamakna"
            if tak is None and act == "ginna" and card in ("naap.rekha", "naap.kshetra", "naap.patti"):      # "12 aur 6, yaani 18 metre": the sum itself is what is shown
                total = jod(world, name, one, [p for p in row.get("pal") or [] if p is not one])
                if total is not None:
                    tak, act, words = {}, "dikhna", words + ([("likho", total)] if total else [])
            if tak and set(tak) == {"tak"} and card in kiski.VAKRA and act in ("naapna", "chamakna", "bas dikhana") and world[name]["maan"].get("dikhe") and float(tak["tak"]) < float(world[name]["maan"]["tak"]) - 1e-9:      # measured or lit up to there: what is drawn beyond stays (2.4i line 38 cut the curve at 3 s)
                tak = {} if act == "naapna" else {"r_se": float(world[name]["maan"][KHINCHE[card]]), "r_tak": tak["tak"]}
            if tak is None and not re.search(r"\d", str(one.get("tak"))):
                whole_ = card == "naap.raasta" and re.search(r"\bse\b.*\btak\b|\bpoora\b|\bek\s+raasta\b", str(one.get("tak")))      # "A se C tak ek raasta": all of it
                with_ = card in ("naap.teer", "naap.meter") and whose and any(q.get("tak") and q.get("cheez") != one.get("cheez") and owner.get(q.get("cheez")) == whose for q in row.get("pal") or [])      # "neeche ka teer" of a ball that turns on this line: its velocity there is worked out from its motion
                if whole_ or with_:
                    tak, act = {}, "aana-jaana" if with_ else act
                    if with_ and not world[name]["maan"].get("dikhe"):      # it stands there before its thing turns, so that the change is seen
                        moments.insert(1 if moments and moments[0].get("tak") else 0, {"shabd": str(texts[n - 1].split()[0]).strip(".,;:?!'’‘"), "cheez": name, "kriya": "dikhna"})
                        vastu.change(world, name, {"dikhe": 1})
            if tak is None:
                why.append(f"{word!r}: {name} up to {one.get('tak')!r}: code cannot read how far")
                continue
            if card in ("naap.teer", "naap.patti") and act != "mitna" and "ank" in world[name]["maan"]:
                size_ = abs(float({**world[name]["maan"], **tak}["maan" if card == "naap.teer" else "lambai"]))
                if any(soch._same((size_, str(world[name]["maan"].get("ikai") or "")), (abs(v), u)) for v, u in chhupe) and "?" not in str(world[name]["maan"].get("naam")):      # 20 m is asked for on the next lines: the arrow comes, its number does not
                    tak = dict(tak, ank=0)
                    world[name]["chhupa"] = 1
                elif world[name].pop("chhupa", 0):
                    tak = dict(tak, ank=1)
            if card == "naap.tikona" or card in CHORDS:  # "slope ka tikona, ank −1 m s⁻²": the slope it has, written by it
                ank_ = SLOPE_ANK.search(str(one.get("dikhe") or "")) if act != "mitna" else None
                if ank_ and not any(k == "likho" for k, _ in words):
                    had = _dhalaan(world, name)
                    if had is not None and abs(had - float(ank_.group(1).replace("−", "-"))) <= 0.006 * max(1, abs(had)):
                        words = words + [("likho", f"slope = {ank_.group(1).replace('-', '−')} {ank_.group(2).strip()}")]
            if card in ("naap.kshetra", "naap.tikona") and (act in ("bharna-khaali", "dikhna") or act == "chamakna" and not world[name]["maan"].get("dikhe")) and world[name]["par"] and int(float(world[name]["maan"].get("tukde") or 1)) == 1:      # "neeche rectangle, uske upar triangle": the strips it was filled with give way to them
                for k in [k for k, x in world.items() if k != name and x["card"]["id"] == "naap.kshetra" and x["par"] == world[name]["par"] and x["maan"].get("dikhe") and float(x["maan"].get("tukde") or 1) > 1 and k not in {p.get("cheez") for p in (row.get("pal") or []) if soch_film.soch_place(texts[n - 1], p.get("shabd")) >= soch_film.soch_place(texts[n - 1], word)}]:
                    moments.append({"shabd": word, "cheez": k, "kriya": "mitna"})
                    vastu.change(world, k, {"dikhe": 0})
            if act == "naapna" and name in tikone:
                moments.append({"shabd": word, "cheez": tikone[name], "kriya": "dikhna"})
                vastu.change(world, tikone[name], {"dikhe": 1})
            if card in kiski.VAKRA and act != "mitna" and world[name]["par"]:
                now, on_ = {**world[name]["maan"], **tak}, world[world[name]["par"]]["maan"]
                most = min(float(on_["x_tak"]), float(now["tak"]) if float(now["tak"]) > float(now[KHINCHE[card]]) else float(on_["x_tak"]))
                since = float(world[name]["maan"]["tak"]) if world[name]["maan"].get("dikhe") and "tak" in tak and float(world[name]["maan"]["tak"]) < most else float(now[KHINCHE[card]])
                if card == "naap.tukde" and float(now.get("gol") or 0) and GOL.search(str(one.get("dikhe") or "")):      # of its bend the words speak, not of all of it
                    bend_ = (float(now["r_se"]), float(now["r_tak"])) if "r_tak" in tak else next(((q[0] - float(now["gol"]), q[0] + float(now["gol"])) for q in soch_film._kone({**now, "gol": 0})[1:-1]), None)
                    since, most = bend_ or (since, most)
                alone_ = sum(x["card"]["id"] in kiski.VAKRA and x["maan"].get("dikhe", 0) and k != name for k, x in world.items()) == 0 and len({p.get("cheez") for p in row.get("pal") or [] if p.get("cheez") in world and world[p["cheez"]]["card"]["id"] in kiski.VAKRA}) < 2
                bad = kiski.ulta(card, now, max(since, float(on_["x_se"])), most, soch_film.kya_hai(on_.get("y_naam")), f"{one.get('dikhe') or ''}, {now.get('naam') or ''}, {word}",      # "curve neeche aata hai" is the line's own way too (2.3e line 9 drew one that only rises)
                                   "" if not alone_ or re.search(r"(?i)\bhiss|\btak\b", str(one.get("dikhe") or "")) and "tak" not in tak else _apna_tukda(texts[n - 1], row.get("pal") or [], word), (world[name].get("taar") or {}).get("ty") if now.get("dhaaga") else None)
                why += [f"{word!r}: {q}: {name} here is {owner.get(name) or 'the curve that was typed'}{chr(39) + 's motion' if owner.get(name) else ''}: say whose it is (kiska) on it in saamaan, or list another line" for q in bad]
                if one.get("kiska") and owner.get(name) != one["kiska"]:
                    why.append(f"{word!r}: {one['kiska']}'s line is meant and {name} here is {owner.get(name) or 'nobody'}'s: list that line too")
            if card == "naap.teer" and act == "mitna" and re.search(r"(?i)\bzero\b", texts[n - 1]):      # "velocity bhi zero hai": the arrow is gone and "v = 0" stands there (2.2f line 36)
                act, tak = "roop badalna", {"maan": 0.0}
            chinh_ = SIRE_CHINH.findall(str(one.get("dikhe") or "")) if world[name]["par"] or card == "naap.rekha" else []
            road_ = name if card == "naap.rekha" else world[name]["par"]
            if len(chinh_) == 2 and world.get(road_, {"card": {}})["card"].get("id") == "naap.rekha":      # "daayein sire par '+', baayein '−'": the two signs stand at the two ends of the line
                moments.append({"shabd": word, "cheez": road_, "kriya": "dikhna", "sire": [(("daayan sira" if a.lower().startswith("daa") else "baayan sira"), w) for a, w in chinh_]})
                vastu.change(world, road_, {"dikhe": 1})
                continue
            if card == "naap.teer" and not tak and act != "mitna" and world[name]["jod"].get("per"):
                its_ = next((q for q in reversed(moments) if q["cheez"] in world and world[q["cheez"]]["card"]["id"] in ("naap.gaadi", "naap.bindu") and world[q["cheez"]]["par"] == world[name]["par"] and q["kriya"] == "aana-jaana" and "maan" in (q.get("tak") or {})), None)
                from_ = next((faasla(world, name, p, model, whose) for p in row.get("pal") or [] if its_ and p.get("cheez") == its_["cheez"] and p.get("se") and p.get("tak")), None) if not world[name]["maan"].get("naam") else None
                if from_:                              # the step a dot has just made, by an arrow with no name: from where it stood to where it is
                    tak = from_
                elif its_ and abs(float(its_["tak"]["maan"]) - float(world[name]["maan"]["se_par"])) > 1e-9:
                    tak = {"maan": round(float(its_["tak"]["maan"]) - float(world[name]["maan"]["se_par"]), 10)}
            if card == "naap.raasta" and act == "tootna" and not tak and world[world[name]["par"]]["card"]["id"] == "naap.rekha":      # "raasta B par toot kar do rang": its second part has a colour of its own from there
                at_ = next((float(y["maan"]["maan"]) for y in world.values() if y["card"]["id"] == "naap.nishan" and y["par"] == world[name]["par"] and y["maan"].get("naam") and re.search(rf"(?<![\w₀-₉]){re.escape(str(y['maan']['naam']))}\s+par\s+(?:se\s+)?toot", str(one.get("dikhe") or ""))), None)
                when_ = ek_pal.kab(model, whose, soch_film.kya_hai(world[world[name]["par"]]["maan"].get("naam")) or "x", at_, -1e9) if at_ is not None and whose else None
                tak = {"tod": round(when_, 9)} if when_ is not None else tak
            if card == "naap.teer":
                name, more, wrong = teer_kaise(world, name, one, act, tak, model, whose)
                asks = act != "mitna" and "?" in texts[n - 1] and not re.search(r"(?i)\bky[ou]n\b", texts[n - 1]) and re.search(r"(?i)\bkhaali\b", str(one.get("dikhe") or "")) and not tak      # "v zero kyon?" has said how much it is
                blank = str(world[name]["maan"]["naam"]).endswith(" = ?")
                if asks and not blank:                   # "t = 2.0 s par velocity kya hai?" with an empty place for the arrow: "v = ?", never the zero it was listed with (2.2f line 6)
                    more = dict(more, ank=0, maan=0.0, naam=f"{world[name]['maan']['naam']} = ?")
                elif blank and not asks and act != "mitna":
                    more = dict(more, ank=1, naam=str(world[name]["maan"]["naam"])[:-4])
                if re.search(r"(?i)\bkoi\s+teer\s+nahi\b", str(one.get("dikhe") or "")):
                    for c in [k for k, x in world.items() if k != name and x["card"]["id"] == "naap.teer" and x["par"] == world[name]["par"] and x["maan"].get("dikhe") and not any(p.get("cheez") == k and p.get("kriya") != "mitna" for p in row.get("pal") or [])]:
                        moments.append({"shabd": word, "cheez": c, "kriya": "mitna"})
                        vastu.change(world, c, {"dikhe": 0})
                if act == "mitna" and "maan" in tak and SIGN.search(str(one.get("dikhe") or "")) and float(world[name]["maan"]["maan"]) != float(tak["maan"]):      # first the arrow with its sign, and on the word the sign goes
                    moments.insert(0, {"shabd": str(texts[n - 1].split()[0]).strip(".,;:?!'’‘"), "cheez": name, "kriya": "dikhna", "tak": {"maan": tak["maan"], "bina_sign": 0}})
                    vastu.change(world, name, {"maan": tak["maan"], "dikhe": 1})
                if act != "mitna" and re.search(r"(?i)[+−-]\s*\d|\b(?:plus|minus|velocity)\b", f"{word} {one.get('dikhe')}") and not re.search(r"(?i)\bmagnitude\b|\bspeed\b|\|v\|", f"{word} {one.get('dikhe')}"):      # spoken of as a velocity again, each has its sign again
                    for c in [k for k, x in world.items() if x["card"]["id"] == "naap.teer" and x["maan"].get("bina_sign")]:
                        vastu.change(world, c, {"bina_sign": 0, "naam": str(world[c]["maan"]["naam"]).strip("|")})
                        moments.append({"shabd": word, "cheez": c, "kriya": "roop badalna", "tak": {"bina_sign": 0, "naam": world[c]["maan"]["naam"]}})
                if (act != "mitna" or "bina_sign" in more) and not float({**world[name]["maan"], **tak, **more}["maan"]) and not re.search(r"(?i)\bzero\b|(?<![\d.])0(?![\d.])|\bkhaali\b|\bkoi\s+teer\s+nahi", f"{texts[n - 1]} {one.get('dikhe')} {one.get('tak')}"):
                    if whose in ((model or {}).get("gati") or {}) and any(q.get("tak") and q is not one and (q.get("kiska") or owner.get(q.get("cheez"))) == whose for q in row.get("pal") or []):
                        khaali_ho.append((word, name))   # its thing moves on this line: its value then is worked out below
                    else:
                        wrong = wrong + [f"{name} is zero long and nobody says zero: give its value in tak"]
                its = next((c for c in (q[0] for q in (world[name]["jod"].get("hat_x") or world[name]["jod"].get("hat_y") or {}).get("refs", [])) if world[c]["card"]["id"] in ("naap.bindu", "naap.gaadi")), "")
                at = next((v for v in (_asked(f"{m} s wali jagah", model, owner.get(its, ""), _paimana(world, its)) for m in _palon(one.get("dikhe"))[-1:]) if v is not None), None) if its and act != "mitna" else None
                if at is not None and abs(at - float(world[its]["maan"]["maan"])) > 1e-9:      # "t = 2.0 s par teer": what it is the velocity of is where it is then
                    moments.append({"shabd": word, "cheez": its, "kriya": "aana-jaana", "tak": {"maan": round(at, 10)}})
                    vastu.change(world, its, {"maan": round(at, 10)})
                why += [f"{word!r}: {q}" for q in wrong]
                tak = dict(tak, **more)
                if "bina_sign" in more and act == "mitna":
                    act = "roop badalna"
                    words = [w for w in words if not re.fullmatch(r"[−+-]", w[1])]
                    for c in [k for k, x in world.items() if k != name and x["card"]["id"] == "naap.teer" and x["maan"].get("dikhe") and re.search(r"(?i)\bdono\b", str(one.get("dikhe")))]:
                        moments.append({"shabd": word, "cheez": c, "kriya": "roop badalna", "tak": teer_kaise(world, c, one, "mitna", {})[1]})
                        _follow(world, moments[-1:])
                for c in dono_teer(world, name, one) if act != "mitna" else []:
                    moments.append({"shabd": word, "cheez": c, "kriya": "dikhna"})
                    vastu.change(world, c, {"dikhe": 1})
            if card == "naap.teer" and act != "mitna":       # the box a force's arrow is on comes with it
                for c in {q[0] for q in (world[name]["jod"].get("hat_x") or {}).get("refs", []) if world[q[0]]["card"]["id"] == "naap.gola" and not world[q[0]]["maan"].get("dikhe")}:
                    moments.append({"shabd": word, "cheez": c, "kriya": "dikhna"})
                    vastu.change(world, c, {"dikhe": 1})
            if card == "naap.meter" and act == "dikhna" and not tak and not world[name]["maan"].get("dikhe") and float(first_maan[name]["maan"]) and not float(world[name]["maan"]["maan"]):
                tak = {"maan": first_maan[name]["maan"]}
            if card == "naap.meter" and act == "dikhna" and not any(k == "bada" for k, _ in words) and not float({**world[name]["maan"], **tak}["maan"]) and not re.search(r"(?i)\bzero\b|(?<![\d.])0(?![\d.])|\bkhaali\b", f"{texts[n - 1]} {one.get('dikhe')} {one.get('tak')}"):
                why.append(f"{word!r}: {name} stands at zero and nobody says zero: give its value in tak")
            if card in ("naap.nishan", "naap.bindu", "naap.rekha") and not tak and re.search(r"(?i)\bzoom\b", str(one.get("dikhe") or "")) and world[line or name]["card"]["id"] == "naap.rekha":
                why.append(f"{word!r}: {one.get('dikhe')!r}: code cannot go nearer on a number line by itself: give two numbers in tak that it must show apart")
            if card == "naap.bindu" and "maan" in tak and world[name]["jod"].get("uncha") and world[name]["par"] and act != "mitna":
                for k in [k for k, x in world.items() if x["par"] == world[name]["par"] and x["card"]["id"] == "naap.tukde" and "x2" in x["maan"]]:
                    its_ = [float(world[k]["maan"][f"x{i}"]) for i in range(1, int(float(world[k]["maan"].get("kone") or 2)) + 1)]
                    if not min(its_) - 1e-9 <= float(tak["maan"]) <= max(its_) + 1e-9:
                        why.append(f"{word!r}: {name} is to go to {float(tak['maan']):g} and {k} ends at {max(its_):g}: draw the line that far")
            if card == "naap.ghadi" and not tak and len({v for v, u in soch.numbers(f"{word} {one.get('dikhe')} ") if u == "s"}) > 1:
                why.append(f"{word!r}: a clock shows one moment, and {word!r} names two")
            start = {} if badla_ else hilao(world, name, one.get("se"), model, whose) if one.get("se") and not isinstance(one.get("tak"), dict) else {}
            if start is None and str(one.get("se") or "").strip() == str(world[name]["maan"].get("naam") or "~"):      # "v₀ se": from where it stands
                start = {}
            if start is None and act == "aana-jaana":
                why.append(f"{word!r}: {name} from {one.get('se')!r}: code cannot read where from")
            if act == "aana-jaana" and card in ("naap.gaadi", "naap.bindu") and "maan" in tak and world[name]["par"] and world[world[name]["par"]]["card"]["id"] == "naap.rekha":
                road = world[world[name]["par"]]["maan"]
                wide, far = abs(float(road["tak"]) - float(road["se"])), abs(float(tak["maan"]) - float((start or {}).get("maan", world[name]["maan"]["maan"])))
                if 0 < far < 0.04 * wide and card == "naap.bindu" and _paas_rekha(float(tak["maan"]), float((start or {}).get("maan", world[name]["maan"]["maan"]))):
                    paas_ko.add(world[name]["par"])      # the line comes nearer (``_khidki``)
                elif 0 < far < 0.04 * wide:              # "gaadi chal rahi hai" over a car that goes 0.64 m of 20: it stood still for the eye (2.2c line 7)
                    why.append(f"{word!r}: {name} goes {far:.3g} on a scale {wide:g} long: it is not seen to move; let it go farther, or give it a nearer scale")
            its = name if card in CHORDS else _refs(world, name) if card == "naap.bindu" and _end(world, name) else ""
            if its and not tak and act != "mitna" and not world[its]["maan"].get("dikhe") and not any(_refs(world, k) == its and _end(world, k) and x["maan"].get("dikhe") and k != name for k, x in world.items()) and \
                    any(abs(float(world[its]["maan"][k]) - v) > 1e-9 for k, v in chords[its].items()):
                tak = dict(chords[its])                  # a chord that comes back by its name is that chord again, not what it had shrunk to
            if world[name]["card"]["id"] == "naap.patti" and "gap" in tak and "lambai" not in world[name]["jod"] and world[world[name]["par"]]["card"]["id"] == "naap.graph":
                line = _refs(world, name)
                at = tak.get("beech", (world.get(line) or {"maan": {}})["maan"].get("beech", 0))
                own = [c for c in chords if c != line and abs(chords[c]["gap"] - tak["gap"]) < 1e-9 and abs(chords[c]["beech"] - at) < 1e-9]
                stands = next((c for c in chords if world[c]["maan"].get("dikhe") and (c == line or c not in own)), "")
                if stands and not own and any(abs(float(world[stands]["maan"][k]) - v) > 1e-9 for k, v in (("gap", tak["gap"]), ("beech", at))):
                    moments.append({"shabd": word, "cheez": stands, "kriya": "roop badalna", "tak": {"gap": tak["gap"], "beech": at}})
                    _follow(world, moments[-1:])
                tak = {"shuru": round(at - tak["gap"] / 2, 10), "lambai": tak["gap"]}
            if card == "naap.patti" and "lambai" in tak and "shuru" not in tak and "lambai" not in world[name]["jod"] and world[world[name]["par"]]["card"]["id"] == "naap.rekha" and \
                    BEECH_MEIN.search(f"{texts[n - 1]} {one.get('dikhe')} {' '.join(map(str, row.get('ankahi') or []))}"):      # "4.0 s ke dono taraf barabar": it closes in on its middle, not on its left end (2.2d line 23)
                now = world[name]["maan"]
                tak["shuru"] = round(float(now["shuru"]) + float(now["lambai"]) / 2 - float(tak["lambai"]) / 2, 10)
            becomes, came = tak.pop("ban", ""), tak.pop("aaya", "")
            if card == "naap.kshetra" and "tak" in tak and khand.get(name) and float(tak["tak"]) > khand[name][1] + 1e-9:      # past its own piece the area is another one: below the axis, or after a jump
                far, tak = float(tak["tak"]), dict(tak, tak=khand[name][1])
                if world[name]["maan"].get("dikhe") and abs(float(world[name]["maan"]["tak"]) - khand[name][1]) < 1e-9:
                    tak.pop("tak")
                for k, (a, b) in khand.items():
                    if k != name and world[k]["par"] == world[name]["par"] and a >= khand[name][1] - 1e-9 and a < far:
                        if not world[k]["maan"].get("dikhe"):
                            moments.append({"shabd": texts[n - 1].split()[0], "cheez": k, "kriya": "roop badalna", "tak": {"tak": a}, "chhupa": 1})
                        aage_ = {"shabd": word, "cheez": k, "kriya": "bharna-khaali", "tak": {"tak": min(b, far)}, "dekha": one.get("dikhe")}
                        moments.append(aage_)
                        vastu.change(world, k, {"tak": min(b, far), "dikhe": 1})
                        bhare[one.get("cheez")] = k
                        if not tak:                      # only the other one fills now: what is written is written by it
                            name, tak = k, {}
            if its_chord := _refs(world, name):
                if card == "naap.bindu" and _end(world, name) and "beech" in tak and one.get("tak"):
                    first_ = _pehla(world, name)
                    world[its_chord]["tika"] = (not first_, round(tak["beech"] + (tak["gap"] / 2 if first_ else -tak["gap"] / 2), 10))
                elif card in CHORDS and len(two_ := [float(v) for v, _ in soch.numbers(f"{one.get('tak') or ''} ")]) == 2:
                    held = world[its_chord].pop("tika", None)
                    if held and (min(two_) if held[0] else max(two_)) == held[1]:      # "2 s wala point pakka rakho": the new stretch from 2 s to 4 s begins at the end that is held, and it is held still when the other comes near again (2.3 d line 19: both points slid to 3 s)
                        world[its_chord]["tika"] = held
            if came:
                name = next((k for k, x in world.items() if k != came and x["card"]["id"] in CHORDS and x["maan"].get("dikhe")), "")
                becomes = came if name else ""
                name = name or came
            looks = tak.pop("par", "") if "zoom" in tak else ""      # what is gone nearer to
            if becomes:                                  # the chord turns into the tangent: it goes there, and the other stands in its place
                to = {k: world[becomes]["maan"][k] for k in ("gap", "beech")}
                chord = _refs(world, name)
                moments += [{"shabd": word, "cheez": chord, "kriya": "roop badalna", "tak": to}, {"shabd": word, "cheez": chord, "kriya": "mitna"},
                            {"shabd": word, "cheez": becomes, "kriya": "dikhna"}]
            else:
                back = _whole_again(world, name, tak, whole)
                if back:
                    begin = str(texts[n - 1].split()[0]).strip(".,;:?!'’‘")      # it opens as the line begins: a cross that comes on this word finds it open
                    moments.insert(0, {"shabd": begin, "cheez": back, "kriya": "roop badalna", "tak": {"zoom": 1}})
                    vastu.change(world, back, {k: whole[back][k] for k in ("x_se", "x_tak", "x_kadam", "y_se", "y_tak", "y_kadam")})
                for par, maan in _nearer(world, name, tak):
                    moments.append({"shabd": word, "cheez": par, "kriya": "roop badalna", "tak": maan})
                    vastu.change(world, par, maan)
                if card in KHINCHE and "tak" in tak and not start and act in ("roop badalna", "aana-jaana", "likhna", "judna") and not world[name]["maan"].get("dikhe"):
                    start = {"tak": float(world[name]["maan"][KHINCHE[card]])}      # it is drawn before the eye, from where it begins
                if start and card == "naap.patti" and "gap" in start:
                    mid = start.get("beech", float((world.get(_refs(world, name)) or {"maan": {}})["maan"].get("beech", 0)))
                    start = {"shuru": round(mid - start["gap"] / 2, 10), "lambai": start["gap"]}
                if act == "roop badalna" and tak and not start and "zoom" not in tak and not world[name]["maan"].get("dikhe") and not world[name]["jod"]:      # what shrinks or grows is seen as it was first
                    was = {k: world[name]["maan"][k] if world[name]["maan"].get(k) != v else first_maan[name].get(k) for k, v in tak.items()}
                    line = str(world[name].get("saath") or "") if card == "naap.patti" else ""
                    stand = next((k for k in [line, *chords] if k in chords and world[k]["maan"].get("dikhe") and float(world[k]["maan"]["gap"]) and world[k]["par"] == world[name]["par"]), "") if line else ""
                    if stand and "lambai" in tak:        # the bar of the interval whose chord stands there
                        wide = float(world[stand]["maan"]["gap"])
                        was = {"shuru": round(float(world[stand]["maan"]["beech"]) - wide / 2, 10), "lambai": wide}
                    less = re.search(r"(?i)\b(?:ghat\w*|sikud\w*|chhot\w*|kam)\b", f"{word} {one.get('dikhe')}")
                    grows = any(k in ("lambai", "gap", "maan") and abs(float(tak[k])) > abs(float(was.get(k) or 0)) for k in tak)
                    start = was if was != tak and not (less and grows) else {}
                pal_ka = lambda said: next((float(v) for v in _palon(f"{said or ''} ")), None) if re.search(r"(?i)\bt\s*=|\bwali\s+jagah", str(said or "")) else None
                se_pal, tak_pal = pal_ka(one.get("se")), pal_ka(one.get("tak"))
                if se_pal is None and re.search(r"(?i)\b(?:chhod\w*|shuru|phenk\w*)\b", str(one.get("se") or "")) and whose in ((model or {}).get("gati") or {}):      # "chhodne ki jagah": where its motion begins
                    se_pal = float(soch_film.motions(model, whose)[0][0])
                if se_pal is None and card in VALUE and VALUE[card] in (start or {}) and VALUE[card] in tak and whose in ((model or {}).get("gati") or {}) and world[name]["chaal"]:
                    kya_, se_, tak_, abhi_ = ek_pal.kya_padhta(world, name)[0] or "x", float(start[VALUE[card]]), float(tak[VALUE[card]]), abhi.get(whose)
                    yahin = abhi_ is not None and ek_pal._value(model, whose, kya_, abhi_) is not None and abs(ek_pal._value(model, whose, kya_, abhi_) - se_) < 1e-6 and abs(tak_ - se_) > 1e-9 and ek_pal.kab(model, whose, kya_, tak_, abhi_) is not None
                    se_pal = abhi_ if yahin else ek_pal.se_kab(model, whose, kya_, se_, tak_)      # it is at that place now and goes on from there: "woh 25 m girne mein 1 second aur" threw the ball up again from the roof and showed five seconds (2.4 h line 8)
                if start and (start != tak or se_pal is not None and tak_pal is not None and se_pal != tak_pal) and not {"zoom", "ban", "aaya"} & set(start) and not world[name]["jod"]:
                    begin = sawaal._plain(texts[n - 1]).split()[0]      # where it starts is where it is as the line begins
                    before_ = [soch_film.soch_place(texts[n - 1], p["shabd"]) + len(sawaal._plain(p["shabd"])) for p in moments if p["cheez"] == name and p.get("tak") and p.get("shabd")]
                    if before_:                          # it has gone somewhere on this line already ("ek direction mein ... tez; ulti direction mein ... dheemi"): it starts again with the clause that speaks of it
                        begin = _naya_vakya(texts[n - 1], max(before_), soch_film.soch_place(texts[n - 1], word))
                        if begin:
                            moments.append({"shabd": begin, "cheez": name, "kriya": "dikhna", "tak": start, **({"t": se_pal} if se_pal is not None else {})})
                        start = {}
                    if start:
                        moments.insert(0, {"shabd": begin if begin != sawaal._plain(word) else "", "cheez": name, "kriya": "dikhna", "tak": start, **({"t": se_pal} if se_pal is not None else {})})
                if "zoom" in tak:
                    par = world[looks or name]["par"] or name
                    if world.get(par, {}).get("card", {}).get("id") == "naap.graph":
                        for k, maan in soch_film.zoom(world, looks or name, float(tak["zoom"]), {k: dict(first_maan[k]) for k in world}):
                            vastu.change(world, k, maan)
                goes_to = _named(world, str(one.get("tak") or ""), but=name)       # what it goes to is seen
                if part_ and not float(world[name]["maan"].get("dikhe") or 0):
                    vastu.change(world, name, {"dikhe": 1})
                if goes_to and world[goes_to]["card"]["id"] == "naap.nishan" and not world[goes_to]["maan"].get("dikhe"):
                    moments.append({"shabd": word, "cheez": goes_to, "kriya": "dikhna"})
                    vastu.change(world, goes_to, {"dikhe": 1})
                when = next(iter(_palon(f"{one.get('tak') or ''} ")), None) if re.search(r"(?i)\bt\s*=|\bwali\s+jagah", str(one.get("tak") or "")) else None
                moments.append(dict({"shabd": word, "cheez": looks or name, "kriya": act, "dekha": one.get("dikhe")}, **({"chup": 1} if one.get("chup") else {}), **({"tak": tak} if tak else {}), **({"kis": one["kiska"]} if one.get("kiska") else {}), **({"beech_me": sum(part_) / 2} if part_ else {}), **({"andaz": 1} if re.search(r"(?i)\bthoda\b", str(one.get("tak") or "")) or HISSA.search(str(one.get("tak") or "")) else {}), **({"t": float(when)} if when is not None and tak else {})))
            if card in ("naap.ghadi", "naap.meter", "naap.ank") and any(k == "kaato" for k, _ in words) and not any(k in ("likho", "card", "bada") for k, _ in words):      # "4 s ke nishaan par ✕" when the clock has gone on to 5 s: the four seconds are crossed, not the clock that shows the right answer (2.4 h line 8)
                other = [(v, u) for v, u in soch.numbers(f"{one.get('dikhe') or ''} ") if u and abs(float(v) - float(world[name]["maan"].get(VALUE.get(card, "maan")) or 0)) > 1e-9]
                if len(other) == 1:
                    words = [w for w in words if w[0] != "kaato"] + [("likho", f"✕ {float(other[0][0]):.10g} {other[0][1]}")]
            for k, w in words:
                if k == "card" and len(w) <= 40:
                    moments[-1].setdefault("likhna", []).append(("likho", w))      # no board stands here: a label by the thing
                elif k == "card":
                    why.append(f"{word!r}: a card with {w!r} has no board in this world to stand on")
                elif k in ("bada", "likho", "kaato", "theek"):
                    moments[-1].setdefault("likhna", []).append((k, w))
            for k in [k for k in jodi if world[k]["card"] is world[name]["card"] and moments and moments[-1]["cheez"] == name and act != "mitna" and not world[k]["jod"] and SAB.search(f"{one.get('shabd')} {one.get('dikhe')}")]:
                moments.insert(-1, dict(moments[-1], cheez=k))      # "dono speed ank 0 se badh kar 6": the second one stood at 0 beside it (2.3c line 17)
                vastu.change(world, k, dict(moments[-1].get("tak") or {}, dikhe=1))
            if card == "naap.bindu" and _end(world, name) and act == "chamakna":      # "dono sire", "P₁ aur P₂ chamkein"
                other_end = next((k for k, x in world.items() if k != name and x["card"]["id"] == "naap.bindu" and _end(world, k) and _refs(world, k) == _refs(world, name)), "")
                if other_end and (re.search(r"(?i)\bdono\s+sir", f"{word} {one.get('dikhe')} {texts[n - 1]}") or _named(world, one.get("dikhe") or "", but=name) == other_end):
                    moments.insert(-1, dict({k: v for k, v in moments[-1].items() if k != "likhna"}, cheez=other_end))
                    vastu.change(world, other_end, {"dikhe": 1})
            _follow(world, moments[-3:] if becomes else moments[-1:])
            seen = moments[-3:] if becomes else moments[-1:]
            for p in seen:
                if p["kriya"] == "mitna":
                    gaye.add(p["cheez"])
                elif p["kriya"] not in ("chamakna",):
                    gaye.discard(p["cheez"])
                vastu.change(world, p["cheez"], {"dikhe": 0 if p["kriya"] == "mitna" else 1})
                if p["kriya"] != "mitna" and world[p["cheez"]]["par"]:
                    vastu.change(world, world[p["cheez"]]["par"], {"dikhe": 1})
                its = [k for k, x in world.items() if k != p["cheez"] and _kiska(world, k) == p["cheez"] and x["card"]["id"] != "naap.patti"]
                for k in its if p["kriya"] == "mitna" else [k for k in its if world[k]["card"]["id"] == "naap.tikona"][:1] if p["kriya"] == "naapna" else []:
                    vastu.change(world, k, {"dikhe": 0 if p["kriya"] == "mitna" else 1})
            if card in CHORDS and act != "mitna":            # a chord named by its ends ("P₁P₂") has them named on it
                for c, x in world.items():
                    if x["card"]["id"] == "naap.bindu" and _end(world, c) and _refs(world, c) == (becomes or name) and not x["maan"].get("dikhe") \
                            and x["maan"].get("naam") and str(x["maan"]["naam"]) in texts[n - 1]:
                        moments.append({"shabd": word, "cheez": c, "kriya": "dikhna"})
                        vastu.change(world, c, {"dikhe": 1})
        for c, x in world.items():                       # a listed dot the voice names is there
            own = _bola_naam(world, c, texts[n - 1]) if x["card"]["id"] == "naap.bindu" and not x["maan"].get("dikhe") and moments else ""
            if own and x["par"] and world[x["par"]]["maan"].get("dikhe") and not any(p["cheez"] == c and p["kriya"] == "mitna" for p in moments) \
                    and (not _end(world, c) or world[_refs(world, c)]["maan"].get("dikhe")):
                moments.append({"shabd": own if texts[n - 1].count(own) == 1 else moments[0]["shabd"], "cheez": c, "kriya": "dikhna"})
                vastu.change(world, c, {"dikhe": 1})
        for p in [p for p in moments if p["cheez"] in world and p["kriya"] != "mitna"]:
            for c in soye.pop(_jad(world, p["cheez"]), []):      # the graph comes back with the curve it left with
                if not world[c]["maan"].get("dikhe") and c not in bare and world[c]["par"] not in bare:
                    moments.insert(moments.index(p), {"shabd": p["shabd"], "cheez": c, "kriya": "dikhna"})
                    vastu.change(world, c, {"dikhe": 1})
            if world[p["cheez"]]["card"]["id"] == "naap.bindu" and world[p["cheez"]]["par"] and world[world[p["cheez"]]["par"]]["card"]["id"] != "naap.graph":
                continue
            for c, x in world.items():                   # a chord, a tangent or a point of a curve is nothing without the curve
                if (x["card"]["id"] == "naap.vakra" or _akela(world, c)) and not x["maan"].get("dikhe") and x["par"] == world[p["cheez"]]["par"] and \
                        (owner.get(c) == owner.get(p["cheez"]) or c not in naye and (not owner.get(c) or not owner.get(p["cheez"]))) and \
                        (world[p["cheez"]]["card"]["id"] == "naap.jeeva" or world[p["cheez"]]["card"]["id"] == "naap.bindu" and (c in dekhe or laaye.get(c, 0) <= n or re.search(r"(?i)\bcurve\s+par\b", str(p.get("dekha") or "")))) and p["cheez"] != c:      # points put on a graph before the curve is drawn through them bring no curve (2.2c line 8)
                    moments.insert(0, {"shabd": p["shabd"], "cheez": c, "kriya": "dikhna"})
                    vastu.change(world, c, {"dikhe": 1})
        dekhe |= {c for c, x in world.items() if x["maan"].get("dikhe")}
        kahe = kahe_number(soch_form, texts, n)
        aage = [abs(float(v)) for i in range(n, min(n + 2, len(texts))) for v, _ in soch.ank(texts[i] + " ")] if "?" in texts[n - 1] else []
        for c, x in world.items():                       # "minus bhi ho sakta hai" turned the arrow round to say what could be: on the next line it is again what the thing on its road did
            its_ = world[x["par"]]["maan"].get("naam") if x["card"]["id"] == "naap.teer" and x["maan"].get("dikhe") and x["par"] and world[x["par"]]["card"]["id"] == "naap.rekha" and c not in {p["cheez"] for p in moments} else None
            if its_ is None or _dhuri_ikai(its_) != str(x["maan"].get("ikai") or "~") or not texts[n - 1].split():
                continue
            gone_ = [float(y["maan"]["maan"]) - float(x["maan"]["se_par"]) for k, y in world.items() if y["par"] == x["par"] and y["card"]["id"] in ("naap.gaadi", "naap.bindu") and y["maan"].get("dikhe") and owner.get(k) == owner.get(c)]
            if len(gone_) == 1 and gone_[0] and abs(gone_[0] + float(x["maan"]["maan"])) < 1e-9:
                moments.insert(0, {"shabd": str(texts[n - 1].split()[0]).strip(".,;:?!'’‘"), "cheez": c, "kriya": "roop badalna", "tak": {"maan": gone_[0]}})
                vastu.change(world, c, {"maan": gone_[0]})
        for p in list(moments):                          # "peeche dashed raasta khinchta jaaye": the way is there while its thing goes, not three lines later (2.4 g lines 6 and 9)
            way = next((c for c, x in world.items() if x["card"]["id"] == "naap.raasta" and not x["maan"].get("dikhe") and owner.get(c) and owner.get(c) == owner.get(p["cheez"]) and x["par"] == world.get(p["cheez"], {}).get("par")), None) if (p.get("tak") or {}).get("maan") is not None and RAASTA_SAATH.search(str(p.get("dekha") or "")) else None
            if way and not any(q["cheez"] == way for q in moments):
                now = abhi.get(owner[way])
                moments.insert(moments.index(p), {"shabd": p["shabd"], "cheez": way, "kriya": "dikhna"})
                vastu.change(world, way, {"dikhe": 1, "tak": float(world[way]["maan"]["se"]) if now is None else now})
        for p in list(moments):                          # "launch ki jagah se ball 20 m upar jaati hai": the arrow from where it stood to where it came grew alone, and the ball lay on the ground (2.4 g line 29)
            c, x = p["cheez"], world.get(p["cheez"])
            go = JAATA.search(texts[n - 1]) if x and x["card"]["id"] == "naap.teer" and x["par"] and p["kriya"] != "mitna" and abs(float(x["maan"]["maan"])) > 1e-9 and "se_par" in x["maan"] and world[x["par"]]["card"]["id"] == "naap.rekha" \
                and _dhuri_ikai(world[x["par"]]["maan"].get("naam")) == str(x["maan"].get("ikai") or "~") else None
            its_ = [k for k, y in world.items() if y["par"] == x["par"] and y["card"]["id"] in ("naap.gaadi", "naap.bindu") and y["maan"].get("dikhe") and owner.get(k) and owner.get(k) == owner.get(c) and "maan" in (y.get("chaal") or {"maan": 1})] if go else []
            its_ = [k for k in its_ if not any(q["cheez"] == k for q in moments) and re.search(rf"(?i)(?<!\w){re.escape(re.findall(chr(92) + 'w+', k)[-1])}(?!\w)", texts[n - 1])]      # "Chitra ki ball": the line speaks of the ball
            a_, b_ = (float(x["maan"]["se_par"]), float(x["maan"]["se_par"]) + float(x["maan"]["maan"])) if its_ else (0, 0)
            t_ = ek_pal.kab(model, owner[c], soch_film.kya_hai(world[x["par"]]["maan"].get("naam")) or "x", a_, -1e9) if its_ else None
            if len(its_) == 1 and t_ is not None:
                i, pehla_ = moments.index(p), str((texts[n - 1].split() or [""])[0]).strip(".,;:?!'’‘")      # where it stood, from the line's first word; from there both go together, and the arrow is as long as the way that is gone
                p.update(tak=dict(p.get("tak") or {}, maan=round(b_ - a_, 10)), sang=its_[0], pehle={"tak": {"maan": 0.0}, "kshan": t_})
                moments[i:i + 1] = [{"shabd": pehla_, "cheez": its_[0], "kriya": "roop badalna", "tak": {"maan": a_}, "t": t_}, *([{"shabd": pehla_, "cheez": c, "kriya": "roop badalna", "tak": {"maan": 0.0}, "kshan": t_}] if c in the_ and pehla_ != p["shabd"] else []),
                                    {"shabd": p["shabd"], "cheez": its_[0], "kriya": "aana-jaana", "tak": {"maan": b_}}, p]
                break
        moments += ek_pal.saath(world, moments, owner, model, abhi, lambda k, m: vastu.change(world, k, m), lambda v: any(abs(abs(v) - q) < 1e-9 for q in aage) and not any(abs(abs(v) - q) < 1e-9 for q in kahe), str((texts[n - 1].split() or [""])[0]).strip(".,;:?!'’‘"))
        for p in (p for p in moments if p.get("sang")):      # the arrow of the way that is gone, at the moment its thing is at
            when = next((q["kshan"] for q in moments if q["cheez"] == p["sang"] and q["shabd"] == p["shabd"] and "kshan" in q), None)
            p.update({} if when is None else {"kshan": when})
        why += [f"{word_!r}: {c} is zero long and nobody says zero: give its value in tak" for word_, c in khaali_ho if not float(world[c]["maan"]["maan"])]
        why += dhalaan_ulta(world, row, moments, thi_)
        for p in list(moments):                          # a tangent or a point stands on what is drawn of its curve: the curve is drawn as far as it goes
            c = p["cheez"]
            if p["kriya"] == "mitna" or c not in world or world[c]["card"]["id"] not in ("naap.bindu", *CHORDS) or not world[c]["par"] or world[world[c]["par"]]["card"]["id"] != "naap.graph":
                continue
            m = world[c]["maan"]
            far = float(m["beech"]) + float(m["gap"]) / 2 if world[c]["card"]["id"] in CHORDS else float(m["maan"])
            for k, x in world.items():
                if x["card"]["id"] in kiski.VAKRA and x["par"] == world[c]["par"] and owner.get(k) == owner.get(c) and x["maan"].get("dikhe") and float(x["maan"]["tak"]) < far - 1e-9 and not any(q["cheez"] == k and "tak" in (q.get("tak") or {}) for q in moments):
                    full = min(float(world[x["par"]]["maan"]["x_tak"]), poora_tak.get(k, 1e6))
                    if full >= far - 1e-9:
                        moments.append({"shabd": p["shabd"], "cheez": k, "kriya": "roop badalna", "tak": {"tak": full}})
                        vastu.change(world, k, {"tak": full})
        for k, x in world.items():                       # a corner has the line on both its sides
            points_ = soch_film._kone(x["maan"]) if x["card"]["id"] == "naap.tukde" and x["maan"].get("dikhe") else []
            at_ = next((i for i, q in enumerate(points_[1:-1], 1) if abs(q[0] - float(x["maan"]["tak"])) < 1e-9), 0)
            if at_ and KONA.search(texts[n - 1]) and any(y["par"] == x["par"] and y["card"]["id"] == "naap.bindu" and y["maan"].get("dikhe") and abs(float(y["maan"]["maan"]) - points_[at_][0]) < 1e-9 for y in world.values()):
                moments.append({"shabd": moments[0]["shabd"], "cheez": k, "kriya": "roop badalna", "tak": {"tak": points_[at_ + 1][0]}})
                vastu.change(world, k, {"tak": points_[at_ + 1][0]})
        spoken = {p.get("cheez") for p in row.get("pal") or []}
        for p in [p for p in moments if p["cheez"] in world and world[p["cheez"]]["card"]["id"] in ("naap.bindu", "naap.gaadi") and "maan" in (p.get("tak") or {})]:
            for c, x in world.items():                   # the velocity it had goes when it goes on to another moment, unless the line speaks of it (2.2f line 12: 10 m/s went along to 4 s)
                if x["card"]["id"] == "naap.teer" and x["maan"].get("dikhe") and c not in spoken and any(q[0] == p["cheez"] for q in (x["jod"].get("hat_x") or x["jod"].get("hat_y") or {}).get("refs", [])):
                    moments.append({"shabd": p["shabd"], "cheez": c, "kriya": "mitna"})
                    vastu.change(world, c, {"dikhe": 0})
        along, leave = saath_rakho(world, row, moments)
        moments += along
        _follow(world, along)
        for c in leave if lead else []:
            hatao[n][1].append(c)
            vastu.change(world, c, {"dikhe": 0})
        for c in [k for k, x in world.items() if x["card"]["id"] == "naap.rekha"] if moments else []:
            begin_ = str(texts[n - 1].split()[0]).strip(".,;:?!'’‘")
            first_, said_ = _khidki(world, c, moments, c in paas_ko and c not in khade_hain, first_maan[c], begin_)      # a line in its real place never comes nearer: the building would grow and go out of the picture (2.4 g line 7)
            moments = ([first_] if first_ else []) + moments
            why += [f"{c}: a dot {said_}"] if said_ else []
        for p in [p for p in moments if p["cheez"] in world and p["kriya"] != "mitna"]:
            c, m = p["cheez"], world[p["cheez"]]["maan"]
            if world[c]["card"]["id"] == "naap.tukde" and SEEDHI.search(texts[n - 1]) and not KONA.search(texts[n - 1]):      # "seedhi line": as far as it is straight; of a ball that hits the wall at 4 s the line under "a = 0" had a corner (2.3 e line 22)
                corner = next((q[0] for q in soch_film._kone(m)[1:-1] if q[0] < float(m["tak"]) - 1e-9), None)
                if corner is not None and corner > float(m.get("se") or -1e9) and not any(x["card"]["id"] in ("naap.bindu", "naap.khadi") and x["maan"].get("dikhe") and x["par"] == world[c]["par"] and float(x["maan"]["maan"]) > corner + 1e-9 for x in world.values()):
                    p["tak"] = dict(p.get("tak") or {}, tak=corner)
                    vastu.change(world, c, {"tak": corner})
            shuru_ = re.fullmatch(r"([A-Za-z])₀", str(m.get("naam") or "")) if world[c]["card"]["id"] in ("naap.bindu", "naap.nishan") and (p.get("tak") or {}).get("maan") is not None and world[c]["par"] and world[world[c]["par"]]["card"]["id"] == "naap.rekha" else None
            if shuru_ and c in the_ and c in ank_tha and abs(ank_tha.get(c, 0.0) - float(p["tak"]["maan"])) > 1e-9:      # the mark called v₀ goes on to 1: what goes is v, and v₀ stays written where it was (2.3 e line 46)
                p["tak"] = dict(p["tak"], naam=shuru_.group(1))
                p["yahan_tha"] = (m["naam"], f"{world[c]['par']}: {ank_tha[c]:.6g}")
                v0_tha[c] = (m["naam"], ank_tha[c])
                vastu.change(world, c, {"naam": shuru_.group(1)})
            elif c in v0_tha and (p.get("tak") or {}).get("maan") is not None and abs(float(p["tak"]["maan"]) - v0_tha[c][1]) < 1e-9:      # back at its start
                p["tak"] = dict(p["tak"], naam=v0_tha.pop(c)[0])
                vastu.change(world, c, {"naam": p["tak"]["naam"]})
        for p in [p for p in moments if p["cheez"] in world and p["kriya"] != "mitna" and world[p["cheez"]]["card"]["id"] in ("naap.ank", "naap.meter")]:
            c, to, naam_ = p["cheez"], (p.get("tak") or {}).get("maan"), str(world[p["cheez"]]["maan"].get("naam") or "")
            if to is not None and float(to) > 0 > ank_tha.get(c, 0.0) and c not in asli_naam and SPEED.search(f"{texts[n - 1]} {p.get('dekha') or ''}") and not SPEED.search(naam_) and not VELOCITY.search(texts[n - 1]):      # "uski speed ghat rahi hai, 3 se 2" of a thing whose velocity is −2: under "v" the 2 would be untrue (2.3 g line 37)
                asli_naam[c] = naam_
                p["tak"] = dict(p["tak"], naam="speed")
                vastu.change(world, c, {"naam": "speed"})
            elif c in asli_naam and (VELOCITY.search(texts[n - 1]) or to is not None and float(to) < 0):
                p["tak"] = dict(p.get("tak") or {}, naam=asli_naam.pop(c))
                vastu.change(world, c, {"naam": p["tak"]["naam"]})
        for c, x in world.items():                       # how much an area is stands in it when the voice has found it, not as it is filled: "+12 m" over "height 3 aur width 4" (2.3 h lines 11 and 25; TG-170)
            if x["card"]["id"] not in ("naap.kshetra", "naap.tikona") or not x["maan"].get("dikhe"):
                continue
            if c in ruka_naam:
                band_, khule_, key = ruka_naam[c]
            elif float(x["maan"].get("ank") or 0):       # its number worked out by the card itself
                likha_ = next((g["text"] for g in vastu.draw(x["card"], dict(x["maan"], dikhe=1), vastu._chain(world, x)[3]) if g["kind"] == "text" and re.search(r"\d", g["text"])), "")
                band_, khule_, key = {"ank": 0}, {"ank": x["maan"]["ank"]}, _jawab(likha_)
            else:
                band_, khule_, key = {"naam": ""}, {"naam": str(x["maan"].get("naam") or "")}, _jawab(x["maan"].get("naam"))
            if not key:
                continue
            at_, mine_ = _bola_kab(key, texts[n - 1]), [p for p in moments if p["cheez"] == c and p["kriya"] != "mitna"]
            if c not in ruka_naam and c not in the_ and mine_ and at_ is None and any(_bola_kab(key, t) is not None for t in texts[n:n + 2]):
                ruka_naam[c] = (band_, khule_, key)
                mine_[0]["tak"] = dict(mine_[0].get("tak") or {}, **band_)
                vastu.change(world, c, band_)
            elif c in ruka_naam and at_ is not None:
                del ruka_naam[c]
                for p in mine_:                          # "3 into 4" is measured, and "12 hua" is two words later
                    p["tak"], p["bina_ank"] = {k: v for k, v in (p.get("tak") or {}).items() if k not in khule_}, 1
                moments.append({"shabd": at_, "cheez": c, "kriya": "dikhna", "tak": khule_})
                vastu.change(world, c, khule_)
        ank_tha = {c: float(x["maan"]["maan"]) for c, x in world.items() if x["card"]["id"] in ("naap.ank", "naap.meter", "naap.bindu", "naap.nishan")}
        moments.sort(key=lambda p: soch_film.soch_place(texts[n - 1], p.get("shabd")))      # as the words are said: a curve that comes on a later word brings its graph then, and the point before it brought its own
        ready.append({"n": n, "hatao": hatao[n], "pal": moments, "maan": row.get("maan") or [], "aam": aam, "kahe": kahe, "jagah": seats.get(n) or {}})
    def axis(p):
        """The axis of a graph a moment means, as a place; "" for any other thing."""
        if world[p.get("cheez")]["card"]["id"] != "naap.graph":
            return ""
        said, maan = f"{p.get('shabd')} {p.get('dekha') or ''}", world[p["cheez"]]["maan"]
        found = next((a for a, how in AXIS if re.search(how, said, re.I)), "")
        close = lambda t: re.sub(r"\s+", "", str(t or "")).lower()
        alone_ = lambda t: bool(re.search(rf"(?<![\w₀-₉]){re.escape(str(t))}(?![\w₀-₉])", said)) if len(str(t)) < 3 else close(t) in close(said)      # "t" is not in "taiyaar"
        unit = lambda k: (re.findall(r"\(([^)]*)\)", str(maan.get(k) or "")) or [""])[-1]
        names = (("x axis", "x_naam"), ("y axis", "y_naam"))
        found = found or next((a for a, k in names if maan.get(k) and alone_(maan[k])), "")      # by its own name, "x(m)"
        qs = {u for _, u in soch.numbers(f"{p.get('shabd')} ")}
        found = found or next((a for a, k in names if unit(k) and qs == {unit(k)} and unit("x_naam") != unit("y_naam")), "")      # by its unit, "2 s se 6 s"
        return f": {found}" if found else ""
    for row in ready:
        us_ka = {}                                       # "daayein jaati axis par label: t (s)", and then "axis par 1 aur 2 ke nishaan": of the same axis
        for p in row["pal"]:
            if p.get("cheez") in world and world[p["cheez"]]["card"]["id"] == "naap.graph":
                meant = axis(p) or (us_ka.get(p["cheez"], "") if re.search(r"(?i)\baxis\s+par\b", str(p.get("dekha") or "")) else "")
                if meant:
                    p["dhuri"] = us_ka[p["cheez"]] = meant
    got, rok = soch_film.lines({}, spec, ready, texts)
    after = vastu.things(spec)
    for row in ready:                                    # what is written: after the things have moved, on the same word
        n, mine = row["n"], got.setdefault(str(row["n"]), [])
        pehle_ = {k: dict(x["maan"]) for k, x in after.items()}
        moves = sorted([e for e in mine if e.get("badlo") and e.get("maan")], key=lambda e: soch_film.soch_place(texts[n - 1], e.get("shabd")))
        def us_pal(word):
            """The world as it stands on a word of the line, before what comes later on it."""
            here, till = {k: dict(x, maan=dict(pehle_[k])) for k, x in after.items()}, soch_film.soch_place(texts[n - 1], word)
            for e in moves:
                if soch_film.soch_place(texts[n - 1], e.get("shabd")) <= till:
                    here[e["badlo"]]["maan"].update(e["maan"])
            return here
        for e in moves:
            vastu.change(after, e["badlo"], e["maan"])
        for p in row["pal"]:
            if p.get("likhna") and world[p["cheez"]]["card"]["id"] == "naap.rekha" and (its := _rekha_par(after, p)):
                p["likhna"], p["cheez"], p["rekha_par"] = its
            elif p.get("likhna") and world[p["cheez"]]["card"]["id"] == "naap.rekha" and (spot := _rekha_ka_ank(after[p["cheez"]]["maan"], p["likhna"])) is not None:
                p["rekha_par"] = f": {spot:.6g}"
            elif p.get("likhna") and world[p["cheez"]]["card"]["id"] == "naap.rekha":      # a sign on a number line stands at the mark or the dot on it
                p["cheez"] = next((k for kind in ("naap.nishan", "naap.bindu") for k, x in after.items() if x["par"] == p["cheez"] and x["card"]["id"] == kind
                                   and x["maan"].get("dikhe")), p["cheez"])
        def jagah(p):
            """On a line, its far end: its middle is where the point stands that the line is about, and a cross there crosses out that."""
            card = after[p["cheez"]]["card"]["id"]
            if "rekha_par" in p:
                return p["rekha_par"]
            side = next((k for t, k in (("Δx", "upar"), ("Δt", "aage")) if re.match(rf"\s*{t}\s+ke\s+saath", str(p.get("dekha") or ""))), "")
            tri = next((k for k, x in after.items() if side and x["card"]["id"] == "naap.tikona" and x["maan"].get("dikhe") and _kiska(world, k) == p["cheez"]), "")
            ends = SIRE_PAR.search(str(p.get("dekha") or "")) if card == "naap.patti" or card in CHORDS and "shuru" in (after[p["cheez"]]["card"].get("jagah") or {}) else None      # "neeche-baayein sire par label: T₁"
            if card == "naap.kshetra":                   # "khadi bhuja par: 3"
                return kshetra_me(after, p)
            if card in ("naap.vakra", "naap.tukde") and re.search(r"(?i)\bshuru\b|\bt\s*=\s*0\b", str(p.get("dekha") or "")) and "shuru" in (after[p["cheez"]]["card"].get("jagah") or {}):
                return ": shuru"
            if ends:                                     # "patti ke baayein sire par t₁"
                return ": shuru" if ends.group(1).lower() in ("baayein", "pehle") else ": sira"
            if soch_film.khadi({"card": card, "maan": after[p["cheez"]]["maan"]}):      # on a line that stands up: the ground at its zero, up and down at its ends
                said__ = str(p.get("dekha") or "")
                return ": 0" if re.search(r"(?i)\b(?:zameen|origin|zero)\b", said__) else ": daayan sira" if re.search(r"(?i)\bupar\b", said__) else ": baayan sira" if re.search(r"(?i)\bneeche\b", said__) else ""
            if tri:                                      # "Δx ke saath 'm'": at that side of its triangle
                p["cheez"] = tri
                return f": {side}"
            return ": sira" if card in CHORDS or card in kiski.VAKRA else ""
        for e in mine:                                   # a ring round the middle of a graph says nothing: the axis that is meant
            if e.get("chamke") and world[e["chamke"].split(":")[0]]["card"]["id"] == "naap.graph":
                p = next((p for p in row["pal"] if p["shabd"] == e.get("shabd") and p["cheez"] == e["chamke"]), {})
                e["chamke"] += p.get("dhuri") or ""
        for p in row["pal"]:                             # "v aur t dono axes ke naam chamkein"
            if p["cheez"] in after and after[p["cheez"]]["card"]["id"] == "naap.graph" and re.search(r"(?i)\bdono\s+axes\b", str(p.get("dekha") or "")):
                mine += [{"chamke": f"{p['cheez']}: {a}", "shabd": p["shabd"]} for a in ("y axis", "x axis") if not any(e.get("chamke") == f"{p['cheez']}: {a}" for e in mine)]
        for p in row["pal"]:
            if p.get("yahan_tha"):
                mine.append({"likho": p["yahan_tha"][0], "par": p["yahan_tha"][1], "shabd": p["shabd"]})
            for spot, w in p.get("sire") or []:
                mine.append({"likho": w, "par": f"{p['cheez']}: {spot}", "shabd": p["shabd"]})
            likhna = p.get("likhna") or []
            sign = next((s for s, k in (("✕ ", "kaato"), ("✓ ", "theek")) if any(q == k for q, _ in likhna)), "")
            if sign and any(k == "likho" for k, _ in likhna):      # "'4 s ki velocity' par ✕": the words are crossed, not the point they stand at
                likhna = [(k, sign + w.strip("✕✓ ") if k == "likho" else w) for k, w in likhna if k not in ("kaato", "theek")]
            likhna = [(k, re.sub(r"^(.*[^\s✕✓])\s*([✕✓])$", r"\2 \1", w) if k == "likho" else w) for k, w in likhna]      # "label: rukne tak doori? ✕": one way of crossing words, the sign before them
            kahan_ = _kahan_likhe(after, p) if p.get("beech_me") is None else ""      # "t₁ ke baad ka hissa, label: ..." is of the part, not of the dot
            if not kahan_ and after[p["cheez"]]["card"]["id"] == "naap.raasta" and re.search(r"(?i)\bdono\s+(?:point|bindu|nishaan)\b.{0,20}\bek\s+hi\b", str(p.get("dekha") or "")):      # "dono point ek hi leti lakeer par, label: usi height": by them, not at the way's end on the ground
                do_ = list(dict.fromkeys(q["cheez"] for q in row["pal"] if q["cheez"] in after and after[q["cheez"]]["card"]["id"] in ("naap.bindu", "naap.nishan") and after[q["cheez"]]["maan"].get("dikhe")))
                kahan_ = do_[-1] if len(do_) > 1 else ""
            if kahan_ and likhna:
                p["cheez"] = kahan_
            likhna = [(k, w.strip(" ,;:")) if k == "likho" else (k, w) for k, w in likhna]
            if after[p["cheez"]]["card"]["id"] == "naap.kshetra" and re.search(r"(?i)\bbhuja", str(p.get("dekha") or "")) and any(k == "likho" and " aur " in w for k, w in likhna):      # "bhujaon par label: u aur T": each by its own side
                w = next(w for k, w in likhna if k == "likho" and " aur " in w)
                likhna = [q for q in likhna if q[1] != w]
                mine += [{"likho": bit.strip(), "par": f"{p['cheez']}: {side}", "shabd": p["shabd"]} for bit, side in zip(w.split(" aur ", 1), ("khadi", "leti"))]
            if after[p["cheez"]]["card"]["id"] == "naap.graph":      # "khadi: a (m s⁻²), leti: t (s)" of a graph that has them on its axes
                dhuri_ = {_kuchh(after[p["cheez"]]["maan"].get(q)) for q in ("x_naam", "y_naam")}
                bits_ = lambda w: [_kuchh(re.sub(r"(?i)^\s*(?:leti|khadi|vertical|horizontal)(?:\s+axis)?\s*:?\s*", "", b)) for b in re.split(r"[,;]", w)]
                kept_ = [(k, w) for k, w in likhna if not (k == "likho" and set(bits_(w)) <= dhuri_)]
                if len(kept_) < len(likhna):
                    mine.append({"chamke": p["cheez"] + (axis(p) or p.get("dhuri") or ": y axis"), "shabd": p["shabd"]})
                likhna = kept_
                if any(k in ("likho", "card") for k, _ in likhna) and SAB_KE_UPAR.search(str(p.get("dekha") or "")):      # "teeno ke upar card: free fall mein motion": over the three graphs, not in the first of them (2.4 i line 39)
                    mine += [{"bada": w, "shabd": p["shabd"]} if len(w) <= BADA else {"likho": w[:40], "par": "upar", "shabd": p["shabd"]} for k, w in likhna if k in ("likho", "card")]
                    likhna = [(k, w) for k, w in likhna if k not in ("likho", "card")]
            tab = us_pal(p["shabd"]) if any(k == "likho" for k, _ in likhna) else after
            likhna = [(k, w) for k, w in likhna if not (k == "likho" and (_padha(after, p["cheez"], w) or any(_padha(tab, c, w) for c, x in tab.items() if x["maan"].get("dikhe") and (c == p["cheez"] or "=" in w or re.fullmatch(r"[A-Z][₀-₉'′]?", w.strip()) and x["par"] and x["par"] == tab[p["cheez"]]["par"]))))]      # it says so already: "a = −1 m s⁻²" over an arrow that reads a = −1 m s⁻²
            own = str(after[p["cheez"]]["maan"].get("naam") or "")
            its_own = {own, *re.split(r"\s*=\s*[+−-]?\s*", own)} if after[p["cheez"]]["card"]["id"] == "naap.teer" else {own}      # "g" of an arrow that reads "a = −g = −9.8 m/s²" stood alone at the far side (2.4 i line 3)
            there = {str(x["maan"].get(q)) for x in after.values() if x["card"]["id"] == "naap.tikona" and x["maan"].get("dikhe") for q in ("aage_naam", "upar_naam")}
            place = (axis(p) or jagah(p)) if any(k != "bada" for k, _ in likhna) else ""
            if p.get("beech_me") is not None and p["cheez"] in after:
                place = f": {p['beech_me']:.6g}"
            named_at = re.search(r"\baxis\s+par\s+nishaan\s*:?\s*([A-Za-z][₀-₉]?)(?![\w₀-₉])", str(p.get("dekha") or "")) if after[p["cheez"]]["card"]["id"] == "naap.graph" else None
            if named_at:                                 # "t axis par nishaan: T (s)": at T, not at the axis's far end (2.3h line 22)
                spot_ = _naam_ka_maan(after, p["cheez"], named_at.group(1), rows)
                place = f": {spot_:.6g}" if spot_ is not None else place
            for k, w in [(k, w) for k, w in likhna if not (k == "likho" and (w in its_own or w in there))]:      # it carries that name already
                if k == "likho" and after[p["cheez"]]["card"]["id"] == "naap.kshetra":
                    place = kshetra_me(after, p, w)
                if k == "bada":
                    mine.append({"bada": w[:24], "shabd": p["shabd"]})
                elif k == "kaato":
                    mine.append({"kaato": p["cheez"] + (place or (": kona" if after[p["cheez"]]["card"]["id"] == "naap.dabba" else "")), "shabd": p["shabd"]})      # over its middle the cross hid the very letter it was for ("t")
                elif k == "likho" and place in (": upar", ": aage") and len(w) <= 6 and after[p["cheez"]]["card"]["id"] == "naap.tikona":      # "Δx ke saath 'm'": the side's own name carries its unit
                    side = place[2:] + "_naam"
                    named_ = f"{re.sub(r' *[(][^)]*[)]$', '', str(after[p['cheez']]['maan'][side]))} ({w})"
                    vastu.change(after, p["cheez"], {side: named_})
                    mine.append({"badlo": p["cheez"], "maan": {side: named_}, "shabd": p["shabd"]})
                else:
                    last = next((e for e in reversed(mine) if e.get("likho") and e.get("par") == p["cheez"] + place), None)
                    if last and w.startswith("=") and len(f"{last['likho']} {w}") <= 40 and last.get("shabd") != p["shabd"]:      # "area = length × breadth", "= 3 × 4", "= 12": one line that grows, never three that stand anyhow
                        last["hate"], w = p["shabd"], f"{last['likho']} {w}"
                    note = {"likho": "✓" if k == "theek" else w[:40], "par": p["cheez"] + place, "shabd": p["shabd"]}
                    if k == "likho" and SOCHTE.search(texts[n - 1]) and not re.search(r"[✕✓?“]", w) and len(w) <= 36:      # "aksar hum sochte hain ki ...": what people think stands there as their thought, never as a fact (2.3 f line 42)
                        note["likho"] = f"“{w}” ?"
                    key = VALUE.get(after[p["cheez"]]["card"]["id"])
                    later = next((e for e in moves if key and e["badlo"] == p["cheez"] and key in e["maan"] and soch_film.soch_place(texts[n - 1], e.get("shabd")) > soch_film.soch_place(texts[n - 1], p["shabd"])), None)
                    if later and not ("=" in w and re.search(r"\d\s*[a-zA-Z⁻¹² ]*\)?\s*[×÷+−]\s*\(?\d", w)):      # (a sum is true wherever the thing goes) true of the value it has now, and it goes on to another one on this line: "+" goes when the dot leaves for minus
                        note["hate"] = later["shabd"]
                    on_ = after[p["cheez"]]
                    then = us_pal(p["shabd"])[p["cheez"]]["maan"].get("beech") if on_["card"]["id"] in CHORDS else None
                    line_ = next((k for k, x in after.items() if x["par"] == on_["par"] and x["card"]["id"] in kiski.VAKRA and x["maan"].get("dikhe")), "") if then is not None and abs(float(then) - float(on_["maan"]["beech"])) > 1e-9 else ""
                    if line_:                            # "a zyada" where the tangent stood at first, "a kam" where it stands at last (2.3d line 32)
                        note["par"] = f"{line_}: {float(then):.6g}"
                    mine.append(note)
        mine[:] = [e for e in mine if not teer_kehta(after, moves, e)]
        dhuri_jale(after, mine, texts[n - 1])
        sum_ = JOD.search(texts[n - 1]) if row["pal"] and not any(after[p["cheez"]]["card"]["id"] in ("naap.board", "naap.talika", "naap.bhaag") for p in row["pal"] if p.get("cheez") in after) else None
        if sum_ and len(sum_.group(0)) <= 40 and not any(re.sub(r"\s", "", sum_.group(1)) in re.sub(r"\s", "", str(e.get("likho") or e.get("bada") or "")) for e in mine):      # "t₁ + t₂ = 2 s + 3 s = 5 s" said over a clock that only ran on to 5 s: the sum stands by it (2.4 g line 46)
            its_ = next((p for p in row["pal"] if p.get("cheez") in after and after[p["cheez"]]["maan"].get("dikhe") and str(p.get("shabd") or "~") in sum_.group(0)), None)
            if its_:
                mine.append({"likho": sum_.group(0).strip(), "par": its_["cheez"], "shabd": its_["shabd"]})
        for word_ in dict.fromkeys(SAID_RATIO.findall(texts[n - 1])) if row["pal"] else []:      # "Δx/Δt" said over a chord, "dv/dt" over a tangent: its slope is that, so it is written by it
            up, along = re.match(r"([Δd])([a-z])/[Δd]([a-z])", word_).group(2, 3)
            shown_ = " ".join([str(e.get(k) or "") for e in mine for k in ("likho", "bada")] + [g["text"] for k, x in after.items() if x["maan"].get("dikhe") for g in naap_aankh._marks(after, k) if g["kind"] == "text"])
            if word_ in re.sub(r"\s*/\s*", "/", shown_) or all(q in shown_ for q in word_.split("/")):
                continue
            first_of = lambda k, a: str(after[after[k]["par"]]["maan"].get(a) or "")[:1]
            on_ = next((k for k, x in after.items() if x["card"]["id"] in CHORDS and x["maan"].get("dikhe") and x["par"] and first_of(k, "y_naam") == up and first_of(k, "x_naam") == along
                        and bool(float(x["maan"]["gap"])) == (word_[0] == "Δ")), "")
            if on_:
                mine.append({"likho": f"slope = {word_}", "par": f"{on_}: sira", "shabd": word_})
    for said in rok:
        m = re.match(r"line (\d+): (.*)", said)
        if m:
            baaki.setdefault(int(m.group(1)), []).append(m.group(2))
    if model:
        whose_ = [dict(r, kiski=o) for r, o in zip(rows, kiski.har_line(rows, owner))]
        likh_do(spec, got, whose_, naap_aankh.jaanch(spec, got, whose_, model), owner)
        for said in naap_aankh.jaanch(spec, got, whose_, model):
            m = re.match(r"line (\d+): (.*)", said)
            baaki.setdefault(int(m.group(1)), []).append(m.group(2))
    for n, why in _bola(spec, got, ready, texts, owner, model).items():
        baaki.setdefault(n, []).extend(why)
    for n, why in maang.jaanch(spec, got, rows).items():
        baaki.setdefault(n, []).extend(why)
    for n, why in _bheed(spec, got, ready).items():
        baaki.setdefault(n, []).extend(why)
    return {"vastu": spec, "n": got, "baaki": {n: list(dict.fromkeys(w)) for n, w in baaki.items() if w}}


def likh_do(spec: dict, got: dict, rows: list, said: list, owner: dict) -> None:
    """A number the form wants on the screen which stands between two marks of its scale ("117.5 m" on a road numbered by tens) is written
    by the thing that stands there: the form gives it as it is written (``likho``)."""
    for one in said:
        m = re.match(r"line (\d+): nahi dikha: ([^,]*) ka (\S+) \((-?[\d.e+]+)\) screen par", one)
        row = next((r for r in rows if m and int(r["n"]) == int(m.group(1))), None)
        if not row:
            continue
        want = next((e for e in row.get("maan") or [] if isinstance(e.get("puch"), dict) and e.get("screen") is not False and e.get("likho") and
                     any(abs(abs(float(v)) - abs(float(m.group(4)))) <= 0.006 * abs(float(m.group(4))) + 1e-9 for v, _ in soch.numbers(f"{e['likho']} "))), None)
        world = vastu.things(spec)
        for r in rows:
            for e in got.get(str(r["n"])) or []:
                if e.get("badlo") and e.get("maan"):
                    vastu.change(world, e["badlo"], e["maan"])
            if r is row:
                break
        cards_ = {"x": ("naap.gaadi", "naap.bindu"), "v": ("naap.teer", "naap.meter", "naap.gaadi", "naap.bindu"), "a": ("naap.teer",), "kab": ("naap.ghadi", "naap.bindu")}.get(m.group(3), ("naap.patti", "naap.gaadi", "naap.bindu"))
        entries = got.setdefault(str(row["n"]), [])
        its = [k for c in cards_ for k, x in world.items() if x["card"]["id"] == c and x["maan"].get("dikhe") and (row.get("kiski") or owner).get(k, owner.get(k)) == m.group(2)]
        last = next((e for e in reversed(entries) if e.get("badlo") in its and e.get("shabd")), None)
        if want and last and len(str(want["likho"])) <= 24 and not teer_kehta(world, [e for e in entries if e.get("badlo") and e.get("maan")], want) and not any(e.get("likho") == want["likho"] for e in entries):
            entries.append({"likho": str(want["likho"]), "par": last["badlo"], "shabd": last["shabd"]})


def _kaun_kaun(text: str) -> set:
    """Every place in an order that a line names: "Chauthe aur paanchve column" is {4, 5}."""
    return {i for i, k in enumerate(KRAM, 1) if re.search(rf"(?i)\b{k}\w*", text)}


def _bola(spec: dict, got: dict, ready: list, texts: list, owner: dict | None = None, model: dict | None = None) -> dict:
    """Lines whose voice says a quantity that nothing on the screen stands at (NIYAM F-0a, dikhaya = bola)."""
    world, out, kiska_ab = vastu.things(spec), {}, dict(owner or {})
    own = {k: str(x["maan"].get("naam") or "") for k, x in world.items()}
    for row in ready:
        n, before = row["n"], naap_aankh.khade(world)
        table, lit = next((k for k, x in world.items() if x["card"]["id"] == "naap.talika"), ""), {"roshan_k": set(), "roshan_p": set()}
        dots = {k for k, x in world.items() if x["maan"].get("dikhe")}        # a name goes when two dots meet; its dot was there
        gaye_naam = set()                                # a name one thing had on this line before it took another: "v₁ = 2", and then "v₂ = 1"
        for e in got.get(str(n)) or []:
            if e.get("badlo") and e.get("maan"):
                gaye_naam |= {str(x["maan"].get("naam")) for x in world.values() if x["maan"].get("dikhe") and x["maan"].get("naam")}
                vastu.change(world, e["badlo"], e["maan"])
                dots |= {k for k, x in world.items() if x["maan"].get("dikhe")}
                for k in lit:
                    lit[k] |= {int(e["maan"][k])} if e["badlo"] == table and e["maan"].get(k) else set()
                before += naap_aankh.khade(world)        # what it passes on this line was seen too ("2 s se ghataakar 1 s")
        written = " ".join(str(e.get(k) or "") for e in got.get(str(n)) or [] for k in ("likho", "bada")) + " " + \
            " ".join(str(v) for x in world.values() if x["maan"].get("dikhe") for k, v in x["maan"].items() if re.fullmatch(r"p\d|naam", k))
        axes = any(world[p["cheez"]]["card"]["id"] in ("naap.graph", "naap.rekha") for p in row["pal"] if p["cheez"] in world)
        gone = [q for q in naap_aankh.bola_khada(world, texts[n - 1], axes, before) if q.split()[0] not in written]
        shown = written + " " + " ".join(g["text"] for k, x in world.items() if x["maan"].get("dikhe")
                                         for g in vastu.draw(x["card"], x["maan"], vastu._chain(world, x)[3]) if g["kind"] == "text")
        names = [t for t in dict.fromkeys(NAAM.findall(texts[n - 1])) if t not in shown and t not in gaye_naam and not any(own.get(k) == t for k in dots)]
        close = lambda t: re.sub(r"[\s*·]", "", t)
        signs = [t for t in dict.fromkeys(SAID_RATIO.findall(texts[n - 1])) if close(t) not in close(shown) and not all(x in shown for x in t.split("/"))]
        signs += [t for t in dict.fromkeys(SAID_OF.findall(texts[n - 1])) if close(t) not in close(shown)]
        if signs:                                        # "x(4.0) = a + 16b aur x(2.0) = a + 4b" over a board with one of the two
            out.setdefault(n, []).append(f"the voice says {', '.join(signs)} and it is written nowhere")
        there = {float(q) for q in re.findall(r"\d+(?:\.\d+)?", shown)}
        exact = [q for q in dict.fromkeys(re.findall(r"(?<![\w.])\d+\.\d{3,}", texts[n - 1])) if float(q) not in there and not any(abs(abs(float(v)) - float(q)) < 1e-12 for v, _, _ in before)]
        if exact and row["pal"]:                         # 3.840002 said over a box that reads 3.8400
            out.setdefault(n, []).append(f"the voice says {', '.join(exact)} and it is written nowhere")
        if names:                                        # "T₁ uska neeche-baayein hissa hai" over a line with no T₁ on it
            out.setdefault(n, []).append(f"the voice names {', '.join(names)} and it is written nowhere: give it as a dot with its naam, or a label")
        mean = [f"the voice names {_bola_naam(dict(world, **{k: dict(x, apna=own[k])}), k, texts[n - 1])} and that dot is not on the screen" for k, x in world.items()
                if x["card"]["id"] == "naap.bindu" and not x["maan"].get("dikhe") and k not in dots and row["pal"] and _bola_naam(dict(world, **{k: dict(x, apna=own[k])}), k, texts[n - 1]) and own[k] not in shown]      # a sign a box carries is written there
        spoken = {p["cheez"] for p in row["pal"]}
        for word, k in (("column", "roshan_k"), ("row", "roshan_p")):      # the fifth column is spoken of and the third one lit (28 December 2026)
            want = _kaun_kaun(texts[n - 1]) if table in spoken and re.search(rf"(?i)\b{word}\b", texts[n - 1]) else set()
            here = lit[k] | ({int(world[table]["maan"].get(k) or 0)} if table else set())
            if want - here and not (want & here and len(want) > 1 and k == "roshan_p"):
                mean.append(f"the voice speaks of {word} {', '.join(map(str, sorted(want)))} and what is lit is {', '.join(map(str, sorted(here - {0}))) or 'nothing'}")
        mean += naap_aankh.ek_naam(world, texts[n - 1]) + naap_aankh.alag_chaudai(world, {p["cheez"] for p in row["pal"]})
        mean += [f"{p['shabd']!r}: the slope of {p['cheez']} is to be measured and nothing measures it" for p in row["pal"]
                 if p["kriya"] == "naapna" and p["cheez"] in world and world[p["cheez"]]["card"]["id"] in (*CHORDS, "naap.tukde", "naap.vakra") and world[p["cheez"]]["maan"].get("dikhe")
                 and not (float(world[p["cheez"]]["maan"].get("ank") or 0) and world[p["cheez"]]["card"]["id"] in CHORDS and any(x["card"]["id"] == "naap.tikona" and x["maan"].get("dikhe") and x["par"] == world[p["cheez"]]["par"] for x in world.values()))
                 and not any(x["card"]["id"] == "naap.tikona" and x["maan"].get("dikhe") and (_kiska(world, k) or p["cheez"]) in (p["cheez"], *([_kiska(world, k)] if world[p["cheez"]]["card"]["id"] == "naap.vakra" else [])) and x["par"] == world[p["cheez"]]["par"] for k, x in world.items())]
        if FARQ.search(f"{texts[n - 1]} {' '.join(str(p.get('dekha') or '') for p in row['pal'])}"):      # a difference is spoken of: it is seen, or the line is not done (2.2e line 6: 3.84000002 on 3.84)
            on: dict = {}
            for k, x in world.items():
                if x["maan"].get("dikhe") and x["card"]["id"] in ("naap.bindu", "naap.nishan") and x["par"] and world[x["par"]]["card"]["id"] == "naap.rekha":
                    on.setdefault(x["par"], []).append((k, float(x["maan"]["maan"])))
            for par, these in on.items():
                wide = abs(float(world[par]["maan"]["tak"]) - float(world[par]["maan"]["se"]))
                mean += [f"{a} and {b} are {abs(u - v):.3g} apart on a scale {wide:g} long: the difference the line speaks of cannot be seen" for i, (a, u) in enumerate(these) for b, v in these[i + 1:] if 0 < abs(u - v) < 0.012 * wide]
        for p in row["pal"]:                             # "chord P₁P₂ se alag": what it is compared with is there too
            seen_ = f" {sawaal._plain(p.get('dekha') or '')} "
            mean += [f"{p['shabd']!r}: {p['dekha']!r} asks for {k} and it is not on the screen" for k, x in world.items()
                     if len(k) > 1 and k not in dots and not x["maan"].get("dikhe") and f" {sawaal._plain(k)} " in seen_ and k != p["cheez"]]
        kiska_ab.update({p["cheez"]: p["kis"] for p in row["pal"] if p.get("kis")})
        if "?" not in texts[n - 1]:                      # on a question the thing waits where it is, for what it will do is asked
            mean += [f"{a} says {u} and {b} says {v}, and there is no moment of this motion at which both are so" for a, u, b, v in ek_pal.jhagda(world, kiska_ab, model)]
        if mean:
            out.setdefault(n, []).extend(dict.fromkeys(mean))
        if gone:
            out[n] = out.get(n, []) + [f"the voice says {', '.join(gone)} and nothing on the screen stands there"]
    return out


FARQ = re.compile(r"(?i)\b(?:upar|neeche)\s+hi\b|\bek\s+hi\s+taraf\b|\bgap\b|\bfarq\b|\bthoda\s+sa\s+(?:upar|neeche|zyada|kam)\b")


def _follow(world: dict, moments: list) -> None:
    """The reading copy of the world goes where these moments take it."""
    for p in moments:
        tak = {k: v for k, v in (p.get("tak") or {}).items() if k != "zoom"}
        chord = _refs(world, p["cheez"]) or p["cheez"]
        for k, v in tak.items():
            at = p["cheez"] if k in world[p["cheez"]]["maan"] and k not in world[p["cheez"]]["jod"] else chord
            if k in world[at]["maan"] and k not in world[at]["jod"]:
                vastu.change(world, at, {k: v})


SUTR = re.compile(r"[=→÷×/²³ⁿ⁻√±]|\bd[xt]\b|lim\b")
BACHE = re.compile(r"(?i)\b(?:bach[aeo]|bachta|reh jaaye)\s+(?:sirf\s+)?(\S[^,;]*)")


AAGE = re.compile(r"(?i)(?:\bke\s+aage\s*:?\s*['‘“\"]?|^\s*)(=[^'’”\"]+?)(?:\s+(?:likha|likhe|jude|aaye|bane)\b.*)?(?=['’”\"]|$)")      # "equation ke aage '= dx/dt'", "= 3.84 m s⁻¹ likha aaye"
BADAL = re.compile(r"[‘'“\"]([^’'”\"]+)[’'”\"]\s+(?:sikud|khul|badal|hat|ban)\s+kar\s+[‘'“\"]?([^’'”\"]+?)[’'”\"]?(?:\s+(?:aaye|bane|ho\s+jaaye|ban\s+jaaye))?\s*$")
NEECHE = re.compile(r"(?i)^\s*(?:uske\s+)?(?:neeche|upar|[a-z-]*patti|pankti|nay[ai]\s+(?:line|pankti))\s*(?:label\s*)?:\s*(.+?)(?:\s*;\s*ruk\w*)?\s*$")
SAATH_IKAI = re.compile(r"(\S{1,4})\s+ke\s+saath\s+'?([^\s,']{1,6})'?\s*(?:,|aur|$)\s*")
UNIT = ("lim", "sin", "cos", "tan", "log", "mol", "atm", "min")


LINE_KAUNSI = re.compile(r"(?i)\b(?:pehli|doosri|teesri|chauthi|agli|nayi|aakhri|ek|us(?:ki)?|neeche\s+ki)\s+line\s*:\s*([^;]+)$")


def _sirf_sutr(text: str) -> bool:
    """Nothing but a formula: no word of the language in it."""
    return bool(SUTR.search(text)) and len(text) <= 60 and all(len(w) <= 2 and w.lower() not in ("ka", "ki", "ke", "se", "ko", "ho", "do") or w in UNIT for w in re.findall(r"[A-Za-z]+", text))


def _likha(one: dict, words: list) -> list:
    """The lines a moment writes on a board: its ``tak`` (the line itself), "bache 2t", one card's or one pair of quotes' words, or
    the spoken word when it is a formula. [] when the form does not say it in so many words: a board is never written by guess
    ("kitaab mein band, teer aage" stood on one in the first try, 28 December 2026)."""
    tak, word, seen = str(one.get("tak") or "").strip(), str(one.get("shabd") or "").strip(), str(one.get("dikhe") or "").strip(" .")
    if tak:
        return [tak]
    line = LINE_KAUNSI.search(seen)
    if line and SUTR.search(line.group(1)):              # "signs ka card khule, pehli line: v₀ = +20 m/s": that line, and nothing of how it comes
        return [line.group(1).strip(" .'’‘")]
    if BACHE.search(seen):
        return [BACHE.search(seen).group(1).strip()]
    if re.search(r"(?i)\b(?:do|dono|teen|teeno)\s+card\b", seen):
        return []                                       # two boards at once: this world lists one
    if SAATH_IKAI.search(seen) and not SAATH_IKAI.sub("", seen).strip():      # "x ke saath m, t ke saath s"
        return [", ".join(f"{a} ({b})" for a, b in SAATH_IKAI.findall(seen))]
    if NEECHE.search(seen):
        return [NEECHE.search(seen).group(1).strip()]
    parts = [x.strip("'’‘“”\" ") for x in re.split(r"\s+(?:aur|phir)\s+|\s*;\s*", seen)]
    if all(_sirf_sutr(x) for x in parts):
        return parts                                    # the moment shows formulas and nothing else: "x(4.0) = a + 16b aur x(2.0) = a + 4b"
    said = [w for k, w in words if k in ("card", "likho")]
    if len(said) > 1:
        return []                                       # two pieces, and nothing says how they stand together
    if said and (SUTR.search(said[0]) or re.search(r"\d", said[0]) or re.search(r"(?i)\bcard\s*:", seen)) and "✕" not in seen:
        return [re.sub(r"(?i)^poora\s*:?\s*", "", said[0])]
    bare = re.sub(r"(?:\s+(?![a-z]{1,3}$)[A-Za-z]{3,})+$", "", word)          # "b = 2.5 m s⁻² rakho" is spoken; "b = 2.5 m s⁻²" is written
    return [bare] if _sirf_sutr(bare) else []


def _awaaz_sutra(line: str) -> str:
    """The longest formula the voice itself says in a line: "v = lim Δt→0 Δx/Δt"; ""."""
    runs, now = [], []
    for w in [*line.split(), "."]:
        bare = w.strip(".,;:?!")
        core = re.sub(r"[()²³ⁿ⁰-⁹⁻]", "", bare)
        if bare and (core != bare and re.fullmatch(r"|\d*[a-zA-ZΔ]{1,2}[₀-₉]*", core) or re.fullmatch(r"(?=.*[\dΔ])(?=.*[a-zA-ZΔ])[\da-zΔ]+", core) or SUTR.search(bare) or re.fullmatch(r"[\d.()+−-]+", bare) or bare in UNIT or re.fullmatch(r"[A-Za-zΔ][₀-₉⁰-⁹²³]*|\d*[a-z]{1,2}[²³]?", bare)) and bare not in ("ka", "ki", "ke", "se", "ko", "ho", "do", "is"):
            now.append(bare)
        else:
            runs.append(now)
            now = []
        if w[-1:] in ".,;:?!" and now:
            runs.append(now)
            now = []
    best = max(runs, key=len, default=[])
    return " ".join(best) if len(best) > 2 and "=" in best else ""


def _pool(thing: dict, one: dict, words: list, lines: list, voice: str) -> list:
    """The board's own lines, given whole with the things, that a moment brings: the one its words are part of, or the one that
    says what the voice says now. Nothing is made up: they are the writer's lines."""
    pool = [x for x in thing.get("poora") or [] if x]
    if not pool:
        return []
    plain = lambda t: sawaal._plain(t).replace(" ", "")
    bits = lambda t: {w for w in re.findall(r"[^\s=+×÷·,;:()?→]+", str(t).lower()) if len(w) > 1 or not w.isascii()}
    said, out = bits(voice), []
    for want in lines or [w for k, w in words if k in ("likho", "card", "lamba")]:
        near = [x for x in pool if plain(want) and plain(want) in plain(x)]
        near = [x for x in near if len(plain(want)) >= (0.65 if lines else 0.6) * len(plain(x)) or not lines and bits(x) and len(bits(x) & (said | bits(want))) >= 0.6 * len(bits(x))]
        near = [x for x in near if x.replace(" ", "") == str(want).replace(" ", "")] or near      # "dₛ ∝ v₀²" is that line, not dₛ = −v₀²/2a before it (2.4k line 16)
        out += near[:1] if lines else near               # a line the moment itself gives is made whole only when most of it is there: "0.08 × 48" is not the line that ends in the answer
    if not out and not lines and not words and one.get("kriya") in ("dikhna", "bas dikhana", "likhna", "roop badalna"):      # a moment with words of its own (a big word, a quote) does not ask for another line
        best = max(pool, key=lambda x: (len(bits(x) & said) / max(1, len(bits(x))), -pool.index(x)))
        if bits(best) and len(bits(best) & said) >= 0.6 * len(bits(best)) or len(pool) == 1:
            out = [best]
    return list(dict.fromkeys(out))


SAB_LINES = re.compile(r"(?i)\b(do|dono|teen|teeno|teenon|chaar|chaaron|saari|saare|sab|sabhi|har)\b(?:\s+(?:hi|ki|ke))?\s*(?:\S+\s+)?(?:equations?|lines?|kadam|sutra|formula\w*)\b")
KITNI = {"do": 2, "dono": 2, "teen": 3, "teeno": 3, "teenon": 3, "chaar": 4, "chaaron": 4}
GINTI_K = tuple(KITNI)
WALI = re.compile(r"(?i)(\S{1,6})\s+wal[aei]\b|(\S{1,3})\s+wal[aei]\s+(?:kadam|line)")
EK = r"(?:d[xytvrs]|[A-Za-zΔθωλμρστ][₀-₉]?(?:²)?)"
EK_CHINH = re.compile(r"(?i)(?:^|\b(?:dono|teeno|saare?|sab|har|ka|ke|ki|mein|se|sirf|wala|bhi)\s+)(d[xytvrs]|[A-Za-zΔθωλμρστ][₀-₉]?(?:²)?)\s+(?:(?:ek\s+saath|\w+)\s+)?(chamk\w*|halk\w*|dhundhl\w*|gayab|ud\b|mit\w*|khatam|kat(?:e|en|i|-te|te|ti|ta|kar|\s+jaa\w+)?\b)")
BANDHE = {"sin", "cos", "tan", "cot", "sec", "log", "ln", "lim", "max", "min", "exp", "ka", "ki", "ke", "se", "ko", "ya", "aur", "par", "hai", "jab", "bina", "sirf"}


def chinh_lagao(line: str, sign: str, how: str) -> str:
    """A written line with one sign of it lit or faded wherever it stands ("t" of ½at² and of v₀t, not of dv/dt or of a word)."""
    a, b = vastu.CHINH[how]
    def put(m):
        run = m.group(0)
        letters = re.sub(r"[₀-₉²³⁻¹\u0304]", "", run)
        if letters.lower() in BANDHE or len(letters) > 3:
            return run
        return re.sub(rf"(?<![dΔ∂]){re.escape(sign)}(?![₀-₉\u0304])", lambda q: f"{a}{q.group(0)}{b}", run)
    return re.sub(r"[A-Za-zΔ-ωāēīōūv̄][A-Za-zΔ-ωāēīōū₀-₉²³\u0304]*", put, line)


def _board(thing: dict, one: dict, words: list, voice: str = "") -> dict | None:
    """What a moment does on a board: several of its lines at once, one sign in all of them, or its next line (``_ek_line``). What was
    lit before goes out when something else is."""
    maan = thing["maan"]
    many = int(maan["panktiyan"])
    lines = {i: str(maan[f"p{i}"]) for i in range(1, many + 1) if str(maan[f"p{i}"])} if maan.get("dikhe") else {}
    clean = {f"p{i}": vastu.bina_chinh(line) for i, line in lines.items() if vastu.CHINH_BINA.search(line)}
    act, seen, tak = one.get("kriya"), str(one.get("dikhe") or ""), str(one.get("tak") or "").strip()
    off = {k: 0 for k in ("roshan_kai",) if maan.get(k)}
    if tak and re.search(r"(?i)\bkhaali\b", seen) and re.search(r"(?i)\bjagah\b", tak) and not SUTR.search(tak) and act != "mitna":      # "equation ki jagah": empty lines, to be filled
        return dict({f"p{i}": "" for i in range(1, many + 1)}, roshan_p=0)
    if tak and sawaal._plain(tak) in (sawaal._plain(thing.get("naam") or "~"), "board"):      # "tak Board": it is where it stands, not a line
        one = {k: v for k, v in one.items() if k != "tak"}
        tak = ""
    both_signs = re.search(r"([+−])\s+aur\s+([+−])\s+(?:\w+\s+)?chamk", seen) if lines and not tak and act in ("chamakna", "bas dikhana") else None
    if both_signs:                                       # "+ aur − chamkein": the sign of every number that has one
        a, b = vastu.CHINH["roshan"]
        got = {f"p{i}": re.sub(r"(?<=[=(,:]\s)([+−])(?=\s?[\w₀-₉])|(?<=[=(,:])([+−])(?=\s?[\w₀-₉])|^([+−])(?=\s?\w)", lambda q: f"{a}{q.group(0)}{b}", vastu.bina_chinh(line)) for i, line in lines.items()}
        if any(a in v for v in got.values()):
            return dict(off, **got, roshan_p=0)
    asks = re.match(r"\s*(\S.{0,30}?)\s+ke\s+(?:paas|aage|upar|saath)\s+[‘'“\"]?\?[’'”\"]?\s*$", seen) if lines and not tak and act != "mitna" else None
    if asks:                                             # "0.2 s ke paas '?'": that line is asked about
        at = next((i for i in sorted(lines, reverse=True) if asks.group(1).strip() in vastu.bina_chinh(lines[i])), 0)
        if at:
            return dict(off, **clean, roshan_p=at)
    flat = lambda q: re.sub(r"\s+", "", vastu.bina_chinh(q))
    together = [i for i, line in lines.items() if "=" in line and re.search(rf"(?<![\w−-]){re.escape(flat(line))}(?![\w₀-₉])", flat(seen).replace("aur", " aur ").replace("saath", " saath ").replace("dono", " dono "))] if lines and not tak and act in ("chamakna", "bas dikhana") and re.search(r"(?i)\bchamk", seen) else []
    if len(together) > 1:                                # both are said to be one thing: both are lit, not the last of them (2.4 k line 14)
        return dict(clean, roshan_kai=sum(2 ** (i - 1) for i in together), roshan_p=0)
    lit_ = int(float(maan.get("roshan_p") or 0)) or next((i for i in sorted(lines, reverse=True) if vastu.CHINH_BINA.search(lines[i])), 0)
    usme = re.search(rf"(?i)\b(?:us|is)me(?:in)?\s+({EK}(?:\s*(?:,|aur)\s*{EK})*)\s+(?:\w+\s+)?chamk", seen) if lit_ in lines and not tak and act in ("chamakna", "bas dikhana") else None
    if usme:                                             # "usme y aur v chamkein": in the line that is being read; "y" was looked for from the foot of the board up (2.4 i line 19)
        line = vastu.bina_chinh(lines[lit_])
        for q in re.split(r"\s*(?:,|\baur\b)\s*", usme.group(1)):
            line = chinh_lagao(line, q, "roshan")
        if vastu.CHINH_BINA.search(line):
            return {**off, **clean, f"p{lit_}": line, "roshan_p": lit_}
    beside = [w for k, w in words if k == "likho"]
    if lit_ in lines and not tak and act == "bas dikhana" and beside and not any(sawaal._plain(w).replace(" ", "") in sawaal._plain(vastu.bina_chinh(h)).replace(" ", "") for w in beside for h in lines.values()):
        return {"roshan_p": lit_}                        # "minus ke paas: 'v² minus?', phir ✕": the words come beside the board, and the line they are about stays lit (2.4 i line 10)
    sign = EK_CHINH.search(seen) if lines and not tak and act in ("chamakna", "mitna", "bas dikhana", "roop badalna") else None
    if sign:
        kate = sign.group(2).lower().startswith("kat")   # "dono dx kat-te dikhein": they are struck out in the line that is read; the whole line went from the board (2.4 f line 3)
        how = "kata" if kate else "roshan" if sign.group(2).lower().startswith("chamk") and act != "mitna" else "halka"
        read_ = int(float(maan.get("roshan_p") or 0))
        got = {f"p{i}": chinh_lagao(vastu.bina_chinh(line), sign.group(1), how) for i, line in lines.items() if not kate or i == (read_ if read_ in lines else max(lines))}
        if any(v != vastu.bina_chinh(lines[int(k[1:])]) for k, v in got.items()):
            return dict(off, **got, roshan_p=0)
    piece = re.match(r"(?:p\d\s+ka\s+|board\s+par\s+)?(\S.{0,34}?)\s+(?:(?:ek|doosre|apne|alag)\s+rang\s+mein\s+|\w+\s+)?(chamk\w*|mit\w*|halk\w*|gayab|kat\w*|khatam)", seen) if lines and not tak and act in ("chamakna", "mitna", "roop badalna") else None
    whole_ = re.sub(r"^(?:p\d\s+ka\s+|board\s+par\s+)", "", seen[: piece.start(2)]).split() if piece else []
    for cut in range(len(whole_), 0, -1):                # "(v + v₀) chamke", "p1 ka v₀t mit jaaye": that piece, where it stands; the longest that does
        bit = " ".join(whole_[:cut])
        if bit.isalpha() or not re.search(r"[=+−×÷/()²³₀-₉½\d]", bit):
            continue
        if any(bit == vastu.bina_chinh(line) for line in lines.values()):      # "v = v₀ + at chamke" is the whole line: "v = v₀ +" was lit and its "at" was not (2.4 a line 5)
            return {**off, **clean, "roshan_p": next(i for i in sorted(lines, reverse=True) if vastu.bina_chinh(lines[i]) == bit)}
        if re.search(r"[=+−×÷/(]$", bit):
            continue
        at = next((i for i in sorted(lines, reverse=True) if bit in vastu.bina_chinh(lines[i]) and bit != vastu.bina_chinh(lines[i])), 0)
        if at:
            a, b = vastu.CHINH["roshan" if piece.group(2).lower().startswith("chamk") else "halka"]
            return {**off, **clean, f"p{at}": vastu.bina_chinh(lines[at]).replace(bit, f"{a}{bit}{b}", 1), "roshan_p": at}
    side = re.search(r"(?i)\b(baay|daay)\w*\s+taraf\b", seen) if lines and not tak and act in ("chamakna", "bas dikhana") else None
    if side:
        at = int(float(maan.get("roshan_p") or 0)) or max(lines)
        at = at if "=" in lines.get(at, "") else next((i for i in sorted(lines, reverse=True) if "=" in lines[i]), 0)
        if at:
            line = vastu.bina_chinh(lines[at])
            left, right = line.split("=", 1)
            a, b = vastu.CHINH["roshan"]
            return {**off, **clean, f"p{at}": f"{a}{left.strip()}{b} = {right.strip()}" if side.group(1).lower() == "baay" else f"{left.strip()} = {a}{right.strip()}{b}", "roshan_p": at}
    group = SAB_LINES.search(seen) if lines and not tak and act in ("chamakna", "bas dikhana", "naapna", "mitna") else None
    only = next((q for m in WALI.finditer(seen) for q in m.groups() if q and not q.isalpha() or q and len(q) == 1), "") if lines and not tak else ""
    if group or only and re.search(r"(?i)\b(?:lines|kadam|equations)\b", seen):
        pick = [i for i, line in lines.items() if ("=" in line or not group) and (not only or only in vastu.bina_chinh(line))]
        want = KITNI.get(group.group(1).lower(), 0) if group else 0
        pick = pick[-want:] if want and not only else pick
        if pick:
            mask = sum(2 ** (i - 1) for i in pick)
            return dict(clean, **({"kata_kai": mask, "roshan_p": 0, "roshan_kai": 0} if "✕" in seen else {"roshan_kai": mask, "roshan_p": 0}))
    label = maang.likhe(re.sub(r"\s*[✕✓]\s*$", "", seen)) if not tak else ""      # "... ke neeche label: rukne tak doori? ✕": the words are crossed, and still those words
    number = re.search(r"(?i)\bke\s+aage\s+label\s*:\s*(\([\d.]+[a-z]?\))", seen) if lines and not tak else None
    if number:                                           # "... ke aage label: (2.5), dabba bane": the equation gets its number, and is lit
        at = next((i for i, line in sorted(lines.items(), reverse=True) if sawaal._plain(vastu.bina_chinh(line)).replace(" ", "") in sawaal._plain(seen).replace(" ", "")), int(float(maan.get("roshan_p") or 0)) or max(lines))
        return {**off, **clean, "roshan_p": at}
    if label and SUTR.search(label) and "=" in label and (re.search(r"(?i)\bkhaali\b", seen) or not lines or act == "roop badalna"):      # "khaali line chamke, label: v² = ? (t ke bina)": that is what stands on it
        one = dict(one, tak=label, kriya="dikhna")
    if clean:
        thing = dict(thing, maan=dict(maan, **clean))
    got = _ek_line(thing, one, words, voice)
    if got is None and label and len(label) <= 40 and act != "mitna" and lines:      # only words are to be written: they stand beside the board
        return dict(off, **clean)
    if got is None:
        return None
    if off and ("roshan_p" in got or "p1" in got):
        got = dict(off, **got)
    if maan.get("kata_kai") and "p1" in got:
        got = dict(got, kata_kai=0)
    return dict(clean, **got) if clean and got else got


def _nayi(given: str, have: list) -> bool:
    """Whether what is to light is a whole equation the board does not have yet: it is written then ("v² = v₀² + 2ax" of three that the
    voice names one by one; until 29 December 2026 the last line with a "=" was lit in its place)."""
    flat = lambda t: re.sub(r"\s+", "", vastu.bina_chinh(str(t)))
    left, sign, right = flat(given).partition("=")
    on = lambda t: any(flat(t) in flat(h) for h in have)
    return bool(sign and left and right and "?" not in given and not on(given) and not all(on(t) for t in re.split(r",\s+", given)))      # "a = 8.5 m,  b = 2.5 m s⁻²" of two lines that stand there


def _ek_line(thing: dict, one: dict, words: list, voice: str = "") -> dict | None:
    """The board's next line filled and lit, the line that is spoken of lit, or {} when the board only comes; on a full board the
    first line goes. None when what it should say is not said."""
    maan = thing["maan"]
    many = int(maan["panktiyan"])
    have = [str(maan[f"p{i}"]) for i in range(1, many + 1) if str(maan[f"p{i}"])] if maan.get("dikhe") else []      # it comes back clean
    plain = lambda t: sawaal._plain(str(t).replace("−", "-")).replace(" ", "")      # with its signs: "dₛ = v₀²/2a" is not the line "dₛ = −v₀²/2a" that stands there (2.4 k line 13)
    act, seen = one.get("kriya"), str(one.get("dikhe") or "")
    full = lambda lines, lit: dict({f"p{i + 1}": lines[i].replace("|", "∣") if i < len(lines) else "" for i in range(many)}, roshan_p=lit)      # a plain bar parts a line into its pieces: |v| came out as v
    quoted = [w for k, w in words if k in ("likho", "card")] + [w.strip("'’‘,.") for w in seen.split() if SUTR.search(w)]
    def where(t):
        """The line that holds these words: as whole words ("lim" is not in "limit"), or as a piece of a formula."""
        whole = lambda h: re.search(rf"(?<![\w]){re.escape(str(t).strip())}(?![\w])", h)
        lit = int(maan.get("roshan_p") or 0) - 1           # the line that is being read, else the last that was written: "is formula mein at" is of v = v₀ + at, not of the step before it (2.3e line 41)
        rows_ = [(i, have[i]) for i in ([lit] if act == "chamakna" and 0 <= lit < len(have) else []) + (list(range(len(have) - 1, -1, -1)) if act == "chamakna" else list(range(len(have))))]
        return next((i for i, h in rows_ if str(t or "").strip() and whole(h)),
                    next((i for i, h in enumerate(have) if plain(t) and plain(t) in plain(h) and not str(t).strip().isalpha()), -1))
    given = str(one.get("tak") or "").strip() or (NEECHE.search(seen).group(1).strip() if act == "bas dikhana" and NEECHE.search(seen) else maang.likhe(seen) if act == "bas dikhana" and re.search(r"(?i)\baage\s*:", seen) else "")
    if given and not one.get("tak"):
        one = dict(one, tak=given)
    if act in ("chamakna", "bas dikhana", "naapna") and not (given and SUTR.search(given) is None and where(given) < 0 or _nayi(given, have) or given and act == "bas dikhana" and where(given) < 0):
        head = re.match(r"\s*(\S{1,12}?)\s+(?:ki|ke|ka|par|chamk\w+)\b", seen)      # "ā ki lakeer chamke": the line with ā in it
        if re.search(r"(?i)\b(?:us|usi|isi|wahi)\s+(?:line|equation|pankti)\b", seen) and 0 < int(maan.get("roshan_p") or 0) <= len(have) and not given:      # "us line mein x dhoondhe": the one that is lit
            return {"roshan_p": int(maan["roshan_p"])}
        for t in ([given] if given else []) + [q for q in quoted if re.search(r"\w", q)] + [one.get("shabd")] + ([head.group(1)] if head and not head.group(1).isascii() else []) + [q for q in quoted if not re.search(r"\w", q)]:
            if where(t) >= 0:
                return {"roshan_p": where(t) + 1}
        return {"roshan_p": len(have)} if have and not quoted else None      # "card chamke"; what is not on it cannot be lit
    title = plain(maan.get("naam"))
    if title and any(plain(w) == title for k, w in words if k == "likho"):      # "card ke upar 'SI unit'": it stands there, as the board's own heading
        return {"roshan_p": 0} if have else {}
    if act == "mitna" and not BACHE.search(seen):
        at = next((where(t) for t in quoted + [one.get("shabd")] if where(t) >= 0), -1)
        return full(have[:at] + have[at + 1:], 0) if at >= 0 else None
    swap, more = BADAL.search(seen), AAGE.search(seen)
    if swap and not one.get("tak") and where(swap.group(1)) >= 0:       # "'displacement ÷ time' sikud kar Δx/Δt": there, not under it
        at = where(swap.group(1))
        return full(have[:at] + [have[at].replace(swap.group(1), swap.group(2)) if swap.group(1) in have[at] else swap.group(2)] + have[at + 1:], at + 1)
    if more and have:                                   # "equation ke aage '= dx/dt' jude"
        after = more.group(1).strip()
        return {"roshan_p": len(have)} if plain(have[-1]).endswith(plain(after)) else full(have[:-1] + [f"{have[-1]} {after}"[:90]], len(have))      # it says so already
    lines = [x[:90] for x in _likha(one, words)]
    whole = _pool(thing, one, words, lines, voice)
    if whole and act != "tootna":
        lines = [x[:90] for x in whole]
    said, pieces = _awaaz_sutra(voice), [w for k, w in words if k == "likho"]
    if len(lines) == 1 and "=" not in lines[0] and said and act != "mitna":      # "2bt" over "v = d/dt(a + bt²) = 2bt": the voice says it as the end of an equation, so it is written with what it is equal to
        flat, want = said.replace(" ", ""), lines[0].replace(" ", "")
        cut = next((i for i in range(1, len(said) + 1) if said[:i].replace(" ", "").endswith("=" + want)), 0)
        lines = [said[:cut].strip()[:90]] if want in flat and cut else lines
    if not lines and pieces and said and all(plain(w) in plain(said) for w in pieces) and act != "tootna":      # "neeche 'Δt→0', daayein 'Δx/Δt'": the voice says how they stand together
        lines = [said]
        have = have[:-1] if have and plain(have[-1]) in plain(said) else have
    quotes = [w for k, w in words if k == "likho"]
    note = have and re.search(r"(?i)\blabel\s*:", seen) and re.match(r"(?i)\s*exam\b", (quotes or [""])[0])      # "label: Exam: calculus se ..." is a word about the board, not a step of the working: it stood among the equations for ten lines (2.4 e)
    if not lines and len(quotes) == 1 and act in ("dikhna", "judna", "likhna") and "✕" not in seen and len(quotes[0]) > 1 and not note:
        lines = quotes                                  # in quotes it is the very word that is written: "neeche 'derivative'"
    if not lines and re.search(r"(?i)\bkhaali\b", seen):      # "do khaali niyam card": a clean board, to be filled
        return full([], 0) if have else {}
    if not lines:
        return {} if any(k == "bada" for k, _ in words) or quotes and ("✕" in seen or quotes == ["?"]) else None      # words beside the card, crossed or asked
    if act == "tootna":
        return None
    if have and have[-1].rstrip().endswith("=") and re.search(r"(?i)\bpoora\b", seen):      # "speed =" is made whole where it stands
        have, lines[0] = have[:-1], lines[0] if plain(have[-1].rstrip(" =")) in plain(lines[0]) else f"{have[-1]} {lines[0]}"
    bits = lambda t: {w for w in re.findall(r"[^\s=+×÷·,()→]+", t) if len(w) > 1}
    for line in lines:
        at = next((i for i, h in enumerate(have) if plain(h) == plain(line)), -1)
        if at < 0:
            tight = lambda t: re.sub(r"\s+", "", str(t))
            flat = tight(line).lstrip("=")
            said_so = next((i for i, h in enumerate(have) if flat and tight(h).endswith("=" + flat) and tight(h) != tight(line)), -1)
            if said_so < 0 and len(flat) > 2 and "=" in flat:      # "v = lim" once "v = lim(Δt→0) Δx/Δt" stands there: it is that line's own beginning (2.2b line 33)
                said_so = next((i for i, h in enumerate(have) if tight(h).startswith(flat) and not tight(h)[len(flat):][:1].isalnum()), -1)
            if said_so >= 0:                            # "dx/dt" once "... = dx/dt" stands there: that line is lit
                at = said_so
                continue
            if have and len(plain(line)) > len(plain(have[-1])) and plain(line).startswith(plain(have[-1])) and ("=" in have[-1] or tight(line)[len(tight(have[-1])):][:1] in ("=", "≈")):      # "v = lim" grows into "v = lim(Δt→0) Δx/Δt" where it stands
                have = have[:-1] + [line]
                at = len(have) - 1
                continue
            if len(have) >= many:                       # the oldest goes that the voice says nothing of: "t³ yaani t × t × t" keeps x = 0.08 t³
                have = list(have)
                have.pop(next((i for i, h in enumerate(have) if not bits(h) & bits(voice)), 0))
            have = have + [line]
            at = len(have) - 1
    return full(have, at + 1)


KRAM = ("pehl", "doosr", "teesr", "chauth", "paanchv", "chhath", "saatv", "aathv")


def _kaunsa(text: str, what: str, last: int) -> int:
    """"teesri row", "saatva column", "aakhri khaana": which one, from 1; 0 when none is named."""
    if re.search(rf"(?i)\baakhri\s+(?:{what})", text):
        return last
    return next((i for i, k in enumerate(KRAM, 1) if re.search(rf"(?i)\b{k}\w*\s+(?:{what})", text)), 0)


def table_ke_number(world: dict, pal: list, text: str) -> list:
    """A line's moments with one more, at its own word, for every number the voice says that no moment of a table speaks of: "5.100824 m
    se 5.139224 m tak khiski" is the car's moment, and those two boxes of the row stayed empty for good (2.2d line 41)."""
    table = next((k for k, x in world.items() if x["card"]["id"] == "naap.talika" and (x["maan"].get("dikhe") or any(p.get("cheez") == k for p in pal))), "")
    if not table:
        return pal
    own = [float(v) for p in pal if p.get("cheez") == table for v, _ in soch.ank(" ".join(str(p.get(k) or "") for k in ("shabd", "dikhe", "tak")) + " ")]
    out = [(soch_film.soch_place(text, p.get("shabd")), i, p) for i, p in enumerate(pal)]
    line_row = 0
    for p in pal:
        if p.get("cheez") == table and p.get("kriya") != "mitna":      # which row its own moment opens, though that comes later in the line
            copy = {"maan": dict(world[table]["maan"]), "poora": list(world[table].get("poora") or []), "row": world[table].get("row", 0)}
            if copy["poora"] and _khaane(copy, p, text):
                line_row = line_row or int(copy.get("row") or 0)
    neeche = _column_bola(world[table], text)
    out += [(at, len(out) + i, {"shabd": said, "cheez": table, "kriya": "dikhna", "apne_aap": v, "row": i, "ikai": unit, "khaana": k}) for i, (at, said, v, unit, k) in enumerate(neeche, 1)]
    for m in re.finditer(r"(?<![\w.])\d+(?:\.\d+)?(?![\w²³])", text):
        if not any(abs(float(m.group(0)) - v) < 1e-9 for v in own) and not any(q[0] == m.start() for q in neeche):
            out.append((soch_film.soch_place(text, m.group(0)), len(out), {"shabd": m.group(0), "cheez": table, "kriya": "dikhna", "apne_aap": m.group(0), "row": line_row, "ikai": next((u for v, u in soch.numbers(f"{text} ") if u and abs(float(v)) == float(m.group(0))), "")}))
    return [p for _, _, p in sorted(out, key=lambda x: x[:2])] if len(out) > len(pal) else pal


def _column_bola(thing: dict, text: str) -> list:
    """[(place in the line, the words, the number, its unit, the column)], one for each row, when the voice reads a column of the table down from its first row to
    its last ("10 m, 20 m, 34 m aur 50 m aayi"): each number opens the box of its own row, whatever else shows it. The bars beside the table
    said it, and the column stood empty for six lines (2.4 k lines 21 to 26). [] when no column that is still closed is read so."""
    rows = [[c.strip() for c in str(r).split("|")] for r in (thing.get("poora") or []) if str(r).strip(" |")]
    if len(rows) < 3:
        return []
    said = [(m.start(), m.group(0), m.group(1), m.group(2) or "") for m in re.finditer(r"(?<![\w.])(\d+(?:\.\d+)?)(?![\w²³]|\.\d)(?:\s(m/s²|m/s|km/h|km|cm|mm|m|s|kg|g|N|°C)(?![\w/²]))?", text)]
    units, close = [u.strip() for u in str(thing["maan"].get("ikai") or "").split("|")], lambda q, u: not q or not u or q == u
    for k in range(1, max(map(len, rows))):
        down = [r[k] if k < len(r) else "" for r in rows]
        if not all(re.fullmatch(r"\d+(?:\.\d+)?", c) for c in down) or any(len(q) > k and q[k] for q in ([c.strip() for c in str(thing["maan"].get(f"p{i}") or "").split("|")] for i in range(1, len(rows) + 1))):
            continue
        for at in range(len(said) - len(down) + 1):
            part = said[at:at + len(down)]
            if all(float(q[2]) == float(c) for q, c in zip(part, down)) and close(part[-1][3], units[k] if k < len(units) else ""):
                return [(q[0], q[1], q[2], part[-1][3], k + 1) for q in part]
    return []


def _apni_row(thing: dict, v: float, row: int = 0, unit: str = "") -> dict:
    """The box of the row that is being filled which holds this number, opened; {} when that row has none, or it is open. The first box is
    the row's own name ("2" of the second second), not a number the voice says of it."""
    row = row or int(thing.get("row") or 0)
    if not row or not thing.get("poora"):
        return {}
    full = [c.strip() for c in thing["poora"][row - 1].split("|")]
    seen = ([c.strip() for c in str(thing["maan"][f"p{row}"]).split("|")] + [""] * len(full))[:len(full)]
    units, first = [u.strip() for u in str(thing["maan"].get("ikai") or "").split("|")], 1 if len(full) > 2 else 0
    close = lambda k: k < len(units) and unit and units[k].split(" per ")[0] == unit
    order = sorted(range(0 if first and close(0) else first, len(full)), key=lambda k: (not close(k), k))      # "Δt = 0.5 s" of a row whose first box is Δt in seconds
    span = lambda c: re.fullmatch(r"(\d+(?:\.\d+)?)\s*(?:se|–|-)\s*(\d+(?:\.\d+)?)", c)      # "0.5 se 2": the stretch of 1.5 m that the voice speaks of
    holds = lambda c: re.fullmatch(r"[-−]?\d+(?:\.\d+)?", c) and abs(float(c.replace("−", "-")) - v) < 1e-9 or bool(span(c)) and abs(float(span(c)[2]) - float(span(c)[1]) - v) < 1e-9
    at = next((k for k in order if holds(full[k]) and not seen[k]), -1)
    if at < 0 or any(re.fullmatch(r"[-−]?\d+(?:\.\d+)?", c) and abs(float(c.replace("−", "-")) - v) < 1e-9 for c in seen[first:]):
        return {}
    seen[at] = full[at]
    seen[0] = full[0] if first else seen[0]
    return {f"p{row}": " | ".join(seen)}


def _naam_se(thing: dict, one: dict, heads: list, rows: list, text: str, line: str = "") -> dict | None:
    """The boxes a moment means by the names that stand on the table: "distance column, 3τ wali row", "t ka column bhare: 0, τ, 2τ". The
    boxes open when they are written; they are only lit when they are spoken of. None when no such name is said."""
    maan, act = thing["maan"], one.get("kriya")
    many = int(maan["panktiyan"])
    tail = r"\s+(?:(?:ka|ke|ki|wal[aei])\s+)?(?:poora\s+)?(?:column|khaan\w*)"
    column = next((i for i, h in sorted(enumerate(heads, 1), key=lambda q: -len(q[1])) if h and re.search(rf"(?<!\S){re.escape(h)}{tail}", text)), 0)
    if not column:
        for m in re.finditer(rf"(\S+){tail}", text):
            on = [i for i, h in enumerate(heads, 1) if m.group(1).lower() in h.lower().split()]
            column = on[0] if len(on) == 1 else column
    firsts = [r[0] if r else "" for r in rows]
    row = next((i for i, c in sorted(enumerate(firsts, 1), key=lambda q: -len(q[1])) if c and i <= many and re.search(rf"(?<!\S){re.escape(c)}\s+(?:wal[aei]\s+)?(?:row|pankti)", text)), 0)
    if not column and row:                               # "τ wali row ka −½gτ²": the box that reads so
        column = next((k for k, c in enumerate(rows[row - 1], 1) if k > 1 and c and f" {c} " in f" {text} "), 0)
    said = [float(v) for v in re.findall(r"(?<![\w.])\d+(?![\w.²³])", str(one.get("shabd") or ""))]
    if len(said) > 2 and not column:                     # "1, 4, 9, 16, 25, 36" of a column that reads y₀, 4y₀, 9y₀: the numbers before its sign
        lead = lambda c: float(re.match(r"\d+", c).group(0)) if re.match(r"\d+(?=[^\d\s.])", c) else 1.0 if c and not c[0].isdigit() and len(c) < 4 else None
        on = [k for k in range(2, len(heads) + 1) if set(said) <= {lead(r[k - 1]) for r in rows if len(r) >= k}]
        if len(on) == 1 or on:
            return {"roshan_k": on[0], "roshan_p": 0}
    if KRAM_COL.search(text) and row and str(one.get("tak") or ""):
        column = _kaunsa(text, "column|khaan", len(heads))
    elif KRAM_COL.search(text):
        return None
    if not column or "|" in str(one.get("tak") or ""):      # the row itself is given
        return None
    if act in ("chamakna", "bas dikhana"):
        return {"roshan_k": column, "roshan_p": row}
    if act not in ("dikhna", "likhna", "judna", "bharna-khaali", "roop badalna", "ginna"):
        return None
    many_rows = range(1, (row or many) + 1) if not row or re.search(r"(?i)\bbhar(?:e|ein|o|te|na)?\b|\bbaaki\b", text) and "," in text or re.search(r"(?i)\bbaaki\s+rows?\b", text) else [row]
    out = {}
    for i in many_rows:
        full = rows[i - 1]
        cells = ([c.strip() for c in str(maan[f"p{i}"]).split("|")] + [""] * len(heads))[:len(heads)]
        new = list(cells)
        if column <= len(full):
            new[column - 1] = full[column - 1]
            new[0] = full[0]
        if new != cells:
            out[f"p{i}"] = " | ".join(new)
    thing["row"] = row or thing.get("row", 0)
    return dict(out, roshan_k=column, roshan_p=row if len(list(many_rows)) == 1 else 0)


KRAM_COL = re.compile(rf"(?i)\b(?:{'|'.join(KRAM)})\w*\s+(?:column|khaan)")


def _khaane(thing: dict, one: dict, line: str) -> dict | None:
    """The boxes of a table a moment speaks of. A number of its words fills its own box (the table's whole content was given with
    the things, and opens as the voice says it); a named column or row is lit. {} when the table only comes; None when
    nothing in the words says which box."""
    maan, text = thing["maan"], f"{one.get('shabd') or ''} {one.get('dikhe') or ''} {one.get('tak') or ''}"
    many = int(maan["panktiyan"])
    heads, units = _heads(maan), [u.strip() for u in str(maan.get("ikai") or "").split("|")]
    full = thing.setdefault("poora", [str(maan[f"p{i}"]) for i in range(1, many + 1)])
    rows = [[c.strip() for c in r.split("|")] for r in full]
    by_name = _naam_se(thing, one, heads, rows, text, line)
    if by_name is not None:
        return by_name
    row = _kaunsa(text, "row|pankti", many) or _kaunsa(line, "row|pankti", many) or thing.get("row", 0)
    seen = {i: [c.strip() for c in str(maan[f"p{i}"]).split("|")] for i in range(1, many + 1)}
    value = lambda c: float(c.replace("−", "-")) if re.fullmatch(r"[-−]?\d+(?:\.\d+)?", c) else None
    quoted_ = [(float(v), u) for v, u in soch.ank(f"{one.get('shabd') or ''} {one.get('dikhe') or ''} ")]
    said, hit = [v for v, _ in quoted_], []
    ka = lambda v: {k for q, u in quoted_ if q == v and u for k, x in enumerate(units) if x == u}      # "2 s" stands in the column whose unit is s, not in the first box that reads 2 (2.3f line 6)
    given = [c.strip() for c in str(one.get("tak") or "").split("|")]
    same_row = next((i for i, r in enumerate(rows, 1) if len(given) > 1 and [c for c in r if c] == [c for c in given if c]), 0)      # the row itself is given: "2 | 1"
    row = same_row or row
    khaali = re.search(r"(?i)\bkhaan\w*\s+khaali|\bkhaali\b", str(one.get("dikhe") or ""))
    zero = [0.0] if same_row and "0" in given and not khaali else []
    said += [v for v in zero if v not in said]
    neeche = next(([(i, k) for v in dict.fromkeys(said) for i in range(1, many + 1) if k < len(rows[i - 1]) and value(rows[i - 1][k]) is not None and abs(value(rows[i - 1][k]) - v) < 1e-9][:len(said)]
                   for k in range(len(heads)) if len(set(said)) > 2 and not same_row and all(any(k < len(q) and value(q[k]) is not None and abs(value(q[k]) - v) < 1e-9 for q in rows) for v in said)), [])
    hit += neeche                                       # one column read down: "3.92, 3.86, 3.845"
    for v in dict.fromkeys([] if neeche else said):
        for i in ([row] if row else []) + [i for i in range(1, many + 1) if i != row]:
            free = [k for k, c in enumerate(rows[i - 1]) if value(c) is not None and abs(value(c) - v) < 1e-9]
            free = [k for k in free if k in ka(v)] if ka(v) else free
            free = [k for k in free if len(seen[i]) <= k or not seen[i][k]] or free
            if free and (i == row or not row or not hit):
                hit.append((i, free[0]))
                if not row or v == value(rows[i - 1][0]):
                    row = i
                break
    mila = {value(rows[i - 1][k]) for i, k in hit}
    if hit and not neeche and not same_row and not str(one.get("tak") or "").strip() and SE_TAK.search(str(one.get("dikhe") or "")) and any(v not in mila for v in said):      # "1 se 6 tak ke squares" is of all of them: the first number alone opened a box of the last column five lines early (2.4 j line 27)
        hit = []
    if hit:
        out = {}
        for i, k in hit:
            cells = (seen[i] + [""] * len(heads))[:len(heads)]
            cells[k] = rows[i - 1][k]
            cells[0] = rows[i - 1][0] if len(heads) > 2 or k == 0 or not rows[i - 1][0] else cells[0]      # a box is read with the name of its row
            if len(hit) > 2 and len({q for _, q in hit}) == 1:      # a column read down in one line is a table already known: its rows are whole ("3.92, 3.86, 3.845 ... kis taraf")
                cells = [c for c in rows[i - 1]] + cells[len(rows[i - 1]):]
            seen[i] = cells
            out[f"p{i}"] = " | ".join(cells)
        thing["row"] = hit[-1][0]
        same = len({k for _, k in hit}) == 1 and len(hit) > 1
        return dict({k: v for k, v in out.items() if v != maan[k]}, roshan_p=0 if same else hit[-1][0], roshan_k=hit[-1][1] + 1 if len(hit) == 1 or same else 0)
    column = _kaunsa(text, "column|khaan", len(heads)) or next(
        (i + 1 for i, h in enumerate(heads) if h and re.search(rf"(?<!\w){re.escape(h)}(?:\s*\([^)]*\))?\s+(?:wal[aei]\s+)?(?:column|khaan)", text)), 0) or \
        next((i + 1 for i, h in enumerate(heads) if h and sawaal._plain(h) == sawaal._plain(str(one.get("shabd")).split("=")[0])), 0)
    if not column:                                       # "'har second' column chamke" over "har second ka change"; a unit said is the column that carries it
        plain = sawaal._plain
        for want in [q for q in QUOTED.findall(text) if re.search(r"(?i)\b(?:column|khaan)", text)]:
            on = [i + 1 for i, h in enumerate(heads) if f" {plain(want)} " in f" {plain(h)} "]
            column = on[0] if len(on) == 1 else column
        units = [u.strip() for u in str(maan.get("ikai") or "").split("|")]
        want = re.search(r"(?i)\bunit\s*:?\s*(\S.*?)\s*$", str(one.get("dikhe") or ""))
        if not column and want and units.count(want.group(1)) == 1:
            column = units.index(want.group(1)) + 1
        if not column and one.get("kriya") == "chamakna" and int(maan.get("roshan_k") or 0) and re.search(r"(?i)\bkhaan\w*\b.*\bchamk", text):
            column = int(maan["roshan_k"])              # "khaali khaane ek-ek karke chamkein": of the column that is spoken of
    named = _kaunsa(text, "row|pankti", many)
    kai = re.search(rf"(?i)\bpehl[ie]\s+({'|'.join(GINTI_K)})\s+(?:row|pankti)", text)
    kholo = list(range(1, min(many, KITNI[kai.group(1).lower()]) + 1)) if kai else [named] if named else []
    khule = {f"p{i}": " | ".join(rows[i - 1]) for i in kholo if any(rows[i - 1]) and not any(seen[i]) and one.get("kriya") != "mitna"}
    if khule and (kai or not column):                    # "pehli teen rows apne khaanon ke saath", "chauthi row bane"
        thing["row"] = named or kholo[-1]
        return dict(khule, roshan_p=named, roshan_k=0)
    if column or named:
        thing["row"] = named or thing.get("row", 0)
        if not named and not column:
            return None
        box = value(rows[named - 1][column - 1]) if named and column and len(rows[named - 1]) >= column else None
        full_ = [m for m in re.findall(r"(?<![\w.])\d+\.\d+", text) if box and 0 < abs(float(m) - box) <= 1e-3 * abs(box)]
        if full_ and one.get("kriya") in ("dikhna", "roop badalna"):      # "poore ankon tak 3.840002": the box says it in full, till it is rounded again (2.2e line 13)
            cells = (seen[named] + [""] * len(heads))[:len(heads)]
            cells[column - 1] = full_[0]
            return {f"p{named}": " | ".join(cells), "roshan_p": named, "roshan_k": column}
        return dict(khule, roshan_p=named, roshan_k=column)
    return {} if one.get("kriya") == "dikhna" and re.search(r"(?i)\b(?:khaali|table)\b", text) else None


def ek_par_ek(world: dict) -> list:
    """Two things that stand by themselves, each with all that stands on it, one lying on the other: a formula's board over a
    table (2.2d, 28 December 2026). Words on words are ``vastu.crowded``'s; this is the picture itself."""
    room, likha = {}, {}
    for naam, text, x0, y0, x1, y1 in vastu.boxes(world):
        if text:                                         # a word that runs out of its thing takes its own room, not a whole corner ("Light intensity" after its arrow, under a meter)
            likha.setdefault(_jad(world, naam), []).append((x0, y0, x1, y1))
        a = room.setdefault(_jad(world, naam), [1e9, 1e9, -1e9, -1e9])
        if not text:
            a[:] = min(a[0], x0), min(a[1], y0), max(a[2], x1), max(a[3], y1)
    names, on = list(room), lambda a, b: min(a[2], b[2]) - max(a[0], b[0]) > 1.5 and min(a[3], b[3]) - max(a[1], b[1]) > 1.5
    whole = {k: [room[k], *likha.get(k, ())] for k in names}
    return [f"{a} lies on {b}" for i, a in enumerate(names) for b in names[i + 1:] if any(on(p, q) for p in whole[a] for q in whole[b])]


JAATA = re.compile(r"(?i)\b(?:jaat[aei]|ga(?:ya|yi|ye)|jaaye(?:g[aei])?|uth[aei]|uthi|uthta|chadh\w*|gir[aei]|girt[aei]|utart?[aei]|pahunch\w*|aage\s+badh\w*)\b")      # a thing goes from there to there
RAASTA_SAATH = re.compile(r"(?i)\b(?:raasta|path|trail)\b[^.,;]{0,24}\b(?:khinch\w*|ban(?:e|ta|ti|te)\b|chhoot\w*|chhod\w*)")      # the way is drawn as the thing goes
NAAM_JAGAH = {"naap.leti": ("naam_neeche", (0, 1, 2, 3)), "naap.tikona": ("naam_kahan", (0, 1, 2, 3)), "naap.graph": ("x_naam_kahan", (0, 1)), "naap.khadi": ("naam_kahan", (0, 1, 2, 3)), "naap.bindu": ("naam_kahan", (0, 4, 6, 1, 5, 2, 3)), "naap.vakra": ("naam_hissa", (0.85, 0.7, 0.55, 0.4, 0.25)), "naap.tukde": ("naam_hissa", (0.85, 0.7, 0.55, 0.4, 0.25)),
              "naap.jeeva": ("naam_kahan", (0, 1, 2, 3, 4, 5))}      # the other places a line's own words can stand


def _bheed(spec: dict, got: dict, ready: list) -> dict:
    """Words on words, or a thing out of the picture, as each line leaves the world. A name that is in the way of what the line
    speaks of goes until there is room again (P₁'s when Q₁ comes beside it); two things the line itself names are said."""
    world, out, names, away = vastu.things(spec), {}, {}, set()
    spoken = {str(r["n"]): {p["cheez"] for p in r["pal"]} for r in ready}
    pehla = {str(r["n"]): next((p["shabd"] for p in r["pal"] if p.get("shabd")), "") for r in ready}
    for n in sorted(got, key=int):
        for e in got[n]:
            if e.get("badlo") and e.get("maan"):
                vastu.change(world, e["badlo"], e["maan"])
        first = next((e["shabd"] for e in got[n] if e.get("shabd")), "") or pehla.get(n, "")
        def name(k, words):
            vastu.change(world, k, {"naam": words})
            mine = next((e for e in got[n] if e.get("badlo") == k), None)
            if mine:
                mine["maan"]["naam"] = words
            elif first:
                got[n].append({"badlo": k, "maan": {"naam": words}, "shabd": first})
        for e in got[n]:                                 # the line itself gives it another name: that is the one it gets back
            if e.get("badlo") in away and "naam" in (e.get("maan") or {}):
                names[e["badlo"]] = e["maan"]["naam"]
                away.discard(e["badlo"])
        for k in sorted(away):                           # there may be room for it again
            if k in spoken.get(n, ()) or not world[k]["maan"].get("dikhe"):
                away.discard(k)
                name(k, names[k])
        def tang(k):
            """How much the name of ``k`` is in the way, or out of the picture, where it stands now."""
            return (2 * (k in vastu.outside(world)) + 2 * sum(k == a.split(":")[0] or k == b.split(":")[0] for a, b in vastu.crowded(world, 0.7)) + (_jad(world, k) in " ".join(ek_par_ek(world)))
                    + sum((0.4 if world.get(c, {}).get("card", {}).get("id") == "naap.raasta" else 1) for a, _, c in vastu.dhake(world) if k == a) + 3 * (vastu.kiska_naam(world, k) if world[k]["card"]["id"] == "naap.bindu" else 0))

        def bithao(k, prop, at, was):
            """The name of ``k`` stands at ``at`` from this line on."""
            vastu.change(world, k, {prop: at})
            if at != was:
                mine = next((e for e in got[n] if e.get("badlo") == k), None)
                if mine:
                    mine["maan"][prop] = at
                else:
                    got[n].append({"badlo": k, "maan": {prop: at}, "shabd": first})
        for k in 2 * [k for k, x in world.items() if x["card"]["id"] in NAAM_JAGAH and x["maan"].get("dikhe") and (x["maan"].get("naam") or x["maan"].get("ank") or x["card"]["id"] in ("naap.graph", "naap.tikona"))]:
            prop, places = NAAM_JAGAH[world[k]["card"]["id"]]
            was = world[k]["maan"][prop]
            if first and tang(k):                        # a curve's name goes along it to where there is room: at its end it stood on the axis's name, or left the picture
                bithao(k, prop, min([was, *[q for q in places if q != was]], key=lambda q: (vastu.change(world, k, {prop: q}), tang(k))[1]), was)
        dots = [k for k, x in world.items() if x["card"]["id"] == "naap.bindu" and x["maan"].get("dikhe") and x["maan"].get("naam")]
        for a, b in [(a, b) for i, a in enumerate(dots) for b in dots[i + 1:] if first and world[a]["par"] == world[b]["par"] and tang(a) + tang(b)]:      # two dots side by side: each name alone found no room, both together do ("going up" at its left, "coming down" over the other)
            was, places = tuple(world[k]["maan"]["naam_kahan"] for k in (a, b)), NAAM_JAGAH["naap.bindu"][1]
            def dono(q):
                vastu.change(world, a, {"naam_kahan": q[0]})
                vastu.change(world, b, {"naam_kahan": q[1]})
                return tang(a) + tang(b)
            best = min([was, *[(x, y) for x in places for y in places if (x, y) != was]], key=dono)
            for k, at, old in zip((a, b), best, was):
                bithao(k, "naam_kahan", at, old)
        for _ in range(8):
            pairs = [(a.split(":")[0], b.split(":")[0], f"{a} and {b} stand on each other") for a, b in vastu.crowded(world)]
            sign = lambda k: bool(re.fullmatch(r"[A-Z][₀-₉'′]?|[A-Za-z][₀-₉]+", str(world[k]["maan"].get("naam") or "")))
            free = next((k for a, b, _ in pairs for k in (a, b) if (k not in spoken.get(n, ()) or not sign(k)) and world[k]["maan"].get("naam")
                         and world[k]["card"]["id"] == "naap.bindu"), "")      # "cheez" over the only dot there is says nothing the voice does not
            if not free:
                break
            names[free] = world[free]["maan"]["naam"]
            away.add(free)
            name(free, "")
        wrong = [w for _, _, w in pairs] + [f"{x} leaves the picture" for x in vastu.outside(world)] + ek_par_ek(world)
        named_ = spoken.get(n, set()) | {world[k]["par"] for k in spoken.get(n, ()) if k in world}
        wrong += [f"{b} runs over the words {t!r} of {a}" for a, t, b in vastu.dhake(world) if {a, b} & named_]
        small = [q for q in vastu.chhote(world) if q[0] in named_]
        wrong += [f"the words {small[0][1]!r} of {small[0][0]} are too small to read ({small[0][2]} of 100 across, at least 1)"] if small else []
        if wrong:
            out[int(n)] = wrong
    return out


ULTI = re.compile(r"(?i)\bult[iae]\b|\bpalat|\+\s*(?:ab\s+)?(?:neeche|baa[yi])")


def palto(lines: dict, rows: list, things: list) -> None:
    """"Neeche ko plus chuno": the scale itself is turned round, every number on it and of what stands on it with the other sign, no thing moved (``naap.rekha`` "ulta"); the next line that does not say so again has it as it was. Only the signs
    on the board were turned before, over a scale that still counted upwards (2.4 g line 23)."""
    scales, turned = {x["naam"] for x in things if x.get("card") == "naap.rekha"}, ""
    for row in rows:
        own = lines.get(str(row["n"]))
        if own is None:
            continue
        said = next((p for p in row.get("pal") or [] if p.get("cheez") in scales and p.get("kriya") in ("ghoomna", "roop badalna") and ULTI.search(str(p.get("dikhe") or ""))), None)
        if turned and not (said and said["cheez"] == turned):
            own.insert(0, {"badlo": turned, "maan": {"ulta": 0}, "shabd": own[0].get("shabd", "") if own else ""})
            turned = ""
        if said and not turned:
            turned = said["cheez"]
            own.append({"badlo": turned, "maan": {"ulta": 1}, "shabd": said["shabd"]})


def jhat(lines: dict, things: list, kiska: dict, model: dict | None) -> None:
    """An arrow of an acceleration that never changes goes to another value at once: "Agar a bhi zero ho jaata" ran it down through −8.5 and −2.06 m/s², and back again on the next line, as if gravity had those values on its way (2.4 g lines 21 and 22)."""
    from .saancha import gati
    steady = set()
    for x in things:
        whose = str(kiska.get(x.get("naam")) or x.get("gati") or "")
        if x.get("card") == "naap.teer" and re.search(r"s²|s⁻²|s\^2", str((x.get("maan") or {}).get("ikai") or "")) and whose in ((model or {}).get("gati") or {}) and len({round(row[3], 9) for row in gati.namune(model, whose)}) == 1:
            steady.add(x["naam"])
    for own in lines.values():
        for e in own:
            if e.get("badlo") in steady and "maan" in (e.get("maan") or {}) and "kshan" not in e:
                e["jhat"] = 1


CHINH = re.compile(r"^[A-Za-zΔδ][A-Za-z₀-₉0-9′']{0,2}$")


def naam_naap_par(lines: dict, things: list) -> None:
    """A sign that is written at a bar or an arrow which has no name is that bar's name: "y = 25 m" on the bar, and not a "y" by itself in the sky beside "25 m" (2.4 g line 12)."""
    bina_naam = {x["naam"] for x in things if x.get("card") in ("naap.patti", "naap.teer") and not (x.get("maan") or {}).get("naam")}
    bina_naam -= {e["badlo"] for own in lines.values() for e in own if (e.get("maan") or {}).get("naam")}
    for own in lines.values():
        for i, e in enumerate(own):
            if e.get("par") in bina_naam and CHINH.match(str(e.get("likho") or "")):
                own[i] = {"badlo": e["par"], "maan": {"naam": e["likho"]}, "shabd": e.get("shabd", "")}


def naya_raasta(lines: dict, things: list) -> None:
    """The dots on a way go when the way is gone anew: "jaate hue" and "aate hue" stood by the ball for twelve more lines, which were about its arrow, its signs and its turning (2.4 g). A dot that a later line speaks of comes back with it."""
    ways = {x["naam"]: x.get("par") for x in things if x.get("card") == "naap.raasta"}
    dots = {x["naam"]: x for x in things if x.get("card") == "naap.bindu" and (x.get("maan") or {}).get("naam") and "kshan" in (x.get("maan") or {}) and not x.get("chaal")}
    shown, hidden, upto = {k for k, x in dots.items() if x["maan"].get("dikhe", 1)}, set(), {}
    for n in sorted(lines, key=int):
        own, said = lines[n], set()
        for e in own:
            said |= {str(e.get(k) or "").split(":")[0] for k in ("badlo", "chamke", "par", "kaato", "tak")}
        for k in sorted(hidden & said):
            e = next(e for e in own if k in {str(e.get(q) or "").split(":")[0] for q in ("badlo", "chamke", "par", "kaato", "tak")})
            if (e.get("maan") or {}).get("dikhe") is None:
                own.insert(own.index(e), {"badlo": k, "maan": {"dikhe": 1}, "shabd": e.get("shabd", "")})
            hidden.discard(k)
        more = []
        for i, e in enumerate(own):
            maan = e.get("maan") or {}
            if e.get("badlo") in dots and "dikhe" in maan:
                (shown.add if maan["dikhe"] else shown.discard)(e["badlo"])
            if e.get("badlo") in ways and isinstance(maan.get("tak"), (int, float)):
                was, upto[e["badlo"]] = upto.get(e["badlo"]), float(maan["tak"])
                if was is not None and upto[e["badlo"]] < was:
                    gone = [k for k in sorted(shown) if k not in said and dots[k].get("par") == ways[e["badlo"]] and upto[e["badlo"]] <= float(dots[k]["maan"]["kshan"]) <= was]
                    more += [(i + 1, {"badlo": k, "maan": {"dikhe": 0}, "shabd": e.get("shabd", "")}) for k in gone]
                    shown -= set(gone)
                    hidden |= set(gone)
        for at, e in reversed(more):
            own.insert(at, e)


def likho(soch_form: dict, tags: dict, texts: list, model: dict | None = None, points: list = ()) -> dict:
    """The film's fixed form for its measuring worlds: {"karo": bie.karo/1, "bane": [lines code wrote whole], "baaki":
    {line: [what is left for a maker]}, "naapne": how many lines stand in such worlds}."""
    from .saancha import gati
    model = gati.jodo(model, soch_form.get("gati_aur"))[0]
    where = {int(r["n"]): r.get("duniya") for r in tags.get("lines") or []}
    soch_form = saamaan.saaf(soch_form, where, model, RANG)      # what the writer's lists plainly mean, before anything is drawn or refused
    said = soch_form.get("saamaan") or {}
    karo, bane, baaki = {"schema": SCHEMA, "duniya": {}, "lines": {}}, [], {}
    measuring = [d["naam"] for d in tags.get("duniya") or [] if d.get("scale") == "abstract"]
    total = 0
    for name in measuring:
        rows = [r for r in soch_form.get("lines") or [] if where.get(int(r["n"])) == name]
        total += len(rows)
        if not rows:
            continue
        khud, spec = apna(soch_form, name)
        if khud:                                         # what forces move, a molecule's electrons: the model is the picture
            try:
                got = khud.ek_duniya(spec, rows)
            except Exception as exc:
                baaki.update({int(r["n"]): [f"{RUKA}: {type(exc).__name__}: {str(exc)[:160]}"] for r in rows})
                continue
            karo["duniya"][name] = got["vastu"]
            karo["lines"].update(got["n"])
            baaki.update(got["baaki"])
            bane += [int(r["n"]) for r in rows if int(r["n"]) not in got["baaki"]]
            continue
        if not said.get(name):
            baaki.update({int(r["n"]): [f"{name}: its things are not listed (saamaan)"] for r in rows})
            continue
        if kahe.apna(said[name]):                        # a subject's own cards, each with the words that change it
            try:
                got = kahe.ek_duniya(name, said[name], rows)
            except Exception as exc:
                baaki.update({int(r["n"]): [f"{RUKA}: {type(exc).__name__}: {str(exc)[:160]}"] for r in rows})
                continue
            karo["duniya"][name] = got["vastu"]
            karo["lines"].update(got["n"])
            baaki.update(got["baaki"])
            bane += [int(r["n"]) for r in rows if int(r["n"]) not in got["baaki"]]
            continue
        bina, unki = shaakha.alag(said[name], rows)
        try:
            got = ek_duniya(name, bina, unki, texts, soch_form, model, points)
        except Exception as exc:                         # a world code cannot draw must not take the other worlds, or the writer's hour, with it (ph28 stopped so, 28 December 2026)
            baaki.update({int(r["n"]): [f"{RUKA}: {type(exc).__name__}: {str(exc)[:160]}"] for r in rows})
            continue
        karo["duniya"][name] = zameen.lagao(got["vastu"], {**(soch_form.get("kiska") or {}), **{str(x.get("naam")): x["kiska"] for x in said[name] if x.get("kiska")}}, model)      # a line in metres stands in its real place (NIYAM PH-10)
        zameen.roshni(got["n"], rows, karo["duniya"][name])
        palto(got["n"], rows, got["vastu"]["cheezein"])
        laid = shaakha.lagao(got["vastu"], got["n"], rows, [x for x in said[name] if x.get("card") == shaakha.KADI], [x["kya"] for b in soch_form.get("baatein") or [] for x in b.get("notes") or [] if isinstance(x, dict) and x.get("khaana") == "chitra" and x.get("kya")])      # boxes that lead to one another stand as one picture, with their arrows
        for n, word in laid:                             # "2 teer are asked for and none stand there": they stand there now
            left = [w for w in got["baaki"].get(n) or [] if not (w.startswith(f"'{word}'") and "teer" in w)]
            got["baaki"].pop(n, None) if not left else got["baaki"].update({n: left})
        shaakha.shuru(got["n"], got["vastu"]["cheezein"], texts)
        jhat(got["n"], got["vastu"]["cheezein"], soch_form.get("kiska") or {}, model)
        naya_raasta(got["n"], got["vastu"]["cheezein"])
        naam_naap_par(got["n"], got["vastu"]["cheezein"])
        soch_badal.lagao(got["n"], got["baaki"], rows, soch_form.get("lines") or [], texts, {x["naam"]: x["card"] for x in got["vastu"]["cheezein"]})
        baaki.update(got["baaki"])
        for r in rows:
            n = int(r["n"])
            karo["lines"][str(n)] = got["n"].get(str(n)) or []
            if n not in got["baaki"] and karo["lines"][str(n)]:
                bane.append(n)
            elif n not in got["baaki"]:
                baaki[n] = ["nothing happens on the screen"]
    return {"karo": karo, "bane": sorted(bane), "baaki": dict(sorted(baaki.items())), "naapne": total}


def aaj_ka(stored: dict | None, soch_run: dict | None, chhaya_run: dict | None, film: str, course: str, points: list = ()) -> dict:
    """A tags run's ``soch-karo.json`` with this film written once more by the code as it is today, from the same run's forms (``soch.json``,
    ``chhaya.json``): no AI is asked. Film 2.4 g was made on the studio machine from the lines that the code of 29 December had written, 11 of its 33,
    and a maker wrote the other 22 in half an hour (job ph35-a, 1 January 2027), while today's code writes them all. What was stored stays when the
    run has no forms, or the code stops on them."""
    stored = stored if isinstance(stored, dict) else {}
    forms, rows = ((soch_run or {}).get("films") or {}), (((chhaya_run or {}).get("films") or {}).get(film) or {})
    if not isinstance(forms.get(film), dict) or not rows.get("tags") or not rows.get("lines"):
        return stored
    from .saancha import gati
    section = re.match(r"\s*([\d.]*\d)", str((soch_run or {}).get("heading") or ""))
    try:
        new = likho(dict(forms[film], rang=rango(list(forms.values()))), rows["tags"], rows["lines"], gati.for_heading(section.group(1), course) if section else None, list(points) or [""] * len(rows["lines"]))
    except Exception:                                    # code's own fault never costs a film: it is made from what was stored
        return stored
    return dict(stored, films=dict(stored.get("films") or {}, **{film: new})) if new["karo"]["duniya"] else stored


JHOOTHI = re.compile(r"asked for and the one drawn|spoken of and it has none|spoken of and on the line drawn|no moment of this motion|two values at once|par pucha hai|code cannot read how far")


def adhoori(coded: dict) -> dict:
    """Of a film's lines that code did not write whole, those that a maker must write: {line: [why]}. On them code shows nothing, or what it shows is not
    what the line says ("neeche aata hai" over a curve that only goes up). A line that code shows with one small thing missing stays as it is and is
    reported: the maker's own version of 22 lines cost more than all the rest of its film (job ph35-a)."""
    return {n: why for n, why in (coded.get("baaki") or {}).items() if not (coded["karo"]["lines"].get(str(n)) or []) or any(JHOOTHI.search(w) for w in why)}


def film_ka(source: dict, film: str) -> dict:
    """One film's lines as code wrote them, out of a tags run's ``soch-karo.json``: {"karo", "bane": {line numbers}, "baaki":
    {line: [why]}}, or {} when that run has none for it."""
    got = ((source or {}).get("films") or {}).get(film) if isinstance(source, dict) else None
    if not isinstance(got, dict) or (got.get("karo") or {}).get("schema") != SCHEMA or not (got["karo"].get("duniya") or {}):
        return {}
    return {"karo": {"schema": SCHEMA, "duniya": got["karo"]["duniya"], "lines": {str(k): v for k, v in (got["karo"].get("lines") or {}).items()}},
            "bane": {int(n) for n in got.get("bane") or []}, "baaki": {int(n): list(w) for n, w in (got.get("baaki") or {}).items()}}


def bina(coded: dict, gone, places, kahan: dict | None = None, texts: list = ()) -> dict:
    """Code's form without the lines that are shown elsewhere now (a board's lines told on the living world: ``dhaara_shot.naqshe``; a motion's on the photo-look stage: ``manch.on_stage``), and without the boards that no line stands on any
    more. ``gone``: those lines' numbers; ``places``: the worlds that the film's lines still stand in. With ``kahan`` ({a line's number: its world}) and ``texts`` a world is found again as its lines left it: what the lines shown elsewhere
    changed in it is changed as its next line begins. Without that the board of 2.4 g line 23 still stood under the clock of line 35: the line that takes it away was shown on the stage."""
    if not coded:
        return coded
    gone = {int(n) for n in gone}
    lines, left = {}, {}
    where = {w: {x["naam"] for x in spec.get("cheezein") or []} for w, spec in coded["karo"]["duniya"].items()}
    for n in sorted(map(int, coded["karo"]["lines"])):
        entries = coded["karo"]["lines"][str(n)]
        if n in gone:
            for e in entries if kahan else ():
                homes = [w for w, names in where.items() if e.get("badlo") in names]
                if len(homes) == 1 and e.get("maan"):
                    left.setdefault(homes[0], {}).setdefault(e["badlo"], {}).update(e["maan"])
            continue
        was = left.pop((kahan or {}).get(n), None)
        first = re.match(r"\s*[\W_]*([\w'’₀-₉-]+)", texts[n - 1]) if was and 0 < n <= len(texts) else None
        lines[str(n)] = [{"badlo": x, "maan": dict(m), "shabd": first.group(1)} for x, m in was.items()] + entries if first else entries
    karo = dict(coded["karo"], lines=lines, duniya={k: v for k, v in coded["karo"]["duniya"].items() if k in places})
    return {**coded, "karo": karo, "bane": {n for n in coded["bane"] if n not in gone}, "baaki": {n: w for n, w in coded["baaki"].items() if n not in gone}} if karo["duniya"] else {}


def pehle_ke(code: dict, purani: dict) -> tuple:
    """(code's form with the lines a maker had written in an earlier run of the same film, where code still cannot; those lines). Of that run's things only those come that his lines name."""
    import json
    his = {int(n): (purani.get("lines") or {})[str(n)] for n in code["baaki"] if (purani.get("lines") or {}).get(str(n))}
    if not his:
        return code, {}
    named = json.dumps(list(his.values()), ensure_ascii=False)
    things = {w: dict(spec, cheezein=[x for x in spec.get("cheezein") or [] if json.dumps(str(x.get("naam")), ensure_ascii=False)[1:-1] in named]) for w, spec in (purani.get("duniya") or {}).items() if w in code["karo"]["duniya"]}
    karo = milao(dict(code, bane=set(map(int, code["karo"]["lines"])) - set(his)), {"duniya": things, "lines": {str(n): e for n, e in his.items()}})
    return dict(code, karo=karo, bane=set(code["bane"]) | set(his), baaki={n: w for n, w in code["baaki"].items() if int(n) not in his}), his


def milao(code: dict, given: dict) -> dict:
    """Code's form with a maker's lines in it: his are the lines code could not do, and the things he adds to a world for them.
    What code wrote stays as it wrote it, whatever came back."""
    given = given if isinstance(given, dict) else {}
    karo = {"schema": SCHEMA, "duniya": {}, "lines": dict(code["karo"]["lines"])}
    for name, spec in code["karo"]["duniya"].items():
        his = (given.get("duniya") or {}).get(name)
        have = {x["naam"] for x in spec["cheezein"]}
        more = [x for x in (his.get("cheezein") if isinstance(his, dict) else None) or [] if isinstance(x, dict) and x.get("naam") and x["naam"] not in have]
        karo["duniya"][name] = dict(spec, cheezein=spec["cheezein"] + more)
    for name, spec in (given.get("duniya") or {}).items():
        karo["duniya"].setdefault(name, spec)
    for n, entries in (given.get("lines") or {}).items():
        if str(n).strip().isdigit() and int(n) not in code["bane"]:
            karo["lines"][str(int(n))] = entries
    return karo
