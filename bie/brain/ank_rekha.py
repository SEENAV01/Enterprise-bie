"""A number seen as a place on a line: the ruler stage (31 December 2026).

Why. "Jab sirf 680 nm se aage ki roshni mile ... 680 nm se aage ka matlab hai 680 se zyada, yaani lambi wavelength" and "Lumen ka pH lagbhag 5 tak gir jaata hai, jabki stroma ka pH lagbhag 8 rehta hai": fifteen lines of two headings speak of a number that
is more or less than another, and stood on a painting of a line on which nothing moved; then for a day on the membrane, where a beam fell on PS I while the voice spoke of PS II. A number line is a thing of every subject (a scale of pH, of temperature, a
thermometer, the years of history, the number line itself), and the form had written each of its moments out: "rekha par 680 nm ka nishaan", "680 se daayein ka hissa chamke", "lumen ki sui gir kar lagbhag 5 par aaye", "har kadam par ×10".

What is drawn is worked out from the numbers and nothing else: the line's ends and steps; a mark on its word, with what is written there; the part of the line that is more than a number, or less; a hand that goes to its number; how many times as much each
step is, as just so many dots (8 to 5, ten times at each number: 1, 10, 100, 1000 of them stand there); and a wave whose crests lie as far apart as its number says, the longer beside the shorter, each to one and the same scale. A wrong thought is drawn pale and
struck out on its word. No subject is known here, no AI is asked. ``bie/brain/khel/ghatna_rekha.js`` draws it."""
from __future__ import annotations

import math
import re

from .anu_manch import kab, pal_ke
from .khep import GINE
from .sawaal import _plain

SCHEMA = "bie.ank-rekha/1"
REKHA = re.compile(r"(?i)\b(?:rekha|patti|scale|paimana|number line|timeline|thermometer)\b")
AUR_KUCH = re.compile(r"(?i)\b(?:graph|table|board|hisaab|parchi)\b")      # a sheet with two axes, or a bill, is no line
ANK = r"(\d+(?:\.\d+)?)"
AAGE, PEECHE = r"daayein|daahine|aage|zyada|upar|badi|bada|bade", r"baayein|peeche|kam|neeche|chhot\w+"
NISHAAN = re.compile(rf"(?i){ANK}\s*(\S{{1,4}})?\s+(?:ka|par|pe)\s+(?:ek\s+)?(?:nishaan|nishan|chinh)")
HISSA = re.compile(rf"(?i){ANK}\s*(?:\S{{1,4}}\s+)?se\s+({AAGE}|{PEECHE})\b")
LEHAR = re.compile(r"(?i)\b(?:lehar\w*|lehr\w+|wave)\b")
NAAPO = re.compile(r"(?i)naap ki lakeer|choton ke beech|crest")
GUNA = re.compile(r"(?i)(?:×\s*|\b)(\d+|das|sau)\s*guna\b|×\s*(\d+)")
KADAM = re.compile(r"(?i)\b(\d+|ek|do|teen|chaar|paanch|chhe)\s+(?:kadam|number)\b")
LABEL = re.compile(r"""(?i)\b(?:label|shabd|bade shabd)\b\s*:?\s*['"]?([^;'"]+)""")
JAAGE, SOYE = re.compile(r"(?i)\b(?:jaag\w*|chamk\w*|roshan)\b"), re.compile(r"(?i)\b(?:dhundhl\w*|bujh\w*|so\w* rahe|nahi (?:chamak|jaag)\w*)\b")
SOCH, KAAT = re.compile(r"(?i)\bsoch\b|\bgalat\b"), re.compile(r"✕|✗")
KAM_ = re.compile(r"(?i)\b(?:kam number|neeche|gir\w*|ghat\w*)\b")
ZYADA_ = re.compile(r"(?i)\b(?:bade number|zyada number|upar|badh\w*)\b")
CHHOTE = {"ki", "ka", "ke", "par", "ek", "ab", "aur", "phir", "wahi", "ph", "rekha", "patti", "scale", "us", "yeh", "hi", "jaate", "mein", "halki", "tak"}
ITNE = 1000                                           # so many dots an eye still sees as so many in one box


