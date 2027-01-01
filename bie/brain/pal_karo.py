"""The fixed form of a painted world's lines, written by code from the form's moments (1 January 2027; NIYAM TG-228).

Why. A heading's form (soch) says of every line, word by word, what is seen ("pal"): on "CO₂ ki availability" the CO₂ goes from the air outside to the pore and is turned back; on "bahar hawa" twelve beads stand outside, on "bahut kam" one goes in. For
worlds that measure, code has written the film from these moments since December (``soch_karo``). For painted worlds it threw them away: it kept one happening of a line, its main one, and guessed the rest from free words. In the blind film of 11.10.4,
line 22 ("Ab bahar hawa mein CO₂ bhari ho, tab bhi woh andar bahut kam aa paati hai") showed nothing at all, line 19 a ring, line 20 a meter that stood still. What was wanted stood in the form each time.

So code reads the moments and writes them in the words that the picture can be shown with (``tasveer_karo.KRIYA``, ``chhaya_film.KARO_VERBS``): who goes, from where to where, how many, and what becomes of him there; how many stand in a place before and after;
which drawn state the picture goes to; what lights, which words come, what was wrongly thought and how it breaks. Each on its own word. A line is taken over only when its main happening could be written; what could not is told (``baaki``), and the line is then
shown as before, or by the maker (``sudhaar``). A number that the line itself says is never changed. No subject is known here."""
from __future__ import annotations

import re

from . import soch_badal, tasveer_karo
from .chhaya_film import LAMBA_LIKHO, norm, on_word, part_of

CHALNA = ("aana-jaana", "le jaana")
ROOP = ("roop badalna", "khulna-band", "bharna-khaali")                 # the painted thing itself becomes another: a drawn state shows it
ANK = {"ek": 1, "do": 2, "teen": 3, "chaar": 4, "char": 4, "paanch": 5, "chhe": 6, "chhah": 6, "saat": 7, "aath": 8, "nau": 9, "das": 10, "gyarah": 11, "baarah": 12}
EK_HI = re.compile(r"(?i)\b(?:sirf|bas|keval)?\s*ek(?:-aadh|\s+hi|\s+moti|\s+akel\w*)?\b")
BAHUT = re.compile(r"(?i)\b(bahut|laakh\w*|anginat|bheed|bhara|bhari|dher|jama|bharpoor|saare|saari)\b")
DHAAR = re.compile(r"(?i)\b(dhaar\w*|lagaataar|lagatar|kiran\w*|boond\w*|dhaara\w*|barsaat)\b")
KAM = re.compile(r"(?i)\b(kam|patl\w*|thod\w*|ek-aadh|dheem\w*|halk\w*)\b")
LAUTE = re.compile(r"(?i)\b(laut\w*|takra\w*|wapas|palat\w*|mud\w*)\b")
ATKE = re.compile(r"(?i)\b(phans\w*|atak\w*|atk\w*|ruk|ruke|rukein|ruk\w*)\b")
GHULE = re.compile(r"(?i)\b(kharch|ghul\s+ja\w*|khatam|gayab)\b")
TEZ, DHEEMA = re.compile(r"(?i)\b(tez\w*|jaldi|phurti)\b"), re.compile(r"(?i)\b(dheem\w*|dheere|sust)\b")
BADE, LABEL, CARD = (re.compile(rf"(?i)\b{w}\s*:\s*([^;]+?)\s*(?:;|,\s*tukde\b|$)") for w in ("bade shabd", "label", "card"))
SAWAAL = re.compile(r"['\"‘’“”(]?\?['\"‘’“”)]?")
BADAL = re.compile(r"(?i)^(?:purani\s+)?soch(?:\s+ke\s+badal)?\b.*?\bmein\s*(?:seedha\s+|ulta\s+)?(?:teer\s*)?:?\s*(.+)$")
DEEWAR = re.compile(r"(?i)\bandar\s+se\b.*\bdeewar\w*\b.*\bteer\w*|\bteer\w*\b.*\bandar\s+se\b.*\bdeewar")
CHAMAK = re.compile(r"(?i)\bchamak\b")
CHEEZEIN = re.compile(r"(?i)\b(moti|molecules?|daane|kan|boondein|cheezein|ions?)\b")
NAHI = re.compile(r"(?i)(?:^|,|\bpar\b|\baur\b)\s*([^,]{4,40}?)\s+nahi(?:n)?\s*(?:hai|hain)?\s*[.!]?\s*$")
SE = re.compile(r"(?i)\b([^\W\d][\w⁺⁻₀-₉'’\- ]{1,40}?)\s+se\b")
ZYADA, EK_SAATH = tasveer_karo.SABSE, 6


