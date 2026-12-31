"""Things that go from one place to another on a picture, when the lines say so (31 December 2026).

Why. "Dukaandar roz apni poonji lagata hai, par shaam ko poonji wapas thaili mein rakh leta hai; ghar sirf uski kamaai jaati hai": the likeness on which the whole of 11.7.2 is hung, in all five of its films, and on the screen a ring went round a
heap, or a name came up beside it. No coin ever went anywhere. The form had said it all, word by word: what goes, from where, to where. Every heading of every subject has such a shop, tank or post office.

So code keeps the account (``Khaata``): which thing lies where, and how many of it. A line's word sets some of them going; they lie where they came to until another word moves them, on this line or ten lines on. The picture is the heading's own,
painted once with the places in it; the things that go are BIE's own and never painted, or they would lie there twice (``apni``). ``bie/brain/khel/ghatna_khep.js`` draws it.

No subject is known here, no AI is asked."""
from __future__ import annotations

import re

from .anu_manch import kab
from .sawaal import _plain

SCHEMA = "bie.khep/1"
SIKKA = re.compile(r"\b(?:sikk\w*|rupay\w*|rupiya\w*|rupaya|paisa|paise|poonji|kamaai|coins?|mudra|dhan)\b")
KAAGAZ = re.compile(r"\b(?:bill|parchi|kaagaz|chitthi\w*|patr|letters?|rasid|form)\b")
BHARE = re.compile(r"\b(?:bhar\w*|poor[aie])\b")
GINE = {"ek": 1, "do": 2, "teen": 3, "chaar": 4, "paanch": 5, "chhe": 6, "saat": 7, "aath": 8, "nau": 9, "das": 10, "gyarah": 11, "baarah": 12, "terah": 13, "chaudah": 14, "pandrah": 15, "solah": 16, "satrah": 17, "athaarah": 18, "unnees": 19, "bees": 20}
SAATH = re.compile(r"\b(?:saath|jud\w*|jod\w*|mil\w*)\b")
NAHI = re.compile(r"\b(?:teer|arrow|roshni|light|dhoop|kiran\w*|lehar|awaaz|nishaan|camera)\b")      # what is no thing that lies somewhere: a sign, light, sound
ZYADA = 20                                      # no more of one thing than this: a heap that an eye can still count
KAM = .6                                        # of a shot's lines so many must have something to show


def _norm(x) -> str:
    return re.sub(r"[^\w₀-₉⁺⁻]+", " ", _plain(x)).strip()


def _jagah(text, places: list) -> str:
    """The place that is meant by these words: the one whose name is in them, or in whose name they are; "" when there is none."""
    t = f" {_norm(text)} "
    if not t.strip():
        return ""
    hit = [p for p in places if f" {_norm(p)} " in t] or [p for p in places if t in f" {_norm(p)} "]
    return max(hit, key=lambda p: len(_norm(p))) if hit else ""


def _sab_jagah(text, places: list) -> list:
    """Every place that is named here, in order, in any of its forms ("galle" is the galla)."""
    t, out = _norm(text), []
    for p in places:
        words = _norm(p).split()
        root = words[0][:-1] if words and len(words[0]) > 3 and words[0][-1] in "aeiou" else words[0] if words else ""
        m = re.search(rf"\b{re.escape(root)}\w{{0,2}}\b", t) if root else None
        if m:
            out.append((m.start(), p))
    return [p for _, p in sorted(out)]


def _ank(text) -> int | None:
    """The first whole number that is said here, as a word or in figures."""
    m = re.search(rf"\b(?:{'|'.join(GINE)}|\d{{1,3}})\b", _plain(text))
    return None if m is None else int(m.group()) if m.group().isdigit() else GINE[m.group()]


def kism(naam, kosh: dict | None = None) -> str:
    """What it is drawn as: "sikka", "kaagaz", "anu" (one of the kit's own), "gola" (a ball in its colour) for the rest."""
    from .chhaya_film import actor
    text = f"{_plain(naam)} ; {_plain((kosh or {}).get('asli_shakal'))}"
    return "kaagaz" if KAAGAZ.search(text) else "sikka" if SIKKA.search(text) else "anu" if actor(naam) else "gola"