def _ank(x: str) -> float:
    return float(x) if re.match(r"\d", x) else float({"das": 10, "sau": 100, "ek": 1, **{k: v for k, v in GINE.items() if isinstance(v, int)}}.get(x.lower(), 0))


def _saaf(x: float):
    return int(x) if float(x).is_integer() else x


def rekha(world: dict, rows: list) -> dict | None:
    """The line of a place in the form: {"naam", "unit", "a", "b", "step", "sire": [[number, what stands at it]]}, or None when it is none. ``rows``: [{"bol", "text"}] of its lines: numbers that they mark widen it."""
    jagahen = [str(j) for j in world.get("jagahen") or []]
    name = " ".join([str(world.get("naam") or ""), *jagahen])
    if str(world.get("scale")) != "abstract" or AUR_KUCH.search(name):
        return None
    marks, unit = [], ""
    for j in jagahen:
        if (m := re.fullmatch(rf"\s*{ANK}\s*([^\d\s(]{{0,4}})\s*(?:\((.+)\))?\s*", j)):
            marks.append([float(m[1]), (m[3] or "").strip()])
            unit = unit or m[2].strip()
    if len(marks) < 2 or not REKHA.search(name):
        return None
    lo, hi = min(m[0] for m in marks), max(m[0] for m in marks)
    said = [float(m[1]) for r in rows for m in [*NISHAAN.finditer(r["text"]), *HISSA.finditer(r["text"])]]
    lo, hi = min([lo, *said]), max([hi, *said])
    ends = re.search(rf"(?i)baayein\s+{ANK}.{{0,12}}daayein\s+{ANK}", str(world.get("cheezon_ki_jagah") or ""))
    if hi <= lo:
        return None
    if ends and float(ends[1]) == lo and float(ends[2]) == hi:
        a, b = lo, hi
    else:                                            # nobody has said where it ends: room on both sides, for "more than the greatest" has a place too
        a, b = max(0.0, lo - (hi - lo)) if lo > 0 else lo - (hi - lo), hi + (hi - lo)
    raw = (b - a) / 8
    base = 10 ** math.floor(math.log10(raw))
    steps = [k * base * q for q in (.1, 1) for k in (1, 2, 5, 10)]
    step = next((x for x in reversed(steps) if (b - a) / x <= 20 and all(abs(v / x - round(v / x)) < 1e-6 for v, _ in marks) and x <= raw * 1.25), next(x for x in steps if x >= raw * .8))      # each number that the form sets on it lies on a step
    a, b = (a, b) if ends else (math.floor(a / step) * step, math.ceil(b / step) * step)
    what = next((re.sub(REKHA, "", j) for j in [*jagahen, str(world.get("naam") or "")] if REKHA.search(j) and not re.match(r"\s*\d", j)), str(world.get("naam") or ""))
    what = re.sub(r"(?i)\s+(?:ki|ka|ke)\s*$", "", what.strip()).strip()
    return {"naam": what, "unit": unit, "a": _saaf(a), "b": _saaf(b), "step": _saaf(round(step, 6)), "sire": [[_saaf(v), s] for v, s in marks if s]}