def jagahen(world: dict) -> dict:
    """{the name as the picture has it: the words by which a moment may call it}: its whole name, and its first word when no other place begins so ("bahar ki hawa": "bahar"; "patti ke andar": "andar")."""
    names = [str(k) for k in world.get("at") or {} if not re.match(r"(?i)^(zyada|kam)( wali taraf)?$", str(k))] + [str(p.get("name") or p.get("id")) for p in world.get("parts") or []]
    out = {n: {norm(n)} for n in dict.fromkeys(names)}
    for side in ("bahar", "andar", "upar", "neeche"):
        mine = [n for n in out if re.search(rf"\b{side}\b", norm(n))]
        if len(mine) == 1 or side in ("bahar", "andar") and mine:
            out[min(mine, key=len)].add(side)
    return out


def kahan_bola(text, world: dict, bina=()) -> str:
    """The place of the picture that a moment's words name, the longest name first; "". ``bina``: names that are not meant (the thing itself)."""
    low, found = norm(text), []
    for n, said in jagahen(world).items():
        if norm(n) in {norm(b) for b in bina} or not tasveer_karo.kahan(world, n):
            continue
        for w in said:
            m = re.search(rf"(?<!\w){re.escape(w)}(?!\w)", low)
            side = w in ("upar", "neeche", "andar", "bahar") and w != norm(n)
            of = m and side and re.search(r"\bk[ei]\s+$", low[:m.start()])
            if m and not (of and w in ("upar", "neeche")):               # "REACTANTS ke neeche": under that word, and not the picture's lower part
                found.append((40 if of else len(w), -m.start(), n))      # "patti ke andar" is its inside, whatever else is called "patti"
    return max(found)[2] if found else ""


def khaali(world: dict, kona=False) -> list:
    """A spot of the picture on which nothing that has a name lies: for what BIE draws and the picture has no place for. ``kona``: in one of its upper corners (or how far down: a question's card lies over the top)."""
    have = [tasveer_karo.kahan(world, n) for n in jagahen(world)] + [v["at"] for v in (world.get("apni") or {}).values()]
    spots = [[x, 20 if kona is True else kona] for x in (86, 14)] if kona else [[x, y] for y in (22, 34, 46, 58) for x in (14, 26, 38, 50, 62, 74, 86)]
    far = lambda q: min([((q[0] - h[0]) ** 2 + ((q[1] - h[1]) * .5625) ** 2) ** .5 for h in have if h] or [99.0])
    return max(spots, key=lambda q: (round(min(far(q), 22.0)), -abs(q[0] - 50) * .01))


def khand(p: dict) -> str:
    """The clause of a moment's words that speaks of its own thing: "pore se bhaap nikle, andar paani ki parat patli" is, for the vapour, the first."""
    text, naam = str(p.get("dikhe") or ""), norm(p.get("cheez"))
    parts = [x for x in re.split(r"[;,]", text) if x.strip()]
    mine = [x for x in parts if naam and any(w in norm(x).split() or len(w) > 2 and w in norm(x) for w in naam.split())]
    return (mine or [text])[0] if len(parts) > 1 else text


def jagah(naam, world: dict, bina=()) -> str:
    """A place of the picture by the form's own name for it: as it is, or the one that its words name."""
    if naam and tasveer_karo.kahan(world, naam):
        return str(naam)
    return kahan_bola(naam, world, bina) if naam else ""