def kitne(kosh: dict | None) -> int:
    """How many of it there are when nobody says a number: one, a few, or a heap."""
    look = _plain((kosh or {}).get("asli_shakal"))
    return 2 if "chhot" in look and "dher" in look else 5 if re.search(r"\b(?:dher|bahut|kai|jhund)\b", look) else 1


def _mel(world: dict) -> list:
    """What each thing of the likeness stands for: [(the thing's words, "poonji = RuBP")]."""
    out = []
    for part in re.split(r"\s*;\s*", str((world or {}).get("misaal_ka_mel") or "")):
        a, eq, b = part.partition("=")
        if eq and a.strip() and b.strip():
            out.append((set(_norm(a).split()), f"{a.strip()} = {re.sub(r'\s*\([^)]*\)', '', b).strip()}"))
    return out


class Khaata:
    """The account of one film's lines in one world: what lies where, and what each word moves."""

    def __init__(self, world: dict, kosh: list, rows: list):
        self.places = [str(p) for p in (world or {}).get("jagahen") or []]
        self.kosh = {_norm(v.get("naam")): v for v in kosh or [] if v.get("naam")}
        self.mel, self.cheez, self.ghar, self.hai = _mel(world), {}, {}, {}
        self.bola, milta = {}, set()                                     # how many the voice says there are of each
        for r in rows:                                                   # what goes at all, and where it lies when it is first spoken of
            for p in r["pal"]:
                name, se = str(p.get("cheez") or ""), _jagah(p.get("se"), self.places)
                n = _ank(p.get("shabd")) if p.get("kriya") in ("ginna", "aana-jaana") else None
                if n:
                    self.bola[name] = max(min(n, ZYADA), self.bola.get(name, 0))
                if p.get("kriya") == "ginna" and (n or _ank(p.get("tak"))) or p.get("kriya") == "aana-jaana" and _jagah(p.get("tak"), self.places):
                    self.naya(name, se or next(iter(_sab_jagah(p.get("dikhe"), self.places)), ""))
        for r in rows:                                                   # "ek naya rupaya jo poonji ke saath judta hai": what it joins lies there already
            for p in r["pal"]:
                tak = _jagah(p.get("tak"), self.places)
                if p.get("kriya") == "aana-jaana" and tak and str(p.get("cheez")) in self.cheez and SAATH.search(_norm(r["bol"])):
                    for name in [str(v["naam"]) for v in kosh or [] if v.get("naam") and kism(v["naam"], v) == self.cheez[str(p["cheez"])]["kism"]]:
                        if name not in self.cheez and (words := next((w - {"ke", "ka", "ki", "naya", "nayi", "naye"} for w, _ in self.mel if w & set(_norm(name).split())), set())) & set(_norm(r["bol"]).split()):
                            self.naya(name, tak)
                            milta.add(name)
        gaye = {str(p.get("cheez")) for r in rows for p in r["pal"] if p.get("kriya") == "aana-jaana"}
        self.cheez = {k: v for k, v in self.cheez.items() if k in gaye | milta or v["kism"] == "sikka" and any(self.cheez[g]["kism"] == "sikka" for g in gaye if g in self.cheez)}      # (what is only counted is a thing of this account beside others of its kind)
        self.shuru = [[t, self.ghar[t], self.hai[t][self.ghar[t]]] for t in self.cheez]
        self.aage = [(_jagah(p.get("se"), self.places)) for r in rows for p in r["pal"] if p.get("kriya") == "aana-jaana" and str(p.get("cheez")) in self.cheez]
        self.rows = [self.line(r) for r in rows]
        sab = [c for r in self.rows for p in r["pal"] for c in p.get("chale") or []]
        bana = {c["naam"] for c in sab if c.get("naam")} - {c["kya"] for c in sab}      # what others became ("teen rupaye kamaai") lay nowhere before
        self.shuru = [x for x in self.shuru if x[0] not in bana]

    def naya(self, name: str, ghar: str) -> None:
        if name in self.cheez or not ghar or NAHI.search(_plain(name)) or _norm(name) in {_norm(x) for x in self.places}:
            return
        row = self.kosh.get(_norm(name)) or {}
        label = next((text for words, text in self.mel if words & set(_norm(name).split()) - {"ke", "ka", "ki"}), "")
        self.cheez[name] = {"kism": kism(name, row), "rang": str(row.get("rang") or ""), "mel": label}
        self.ghar[name], self.hai[name] = ghar, {ghar: self.bola.get(name) or kitne(row)}

    def kahan(self, name: str) -> str:
        got = {p: n for p, n in self.hai[name].items() if n}
        return max(got, key=got.get) if got else self.ghar[name]

    def jao(self, name: str, se: str, tak: str, n: int | None, out: list) -> None:
        """Some of a thing set going: from where it lies, by the way of the place it is said to come from. What has gone all the way already is first back where this line begins."""
        at = self.kahan(name)
        se = se or at
        other = next((t for t in self.cheez if t != name and n and self.cheez[t]["kism"] == self.cheez[name]["kism"] and self.hai[t].get(se, 0) == n and se != tak), None)
        if other:                                                        # "teen rupaye kamaai": of the coins that lie there these three are now the earnings
            out.append({"kya": other, "se": se, "tak": tak, "n": n, "naam": name})
            self.hai[other][se], self.hai[other][tak], self.hai[name] = 0, self.hai[other].get(tak, 0) + n, {}
            return
        if at == tak and se != tak:                                      # told once more: it is quietly back where it sets out
            out.append({"kya": name, "se": at, "tak": se, "n": self.hai[name][at], "chup": True})
            self.hai[name] = {se: self.hai[name].get(at, 0) + self.hai[name].get(se, 0)}
            at = se
        many = min(n or self.hai[name].get(at, 0), self.hai[name].get(at, 0)) or self.hai[name].get(at, 0)
        if at == tak or not many:
            return
        out.append({"kya": name, "se": at, "tak": tak, "n": many, **({"se_hokar": se} if se not in (at, tak) else {})})
        self.hai[name][at] -= many
        self.hai[name][tak] = self.hai[name].get(tak, 0) + many

    def line(self, r: dict) -> dict:
        pal, gine = [], []
        for p in r["pal"]:
            name, kriya, text = str(p.get("cheez") or ""), p.get("kriya"), f"{p.get('dikhe') or ''}"
            one: dict = {"shabd": p.get("shabd"), "chale": []}
            place = _jagah(name, self.places) if _norm(name) in {_norm(x) for x in self.places} else ""
            if kriya == "aana-jaana" and name in self.cheez and _jagah(p.get("tak"), self.places):
                self.jao(name, _jagah(p.get("se"), self.places), _jagah(p.get("tak"), self.places), _ank(p.get("shabd")), one["chale"])
            elif kriya == "bharna-khaali" and place and BHARE.search(_norm(f"{text} {p.get('shabd')}")):
                mine = next((t for t, g in self.ghar.items() if g == place), "")
                frm = next((q for q in _sab_jagah(text, self.places) if q != place), "")
                if mine:
                    self.jao(mine, frm, place, None, one["chale"])
                one["jagah"] = [place]
            elif kriya == "ginna" and (_ank(p.get("shabd")) or _ank(p.get("tak"))):
                n = min(ZYADA, _ank(p.get("shabd")) or _ank(p.get("tak")))
                if name in self.cheez:
                    at = self.kahan(name)
                    gine.append((name, self.hai[name].get(at, n)))
                    one["gin"] = {"kya": name, "jagah": at, "n": self.hai[name].get(at, n)}
                    kul = _ank(p.get("tak"))
                    if len(gine) > 1 and kul == sum(x for _, x in gine):      # they are put together, where the next of them sets out from
                        one["card"] = f"{' + '.join(str(x) for _, x in gine)} = {kul}"
                        for t, _ in gine:
                            if (to := next((q for q in self.aage if q), "")) and self.kahan(t) != to:
                                self.jao(t, "", to, None, one["chale"])
            elif kism(name, self.kosh.get(_norm(name))) == "kaagaz":
                one["kaagaz"] = _sab_jagah(text, self.places)[:2] or [""]
                one["naam"] = name
            else:
                one["jagah"] = [q for q in ([place] if place else _sab_jagah(text, self.places)[:2]) if q]
                if name in self.cheez:
                    one["roshan"] = name
            pal.append({k: v for k, v in one.items() if v not in ([], "", None)})
        return {"n": r["n"], "pal": pal}


