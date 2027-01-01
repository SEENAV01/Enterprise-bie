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
KIRAN = re.compile(r"\b(?:roshni|light|dhoop|kiran\w*|photons?)\b")
BANE = re.compile(r"\bban(?:e|ein|ti|ta|te|i|a|kar|ne|jaa\w*|ata|ati|ate|aya|ayi|aye|akar|aay\w*)?\b")      # "ban jaaye", "bane", "banti hai": something is made
DAANE = re.compile(r"\b(?:daan[aeo]\w*|dher\w*|boond\w*|tukd\w*|grains?|granules?)\b")      # a made thing that is many small ones
GOL = re.compile(r"\b(?:gol\w*|gend\w*|kankad\w*|patthar\w*|daan\w*|boond\w*|moti|bead|ball|beej\w*)\b")
APNI_SHAKAL = ("roz", "sharir", "bhoo", "lab", "koshika")      # sizes at which a thing has a look of its own (a car, a potato): a ball does not stand for it
SABHI = re.compile(r"\b(?:dono|teeno|chaaro|sabhi|sab|har)\s+(\w{4,})\s+(?:ke\s+andar\s+)?(?:se|mein\s+se)\b")      # "dono paudhon se"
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


def _kai_se(text, places: list) -> list:
    """The several places that these words mean at once ("dono paudhon se"): two or more, or none."""
    m = SABHI.search(_norm(text))
    root = m.group(1)[:max(4, len(m.group(1)) - 2)] if m else ""
    got = [p for p in places if root and re.search(rf"\b{re.escape(root)}", _norm(p))]
    return got if len(got) > 1 else []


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
    """The account of one film's lines in one world: what lies where, what each word moves, what becomes of it there ("wahan starch bankar jama ho gayi"), and what is made."""

    def __init__(self, world: dict, kosh: list, rows: list):
        self.places = [str(p) for p in (world or {}).get("jagahen") or []]
        self.kosh = {_norm(v.get("naam")): v for v in kosh or [] if v.get("naam")}
        self.mel, self.cheez, self.ghar, self.hai = _mel(world), {}, {}, {}
        self.chala: dict = {}                                            # the line on which a thing went last
        self.raaste: dict = {}                                           # the ways that the lines name piece by piece, for each thing
        for p in (p for r in rows for p in r["pal"] if p.get("kriya") == "aana-jaana"):
            a, b = _jagah(p.get("se"), self.places), _jagah(p.get("tak"), self.places)
            if a and b and a != b:
                self.raaste.setdefault(str(p.get("cheez")), set()).add((a, b))
        self.nateeje: list = []                                          # what the last run gave: (thing, place, how many, its line)
        self.is_line: list = []                                          # what has gone on this line
        self.n, self.bol, self.banta = 0, "", set()                      # (``banta``: what is made where it first sets out)
        self.gaya: set = set()                                           # what has become something else
        self.bola, milta = {}, set()                                     # how many the voice says there are of each
        for r in rows:                                                   # what goes at all, and where it lies when it is first spoken of
            for p in r["pal"]:
                name, se = str(p.get("cheez") or ""), _jagah(p.get("se"), self.places)
                n = _ank(p.get("shabd")) if p.get("kriya") in ("ginna", "aana-jaana") else None
                if n:
                    self.bola[name] = max(min(n, ZYADA), self.bola.get(name, 0))
                if p.get("kriya") == "ginna" and (n or _ank(p.get("tak"))) or p.get("kriya") == "aana-jaana" and _jagah(p.get("tak"), self.places):
                    many = _kai_se(p.get("dikhe"), self.places) if not se and not n else []
                    for one in [name, *self.saathi(p)]:
                        self.naya(one, se or next(iter(many or _sab_jagah(p.get("dikhe"), self.places)), ""), many)
        for r in rows:                                                   # "ek naya rupaya jo poonji ke saath judta hai": what it joins lies there already
            for p in r["pal"]:
                tak = _jagah(p.get("tak"), self.places)
                if p.get("kriya") == "aana-jaana" and tak and str(p.get("cheez")) in self.cheez and SAATH.search(_norm(r["bol"])):
                    for name in [str(v["naam"]) for v in kosh or [] if v.get("naam") and kism(v["naam"], v) == self.cheez[str(p["cheez"])]["kism"]]:
                        if name not in self.cheez and (words := next((w - {"ke", "ka", "ki", "naya", "nayi", "naye"} for w, _ in self.mel if w & set(_norm(name).split())), set())) & set(_norm(r["bol"]).split()):
                            self.naya(name, tak)
                            milta.add(name)
        gaye = {x for r in rows for p in r["pal"] if p.get("kriya") == "aana-jaana" for x in [str(p.get("cheez")), *self.saathi(p)]}
        self.cheez = {k: v for k, v in self.cheez.items() if k in gaye | milta or v["kism"] == "sikka" and any(self.cheez[g]["kism"] == "sikka" for g in gaye if g in self.cheez)}      # (what is only counted is a thing of this account beside others of its kind)
        self.hai = {t: v for t, v in self.hai.items() if t in self.cheez}
        gaye = set()
        for p in (p for r in rows for p in r["pal"]):                    # what is made on the way lies nowhere until then ("chakki par aata ban jaata hai", and it goes to the shop a line later)
            if p.get("kriya") == "aana-jaana":
                gaye |= {str(p.get("cheez")), *self.saathi(p)}
            else:
                for x in self.kya_bane(p) if p.get("kriya") == "roop badalna" else [str(p.get("cheez"))] if BANE.search(_norm(p.get("dikhe"))) and p.get("kriya") != "ginna" and _sab_jagah(p.get("dikhe"), self.places) else []:
                    if x in self.cheez and x not in gaye and self.cheez[x]["kism"] not in ("sikka", "kaagaz"):
                        self.hai[x] = {}
        self.shuru = self.abhi()
        self.aage = [(_jagah(p.get("se"), self.places)) for r in rows for p in r["pal"] if p.get("kriya") == "aana-jaana" and str(p.get("cheez")) in self.cheez]
        self.rows, self.pehle = [], {}                                   # ``pehle``: what lay where before each line
        for self.n, r in enumerate(rows):
            self.bol, self.is_line = str(r.get("bol") or ""), []
            self.pehle[r["n"]] = self.abhi()
            self.rows.append(self.line(r))
        sab = [c for r in self.rows for p in r["pal"] for c in p.get("chale") or []]
        bana = {c["naam"] for c in sab if c.get("naam")} - {c["kya"] for c in sab}      # what others became ("teen rupaye kamaai") lay nowhere before
        self.shuru = [x for x in self.shuru if x[0] not in bana | self.banta]
        self.pehle = {n: [x for x in v if x[0] not in bana] for n, v in self.pehle.items()}

    def abhi(self) -> list:
        """What lies where now: [[thing, place, how many]]."""
        return [[t, p, n] for t, at in self.hai.items() for p, n in at.items() if n]

    def saathi(self, p: dict) -> list:
        """What goes along with a moment's thing by the form's own words: "ATP aur NADPH thylakoid se nikal kar stroma mein"."""
        words, main = f" {_norm(str(p.get('dikhe') or '').replace(',', ' aur '))} ", _norm(p.get("cheez"))
        found = sorted((m.start(), m.end(), v["naam"]) for k, v in self.kosh.items() if k and k not in {_norm(x) for x in self.places} and not NAHI.search(_plain(v["naam"])) for m in re.finditer(rf"(?<= ){re.escape(k)}(?= )", words))
        found = [x for x in found if not any(y[0] <= x[0] and x[1] <= y[1] and y != x for y in found)]
        at = next((i for i, x in enumerate(found) if _norm(x[2]) == main), None)
        if at is None:
            return []
        out = []
        for step in (1, -1):
            i = at
            while 0 <= i + step < len(found) and words[min(found[i][1], found[i + step][1]):max(found[i][0], found[i + step][0])].strip() in ("aur", "and"):
                i += step
                out.append(str(found[i][2]))
        return [x for x in dict.fromkeys(out) if _norm(x) != main]

    def naya(self, name: str, ghar: str, kai=(), n: int | None = None) -> None:
        if name in self.cheez or not ghar or NAHI.search(_plain(name)) or _norm(name) in {_norm(x) for x in self.places}:
            return
        row = self.kosh.get(_norm(name)) or {}
        label = next((text for words, text in self.mel if words & set(_norm(name).split()) - {"ke", "ka", "ki"}), "")
        self.cheez[name] = {"kism": kism(name, row), "rang": str(row.get("rang") or ""), "mel": label}
        self.ghar[name], self.hai[name] = ghar, {q: kitne(row) for q in kai} or {ghar: (self.bola.get(name) or kitne(row)) if n is None else n}

    def kahan(self, name: str) -> str:
        got = {p: n for p, n in self.hai[name].items() if n}
        return max(got, key=got.get) if got else self.ghar[name]

    def yahin_bana(self, name: str) -> bool:
        """The line says of this very thing that it is made ("ATP aur NADPH bante hain"), and not that something is made of it ("CO₂ se sugar banti hai")."""
        others = "|".join(re.escape(k) for k in self.kosh if k)
        return bool(re.search(rf" {re.escape(_norm(name))} (?:(?:aur|and) (?:{others}) |(?:bhi|dono|hi|phir|yahan|wahan|yahin|wahin|roz|din bhar|ka molecule) )*{BANE.pattern}", f" {_norm(self.bol)} "))

    def jao(self, name: str, se: str, tak: str, n: int | None, out: list) -> None:
        """Some of a thing set going: from where it lies, by the way of the place it is said to come from. What has gone all the way already is first back where this line begins."""
        if se == tak:                                                    # "PS I se ghoom kar wahin lautta hai": a round
            at = self.kahan(name)
            if self.cheez[name]["kism"] in ("sikka", "kaagaz") or not self.hai[name].get(at):
                return
            if at != se:
                out.append({"kya": name, "se": at, "tak": se, "n": self.hai[name][at], "chup": True})
                self.hai[name] = {se: self.hai[name][at] + self.hai[name].get(se, 0)}
            out.append({"kya": name, "se": se, "tak": se, "n": n or 1, "gol": self.gol(name, se)})
            self.chala[name] = self.n
            return
        if name in self.gaya and not any(self.hai[name].values()):      # all of it has become something else: more of it sets out from where it comes from
            n = n or kitne(self.kosh.get(_norm(name)))
            out.append({"kya": name, "se": se or self.ghar[name], "tak": tak, "n": n, "naya": True})
            self.hai[name][tak], self.chala[name] = n, self.n
            return
        said_se = se or None
        if name not in self.chala and self.cheez[name]["kism"] not in ("sikka", "kaagaz") and self.yahin_bana(name):      # "thylakoid mein roshni se ATP bante hain, aur stroma mein chhode jaate hain": it is made where it sets out, and was not there before
            n = n or kitne(self.kosh.get(_norm(name)))
            self.banta.add(name)
            for r in self.pehle.values():
                r[:] = [x for x in r if x[0] != name]
            out.append({"kya": name, "se": se or self.ghar[name], "tak": tak, "n": n, "naya": True})
            self.hai[name], self.chala[name] = {tak: n}, self.n
            return
        at = se if se and self.hai[name].get(se) else self.kahan(name)
        se = se or at
        other = next((t for t in self.cheez if t != name and n and self.cheez[name]["kism"] == "sikka" and self.cheez[t]["kism"] == self.cheez[name]["kism"] and self.hai[t].get(se, 0) == n and se != tak), None)
        if other:                                                        # "teen rupaye kamaai": of the coins that lie there these three are now the earnings
            out.append({"kya": other, "se": se, "tak": tak, "n": n, "naam": name})
            self.hai[other][se], self.hai[other][tak], self.hai[name] = 0, self.hai[other].get(tak, 0) + n, {}
            return
        thing = self.cheez[name]["kism"] not in ("sikka", "kaagaz")      # (of coins these very ones are followed; of electrons, letters of water or sacks another one like them sets out)
        if thing and said_se is None and at not in (self.ghar[name], tak) and self.chala.get(name, -9) < self.n - 1:
            return                                                       # it lies where it was brought long ago, and nobody says from where it goes now: that is not made up
        if at == tak and se != tak or thing and se != at:                # told once more, or told from another place: it is quietly back where it sets out
            out.append({"kya": name, "se": at, "tak": se, "n": self.hai[name][at], "chup": True})
            self.hai[name] = {se: self.hai[name].get(at, 0) + self.hai[name].get(se, 0)}
            at = se
        many = min(n or self.hai[name].get(at, 0), self.hai[name].get(at, 0)) or self.hai[name].get(at, 0)
        if at == tak or not many:
            return
        self.chala[name] = self.n
        out.append({"kya": name, "se": at, "tak": tak, "n": many, **({"se_hokar": se} if se not in (at, tak) else {})})
        self.hai[name][at] -= many
        self.hai[name][tak] = self.hai[name].get(tak, 0) + many

    def gol(self, name: str, se: str) -> list:
        """The places of a round, in order, when the film's lines have named its way piece by piece ("PS I se acceptor", "acceptor se kadi", "kadi se PS I"): the shortest that comes back; [] when nobody has: then it is a round in the open."""
        ways, line = self.raaste.get(name) or set(), [[se]]
        while line:
            way = line.pop(0)
            for a, b in sorted(ways):
                if a == way[-1] and b == se and len(way) > 1:
                    return way[1:]
                if a == way[-1] and b not in way and len(way) < 7:
                    line.append([*way, b])
        return []

    def phal(self, p: dict) -> list:
        """What comes of a moment by the form's own words, after what goes: "electron NADP⁺ tak; ATP aur NADPH dono bane". Not what does not: "NADPH nahi"."""
        out, names = [], sorted((k for k in self.kosh if k), key=len, reverse=True)
        for part in re.split(r"[;,.]", str(p.get("dikhe") or ""))[1:]:
            text = f" {_norm(part)} "
            m = re.search(rf" ((?:{'|'.join(map(re.escape, names))})(?: aur (?:{'|'.join(map(re.escape, names))}))*) (?:(?:dono|teeno|bhi|phir|hi|ek|do|teen) )*{BANE.pattern}(?! nahi)(?! na )", text) if names else None
            out += [str(self.kosh[x]["naam"]) for x in (m.group(1).split(" aur ") if m else [])]
        return [x for x in dict.fromkeys(out) if kism(x, self.kosh.get(_norm(x))) not in ("sikka", "kaagaz") and not NAHI.search(_plain(x)) and _norm(x) != _norm(p.get("cheez"))]

    def nateeja(self, p: dict, place: str, one: dict) -> None:
        """What comes of it is seen to come, there where it happens; out of what came there on this line when that is the same thing with a group changed (ADP that was brought becomes ATP)."""
        from . import molecule_badlaav
        got = self.phal(p)
        if not got:
            return
        if self.nateeje and self.nateeje[0][3] != self.n:                # another run of it: what the last one gave is put away
            one["hatao"] = [[t, q, n] for t, q, n, _ in self.nateeje if self.hai.get(t, {}).get(q, 0) >= n]
            for t, q, n in one["hatao"]:
                self.hai[t][q] -= n
            self.nateeje = []
        for x in got:
            self.naya(x, place, n=0)
            if x not in self.cheez:
                continue
            smiles = lambda t: str((self.kosh.get(_norm(t)) or {}).get("smiles") or "")
            was = next((t for t in self.is_line if t != x and self.hai.get(t, {}).get(place) and smiles(t) and smiles(x) and molecule_badlaav.saath(smiles(t), smiles(x))), None)
            if was:
                n = self.hai[was][place]
                one.setdefault("badle_", []).append({"kya": [[was, n]], "ban": [[x, n]], "jagah": place})
                self.hai[was][place] = 0
                self.gaya.add(was)
            else:
                n = 1
                one.setdefault("bana_", []).append({"kya": x, "jagah": place, "n": n})
            self.hai[x][place] = self.hai[x].get(place, 0) + n
            self.nateeje.append((x, place, n, self.n))

    def kya_bane(self, p: dict) -> list:
        """What a thing becomes by the form's own words: things of the heading by their names, or else the words themselves."""
        words = str(p.get("tak") or "")
        into = [str(v["naam"]) for k, v in self.kosh.items() if k and f" {k} " in f" {_norm(words)} "]
        return [x for x in into if not any(x != y and _norm(x) in _norm(y) for y in into)] or ([words] if words else [])

    def badlo(self, p: dict) -> dict | None:
        """A thing becomes another where it lies: {"kya": [[what was, how many]], "ban": [[what is, how many]], "jagah"}; None when it does not lie anywhere, or the form names nothing that it becomes."""
        name, words = str(p.get("cheez") or ""), str(p.get("tak") or "")
        into = self.kya_bane(p)
        if name not in self.cheez or not self.abhi() or not into or _norm(name) in {_norm(x) for x in into}:
            return None
        was = [name, *[x for x in self.saathi(p) if x in self.cheez and x not in into]]
        place = next((q for q in _sab_jagah(p.get("dikhe"), self.places) if self.hai[name].get(q)), "") or self.kahan(name)
        gone = [[x, self.hai[x].get(place, 0)] for x in was if self.hai[x].get(place)]
        if not gone:
            return None
        came = []
        for i, x in enumerate(into):
            grains = bool(DAANE.search(_plain(words)))
            key = words[:1].upper() + words[1:] if grains else x
            n = 5 if grains else min(ZYADA, _ank(words) or gone[min(i, len(gone) - 1)][1])
            if key not in self.cheez:
                self.naya(key, place, n=0)
                if key not in self.cheez:
                    return None
                if grains:                                               # (small ones in a heap, in the colour that the form gives the thing itself)
                    self.cheez[key] = {"kism": "gola", "rang": str((self.kosh.get(_norm(x)) or next((v for k, v in self.kosh.items() if k and k in _norm(words)), {})).get("rang") or ""), "mel": ""}
            came.append([key, n])
        for x, n in gone:
            self.hai[x][place] -= n
            self.gaya.add(x)
        for x, n in came:
            self.hai[x][place] = self.hai[x].get(place, 0) + n
        return {"kya": gone, "ban": came, "jagah": place}

    def wahi_bane(self, p: dict) -> bool:
        """It is this thing that is made by the form's words, and not another out of it ("ADP + Pi se ATP bane")."""
        text, name = f" {_norm(p.get('dikhe'))} ", _norm(p.get("cheez"))
        got = BANE.search(text)
        if not got:
            return False
        if f" {name} " in text:
            return bool(re.search(rf" {re.escape(name)} (?:(?:ka|ki|ke|ek|naya|nayi|bhi|molecule\w*|wahan|wahin|yahin|phir|se) )*?$", text[:got.start()])) and not re.search(rf" {re.escape(name)} se ", text)
        return not any(k and f" {k} " in text for k in self.kosh if k not in {_norm(x) for x in self.places})

    def bana(self, p: dict) -> dict | None:
        """A thing of the heading that lay nowhere comes to be at a place ("stroma mein sugar ka molecule bane"): {"kya", "jagah", "n"}."""
        name = str(p.get("cheez") or "")
        place = next(iter(_sab_jagah(p.get("dikhe"), self.places)), "")
        if not place or not self.cheez or {w for w in _norm(name).split() if len(w) > 3} & set(_norm(place).split()) or kism(name, self.kosh.get(_norm(name))) in ("sikka", "kaagaz") or _norm(name) not in self.kosh or not self.wahi_bane(p) or any(self.hai.get(name, {}).values()):
            return None
        self.naya(name, place, n=0)
        if name not in self.cheez:
            return None
        self.hai[name][place] = 1
        return {"kya": name, "jagah": place, "n": 1}

    def line(self, r: dict) -> dict:
        pal, gine = [], []
        for p in r["pal"]:
            name, kriya, text = str(p.get("cheez") or ""), p.get("kriya"), f"{p.get('dikhe') or ''}"
            one: dict = {"shabd": p.get("shabd"), "chale": []}
            place = _jagah(name, self.places) if _norm(name) in {_norm(x) for x in self.places} else ""
            if kriya == "aana-jaana" and name in self.cheez and _jagah(p.get("tak"), self.places):
                se, tak = _jagah(p.get("se"), self.places), _jagah(p.get("tak"), self.places)
                for q in _kai_se(text, self.places) if not se else []:   # "dono paudhon se": from each of them
                    if q != tak and self.hai[name].get(q):
                        self.jao(name, q, tak, None, one["chale"])
                if not one["chale"]:
                    self.jao(name, se, tak, _ank(p.get("shabd")), one["chale"])
                for x in self.saathi(p):
                    if x in self.cheez:
                        self.jao(x, se, tak, None, one["chale"])
                self.is_line += [c["kya"] for c in one["chale"] if not c.get("gol")]
                self.nateeja(p, tak, one)
            elif kriya == "aana-jaana" and KIRAN.search(_plain(name)) and _jagah(p.get("tak"), self.places):
                one["roshni"] = _jagah(p.get("tak"), self.places)
                self.nateeja(p, one["roshni"], one)
            elif kriya == "roop badalna" and (new := self.badlo(p)):
                one["badle"] = [new]
            elif kriya not in ("aana-jaana", "ginna", "roop badalna") and (new := self.bana(p)):
                one["bana"] = [new]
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
                named = place or (_jagah(name, self.places) if name not in self.cheez and _norm(name) not in _norm(" ; ".join(self.places)) else "")      # "Stroma ka ras" is of the stroma
                one["jagah"] = [q for q in ([named] if named else _sab_jagah(text, self.places)[:2]) if q]
                if name in self.cheez:
                    one["roshan"] = name
            for k in ("badle", "bana"):
                if one.get(f"{k}_"):
                    one[k] = [*one.get(k, []), *one.pop(f"{k}_")]
            pal.append({k: v for k, v in one.items() if v not in ([], "", None)})
        return {"n": r["n"], "pal": pal, **({"poochh": True} if str(r.get("bol") or "").strip().endswith("?") else {})}      # (a question stands on a card at the top: nothing else is written there)