def kitne(p: dict, bola: bool = False) -> int | None:
    """How many of its thing a moment shows; None when it does not say. ``bola``: only a number, not a word like many or few."""
    for text in (str(p.get("tak") or ""), str(p.get("dikhe") or "")):
        m = re.search(r"(?<![\w.+−-])(\d{1,7})(?![\w.⁺⁻]|\s*(?:ml|litre|metre|m|cm|nm)\b|\s*[%°])", text)
        if m:
            return int(m.group(1))
        words = [ANK[w] for w in re.findall(r"[a-z]+", text.lower()) if w in ANK and not (w == "ek" and not EK_HI.search(text))]
        if words:
            return words[0]
    if bola:
        return None
    text = str(p.get("dikhe") or "")
    return ZYADA if BAHUT.search(text) else 2 if KAM.search(text) else None


class Likhne:
    """One film's moments on its painted worlds, in the order of its lines: what stands where is remembered from line to line."""

    def __init__(self, maps: dict, kosh: list, haalat: dict | None = None, rows: dict | None = None):
        self.rows, self.bol = rows or {}, ""            # {line: {"duniya", "pal"}}; the line that is being written
        self.worlds = {norm(k): v for k, v in (maps.get("worlds") or {}).items()}
        self.kosh = {norm(v.get("naam")): v for v in kosh or []}
        self.worlds = {k: dict(v, apni=dict(v.get("apni") or {})) if isinstance(v, dict) else v for k, v in self.worlds.items()}
        self.jagah: dict = {}                           # {world: {name: {"at"}}}: places that the picture has not and code gives
        self.haalat = haalat or {}                      # {line: [the drawn states it goes through]}
        self.khade: dict = {}                           # {(world, thing, place): how many stand there}
        self.tez: dict = {}                             # {world: the lively crowd that stands in it}
        self.pichhli = ()                               # (the line, the thing, the place) that code gave a place last
        self.soch = ""                                  # the thought that stands over the picture

    def drawn(self, naam) -> bool:
        return bool(tasveer_karo.kya(naam, self.kosh)[0])

    def nayi(self, w: dict, row: dict, naam: str, kona=False, paas: str = "") -> str:
        """A place for a thing that BIE draws and that has none on this picture, by a name of its own; ``paas``: beside this one."""
        name = f"{naam} ki jagah"
        if norm(name) not in w["apni"]:
            x, y = tasveer_karo.kahan(w, paas) if paas else khaali(w, kona)
            at = {"at": [round(x + (26 if x < 56 else -26), 1), round(min(max(y, 16), 66), 1)] if paas else [x, y]}
            w["apni"][norm(name)] = at
            self.jagah.setdefault(str(row.get("duniya")), {})[name] = at
        return name

    def kona(self, text: str):
        return (34 if "?" in self.bol else 20) if re.search(r"(?i)\bkone\b", text) else False

    def phir_bhi(self, n: int, naam: str) -> bool:
        """Does the next line, in the same place, speak of this thing again? Then it stays; else it goes with its line."""
        now, nxt = self.rows.get(n) or {}, self.rows.get(n + 1) or {}
        return bool(nxt) and norm(nxt.get("duniya")) == norm(now.get("duniya")) and norm(naam) in {norm(p.get("cheez")) for p in nxt.get("pal") or []}

    def dheema_hoga(self, n: int) -> int:
        """The line, among the next ones in the same place, on which the work that goes on here slows down; 0."""
        now = norm((self.rows.get(n) or {}).get("duniya"))
        for k in range(n + 1, n + 5):
            r = self.rows.get(k) or {}
            if norm(r.get("duniya")) != now:
                return 0
            if any(p.get("kriya") == "ghoomna" and DHEEMA.search(str(p.get("dikhe") or "")) for p in r.get("pal") or []):
                return k
        return 0

    def sthir(self, n: int, p: dict, w: dict) -> bool:
        """Do the drawn states of this line show what the moment says: the picture goes from one to another, or it stands in the one that the moment names ("poora bhara cell": the state "bhara")?"""
        way = self.haalat.get(n) or []
        if len(set(way)) > 1:
            return True
        name = norm((w.get("haalat_naam") or {}).get(way[0])) if way else ""
        said = norm(f"{p.get('tak') or ''} {p.get('dikhe') or ''}").split()
        return any(len(a) > 2 and (b == a or len(a) > 3 and b[:4] == a[:4]) for a in name.split() for b in said)

    # ---- one moment ------------------------------------------------------------------------------------------------------------
    def chale(self, p: dict, w: dict, row: dict) -> tuple:
        naam, dikhe = str(p.get("cheez") or ""), khand(p)
        raah = [x.strip() for x in re.split(r"→|->", str(row.get("raasta") or "")) if x.strip()] if p.get("kriya") == row.get("kriya") else []
        raah = [jagah(x, w, [naam]) for x in raah if not re.search(r"(?i)\bwapas\b", x)]
        raah = [x for x in raah if x]
        hai = self.drawn(naam)
        tak = jagah(p.get("tak"), w) or (raah[-1] if raah and norm(p.get("tak")) != norm(naam) else "") or (kahan_bola(dikhe, w, [naam]) if norm(p.get("tak")) != norm(naam) else "")
        if hai and not tak and norm(p.get("tak")) == norm(naam):        # "Enzymes se Sugar tak": what is made comes out, to where there is room
            tak = self.nayi(w, row, naam)
        if not tak:
            return None, f"{naam}: it is not told where it goes, by a name of this picture ({p.get('tak') or dikhe})"
        if part_of(w, naam) and not p.get("se"):
            return [{"chale": naam, "tak": tak}], ""
        if not hai:
            return None, f"{naam}: BIE has no drawing of it that can go"
        said = [jagah(m.group(1), w, [naam, tak]) for m in SE.finditer(dikhe)]
        se = jagah(p.get("se"), w) or next((x for x in said if x), "") or (raah[0] if len(raah) > 1 else "") or (naam if tasveer_karo.kahan(w, naam) else "")
        a, b = tasveer_karo.kahan(w, se) if se else [], tasveer_karo.kahan(w, tak)
        if not a:
            return None, f"{naam}: it is not told from where it comes ({dikhe})"
        if abs(a[0] - b[0]) + abs(a[1] - b[1]) < 6:
            return None, f"{naam}: {se} and {tak} are one place on this picture"
        n = kitne(p, bola=True) or (1 if EK_HI.search(dikhe) else 2 if KAM.search(dikhe) else EK_SAATH if DHAAR.search(dikhe) or BAHUT.search(dikhe) else 3 if CHEEZEIN.search(f"{dikhe} {naam}") or norm(naam) in ("bhaap", "hawa", "vapour", "gas") else 1)
        phir = "laute" if LAUTE.search(dikhe) or re.search(r"(?i)\bwapas\b", str(row.get("raasta") or "")) and p.get("kriya") == row.get("kriya") else "ghul" if GHULE.search(dikhe) else "atke" if ATKE.search(dikhe) else "rahe"
        e = {"chale": naam, "se": se, "tak": tak, "kitne": max(1, min(tasveer_karo.EK, n)), "phir": phir}
        if TEZ.search(dikhe) or DHEEMA.search(dikhe):
            e["chaal"] = "tez" if TEZ.search(dikhe) else "dheema"
        return [e], ""

    def ginti(self, p: dict, w: dict, row: dict) -> tuple:
        naam, dikhe = str(p.get("cheez") or ""), str(p.get("dikhe") or "")
        if not self.drawn(naam):
            many = next((v for k, v in (w.get("at") or {}).items() if norm(k) == norm(naam) and v and isinstance(v[0], list) and len(v) > 1), None)
            if not many:
                return None, f"{naam}: BIE has no drawing of it that can be counted"
            out = []                                     # painted more than once: each is pointed at
            for i, q in enumerate(many[:4], 1):
                name = f"{naam} {i}"
                w["apni"].setdefault(norm(name), {"at": q})
                self.jagah.setdefault(str(row.get("duniya")), {})[name] = {"at": q}
                out.append({"chamke": name})
            return out, ""
        par = kahan_bola(dikhe, w, [naam]) or (naam if tasveer_karo.kahan(w, naam) else "") or self.nayi(w, row, naam, self.kona(dikhe))
        if not par:
            return None, f"{naam}: it is not told where they stand, by a name of this picture ({dikhe})"
        n = kitne(p)
        if n is None:
            return None, f"{naam}: it is not told how many ({dikhe})"
        if n > ZYADA and not p.get("chuna") and not BAHUT.search(dikhe):      # a number that the line says is not shown as another
            return None, f"{naam}: {n} are too many to be counted in this picture"
        n, key = min(n, ZYADA), (norm(row.get("duniya")), norm(naam), norm(par))
        said = re.search(r"\d+", str(p.get("se") or ""))
        pehle = min(int(said.group()), ZYADA) if said else self.khade.get(key, 0)
        if re.search(r"(?i)\b(ghat\w*|hat\s+ja\w*|kam\s+ho\w*|nikal\s+ja\w*)\b", dikhe) and pehle <= n:
            pehle = min(ZYADA, max(n + 3, 2 * n))
        line = int(row.get("n") or 0)
        e, slow = {"ginti": naam, "par": par, "pehle": pehle, "kitne": n}, 0
        if CHAMAK.search(dikhe) and n > 2:                # they work on each other
            e.update(chaal="tez", chamak=1)
            slow = self.dheema_hoga(line)
            if slow:
                self.tez[norm(row.get("duniya"))] = {**e, "rahe": 1}
        if slow or self.phir_bhi(line, naam):
            self.khade[key], e["rahe"] = n, 1
        else:
            self.khade.pop(key, None)
        return [e], ""

    def dikhe(self, p: dict, w: dict, row: dict, text: str) -> tuple:
        """What lights, is named or is asked on the picture."""
        naam, dikhe = str(p.get("cheez") or ""), str(p.get("dikhe") or "")
        out, here, hai = [], naam if norm(naam) in {norm(x) for x in jagahen(w)} and tasveer_karo.kahan(w, naam) else "", self.drawn(naam)
        if (m := BADAL.match(dikhe)) and re.search(r"(?i)\bsoch\b", naam + " " + dikhe[:24]):
            words = re.sub(r"(?i)^teer\s*:\s*", "", m.group(1)).strip(" .")
            words = re.sub(r"\s*→\s*", "→", words) if len(words) > soch_badal.LAMBAI else words
            if len(words) > soch_badal.LAMBAI:
                return None, f"the thought is too long to be read at a glance: {words}"
            self.soch = words
            return [{"soch": words, "rahe": 1}], ""
        if m := BADE.search(dikhe):
            words = m.group(1).strip(" .'\"")
            if len(words) <= 24:
                out.append({"bada": words})
        for m in [*LABEL.finditer(dikhe), *CARD.finditer(dikhe)]:
            words = m.group(1).strip(" .'\"")
            if 0 < len(words) <= LAMBA_LIKHO:
                out.append({"likho": words, **({"par": here or kahan_bola(dikhe[:m.start()], w)} if here or kahan_bola(dikhe[:m.start()], w) else {})})
        bare = LABEL.sub("", BADE.sub("", CARD.sub("", dikhe))).strip(" ,;")
        if self.drawn(naam) and CHEEZEIN.search(bare) and kitne(p) and (kitne(p) or 0) > 2:
            got, why = self.ginti(p, w, row)
            return ([*(got or []), *out], "") if got else (None, why)
        if hai and not here and (out and "likho" in out[-1] or re.search(r"(?i)\bkone\b|\bcham\w*", bare) or SAWAAL.search(bare)):      # BIE draws it, and it has no place here: it is given one, and what is said of it is said there
            spot = re.search(r"(?i)^(.*?)\s+ke\s+paas\b", bare)
            inside = kahan_bola(bare, w, [naam]) if not spot else ""
            here = inside or self.nayi(w, row, naam, self.kona(bare), kahan_bola(spot.group(1), w, [naam]) if spot else "")
            was = self.pichhli == (int(row.get("n") or 0) - 1, norm(naam), norm(here))
            self.pichhli = (int(row.get("n") or 0), norm(naam), norm(here))
            return [{"ginti": naam, "par": here, "pehle": int(was), "kitne": 1}, *([{"likho": "?", "par": here}] if SAWAAL.search(bare) else []), *({**e, "par": here} if "likho" in e else e for e in out)], ""
        if SAWAAL.search(bare) and (here or kahan_bola(bare, w)):
            out.append({"likho": "?", "par": here or kahan_bola(bare, w)})
        elif bare and re.search(r"(?i)\bcham\w*|\broshan\b|\bghere\b|\bjal\w*|\bchamak\b", bare) or p.get("kriya") == "chamakna" or bare and not out:
            spot = kahan_bola(bare, w, [] if here else [naam]) if not here or p.get("kriya") == "chamakna" and re.search(r"(?i)\b(ke andar|ka ghol|deewar\w*)\b", bare) else here
            spot = spot or here
            if spot:
                out.insert(0, {"chamke": spot})
        if DEEWAR.search(dikhe) and here and len(tasveer_karo.ghera_ka(w, here)) >= 3:
            out = [{"dabaav": here, "disha": "bahar", "zor": 2}]
        return (out, "") if out else (None, f"{naam}: {dikhe or 'nothing is said of what is seen'}")

    def ek(self, p: dict, w: dict, row: dict, text: str) -> tuple:
        """([entries], "") for a moment that code can write, ([], "") for one that the drawn states show already, (None, why) for what it cannot."""
        k, n, naam = str(p.get("kriya") or ""), int(row.get("n") or 0), str(p.get("cheez") or "")
        if k in CHALNA:
            return self.chale(p, w, row)
        if k == "ginna":
            return self.ginti(p, w, row)
        if k in ROOP:
            return ([], "") if self.sthir(n, p, w) else (None, f"{naam}: no drawn state of this picture shows it ({p.get('dikhe')})")
        if k == "ghoomna":
            crowd = self.tez.pop(norm(row.get("duniya")), None) if DHEEMA.search(str(p.get("dikhe") or "")) else None
            if crowd:                                    # the work that went on fast goes on slowly
                return [{**{k: v for k, v in crowd.items() if k != "rahe"}, "pehle": crowd["kitne"], "chaal": ["tez", "dheema"]}], ""
            return ([{"ghoome": naam}], "") if part_of(w, naam) and not self.haalat.get(n) and not DHEEMA.search(str(p.get("dikhe") or "")) else (None, f"{naam}: it is no cut part of this picture that can turn, or slow down")
        if k == "naapna" and re.search(r"(?i)\b(ghera|rang|sateh)\b", str(p.get("dikhe") or "")) and tasveer_karo.kahan(w, naam):
            return [{"chamke": naam}], ""
        if k == "tootna" and self.soch and re.search(r"(?i)\bsoch\b", naam + " " + str(p.get("dikhe") or "")):
            self.soch = ""
            return [{"soch_toot": 1}], ""
        if k == "mitna":
            mine = [q for q in self.khade if q[0] == norm(row.get("duniya")) and q[1] == norm(naam) and self.khade[q]]
            denied = NAHI.search(text) if "✕" in str(p.get("dikhe") or "") else None
            if not mine and denied:                      # what the line denies is written, and struck out on its "nahi"
                return [{"likho": denied.group(1).strip(), "par": self.nayi(w, row, "nahi wali baat"), "kaata": "nahi", "shabd": denied.group(1).split()[0]}], ""
            if not mine:
                return None, f"{naam}: none of it stands there ({p.get('dikhe')})"
            was, self.khade[mine[-1]] = self.khade[mine[-1]], 0
            return [{"ginti": naam, "par": next(x for x in jagahen(w) if norm(x) == mine[-1][2]) if any(norm(x) == mine[-1][2] for x in jagahen(w)) else mine[-1][2], "pehle": was, "kitne": 0}], ""
        if k in ("dikhna", "bas dikhana", "chamakna"):
            return self.dikhe(p, w, row, text)
        return None, f"{naam}: {k} is shown from its sum or its model, not from here"

    # ---- one line --------------------------------------------------------------------------------------------------------------
    def line(self, row: dict, pal: list, text: str) -> tuple:
        """(the line's entries, [what could not be written]); ([], why) when its main happening is among these: then it is shown as before."""
        w = self.worlds.get(norm(row.get("duniya")))
        if not w or not pal:
            return [], ["no picture or no moments"]
        out, baaki, main = [], [], False
        self.bol = text
        states = self.haalat.get(int(row.get("n") or 0)) or []
        said = [(p, *self.ek(p, w, row, text)) for p in pal]
        word = next((p.get("shabd") for p, got, _ in said if p.get("kriya") in ROOP and got is not None), "") or row.get("shabd")
        if states:
            out += [{"haalat": states[0], "shabd": pal[0].get("shabd") or ""}] + ([{"haalat": states[-1], "shabd": word}] if states[-1] != states[0] else [])
        for p, got, why in said:
            if got is None:
                baaki.append(why)
                continue
            main = main or p.get("kriya") == row.get("kriya") or bool(got) and row.get("kriya") in ROOP      # (no other way of showing has more for a painted thing that stays as it is)
            out += [{**e, "shabd": e.get("shabd") or p.get("shabd") or ""} for e in got]
        seen = []
        for e in out:                                                    # the same thing said twice is done once
            if on_word(text, e.get("shabd") or "") == "":
                e.pop("shabd", None)
            if {k: v for k, v in e.items() if k != "shabd"} not in [{k: v for k, v in x.items() if k != "shabd"} for x in seen]:
                seen.append(e)
        named = [e for e in seen if "likho" in e and e.get("par")]
        for i, e in enumerate(named):                                    # two words at one place: what the second says with the first is said once, and another stands under it
            for f in named[:i]:
                if norm(f["par"]) == norm(e["par"]) and f in seen:
                    if norm(f["likho"]) in norm(e["likho"]):
                        seen.remove(f)
                    elif (at := tasveer_karo.kahan(w, e["par"])):
                        name = f"{e['par']} ke neeche"
                        w["apni"].setdefault(norm(name), {"at": [round(at[0], 1), round(min(at[1] + 13, 74), 1)]})
                        self.jagah.setdefault(str(row.get("duniya")), {})[name] = w["apni"][norm(name)]
                        e["par"] = name
        return (seen[:6], baaki) if main and seen else ([], baaki or ["its main happening is not among its moments"])