def banao(world: dict, kosh: list, rows: list, chalti: bool = False) -> dict | None:
    """The lines of a shot told as things that go, or None when nothing goes on them or too few have anything to show. ``rows``: [{"n", "bol", "pal": [the form's moments]}]. ``chalti``: on another shot of this film things go in this very place: then a
    paper that is only put down here is put down in the same way."""
    if not world or not chalti and not any(p.get("kriya") == "aana-jaana" for r in rows for p in r.get("pal") or []):
        return None
    k = Khaata(world, kosh, [{**r, "pal": r.get("pal") or []} for r in rows])
    going = sum(any(not c.get("chup") for p in r["pal"] for c in p.get("chale") or []) for r in k.rows)
    shown = sum(any(set(p) - {"shabd"} for p in r["pal"]) for r in k.rows)
    paper = chalti and any(p.get("kaagaz") for r in k.rows for p in r["pal"])
    if not (k.cheez and going or paper) or shown < KAM * len(k.rows):
        return None
    return {"schema": SCHEMA, "cheez": k.cheez, "shuru": k.shuru, "jagahen": k.places, "rows": k.rows}


def apni(world: dict, kosh: list, films: list) -> list:
    """The things of a world that BIE moves itself, so that no picture paints them. ``films``: for each film its rows of this world ([{"n", "bol", "pal"}])."""
    out: list = []
    for rows in films:
        got = banao(world, kosh, rows)
        out += [n for n, c in ((got or {}).get("cheez") or {}).items() if c["kism"] in ("sikka", "kaagaz") and n not in out]
        if got:
            out += [p["naam"] for r in got["rows"] for p in r["pal"] if p.get("naam") and p["naam"] not in out]
    return out