def _hota(row: dict) -> bool:
    """Something happens on this line: a thing goes, becomes another, or is made."""
    return any(p.get("badle") or p.get("bana") or any(not c.get("chup") for c in p.get("chale") or []) for p in row["pal"])


def banao(world: dict, kosh: list, rows: list, chalti: bool = False) -> dict | None:
    """The lines of a shot told as things that go, or None when nothing goes on them or too few have anything to show. ``rows``: [{"n", "bol", "pal": [the form's moments]}]. ``chalti``: on another shot of this film things go in this very place: then a
    paper that is only put down here is put down in the same way."""
    return tukde(world, kosh, [rows], chalti)[0]


def tukde(world: dict, kosh: list, shots: list, chalti: bool = False) -> list:
    """The same for all the shots of a film in one place, in order: one account goes through them, and each finds things where the shot before it has left them. A thing that is first spoken of in a later shot is not seen lying about in this one."""
    sab = [{**r, "pal": r.get("pal") or []} for rows in shots for r in rows]
    if not world or not chalti and not any(p.get("kriya") == "aana-jaana" for r in sab for p in r["pal"]):
        return [None] * len(shots)
    k, out, at, jaane, pata = Khaata(world, kosh, sab), [], 0, set(), set()
    for rows in shots:
        mine, at = k.rows[at:at + len(rows)], at + len(rows)
        going, shown = sum(map(_hota, mine)), sum(any(set(p) - {"shabd"} for p in r["pal"]) for r in mine)
        jaane |= {x for r in mine for p in r["pal"] for x in _kaun(p)} if len(shots) > 1 else set(k.cheez)
        paper = chalti and any(p.get("kaagaz") for r in mine for p in r["pal"])
        if not mine or not (jaane and going or paper) or shown < KAM * len(mine):
            out.append(None)
            continue
        jab = {}                                                         # what nobody has spoken of yet is not seen before its line (coins lie in the open from the first)
        for r in mine[::-1]:
            jab.update({x: r["n"] for p in r["pal"] for x in _kaun(p)})
        out.append({"schema": SCHEMA, "cheez": {t: c for t, c in k.cheez.items() if t in jaane}, "jagahen": k.places, "rows": mine,
                    "shuru": [[*x, *([jab[x[0]]] if k.cheez[x[0]]["kism"] not in ("sikka", "kaagaz") and x[0] not in pata and jab.get(x[0], mine[0]["n"]) != mine[0]["n"] else [])] for x in (k.pehle[mine[0]["n"]] if len(shots) > 1 else k.shuru) if x[0] in jaane]})
        pata |= set(jab)
    return out


