"""What is needed, what comes, and what is still wanting: the holes of a need, filled one by one (31 December 2026).

Why. "ATP ki zyada maang poori karne ke liye hi shayad cyclic phosphorylation hota hai ... kyunki agar sirf seedha raasta chale, to har ATP ke saath NADPH bhi banega, aur ATP kam pad jaayega." The form had set it on a pair of scales, a pan for the ATP and a
pan for the NADPH; in the rehearsal six ATP floated in a row before a brass balance that hung level. A balance cannot say it anyway: put on the other's pan, the ATP that was wanting would make the scales even by becoming what it is not. What the lines
tell is a need of two things (three of the one, two of the other, counted on the bill just before), one source that gives both together and falls short, and one that gives the wanting one alone.

So each thing has a row with as many holes as are needed. What a source gives drops into them; two that come only together come two by two until one of the rows is full, and a hole that stays open is ringed and named: "1 ATP kam". The same picture is the
limiting reagent of chemistry, food against the day's need, bricks and doors for a house. The numbers are the script's own, from the last total it has counted; without such a total nothing is drawn here. No subject is known, no AI is asked.
``bie/brain/khel/ghatna_poorti.js`` draws it."""
from __future__ import annotations

import re

from .anu_manch import kab
from .ganana import vakya
from .khep import GINE, _rang, kism
from .sawaal import _plain

SCHEMA = "bie.poorti/1"
PALDA = re.compile(r"(?i)^(.+?)\s+(?:ka|ki|ke)\s+pald\w*$")
SAATH = re.compile(r"\b(?:ek saath|saath-saath|saath saath|dono|barabar badh\w*|jode mein|jodi)\b")
WAHI = re.compile(r"\b(?:wahi|utni hi|utna hi|jas ka tas|nahi badh\w*)\b")
KAM_PADE = re.compile(r"\bkam\b|\badhoor\w*|\btirchh\w*|\bkami\b")
DEKAR = re.compile(r"\b(?:aaye|aata|aati|aakar|mile|milta|de|deta|deti|bhare|poor[aie]|barabar)\b")
ITNE = 12                                             # so many holes in a row are still seen at once


def zaroorat(world: dict, lines_no: list, pal: dict) -> list | None:
    """[[thing, how many are needed]] for the two pans of a place, from the last total counted before its first line ("Kul | 3 ATP | 2 NADPH"); None when the place has no two such pans, or nobody has counted them."""
    things = [m[1].strip() for j in world.get("jagahen") or [] if (m := PALDA.match(str(j).strip()))]
    if len(things) != 2 or not lines_no:
        return None
    for n in sorted((n for n in pal if n < lines_no[0]), reverse=True):
        for p in reversed(pal[n] or []):
            s = vakya(p.get("tak"))
            if not s:
                continue
            many = {_plain(u): a * k for a, k, u in [*s["l"], *s["r"]]}
            if all(_plain(t) in many for t in things):
                got = [[t, many[_plain(t)]] for t in things]
                return got if all(0 < k <= ITNE for _, k in got) and got[0][1] != got[1][1] else None
    return None


def _srot(p: dict, thing: str, shabd: str) -> str:
    """Whose it is that comes: "gol raaste ka ATP" -> "gol raasta"; else the moment's own word, when it is not the thing itself."""
    m = re.search(rf"(?i)((?:[\w-]+\s+)?[\w-]+)\s+(?:ka|ki|ke)\s+{re.escape(thing)}(?!\w)", str(p.get("dikhe") or "")) if thing else None
    said = m[1] if m else re.sub(r"(?i)^(?:sirf|agar|jab|to|bas)\s+", "", str(shabd or "").strip())
    said = re.sub(r"(?i)\b(\w+)aste$", r"\1asta", said.strip())
    return "" if thing and _plain(thing) in _plain(said) and not m or len(said) > 34 else said[:1].upper() + said[1:]