# ---- in a film -----------------------------------------------------------------------------------------------------------
LAMBA = 1.5                                     # so many seconds one goes, when there is time
RANG = (("teal", "#1fa7a0"), ("peel", "#f4c62f"), ("sunehr", "#e8ac28"), ("neel", "#3a7bdc"), ("laal", "#d8412f"), ("hara", "#3fa85c"), ("hari", "#3fa85c"), ("baingan", "#8a5bd0"), ("narang", "#ec8a2e"), ("gulab", "#e58aa6"), ("bhoor", "#9a6a3c"), ("dhoos", "#b9c3c9"), ("safed", "#eef2f4"), ("kaal", "#3a4048"))


def _rang(rang: str) -> str:
    """The colour that the form gives a thing ("teal ghera (RuBP jaisa)"), as it is drawn."""
    word = _plain(rang)
    return next((en for hi, en in RANG if hi in word), "#c9d3dc")


def apply(film: dict, maps: dict, chhaya: dict, pal: dict) -> list:
    """Every shot on a painted picture on which more goes by the form's own words than the film's maker has moved: its lines are told as an account (``banao``). ``pal``: {a line's number: the form's moments}. The shots' ids."""
    worlds = {_norm(k): v for k, v in (maps.get("worlds") or {}).items()}
    forms = {_norm(w.get("naam")): w for w in (chhaya or {}).get("duniya") or []}
    done, line_no, chalti = [], 0, set()
    for shot in film.get("shots") or []:                                 # the places of this film in which something goes on some line
        for i, _ in enumerate(shot.get("sentences") or [], line_no + 1):
            if any(p.get("kriya") == "aana-jaana" and kism(p.get("cheez")) in ("sikka", "kaagaz") for p in pal.get(i) or pal.get(str(i)) or []):
                chalti.add(_norm(shot.get("place")))
        line_no += len(shot.get("sentences") or [])
    line_no = 0
    for shot in film.get("shots") or []:
        sentences, first = shot.get("sentences") or [], line_no
        line_no += len(sentences)
        world, form = worlds.get(_norm(shot.get("place"))), forms.get(_norm(shot.get("place")))
        if not world or not form or shot.get("ghatna") or shot.get("patri"):
            continue
        rows = [{"n": first + i + 1, "bol": str(s.get("roman") or ""), "pal": pal.get(first + i + 1) or pal.get(str(first + i + 1)) or []} for i, s in enumerate(sentences)]
        told = banao(form, chhaya.get("vastu_kosh") or [], rows, _norm(shot.get("place")) in chalti)
        if not told:
            continue
        at = {_norm(k): v for k, v in (world.get("at") or {}).items() if v and not isinstance(v[0], (list, tuple))}
        used = {t[1] for t in told["shuru"]} | {q for r in told["rows"] for m in r["pal"] for q in m.get("kaagaz") or [] if q} | {c[k] for r in told["rows"] for m in r["pal"] for c in m.get("chale") or [] for k in ("se", "tak", "se_hokar") if c.get(k)}
        where = {p: at.get(_norm(p)) or next((v for k, v in at.items() if k and (k in _norm(p) or _norm(p) in k)), None) for p in told["jagahen"]}
        if any(not where.get(p) for p in used):
            continue
        goes = sum(any(not c.get("chup") for m in r["pal"] for c in m.get("chale") or []) for r in told["rows"])
        own = all(c["kism"] in ("sikka", "kaagaz") for c in told["cheez"].values())
        if not own and goes <= sum(bool(s.get("moves") or s.get("reacts") or s.get("cycles") or any(a.get("do") == "go" for a in s.get("acts") or [])) for s in sentences):
            continue
        told["at"] = {p: [round(float(v[0]), 1), round(float(v[1]), 1)] for p, v in where.items() if v}
        shot["ghatna"] = {"khep": told}
        shot["sentences"] = [{k: s[k] for k in ("roman", "voice", "key", "english", "kriya", "pause") if k in s} for s in sentences]
        for gone in ("dive", "vastu", "split", "table", "figure", "frame", "whole", "side_words"):
            shot.pop(gone, None)
        shot.setdefault("visual", {})["parts"] = []
        done.append(shot["id"])
    return done