def _kaun(p: dict) -> list:
    """The things of the account that a moment tells of."""
    return [x for x in [*(c[w] for c in p.get("chale") or [] for w in ("kya", "naam") if c.get(w)), *(t for b in p.get("badle") or [] for w in ("kya", "ban") for t, _ in b[w]), *(b["kya"] for b in p.get("bana") or []), (p.get("gin") or {}).get("kya"), p.get("roshan")] if x]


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
BADAL = .9                                      # so many seconds a thing takes to become another
LAMBA = 1.5                                     # so many seconds one goes, when there is time
RANG = (("teal", "#1fa7a0"), ("peel", "#f4c62f"), ("sunehr", "#e8ac28"), ("neel", "#3a7bdc"), ("laal", "#d8412f"), ("hara", "#3fa85c"), ("hari", "#3fa85c"), ("hare", "#3fa85c"), ("baingan", "#8a5bd0"), ("narang", "#ec8a2e"), ("gulab", "#e58aa6"), ("bhoor", "#9a6a3c"), ("dhoos", "#b9c3c9"), ("safed", "#eef2f4"), ("kaal", "#3a4048"))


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
    from . import chhaya_film, studio_film
    chhaya_film.chhaya_molecules(chhaya or {})                           # the heading's own molecules are drawn from their structures here too
    line_no, jagah = 0, {}
    for shot in film.get("shots") or []:
        sentences, first = shot.get("sentences") or [], line_no
        line_no += len(sentences)
        world, form = worlds.get(_norm(shot.get("place"))), forms.get(_norm(shot.get("place")))
        if world and form and not shot.get("ghatna") and not shot.get("patri") and not str(world.get("picture") or "").startswith("vastu-"):      # a measuring world is no painting: code draws its things already (the ball of 2.4 g on its own line became a ball going between rings, 31 December 2026)
            jagah.setdefault(_norm(shot["place"]), []).append((shot, [{"n": first + i + 1, "bol": str(s.get("roman") or ""), "pal": pal.get(first + i + 1) or pal.get(str(first + i + 1)) or []} for i, s in enumerate(sentences)]))
    for name, there in jagah.items():
        at = {_norm(k): v[len(v) // 2] if isinstance(v[0], (list, tuple)) else v for k, v in (worlds[name].get("at") or {}).items() if v}      # a place that the eyes marked all along (the lane home): its middle (the shop of 11.7.2 a stood there without one coin for it)
        kahaani = tukde(forms[name], chhaya.get("vastu_kosh") or [], [rows for _, rows in there], name in chalti)
        zyada = sum(_kitna(r) for told in kahaani if told for r in told["rows"]) > sum(_chalaya(s) for (shot, _), told in zip(there, kahaani) if told for s in shot["sentences"])      # (weighed over the whole place: one way of telling it, not two by turns)
        for (shot, _), told in zip(there, kahaani):
            if not told:
                continue
            used = {t[1] for t in told["shuru"]} | {q for r in told["rows"] for m in r["pal"] for q in _kahan(m)}
            where = {p: at.get(_norm(p)) or next((v for k, v in at.items() if k and (k in _norm(p) or _norm(p) in k)), None) for p in told["jagahen"]}
            khud = {p: chhaya_film.actor(p) for p in used if not where.get(p) and chhaya_film.actor(p)}      # a place that is a thing BIE draws itself (NADP⁺, to which the electron goes) is on no painting: BIE sets it beside what the form names it with
            for p in khud:
                where[p] = _paas(p, {k: v for k, v in where.items() if v}, forms[name])
            if any(not where.get(p) for p in used):
                continue
            own = all(c["kism"] in ("sikka", "kaagaz") for c in told["cheez"].values())
            kosh = {_norm(v.get("naam")): v for v in chhaya.get("vastu_kosh") or []}
            if any(c["kism"] == "gola" and str(kosh.get(_norm(t), {}).get("scale")) in APNI_SHAKAL and not GOL.search(_plain(f"{t} {kosh[_norm(t)].get('asli_shakal')}")) for t, c in told["cheez"].items()):
                continue
            mera, uska = [_kitna(r) for r in told["rows"]], [_chalaya(s) for s in shot["sentences"]]
            if not own and (not zyada or any(b and not a for a, b in zip(mera, uska))):
                continue                                                 # its maker has something happen on a line on which the account has nothing, or no less in all: that shot stands
            told["khud"] = khud
            told["anu"] = {t: {"id": k, **({"parts": studio_film.KIT["molecules"][k]["parts"]} if studio_film.KIT["molecules"].get(k, {}).get("from") == "chhaya" else {})} for t in [*(t for t, c in told["cheez"].items() if c["kism"] == "anu"), *khud] if (k := chhaya_film.actor(t))}
            told["chehre"] = [[round(float(v), 1) for v in q["face"][:2]] for q in worlds[name].get("people") or [] if len(q.get("face") or []) >= 2]
            told["at"] = {p: [round(float(v[0]), 1), round(float(v[1]), 1)] for p, v in where.items() if v}
            shot["ghatna"] = {"khep": told}
            shot["sentences"] = [{k: s[k] for k in ("roman", "voice", "key", "english", "kriya", "pause") if k in s} for s in shot["sentences"]]
            for gone in ("dive", "vastu", "split", "table", "figure", "frame", "whole", "side_words"):
                shot.pop(gone, None)
            shot.setdefault("visual", {})["parts"] = []
            done.append(shot["id"])
    return done


def _paas(place: str, where: dict, form: dict) -> list | None:
    """Room for a place that is not on the painting: beside the last place that the form names before it in the same breath ("daayein PS I aur NADP⁺"), on the side that is freest; None when it names none."""
    part = next((x for x in re.split(r"[;:.]|, ", str(form.get("cheezon_ki_jagah") or "")) if f" {_norm(place)} " in f" {_norm(x)} "), "")
    near = [q for q in where if f" {_norm(q)} " in f" {_norm(part)} "]
    if not near:
        return None
    x, y = where[near[-1]][:2]
    free = [[x + dx, y + dy] for dx, dy in ((16, 0), (14, -16), (-16, 0), (-14, -16), (14, 14), (0, -22)) if 8 <= x + dx <= 92 and 14 <= y + dy <= 74]
    return max(free, key=lambda q: min(((q[0] - v[0]) ** 2 + (.5625 * (q[1] - v[1])) ** 2) ** .5 for v in where.values())) if free else None


def _kahan(m: dict) -> list:
    """The places in which something is seen on a moment."""
    return [q for q in [*(m.get("kaagaz") or []), *(c.get(k) for c in m.get("chale") or [] for k in ("se", "tak", "se_hokar")), *(q for c in m.get("chale") or [] for q in c.get("gol") or []), *(b["jagah"] for k in ("badle", "bana") for b in m.get(k) or []), m.get("roshni")] if q]


def _kitna(r: dict) -> int:
    """How many things happen on a line of the account."""
    return sum(sum(not c.get("chup") for c in m.get("chale") or []) + len(m.get("badle") or []) + len(m.get("bana") or []) + bool(m.get("roshni")) for m in r["pal"])


def _chalaya(s: dict) -> int:
    """How many happen on this line as its film's maker has it: a ring, a lens or a name only points, and a row of dots that runs across the picture is no thing."""
    return (sum(m.get("what") != "dot" for m in s.get("moves") or []) + sum(len(s.get(k) or []) for k in ("reacts", "cycles", "grows", "fuses", "badle", "milao")) + sum(a.get("do") == "go" for a in s.get("acts") or [])
            + sum(w.get("do") == "count" for w in s.get("words") or []) + sum(k.get("kind") not in ("ring", "lens", "text") for k in s.get("sketch") or []))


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
                wait = BADAL + .1 if not c.get("gol") and any(b["jagah"] == c["tak"] for q in pal for k in ("bana", "badle") for b in q.get(k) or [] if k == "bana" or q is not p) else 0.0      # (what is made of it there needs its time too)
                naam = f" {_norm(c['kya'])} " in f" {_norm(s['text'])} "
                word = min(p["t"], kab(s["text"], c["kya"], 0, 1, t, long)) if wait and naam else p["t"]      # ("sugar bhi yahin banti hai: CO₂, ATP aur NADPH milte hain": it comes when it is named, so that there is time to see what is made)
                later = min(next((q["t"] for q in pal[i + 1:] if q.get("chale")), end), end - wait) - .1
                if c.get("chup"):                                        # quietly back to where it sets out, before its word
                    a, d_ = free, max(.35, min(.8, p["t"] - .1 - free))
                else:
                    a = max(free, word - .15)
                    lamba = LAMBA if d["cheez"][c["kya"]]["kism"] in ("sikka", "kaagaz") else max(LAMBA, min(LAMBA * 1.8, .55 * (later - a)))      # (one thing that goes far is followed all the way, when there is time)
                    d_ = max(.7, min(lamba * (1.5 if c.get("se_hokar") else 1), later - a))
                born = {"janam": round(max(t + .05, min(a - .6, kab(s["text"], c["kya"], 0, 1, t, long) if naam else a - .6)), 2)} if c.get("naya") else {}      # it is made on its own name, and then goes
                chale.append({**c, "t": round(a, 2), "d": round(d_, 2), **born})
                free = a + d_ * (.45 if not c.get("chup") and len(p["chale"]) > 1 else 1)
            if chale:
                p["chale"] = chale
        for i, p in enumerate(pal):                                      # a thing becomes another only when it has come there, and one is made only when what comes there on this line has come
            aaye = lambda jagah, kya=None, upto=len(pal): max((c["t"] + c["d"] for q in pal[:upto] for c in q.get("chale") or [] if c["tak"] == jagah and (kya is None or c["kya"] in kya)), default=0.0)
            for w in ("badle", "bana"):
                if p.get(w):
                    p[w] = [{**b, "t": round(max(t + .05, min(max(p["t"] + (.5 if p.get("roshni") else 0), aaye(b["jagah"], [x for x, _ in b["kya"]], i + 1) if w == "badle" else aaye(b["jagah"])), end - BADAL - .05)), 2), "d": BADAL} for b in p[w]]
            if p.get("hatao"):
                p["hatao"] = {"kya": p["hatao"], "t": round(t + .05, 2)}
        rows.append({"n": r["n"], **({"poochh": True} if r.get("poochh") else {}), "t0": round(t, 2), "t1": round(end, 2), "pal": pal})
        t = end
    cheez = {k: {**v, "col": _rang(v["rang"])} for k, v in d["cheez"].items()}
    kam = [f"line {r['n']}: nothing goes on it, and nothing is lit" for r in rows if not any(set(p) - {"t"} for p in r["pal"])]
    return {"g": {"duniya": "khep", "cheez": {k: {} for k, v in cheez.items() if v["kism"] == "anu"}, "hisse": [], "manch": {"tasveer": "khep", "jagah": {}}, "khep": {"rows": rows, "cheez": cheez, "shuru": [[*x[:3], round(next(r["t0"] for r in rows if r["n"] == x[3]) - .1, 2)] if len(x) > 3 else x for x in d["shuru"]], "at": d["at"], "anu": d.get("anu") or {}, "khud": d.get("khud") or {}, "chehre": d.get("chehre") or []}},
            "film": {"gaanth": [[0.0, 0.0, "khep"], [round(t, 2), round(t, 2), "khep"]], "nazar": [], "naye_naam": {}, "baaki": []}, "jaanch": kam}