def banao(world: dict, chhaya: dict, lines: list, pal: dict | None = None, kit: dict | None = None) -> dict | None:
    """The lines of a pair of scales told as a need that is filled, or None."""
    rows = [(int(r.get("n") or 0), str(lines[int(r["n"]) - 1]["roman"])) for r in sorted(chhaya.get("lines") or [], key=lambda r: int(r.get("n") or 0)) if str(r.get("duniya")) == str(world.get("naam")) and 0 < int(r.get("n") or 0) <= len(lines)]
    chahiye = zaroorat(world, [n for n, _ in rows], pal or {})
    if not chahiye:
        return None
    kosh = {_plain(v.get("naam")): v for v in chhaya.get("vastu_kosh") or []}
    zyada = max(chahiye, key=lambda x: x[1])[0]       # of which more is needed: that is the one that falls short when both come together
    bhara, out = {t: [] for t, _ in chahiye}, []      # {thing: [whose each one is that has come]}
    need = dict(map(tuple, chahiye))
    for n, bol in rows:
        mine, ops = (pal or {}).get(n) or [], []
        hai = {t: list(v) for t, v in bhara.items()}
        text = _plain(" ; ".join(f"{p.get('dikhe')} ; {p.get('tak')}" for p in mine) + " ; " + bol)
        if re.search(r"\b(?:agar|sirf|bina|jab)\b", _plain(bol)) and KAM_PADE.search(text) and any(bhara.values()):      # "if there were only the one ...": what has come till now is taken away, and it is told anew
            bhara = {t: [] for t in bhara}
            ops.append({"shabd": "", "khaali": True})
        for p in mine:
            said = _plain(f"{p.get('dikhe')} ; {p.get('tak')}")
            named = [t for t in bhara if re.search(rf"(?<!\w){re.escape(_plain(t))}(?!\w)", f"{said} ; {_plain(p.get('cheez'))}")]
            op = {"shabd": str(p.get("shabd") or "")}
            if "?" in str(p.get("dikhe") or "") or "?" in bol and not DEKAR.search(said):
                op["prashn"] = zyada
            elif len(named) == 2 and SAATH.search(f"{said} ; {_plain(bol)}") and p.get("kriya") in ("bharna-khaali", "aana-jaana", "judna", "ginna"):      # they come two by two, till the first of the two rows is full
                k = min(need[t] - len(bhara[t]) for t in named)
                if k > 0:
                    op["aaye"] = [[t, k] for t in named]
                    op["jode"], op["srot"] = True, _srot(p, "", op["shabd"])
            elif (t := next((t for t in named if _plain(t) == _plain(p.get("cheez"))), None)) and p.get("kriya") in ("aana-jaana", "bharna-khaali") and need[t] > len(bhara[t]):
                many = re.search(rf"(?i)\b(\d+|{'|'.join(GINE)})\s+{re.escape(t)}", f"{p.get('dikhe')}")
                k = int(GINE.get(many[1].lower(), many[1])) if many else need[t] - min(need.values()) or 1      # as many as were wanting
                if not bhara[t] and k <= need[t] - min(need.values()):
                    op["ant"] = True                 # into the holes that the other of the two does not have
                op["aaye"], op["srot"] = [[t, min(k, need[t] - len(bhara[t]))]], _srot(p, t, op["shabd"])
            elif len(named) == 1 and (WAHI.search(said) or p.get("kriya") in ("dikhna", "chamakna", "bas dikhana")):
                op["dekho"] = named[0]
            elif KAM_PADE.search(f"{said} ; {_plain(op['shabd'])}"):
                op["kam"] = True
            for t, k in op.get("aaye") or []:
                bhara[t] += [op.get("srot") or ""] * k
            ops.append(op)
        if KAM_PADE.search(_plain(bol)) and any(o.get("aaye") for o in ops) and any(len(v) < need[t] for t, v in bhara.items()) and not any(o.get("kam") for o in ops):
            m = re.search(r"(?i)\b\S+\s+kam\b(?:\s+pad\w*)?", bol)
            ops.append({"shabd": m[0] if m else "", "kam": True})
        out.append({"n": n, "hai": hai, "pal": ops})
    if sum(any(set(o) - {"shabd"} for o in x["pal"]) for x in out) < len(out) or not any(o.get("aaye") for x in out for o in x["pal"]):
        return None
    of = re.search(r"(?i)\bpald\w*\s*=\s*([^;,]+)", str(world.get("misaal_ka_mel") or ""))      # whose need it is, as the form says it: "palde = chakkar ki maang"
    naam_ = of[1].strip() if of and len(of[1].strip()) <= 34 else "Zaroorat"
    return {"schema": SCHEMA, "naam": naam_[:1].upper() + naam_[1:], "chahiye": chahiye, "cheez": {t: {"kism": kism(t, kosh.get(_plain(t))), "col": _rang(str((kosh.get(_plain(t)) or {}).get("rang") or ""))} for t, _ in chahiye}, "lines": out}