def for_player(d: dict, sentences: list) -> dict:
    """The account on the film's clock, in the shape a chain's world has for the player: {"g", "film", "jaanch"}."""
    rows, t = [], 0.0
    for r, s in zip(d["rows"], sentences):
        long = float(s["dur"])
        end = t + long + float(s.get("after") if s.get("after") is not None else 0.45)
        pal = [{**{k: v for k, v in p.items() if k != "shabd"}, "t": kab(s["text"], p.get("shabd"), i, len(r["pal"]), t, long)} for i, p in enumerate(r["pal"])]
        free = t + .05
        for i, p in enumerate(pal):
            chale = []
            for c in p.get("chale") or []:
                later = next((q["t"] for q in pal[i + 1:] if q.get("chale")), end) - .1
                if c.get("chup"):                                        # quietly back to where it sets out, before its word
                    a, d_ = free, max(.35, min(.8, p["t"] - .1 - free))
                else:
                    a = max(free, p["t"] - .15)
                    d_ = max(.7, min(LAMBA * (1.5 if c.get("se_hokar") else 1), later - a))
                chale.append({**c, "t": round(a, 2), "d": round(d_, 2)})
                free = a + d_ * (.45 if not c.get("chup") and len(p["chale"]) > 1 else 1)
            if chale:
                p["chale"] = chale
        rows.append({"n": r["n"], "t0": round(t, 2), "t1": round(end, 2), "pal": pal})
        t = end
    cheez = {k: {**v, "col": _rang(v["rang"])} for k, v in d["cheez"].items()}
    kam = [f"line {r['n']}: nothing goes on it, and nothing is lit" for r in rows if not any(set(p) - {"t"} for p in r["pal"])]
    return {"g": {"duniya": "khep", "cheez": {k: {} for k, v in cheez.items() if v["kism"] == "anu"}, "hisse": [], "manch": {"tasveer": "khep", "jagah": {}}, "khep": {"rows": rows, "cheez": cheez, "shuru": d["shuru"], "at": d["at"]}},
            "film": {"gaanth": [[0.0, 0.0, "khep"], [round(t, 2), round(t, 2), "khep"]], "nazar": [], "naye_naam": {}, "baaki": []}, "jaanch": kam}