def likho(soch_form: dict, tags: dict, texts: list, maps: dict, kosh: list, flips: dict | None = None, shots: list = (), drawn: dict | None = None, sirf=None) -> dict:
    """{"lines": {line: its entries}, "baaki": {line: [what code could not write]}} for a film's painted worlds. ``maps``: where everything stands in their pictures; ``flips``, ``shots``: the drawn states that stand on each line ("<shot>|<line in it>"); ``drawn``: {world: its picture's
    states}, for the check; ``sirf``: only these lines. Every line is checked as a maker's is (``chhaya_film.karo_problems``), and one that fails is left out with the reason."""
    from . import chhaya_film
    at, n = {}, 0
    for s in shots or []:
        for k, _ in enumerate(s.get("lines") or []):
            way = (flips or {}).get(f"{s.get('id')}|{k}")
            if way:
                at[int(s["lines"][k])] = [tasveer_karo.naam_haalat(x) for x in way]
    rows = {int(r.get("n") or 0): r for r in tags.get("lines") or []}
    abstract = {norm(d.get("naam")) for d in tags.get("duniya") or [] if str(d.get("scale")) == "abstract"}
    w, lines, baaki = Likhne(maps, kosh, at, {int(r.get("n") or 0): {"duniya": (rows.get(int(r.get("n") or 0)) or {}).get("duniya"), "pal": r.get("pal")} for r in soch_form.get("lines") or []}), {}, {}
    for r in sorted(soch_form.get("lines") or [], key=lambda r: int(r.get("n") or 0)):
        n = int(r.get("n") or 0)
        row = rows.get(n) or {}
        place = str(row.get("duniya") or "")
        if not 0 < n <= len(texts) or not place or norm(place) in abstract or place.startswith(chhaya_film.APNI) or sirf is not None and n not in sirf or row.get("karo"):
            continue
        entries, why = w.line(row, [p for p in r.get("pal") or [] if isinstance(p, dict)], texts[n - 1])
        if entries:
            bad = chhaya_film.karo_problems({"jagah": w.jagah, "lines": {str(n): entries}}, chhaya_film.clean_part_ids(maps), {**tags, "vastu_kosh": kosh}, [{"roman": t} for t in texts], sirf={n}, haalatein=drawn or {})
            if bad:
                entries, why = [], [*why, *bad]
        if entries:
            lines[str(n)] = entries
        if why:
            baaki[n] = why
    used = {e.get(k) for es in lines.values() for e in es for k in ("par", "tak", "se", "chamke", "aaye", "jaaye")}
    return {"lines": lines, "baaki": baaki, "jagah": {d: mine for d, names in w.jagah.items() if (mine := {n: v for n, v in names.items() if n in used})}}