class _Kahani:
    """The lines read one after another: what stands on the line, where the hands are."""

    def __init__(self, line: dict, rows: list):
        self.r, self.haath, self.nishan, self.guna, self.akhri = line, {}, {}, None, None      # haath: {a hand's name: its number}; nishan: {number: what is written there}
        sab = " ; ".join(f"{r['text']} ; {r['bol']}" for r in rows)
        if (m := GUNA.search(sab)) and re.search(r"(?i)\bnumber\b|\bkadam\b", sab):      # each step so many times as much: known from the lines as a whole
            self.guna = _ank(next(x for x in m.groups() if x))
        self.kya = next((str(c) for r in rows for c in r["cheezein"] if self.guna and re.search(rf"(?<!\w){re.escape(str(c))}(?!\w)", r["bol"]) and not REKHA.search(str(c)) and re.search(r"(?i)\bbadh|\bguna|\bkitne", r["bol"])), "")
        self.ulta = bool(re.search(r"(?i)badh\w*[^;.]*?\b(?:sui|number)[^;.]*?\b(?:kam|neeche)|zyada[^;.]*\bkam\b", sab))      # more of it, a smaller number
        self.aage = {}                                # what a later line says of a hand: "it falls", and four lines on "to about 5"
        for r in rows:
            for clause in re.split(r"[;,]|\bphir\b", r["text"]):
                if re.search(r"(?i)\bsui\w*\b", clause) and (m := re.search(rf"(?i){ANK}\s*(?:\S{{1,4}}\s+)?(?:par|tak|pe)\b", clause)) and self.andar(float(m[1])):
                    self.aage[self.kaun(clause, "")] = float(m[1])
        self.most = max([v for v in self.aage.values()] or [line["b"]])

    def andar(self, v: float) -> bool:
        return self.r["a"] <= v <= self.r["b"]

    def kaun(self, clause: str, bol: str) -> str:
        """Whose hand: "lumen ki sui"; "" the one that has no name."""
        m = re.search(r"(?i)([\w⁺⁻-]+)\s+ki\s+sui", clause)
        name = m[1] if m and m[1].lower() not in CHHOTE else ""
        return name[:1].upper() + name[1:]

    def pal(self, text: str, bol: str, shabd: str) -> list:
        """What one moment of the form does: [{"shabd", ...}]."""
        out, soch, pichhla = [], False, None
        for clause in (x.strip() for x in re.split(r"[;,]|\bphir\b", text) if x.strip()):
            plain, op = _plain(clause), {}
            soch = soch or bool(SOCH.search(clause))
            if KAAT.search(clause) and (soch or any(o.get("galat") for o in out)):
                word = re.search(r"""["']([^"']+)["']\s+par""", clause)
                out.append({"shabd": word[1] if word else shabd, "kaat": True})
                soch = False
                continue
            if (m := NISHAAN.search(clause)) and self.andar(float(m[1])):
                op = {"nishan": _saaf(float(m[1])), "shabd": m[1]}
                self.nishan.setdefault(op["nishan"], "")
                pichhla = self.akhri = op["nishan"]
            elif (m := HISSA.search(clause)) and self.andar(float(m[1])):
                more = bool(re.fullmatch(AAGE, m[2], re.I))
                op = {"hissa": [_saaf(float(m[1])), self.r["b"]] if more else [self.r["a"], _saaf(float(m[1]))], **({"teer": True} if re.search(r"(?i)\bteer\b", clause) else {})}
                self.akhri = _saaf((op["hissa"][0] + op["hissa"][1]) / 2)
                if LEHAR.search(clause):
                    op["lehar"] = self.akhri
            elif re.search(r"(?i)\bsui\w*\b", clause):
                who = self.kaun(clause, bol)
                m = re.search(rf"(?i){ANK}\s*(?:\S{{1,4}}\s+)?(?:par|tak|pe)\b", clause)
                now = self.haath.get(who)
                if m and self.andar(float(m[1])):
                    to = float(m[1])
                elif who and who in self.aage and (KAM_.search(clause) or ZYADA_.search(clause)):
                    to = self.aage[who]
                elif (kam := KAM_.search(clause)) or ZYADA_.search(clause):
                    now = now if now is not None else (self.r["a"] + self.r["b"]) / 2
                    to = max(self.r["a"], now - 1) if kam else min(self.r["b"], now + 1)
                else:
                    to = now if now is not None else (self.r["a"] + self.r["b"]) / 2
                op = {"sui": who, "tak": _saaf(to), **({"shabd": m[1], "ank": "≈ " if re.search(r"(?i)\b(?:lagbhag|kareeb|qareeb)\b", clause) else ""} if m else {"shabd": who} if who else {})}
                if who not in self.haath and KAM_.search(clause):      # it falls: from where the highest of the others stands
                    op["se"] = _saaf(max([v for q, v in {**self.aage, **self.haath}.items() if q != who] or [self.r["b"]]))
                if not soch:
                    self.haath[who] = to
            elif LEHAR.search(clause) or NAAPO.search(clause):
                m = re.search(rf"{ANK}\s*{re.escape(self.r['unit'])}", clause) if self.r["unit"] else None
                v = float(m[1]) if m and self.andar(float(m[1])) else self.akhri if self.akhri is not None else (self.r["a"] + self.r["b"]) / 2
                op = {"lehar": _saaf(v), **({"naapo": True} if NAAPO.search(clause) else {}), **({"akeli": True} if re.search(r"(?i)\bsirf\b|\bakel\w+", clause) else {})}
            elif self.guna and GUNA.search(clause):
                many = KADAM.search(text)
                op = {"guna": max(1, int(_ank(many[1])) if many else len(re.findall(r"×", clause)) or 1)}
                if any(o.get("guna") for o in out):
                    continue
            elif pichhla is not None and (m := LABEL.search(clause)):      # what is written at the mark
                self.nishan[pichhla] = m[1].strip()
                out[-1]["likha"] = self.nishan[pichhla]
                pichhla = None
                continue
            elif (m := LABEL.search(clause)) and out and out[-1].get("naapo"):      # what is measured, written where it is measured
                out[-1]["naam"] = m[1].strip()
                continue
            elif (m := LABEL.search(clause)):
                op = {"card": m[1].strip()}
            if not op or "lehar" in op:
                who = next((v for v, s in self.nishan.items() if s and any(w in plain.split() and w not in CHHOTE and len(w) > 1 for w in _plain(s).split()) and (JAAGE.search(clause) or SOYE.search(clause)) and self._naam_hai(s, clause)), None)
                if who is not None:
                    op["soye" if SOYE.search(clause) else "jaage"] = who
            if op:
                out.append({"shabd": shabd, **op, **({"galat": True} if soch else {})})
        return out

    @staticmethod
    def _naam_hai(label: str, clause: str) -> bool:
        """Does the clause name what stands at that mark ("PS II" of "P680 (PS II)", and not "PS I")?"""
        return any(re.search(rf"(?<![\w]){re.escape(x)}(?![\w])", clause) for x in re.split(r"[()]", label) if len(x.strip()) > 1 for x in [x.strip()])