# ---- on the voice's seconds ----------------------------------------------------------------------------------------------
def for_player(d: dict, sentences: list) -> dict:
    """The need on the film's clock: when each thing drops into its hole, what is asked, what is wanting; in the shape a chain's world has for the player ({"g", "film", "jaanch"})."""
    pehla = (d["lines"][0].get("hai") if d["lines"] else None) or {}
    need = dict(map(tuple, d["chahiye"]))
    aaye = [{"u": t, "k": need[t] - len(v) + k if len(v) <= need[t] - min(need.values()) else k, "t": -9.0, "srot": s} for t, v in pehla.items() for k, s in enumerate(v)]
    rows, prashn, kam, dekho, srot, t = [], [], [], [], [], 0.0
    ab = lambda f, u: [x for x in aaye if x["u"] == u and x["t"] <= f and x.get("t1", 1e9) > f]
    for line, s in zip(d["lines"], sentences):
        long, text = float(s["dur"]), s["text"]
        end = t + long + float(s.get("after") if s.get("after") is not None else 0.45)
        many = len(line["pal"])
        times = [round(t + .15, 2) if p.get("khaali") else kab(text, p.get("shabd"), i, many, t, long) for i, p in enumerate(line["pal"])]
        for i, (p, at) in enumerate(zip(line["pal"], times)):
            agla = min([x for x in times[i + 1:] if x > at] or [end - .4])
            if p.get("khaali"):
                for x in aaye:
                    x.setdefault("t1", at)
            for q, (u, n) in enumerate(p.get("aaye") or []):
                have, lamba = need[u] - n if p.get("ant") else len(ab(at, u)), max(.5, min(2.6 if p.get("jode") else 1.4, agla - at - .5))
                aaye += [{"u": u, "k": have + k, "t": round(at + lamba * k / max(1, n) + .12 * q, 2), "srot": p.get("srot") or ""} for k in range(n)]
            if p.get("srot") and p.get("aaye"):
                srot.append({"t": at, "t1": round(end, 2), "naam": p["srot"], "ko": [u for u, _ in p["aaye"]]})
            if p.get("prashn"):
                prashn.append({"t": at, "t1": round(end, 2), "u": p["prashn"]})
            if p.get("dekho"):
                dekho.append({"t": at, "t1": round(end, 2), "u": p["dekho"]})
            if p.get("kam"):
                late = max([x["t"] + .6 for x in aaye if x["t"] <= end] or [at])
                kam.append({"t": round(min(max(at, late), end - .5), 2), "t1": round(end, 2)})
        rows.append({"n": line["n"], "t0": round(t, 2), "t1": round(end, 2)})
        t = end
    for k in kam:
        k["kya"] = [[u, n - len(ab(k["t"], u))] for u, n in need.items() if n > len(ab(k["t"], u))]
    wrong = [f"line {r['n']}: nothing is seen of the need" for r, x in zip(rows, d["lines"]) if not any(set(p) - {"shabd"} for p in x["pal"])]
    return {"g": {"duniya": "poorti", "cheez": {}, "hisse": [], "saath": [u for u, _ in d["chahiye"]], "manch": {"tasveer": "", "jagah": {}}, "poorti": {"naam": d["naam"], "chahiye": d["chahiye"], "cheez": d["cheez"], "aaye": aaye, "srot": srot, "prashn": prashn, "kam": kam, "dekho": dekho, "rows": rows}},
            "film": {"gaanth": [[0.0, 0.0, "poorti"], [round(t, 2), round(t, 2), "poorti"]], "nazar": [], "naye_naam": {}, "baaki": []}, "jaanch": wrong}