def banao(world: dict, chhaya: dict, lines: list, pal: dict | None = None, kit: dict | None = None) -> dict | None:
    """The lines of one number line told on it, or None when the place is no such line, or when more than two in five of its lines would have nothing to show."""
    rows = []
    for r in sorted(chhaya.get("lines") or [], key=lambda r: int(r.get("n") or 0)):
        n = int(r.get("n") or 0)
        if str(r.get("duniya")) == str(world.get("naam")) and 0 < n <= len(lines):
            bol = str(lines[n - 1]["roman"])
            told = (pal or {}).get(n)
            moments = [(str(p.get("shabd") or ""), str(p.get("dikhe") or "")) for p in told] if told else [(str(r.get("shabd") or ""), str(r.get("dekhna") or ""))]
            rows.append({"n": n, "bol": bol, "text": " ; ".join(t for _, t in moments), "moments": moments, "cheezein": r.get("cheezein") or []})
    if len(rows) < 2 or not (line := rekha(world, rows)):
        return None
    k, out, haath, hai = _Kahani(line, rows), [], [], {}
    for r in rows:
        ops, pehle = [], hai                         # what stands on the line before this one is said: a shot may begin here (``for_player``)
        for shabd, text in r["moments"]:
            for op in k.pal(text, r["bol"], shabd):
                if str(op["shabd"]).lower() not in r["bol"].lower():      # its own word is not said: it comes with the word of its moment
                    op["shabd"] = shabd
                ops.append(op)
        haath = list(dict.fromkeys(p["sui"] for p in ops if "sui" in p)) or haath      # the hands that this line speaks of; a line that speaks of none has those before it
        ank = {p["sui"]: p["ank"] for p in ops if "ank" in p}
        hai = {"nishan": [[v, s] for v, s in k.nishan.items()], "sui": {q: {"v": _saaf(v), **({"ank": ank[q]} if q in ank else {x: y for x, y in (pehle.get("sui") or {}).get(q, {}).items() if x == "ank"})} for q, v in k.haath.items()}}
        out.append({"n": r["n"], "hai": pehle, "haath": haath, "pal": ops, "ghol": bool(k.guna and k.kya and re.search(rf"(?<!\w){re.escape(k.kya)}", r["bol"] + r["text"]))})
    if sum(any(set(p) - {"shabd", "card"} for p in x["pal"]) for x in out) < max(2, .6 * len(out)):
        return None
    if k.guna and k.guna ** max([p["guna"] for x in out for p in x["pal"] if p.get("guna")] or [1]) > ITNE:
        k.guna = None                                # more than can be shown as so many: they are not drawn
    lehar = any("lehar" in p for x in out for p in x["pal"])
    return {"schema": SCHEMA, **line, **({"rang": rang} if (rang := _rang(line, lehar)) else {}), "guna": {"har": _saaf(k.guna), "kya": k.kya, "ulta": k.ulta, "ek_par": _saaf(k.most if k.ulta else min([*k.aage.values()] or [line["a"]]))} if k.guna and k.kya else None, "lines": out}


RANG = {"ph": ["#d7263d", "#e8562a", "#f49d37", "#f2d13b", "#6fbf4a", "#2f9e6e", "#2a7fb8", "#4b4fa6", "#6a3d9a"], "temperature": ["#2f6fd0", "#7fb4e8", "#e9e4d4", "#f0a35c", "#d7263d"]}      # the colours in which every book prints these two


def _rang(line: dict, lehar: bool) -> list | None:
    """The colours all along the line: of light at its wavelengths, or those that a quantity is always printed in."""
    if lehar and line["unit"] == "nm":
        from .ghatna_kahani import rang_nm
        return ["#%02x%02x%02x" % tuple(round(float(x)) for x in rang_nm(line["a"] + (line["b"] - line["a"]) * i / 24)) for i in range(25)]
    return RANG.get(_plain(line["naam"]).strip())


# ---- on the voice's seconds ----------------------------------------------------------------------------------------------
def for_player(d: dict, sentences: list) -> dict:
    """The line on the film's clock: when each mark comes, a hand goes, a part of it is lit; in the shape a chain's world has for the player ({"g", "film", "jaanch"})."""
    out: dict = {"nishan": [], "sui": {}, "hissa": [], "lehar": [], "guna_kab": [], "card": [], "kaat": []}
    rows, t = [], 0.0
    pehle = (d["lines"][0].get("hai") if d["lines"] else None) or {}      # what the lines of an earlier shot have left on it
    out["nishan"] = [{"t": -9.0, "v": v, "likha": s, "jaage": [], "soye": []} for v, s in pehle.get("nishan") or []]
    out["sui"] = {q: [{"t": -9.0, "a": x["v"], "b": x["v"], **({"ank": x["ank"]} if "ank" in x else {})}] for q, x in (pehle.get("sui") or {}).items()}
    for line, s in zip(d["lines"], sentences):
        long, text = float(s["dur"]), s["text"]
        end = t + long + float(s.get("after") if s.get("after") is not None else 0.45)
        many, last = len(line["pal"]), t - 9
        times = []
        for i, p in enumerate(line["pal"]):
            at = kab(text, p.get("shabd"), i, max(1, many), t, long)
            at = max(at, last + .55) if i and at < last + .55 else at      # one after the other, never two at once
            at = round(min(at, end - .5), 2)
            last = at
            times.append(at)
            kaat = next((kab(text, q.get("shabd"), j, many, t, long) for j, q in enumerate(line["pal"]) if j > i and q.get("kaat")), None) if p.get("galat") else None
            if p.get("galat") and kaat is None and (nxt := next(iter(zip(d["lines"][len(rows) + 1:], sentences[len(rows) + 1:])), None)):      # "many think so." "But it is the other way round": the thought stands till that word
                kaat = next((kab(nxt[1]["text"], q.get("shabd"), j, len(nxt[0]["pal"]), end, float(nxt[1]["dur"])) for j, q in enumerate(nxt[0]["pal"]) if q.get("kaat")), None)
            till = round(kaat + .9, 2) if kaat else round(end, 2)
            galat = {"galat": round(kaat, 2) if kaat else True} if p.get("galat") else {}
            if "nishan" in p and not any(q["v"] == p["nishan"] for q in out["nishan"]):
                out["nishan"].append({"t": at, "v": p["nishan"], "likha": p.get("likha") or "", "jaage": [], "soye": []})
            for q in out["nishan"]:
                for what in ("jaage", "soye"):
                    if p.get(what) == q["v"] and what in p:
                        q[what].append([at, round(end, 2)])
            if "hissa" in p:
                out["hissa"].append({"t": at, "t1": till if galat else round(end + .4, 2), "a": p["hissa"][0], "b": p["hissa"][1], **({"teer": True} if p.get("teer") else {}), **galat})
            if "lehar" in p:
                same = next((q for q in out["lehar"] if q["v"] == p["lehar"] and q["t1"] >= t - .5 and not q.get("galat") and not galat), None)
                if same and p.get("akeli"):          # now it is this one alone: the one beside it goes
                    same["t1"] = at
                    same = None
                if same:
                    same["t1"] = round(end + .4, 2)
                else:
                    out["lehar"].append(same := {"t": at, "t1": till if galat else round(end + .4, 2), "v": p["lehar"], **({"akeli": True} if p.get("akeli") else {}), **galat})
                if p.get("naapo"):
                    same.update({"naapo": at, "naam": p.get("naam") or ""})
            if "sui" in p:
                way = out["sui"].setdefault(p["sui"], [])
                now = way[-1]["b"] if way else p.get("se", p["tak"])
                way.append({"t": at, "a": now, "b": p["tak"], **({"ank": p["ank"]} if "ank" in p else {}), **galat})
                if galat:                            # a wrong thought goes back when it is struck out
                    way.append({"t": round(kaat + .7 if kaat else end - .9, 2), "a": p["tak"], "b": now})
            if "guna" in p:
                out["guna_kab"].append({"t": at, "t1": round(end, 2), "n": p["guna"]})
            if "card" in p:
                out["card"].append({"t": at, "t1": round(end + .3, 2), "likha": p["card"]})
            if p.get("kaat"):
                out["kaat"].append(at)
        rows.append({"n": line["n"], "t0": round(t, 2), "t1": round(end, 2), "pal": times, "ghol": line["ghol"], "haath": line["haath"]})
        t = end
    for a, b in zip(out["card"], out["card"][1:]):
        a["t1"] = min(a["t1"], b["t"])
    kam = [f"line {r['n']}: nothing is seen on the number line" for r, x in zip(rows, d["lines"]) if not any(set(p) - {"shabd"} for p in x["pal"])]
    return {"g": {"duniya": "rekha", "cheez": {}, "hisse": [], "manch": {"tasveer": "", "jagah": {}}, "rekha": {**{k: d.get(k) for k in ("naam", "unit", "a", "b", "step", "sire", "rang", "guna")}, "rows": rows, **out}},
            "film": {"gaanth": [[0.0, 0.0, "rekha"], [round(t, 2), round(t, 2), "rekha"]], "nazar": [], "naye_naam": {}, "baaki": []}, "jaanch": kam}
