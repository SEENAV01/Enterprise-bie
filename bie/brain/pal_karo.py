"""The fixed form of a painted world's lines, written by code from the form's moments (1 January 2027; NIYAM TG-228).

Why. A heading's form (soch) says of every line, word by word, what is seen ("pal"): on "CO₂ ki availability" the CO₂ goes from the air outside to the pore and is turned back; on "bahar hawa" twelve beads stand outside, on "bahut kam" one goes in. For
worlds that measure, code has written the film from these moments since December (``soch_karo``). For painted worlds it threw them away: it kept one happening of a line, its main one, and guessed the rest from free words. In the blind film of 11.10.4,
line 22 ("Ab bahar hawa mein CO₂ bhari ho, tab bhi woh andar bahut kam aa paati hai") showed nothing at all, line 19 a ring, line 20 a meter that stood still. What was wanted stood in the form each time.

So code reads the moments and writes them in the words that the picture can be shown with (``tasveer_karo.KRIYA``, ``chhaya_film.KARO_VERBS``): who goes, from where to where, how many, and what becomes of him there; how many stand in a place before and after;
which drawn state the picture goes to; what lights, which words come, what was wrongly thought and how it breaks. Each on its own word. A line is taken over only when its main happening could be written; what could not is told (``baaki``), and the line is then
shown as before, or by the maker (``sudhaar``). A number that the line itself says is never changed. No subject is known here."""
from __future__ import annotations

import re

from . import gyaan, soch_badal, tasveer_karo
from .chhaya_film import LAMBA_LIKHO, norm, on_word, part_of, spoken

CHALNA = ("aana-jaana", "le jaana")
HATE = re.compile(r"(?i)\b(hat\w*|utaar\w*|utar\w*|gaayab|gayab|nikaal\w*|khol\w*|khul\w*)\b")      # it is taken off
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
GHATTI = re.compile(r"(?i)\b(patl[ie]\w*|dheem\w*|sust|kam|ghat\w*|ek-aadh|halk[ie]\w*)\b")      # a stream or a making that grows less
RUKTI = re.compile(r"(?i)\b(ruk\w*|tham\w*|band|khatam)\b")                # and that stops
BADHTI = re.compile(r"(?i)\b(tez\w*|mot[ie]\w*|badh\w*|zor)\b")            # and that grows
DHAAR_HAI = re.compile(r"(?i)\b(dhaar\w*|bahaav\w*)\b")
MOTA_TEER = re.compile(r"(?i)\b(mot\w*|patl\w*)\s+teer\b")                # how much acts there is told by how thick its arrow is
KISKA_ASAR = re.compile(r"(?i)([^\W\d_][\w₀-₉⁺⁻]*)\s+k[ai]\s+(?:asar|prabhav|effect)\b")
ASAR, ASAR_NAAM = "asar kahan se", "asar kiska"
BAAKI = re.compile(r"(?i)^(.*?)\bbaaki\b(.*)$")
SATEH = re.compile(r"(?i)\b(sateh\w*|surface|area|kshetrafal)\b")          # how much room a thing takes
CHHOTA = re.compile(r"(?i)\b(chhot\w*|ghat\w*|kam|sikud\w*)\b")
SUKSHM = ("anu", "kan")                          # what is never there as one alone, unless the line says so
CHEEZEIN = re.compile(r"(?i)\b(moti|molecules?|daane|kan|boondein|cheezein|ions?)\b")
NAHI = re.compile(r"(?i)(?:^|,|\bpar\b|\baur\b)\s*([^,]{4,40}?)\s+nahi(?:n)?\s*(?:hai|hain)?\s*[.!]?\s*$")
SE = re.compile(r"(?i)\b([^\W\d][\w⁺⁻₀-₉'’\- ]{1,40}?)\s+se\b")
ZYADA, EK_SAATH = tasveer_karo.SABSE, 6
EK_AKELA = ("e-", "light", "H", "dot")            # these the lines follow one by one (and a bead stands for anything small, a photosystem too)
BINA_RUKE = re.compile(r"(?i)\b(?:bina|binaa)\s+(?:\w+\s+)?(?:ruk|atk|tham)\w*|\b(?:ruk|tham)\w*\s+nahi\w*|\bna(?:hi)?\s+(?:ruk|tham)\w*")      # it does not stop
# a thing that measures, by the look of the gauge that stands for it in the corner (a painted one cannot move)
PAIMANA = ((re.compile(r"(?i)\b(thermometer|taapmaapi|paara)\b"), "thermometer"), (re.compile(r"(?i)\b(battery|phone|mobile)\b"), "battery"), (re.compile(r"(?i)\b(bottle|botal)\b"), "bottle"),
           (re.compile(r"(?i)\bchammach\b"), "chammach"), (re.compile(r"(?i)\b(baalti|balti|bucket|tasla)\b"), "baalti"), (re.compile(r"(?i)\b(glass|gilaas|bartan|pyaala|tanki|matka|ghada|beaker|thaili|galla|cup)\b"), "gilaas"), (re.compile(r"(?i)\b(meter|dial|gauge|kaanta)\b"), "meter"))
STAR = ((r"(?:lagbhag|almost)\s+khaali", .1), (r"khaali|khatam|zero", .0), (r"ek[- ]chauthai", .25), (r"ek[- ]tihaai", .33), (r"aadh[aeiy]\w*|half|beech", .5), (r"do[- ]tihaai", .67), (r"teen[- ]chauthai", .75), (r"thod[aei]\b|zara", .2), (r"poor[aie]\b|labaalab|bhari|bhara", 1.0), (r"oonch\w*|upar", .85), (r"neech\w*", .2))
GHATE = re.compile(r"(?i)\b(utr\w*|ghat\w*|gir\w*|neeche|khaali\s+ho\w*|khatam|sookh\w*|kam\s+ho\w*|nikal\w*|mein\s+jaaye|bache)\b")
BADHE = re.compile(r"(?i)\b(chadh\w*|badh\w*|bhar\w*|upar|oonch\w*|uth\w*)\b")
SAU = re.compile(r"(?i)\b(sau|100|percent|pratishat|fisad[i]?)\b|%")
UTHE = re.compile(r"(?i)\b(uth\w*|ud\w*|nikl\w*|chadh\w*)\b")
BATE = re.compile(r"(?i)\b(do\s+mein\s+(?:bat|bant|toot)\w*|(?:ek\s+se\s+)?do\s+ban\w*|ek\s+se\s+do|dugn\w*|doubl\w*|vibhaj\w*|divid\w*)\b")      # what divides: one becomes two, two become four
JEEV_CELL = re.compile(r"(?i)\b(cells?|koshika\w*|bacteri\w*|jeevanu\w*|yeast|zygote|amoeba\w*|spores?)\b")
PATTI_PAR = re.compile(r"(?i)\b(hiss\w*|patt[ie]\w*|sataah|kaagaz)\b")      # what changes its colour there is no liquid in a vessel
BARTAN = re.compile(r"(?i)\b(test ?tube\w*|parakhnali\w*|ghol|solution|indicator|litmus|jaar|beaker|iodine|starch|benedict\w*)\b")
RANG_BOL = re.compile(r"(?i)\b(teal|peel\w*|sunehr\w*|neel\w*|laal|hara|hari|hare|baingan\w*|narang\w*|gulab\w*|bhoor\w*|safed|kaal[aei]|berang|saaf)\b")
JEEV = ((re.compile(r"(?i)\b(cilia|cilium|pakshmabh\w*|roma\w*)\b"), "cilia"), (re.compile(r"(?i)\b(flagell\w*|kashabh\w*|euglena|sperm\w*|shukranu\w*|chlamydomonas)\b"), "flagellum"), (re.compile(r"(?i)\b(amoeba\w*|pseudopod\w*|padabh\w*)\b"), "amoeba"))
HILE = re.compile(r"(?i)\b(hil\w*|lehr\w*|chal\w*|tair\w*|reng\w*|dhak\w*|aage\s+badh\w*|phenk\w*|nik[aá]l\w*|phail\w*|beh\w*|jhaad\w*)\b")
ANJAANI = ("koshika", "kan", "anu")             # what no one has seen with his own eyes needs its name
KAI_SAU = re.compile(r"(?i)\b(do|teen|chaar|char|paanch|chhe|chhah|saat|aath|nau|kai|\d+)\s+sau\b")      # three hundred are not a hundred
BANE = re.compile(r"(?i)\b(ban\w*|paida|taiyaar)\b")
LAGBHAG_SAB = re.compile(r"(?i)\b(lagbhag\s+saar\w*|lagbhag\s+sab|almost all|zyadatar)\b")
LIKHA = re.compile(r"(?i)(?:^|\b(?:par|upar|neeche|mein|aage|saath)\s+(?:aage\s+)?)likha(?:\s+(?:ho|hua|aaye))?\s*:\s*([^;]+?)\s*(?:;|$)")      # "panne par likha: oxygen"
JALTI = re.compile(r"(?i)\b(mombatti\w*|candles?|batti|diya|diye|deepak|laltern|lantern|burner|ch(?:u|oo)l?h[aeo]\w*|angeethi|bhatt[hi]\w*|stove|tandoor|aag|teeli|splinter|splint|maachis|alaav|lakdi ki aag)\b")      # what burns with a flame of its own
LAU = re.compile(r"(?i)\b(lau|aag|flame|jal\w*|bujh\w*|sulag\w*|bhadak\w*|dhak\s+se)\b")
BUJHE = re.compile(r"(?i)(?<!nahi )(?<!na )\bbujh\w*(?!\s+nahi)\b")
BUJHI = re.compile(r"(?i)\bbujh(?:i|a|e)\s+(?:hui\s+|hua\s+)?(?:mombatti\w*|candles?|batti|diya|diye|deepak|teeli|laltern|lau)\b")      # it is out already, and does not go out now
JALE = re.compile(r"(?i)\b(jal\s+uth\w*|jal\s+pad\w*|jal\s+jaa\w*|jale|jala\w*|bhadk\w*|bhadak\w*|sulag\s+uth\w*|(?:dobara|phir\s+se|turant)\s+jal\w*)\b")
CHHOTI_LAU = re.compile(r"(?i)\b(?:lau|aag)\b[^,;]*\b(?:chhoti|dheemi|kam|halki)\b|\b(?:chhoti|dheemi|kam|halki)\s+(?:lau|aag)\b")
BUBBLE = re.compile(r"(?i)\bbubble\s*:\s*([^;]+?)\s*(?:;|$)")
DISHA = re.compile(r"(?i)^(.+?)\s+(?:ke|ki|se)\s+(bahar|andar|upar|neeche)\b")
CHEEZ_BOL = re.compile(r"(?i)\b(paani|bhaap|taazi hawa|hawa|thandak|dhuan|dhoop|roshni|kiran\w*|boond\w*|khoon|garmi)\b")      # what goes, when the moment names only who takes it: "Jad: mitti ka paani jad mein chadhe"


def jagahen(world: dict) -> dict:
    """{the name as the picture has it: the words by which a moment may call it}: its whole name, and its first word when no other place begins so ("bahar ki hawa": "bahar"; "patti ke andar": "andar")."""
    names = [str(k) for k in world.get("at") or {} if not re.match(r"(?i)^(zyada|kam)( wali taraf)?$", str(k))] + [str(p.get("name") or p.get("id")) for p in world.get("parts") or []]
    out = {n: {norm(n)} for n in dict.fromkeys(names)}
    for side in ("bahar", "andar", "upar", "neeche"):
        mine = [n for n in out if re.search(rf"\b{side}\b", norm(n))]
        if len(mine) == 1 or side in ("bahar", "andar") and mine:
            out[min(mine, key=len)].add(side)
    for said in out.values():                                            # "darwaza", and "darwaze tak", "darwazon par"
        said |= {w[:-1] + end for w in list(said) if len(w) > 3 and w.endswith("a") for end in ("e", "on")}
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


def bagal(world: dict, paas: str) -> list:
    """A spot beside a place of the picture: of those to its right, its left and below it, the one farthest from every other thing that has a name."""
    x, y = tasveer_karo.kahan(world, paas)
    have = [q for n in jagahen(world) if (q := tasveer_karo.kahan(world, n)) and abs(q[0] - x) + abs(q[1] - y) > 3] + [v["at"] for v in (world.get("apni") or {}).values()]
    far = lambda q: min([((q[0] - h[0]) ** 2 + ((q[1] - h[1]) * .5625) ** 2) ** .5 for h in have] or [99.0])
    tries = [[round(x + dx, 1), round(y + dy, 1)] for dx, dy in ((26, 0), (-26, 0), (20, 12), (-20, 12), (20, -12), (-20, -12))]
    return max([q for q in tries if 6 <= q[0] <= 94 and 14 <= q[1] <= 70] or [[round(x + (26 if x < 56 else -26), 1), round(min(max(y, 16), 66), 1)]], key=lambda q: round(min(far(q), 18.0)))


def khand(p: dict) -> str:
    """The clause of a moment's words that speaks of its own thing: "pore se bhaap nikle, andar paani ki parat patli" is, for the vapour, the first."""
    text, naam = str(p.get("dikhe") or ""), norm(p.get("cheez"))
    text = BINA_RUKE.sub("", text)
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
        words = [ANK[w] for w in re.findall(r"[a-z]+", re.sub(r"\bek[- ]ek\b", "", text.lower())) if w in ANK and not (w == "ek" and not EK_HI.search(text))]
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
        self.jagahein: dict = {}                        # {world: {name: {"at"}}}: places that the picture has not and code gives
        self.haalat = haalat or {}                      # {line: [the drawn states it goes through]}
        self.khade: dict = {}                           # {(world, thing, place): how many stand there}
        self.tab_tak: dict = {}                         # and to which line they do
        self.tez: dict = {}                             # {world: the lively crowd that stands in it}
        self.abhi: dict = {}                            # where each thing of this very line has got to
        self.naam_aaya: set = set()                     # what has stood with its name in this film
        self.mukhya = None                              # the moment of the line that is its main happening
        self.roshan = ""                                # what this very line has lit last
        self.asar_ka = 0                                # the line whose arrows have said whose effect they are
        self.pichhli = ()                               # (the line, the thing, the place) that code gave a place last
        self.bade_the = ()                              # (the line, its picture, the big word that stood over it)
        self.ghola: dict = {}                           # {(world, thing): the place whose liquid it was last shown to be}
        self.soch = ()                                  # the thought that stands over the picture, and where it was told
        self.wahan: dict = {}                           # {(world, thing): where it was last}, and ("", ""): where the last thing of this line went
        self.mool: dict = {}                            # {(world, what it is drawn as): the place from which it came first}
        self.star: dict = {}                            # {(world, gauge): how full it stands}
        self.hate: dict = {}                            # {(world, painted thing): its name}: what was taken away from the picture that stands now
        self.lau_hai: dict = {}                         # {(world, what burns): how well it burns now}
        self.sau: dict = {}                             # {world: (the thing, how many are lit, how many are gone)}: the hundred in the corner

    def drawn(self, naam, w: dict | None = None) -> bool:
        return bool(tasveer_karo.kya(naam, self.kosh, w)[0])

    def jagah(self, naam, w: dict, row: dict, bina=()) -> str:
        """A place of the picture by the form's own name for it; "darwaze ke bahar" is beside the door, on the side away from the middle, where the picture has no place of that name."""
        side = DISHA.match(str(naam or ""))
        if naam and tasveer_karo.kahan(w, naam) and not (side and norm(naam) not in {norm(k) for k in [*(w.get("at") or {}), *w["apni"]]}):
            return str(naam)
        base = kahan_bola(side.group(1), w, bina) if side else ""
        if base and side.group(2) in ("bahar", "andar"):
            x, y = tasveer_karo.kahan(w, base)
            out = 1 if side.group(2) == "bahar" else -1
            at = [x + out * (18 if x > 50 else -18), y] if abs(x - 50) > 14 else [x, y - 24 * out]
            if norm(base) in norm(row.get("duniya")) or out < 0 and abs(x - 50) <= 14:      # inside the very place that is seen: it is the place
                return base
            at = [round(min(max(at[0], 4), 96), 1), round(min(max(at[1], 10), 70), 1)]
            w["apni"].setdefault(norm(naam), {"at": at})
            self.jagah_likho(row, str(naam), w["apni"][norm(naam)])
            return str(naam)
        return kahan_bola(naam, w, bina) if naam else ""

    def jagah_likho(self, row: dict, name: str, v: dict) -> None:
        self.jagahein.setdefault(str(row.get("duniya")), {})[name] = v

    def kaun(self, p: dict, w: dict) -> str:
        """What goes in this moment: its own thing when BIE can draw it, else the one that its words say goes ("naali se paani khet mein"); ""."""
        naam, dikhe = str(p.get("cheez") or ""), str(p.get("dikhe") or "")
        if self.drawn(naam, w):
            return naam
        low = norm(dikhe)
        for v in sorted(self.kosh.values(), key=lambda v: -len(str(v.get("naam")))):
            if re.search(rf"(?<!\w){re.escape(norm(v.get('naam')))}(?!\w)", low) and norm(v.get("naam")) != norm(naam) and self.drawn(v.get("naam"), w):
                return str(v["naam"])
        m = CHEEZ_BOL.search(dikhe)
        return m.group(1).capitalize() if m and self.drawn(m.group(1), w) else ""

    def paimana(self, p: dict, w: dict, row: dict) -> list:
        """A gauge in the corner for a moment whose thing measures or holds something and whose level the painting cannot change; [] when it says no level."""
        naam, dikhe = str(p.get("cheez") or ""), str(p.get("dikhe") or "")
        roop = next((r for words, r in PAIMANA if words.search(naam)), "")
        if not roop:
            return []
        level = lambda text: next((v for words, v in STAR if re.search(rf"(?i)\b(?:{words})", str(text or ""))), None)
        key = (norm(row.get("duniya")), norm(naam))
        ghate, badhe = bool(GHATE.search(dikhe)), bool(BADHE.search(dikhe))
        tak = level(p.get("tak")) if level(p.get("tak")) is not None else level(dikhe) if not (ghate and re.search(r"(?i)\bbhar\w*", dikhe)) else None
        if tak is None and not ghate and not badhe and p.get("kriya") == "bharna-khaali" and re.search(r"\d", str(p.get("tak") or "")):      # so much is put into it
            badhe = True
        if tak is None and not ghate and not badhe:
            return []
        se = level(p.get("se")) if p.get("se") else None
        se = self.star.get(key) if se is None else se
        if ghate and not (badhe and tak):
            tak = tak if tak is not None and tak < (1 if se is None else se) else .2 if roop != "chammach" else .25
            se = se if se is not None and se > tak else .9
        elif badhe or tak is not None:
            tak = .9 if tak is None else tak
            se = se if se is not None and abs(se - tak) > .08 else .12 if tak > .4 else .9
        self.star[key] = tak
        return [{"paimana": naam[:24], "roop": roop, "pehle": round(se, 2), "kitne": round(tak, 2)}]

    def sau_mein(self, p: dict, w: dict, row: dict) -> list:
        """The hundred parts in the corner for a moment that speaks of so many in a hundred; [] when it does not."""
        naam, dikhe, tak = str(p.get("cheez") or ""), str(p.get("dikhe") or ""), str(p.get("tak") or "")
        place = norm(row.get("duniya"))
        said, have = SAU.search(f"{tak} {dikhe}") if not KAI_SAU.search(f"{tak} {dikhe}") else None, self.sau.get(place)
        if not said and not have or not self.drawn(naam, w):
            return []
        who, lit, gone = have or (naam, 0, 0)
        digits = [int(x) for x in re.findall(r"(?<![\w.])(\d{1,3})(?![\w.])", tak) if int(x) <= 100]
        if p.get("kriya") == "ginna" and digits:
            lit, gone = (0 if digits[0] == 100 else lit), 100 - digits[0]
        elif LAGBHAG_SAB.search(dikhe):
            gone = 99 - lit
        elif EK_HI.search(dikhe) and (said or re.search(r"(?i)\bhari\b", dikhe)) or re.search(r"(?i)\bhari\s+boond\b", dikhe):
            lit = 1
        elif not said:
            return []
        self.sau[place] = (who, lit, gone)
        return [{"sau": who[:24], "kitne": lit, "gaye": gone}]

    def nayi(self, w: dict, row: dict, naam: str, kona=False, paas: str = "") -> str:
        """A place for a thing that BIE draws and that has none on this picture, by a name of its own; ``paas``: beside this one."""
        name = f"{naam} ki jagah"
        if norm(name) not in w["apni"]:
            side = gyaan.taraf(naam, f"{row.get('duniya')} {' '.join(jagahen(w))}")      # where it is known to be met there, when the picture has that place
            there = next((n for n in jagahen(w) if side and re.search(rf"(?i)\b{side}\b", n) and tasveer_karo.kahan(w, n)), "")
            asar = w["apni"].get(norm(ASAR)) if kona else None      # (in the corner over the place from which the arrows of this line set out)
            at = {"at": tasveer_karo.kahan(w, there) if there else bagal(w, paas) if paas else [asar["at"][0], khaali(w, kona)[1]] if asar else khaali(w, kona)}
            w["apni"][norm(name)] = at
            self.jagah_likho(row, name, at)
        return name

    def kona(self, text: str):
        return (34 if "?" in self.bol else 20) if re.search(r"(?i)\bkone\b", text) else False

    def ghol(self, naam: str, dikhe: str, w: dict) -> bool:
        """Is it the liquid or the air of a place that the moment speaks of ("cell ke andar paani ka ghol chamke")? There are many molecules of it, never one."""
        return self.sukshm(naam) and tasveer_karo.kya(naam, self.kosh, w)[0] not in EK_AKELA and bool(re.search(r"(?i)\b(ghol\w*|maahaul|bhar\w*|hawa)\b", dikhe))

    def ghol_badle(self, p: dict, w: dict, row: dict) -> list:
        """The liquid of a place grows less, or more, and no state of the picture shows it ("Paani ghate": "ghol ghate"): its molecules, as many as the line before had there, are counted down or up; []."""
        naam, dikhe = str(p.get("cheez") or ""), str(p.get("dikhe") or "")
        first = re.split(r"[,;]", dikhe)[0]
        ghate, badhe = bool(GHATE.search(first) or GHATTI.search(first)), bool(BADHE.search(first))
        if ghate == badhe or not self.sukshm(naam) or not self.drawn(naam, w) or not self.ghol(naam, dikhe, w) and not re.search(r"(?i)\b(?:parat|satah|star|maatra)\b", first):      # "patti ke andar paani ki parat patli" (line 12)
            return []
        par = self.ghola.get((norm(row.get("duniya")), norm(naam))) or kahan_bola(first, w, [naam]) or (naam if tasveer_karo.kahan(w, naam) else "")
        return [{"ginti": naam, "par": par, "pehle": 5 if ghate else 2, "kitne": 2 if ghate else 5}] if par else []

    def sukshm(self, naam: str) -> bool:
        """Is it a thing so small that there are always many of it?"""
        return str((self.kosh.get(norm(naam)) or {}).get("scale")) in SUKSHM

    def raftaar(self, p: dict, w: dict, row: dict, naam: str, se: str, tak: str) -> list:
        """A stream, or a making, whose quickness the moment changes ("sugar banne ki dhaar patli ho kar ruke"); [] when it tells of none."""
        dikhe = BINA_RUKE.sub("", str(p.get("dikhe") or ""))
        bane = bool(re.search(r"(?i)\bban(?:e|ne|na|ti|ta|te)\b", dikhe))
        if not DHAAR_HAI.search(dikhe) and not bane or SAWAAL.search(dikhe):
            return []
        ruki, ghati, badhi = bool(RUKTI.search(dikhe)), bool(GHATTI.search(dikhe)), bool(BADHTI.search(dikhe))
        if not ruki and not ghati and not (badhi and DHAAR_HAI.search(dikhe)):
            return []
        if bane and not se and tak:                      # it is made there: from there it comes out, to where there is room
            se, tak = tak, self.nayi(w, row, naam, paas=tak)
        if not se or not tak or norm(se) == norm(tak):
            return []
        return [{"raftaar": naam, "se": se, "tak": tak, "pehle": 3 if ruki or ghati else 1, "kitne": 0 if ruki else 1 if ghati else 3}, *(self.kami_ki_sui(int(row.get("n") or 0), naam, self.bol) if ghati and not ruki and not bane else [])]

    def hisaab(self, p: dict, w: dict, row: dict, text: str) -> list:
        """What goes in and what comes of it, by the line's own sum ("hisaab"): they come to the place where it happens, and there become the others. Of water that only went in and was gone one who hears nothing could not tell that it was used up (11.10.4 b, line 2); [] when
        the line has no sum, or not all of it can be drawn."""
        sum_ = row.get("hisaab") if isinstance(row.get("hisaab"), dict) else {}
        before, after = ([x for naam, n in (sum_.get(k) or {}).items() for x in [str(naam)] * int(n or 0)] if isinstance(sum_.get(k), dict) else [] for k in ("pehle", "baad"))
        naam = next((x for x in before if norm(x) == norm(p.get("cheez"))), "")
        if not naam or not after or len(before) > 4 or len(after) > 10 or not all(self.drawn(x, w) for x in {*before, *after}):
            return []
        tak = self.jagah(p.get("tak"), w, row) or kahan_bola(p.get("dikhe"), w, [naam]) or next((n for n in sorted(jagahen(w), key=len, reverse=True) if norm(n) != norm(naam) and re.search(rf"(?<!\w){re.escape(norm(n))}(?!\w)", norm(row.get("duniya")))), "")
        if not tak or norm(tak) == norm(naam):
            return []
        opening, mine = re.match(r"\W*([\w'-]+)", text or ""), (self.rows.get(int(row.get("n") or 0)) or {}).get("pal") or []
        pehla = next((str(q.get("shabd") or "") for q in mine if isinstance(q, dict) and q.get("shabd") and norm(q.get("shabd")) != norm(p.get("shabd"))), "") if mine and mine[0] is not p and norm((mine[0] or {}).get("shabd")) != norm(p.get("shabd")) else ""
        se = naam if tasveer_karo.kahan(w, naam) and norm(naam) != norm(tak) else self.nayi(w, row, naam, paas=tak)
        return [{"chale": naam, "se": se, "tak": tak, "kitne": before.count(naam), "phir": "rahe", "shabd": pehla or (opening[1] if opening else "")}, {"badle": before, "ban": after, "par": tak}]

    def kami_ki_sui(self, n: int, naam: str, text: str) -> list:
        """A stream that has grown less behind a way that is shut already when the line begins: nothing of "more" is seen, and one molecule at a shut slit does not say that little goes through (11.10.4 b, line 21). A needle says it, by the line's own words ("paani ka udna")."""
        way = self.haalat.get(n) or []
        if not way or len({*way}) != 1 or not re.search(r"(?i)\b(band|shut|closed)\b", text):
            return []
        m = re.search(r"(?i)(?<!\w)([\w₀-₉⁺⁻]+ k[aie] [\w-]+na)(?!\w)", text)
        return [{"paimana": (m.group(1) if m else f"{naam} ka jaana")[:24], "roop": "meter", "pehle": .85, "kitne": .15}]

    def teer(self, p: dict, w: dict, row: dict) -> list:
        """A thick or a thin arrow to what the moment speaks of: how much acts there. All of one line's set out from one place; with the line's own "zyada" and "kam" on them where it says both."""
        dikhe, naam = str(p.get("dikhe") or ""), str(p.get("cheez") or "")
        m = MOTA_TEER.search(dikhe)
        if not m or p.get("kriya") in CHALNA or self.drawn(naam, w) and tasveer_karo.kya(naam, self.kosh, w)[0] == "light":      # (thick arrows of light are its rays)
            return []
        mota = m.group(1).lower().startswith("mot")
        par = naam if tasveer_karo.kahan(w, naam) else f"{naam} ki jagah" if tasveer_karo.kahan(w, f"{naam} ki jagah") else kahan_bola(dikhe, w, [naam])
        if not par:
            return []
        both = re.search(r"(?i)\bzyada\b", self.bol) and re.search(r"(?i)\bkam\b", self.bol)
        kiska = KISKA_ASAR.search(self.bol)
        out, nayi = [], norm(ASAR) not in w["apni"]
        if nayi:                                         # half-way up, on the side with more room: what stands in a corner is then over it, and no arrow crosses the picture
            have = [q for n in jagahen(w) if (q := tasveer_karo.kahan(w, n))]
            far = lambda q: min([((q[0] - h[0]) ** 2 + ((q[1] - h[1]) * .5625) ** 2) ** .5 for h in have] or [99.0])
            w["apni"][norm(ASAR)] = {"at": max(([x, y] for y in (44, 34, 54) for x in (86, 14)), key=lambda q: round(min(far(q), 22.0)))}
            self.jagah_likho(row, ASAR, w["apni"][norm(ASAR)])
        if kiska and self.asar_ka != (n := int(row.get("n") or 0)):      # whose effect it is stands where they set out
            self.asar_ka = n
            x, y = w["apni"][norm(ASAR)]["at"]           # under it: the arrows that go up from there leave it free
            w["apni"][norm(ASAR_NAAM)] = {"at": [x, y + 14]}
            self.jagah_likho(row, ASAR_NAAM, w["apni"][norm(ASAR_NAAM)])
            out.append({"likho": kiska.group(1), "par": ASAR_NAAM})
        out.append({"teer": [ASAR, par], "mota": 3 if mota else 1, **({"likho": ("zyada" if mota else "kam") + (" asar" if kiska else "")} if both else {})})
        word = max(re.findall(r"[^\W\d_]{5,}", str(p.get("shabd") or "")), key=len, default="")
        if par != naam and word and norm(word) not in norm(naam) and norm(word) not in ("seedhe", "zyada", "sabse"):      # what stands there for something else says for what: two drops in a corner for photosynthesis
            out.append({"likho": word, "par": par})
        return out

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
        if len(set(way)) > 1:                            # (a meter that the picture does not have moves by none of its states: 11.10.4 b, line 23)
            return bool(tasveer_karo.kahan(w, p.get("cheez"))) or not re.search(r"(?i)\b(meter|sui|gauge)\b", f"{p.get('cheez') or ''} {p.get('dikhe') or ''}")
        name = norm((w.get("haalat_naam") or {}).get(way[0])) if way else ""
        said = norm(f"{p.get('tak') or ''} {p.get('dikhe') or ''}").split()
        return any(len(a) > 2 and (b == a or len(a) > 3 and b[:4] == a[:4]) for a in name.split() for b in said)

    # ---- one moment ------------------------------------------------------------------------------------------------------------
    def chale(self, p: dict, w: dict, row: dict) -> tuple:
        cheez, dikhe, place = str(p.get("cheez") or ""), khand(p), norm(row.get("duniya"))
        naam = cheez if part_of(w, cheez) and not p.get("se") and not self.drawn(cheez, w) and not CHEEZ_BOL.search(str(p.get("dikhe") or "")) else self.kaun(p, w) or cheez
        raah = [x.strip() for x in re.split(r"→|->", str(row.get("raasta") or "")) if x.strip()] if p is self.mukhya else []      # the way that the form gives the line is its main moment's
        raah = [self.jagah(x, w, row, [naam]) for x in raah if not re.search(r"(?i)\bwapas\b", x)]
        raah = [x for x in raah if x]
        hai, same = self.drawn(naam, w), norm(p.get("tak")) == norm(naam)
        tak = self.jagah(p.get("tak"), w, row) or (raah[-1] if raah and not same else "") or (kahan_bola(dikhe, w, [naam]) if not same else "")
        if hai and not tak and same:        # "Enzymes se Sugar tak": what is made comes out, to where there is room
            tak = self.nayi(w, row, naam)
        if not tak:
            return None, f"{naam}: it is not told where it goes, by a name of this picture ({p.get('tak') or dikhe})"
        if part_of(w, naam) and not hai:                 # the painted thing itself is lifted and goes from where it is painted
            a, b = tasveer_karo.kahan(w, naam), tasveer_karo.kahan(w, tak)
            if a and b and abs(a[0] - b[0]) + abs(a[1] - b[1]) < 6:
                return ([{"chamke": naam}], "") if p is not self.mukhya else (None, f"{naam}: it is painted where it is to go ({tak})")
            return [{"chale": naam, "tak": tak}], ""
        if not hai:
            return None, f"{naam}: BIE has no drawing of it that can go"
        what = {"water": "drop"}.get(tasveer_karo.kya(naam, self.kosh, w)[0]) or tasveer_karo.kya(naam, self.kosh, w)[0]      # (drops and a stream are one water)
        said = [self.jagah(m.group(1), w, row, [naam, tak]) for m in SE.finditer(dikhe)]
        se = self.jagah(p.get("se"), w, row) or next((x for x in said if x), "") or (raah[0] if len(raah) > 1 else "") or self.abhi.get(what, "") or (naam if tasveer_karo.kahan(w, naam) else "")
        before = (cheez if cheez != naam and tasveer_karo.kahan(w, cheez) else "", self.wahan.get((place, what), ""), self.mool.get((place, what), ""))      # who sends it; where it got to last; where it came from at first
        se = se if se and norm(se) != norm(tak) else next((x for x in before if x and norm(x) != norm(tak)), se)
        if not se and (p.get("se") or SE.search(dikhe)) and what in tasveer_karo.BAHTE:      # told, and not a thing of this picture ("mitti se"): it comes from beside, where that is
            se = self.nayi(w, row, str(p.get("se") or SE.search(dikhe).group(1)).split(",")[-1].strip()[-28:], paas=tak)
        if what != "light" and (got := self.raftaar(p, w, row, naam, se, tak)):
            return got, ""
        a, b = tasveer_karo.kahan(w, se) if se else [], tasveer_karo.kahan(w, tak)
        if not a and what not in tasveer_karo.BAHTE and what != "light" and BANE.search(dikhe):      # it is made there, or was to be made and is not: it comes up, or goes out
            bana = not (LAUTE.search(dikhe) or ATKE.search(dikhe) or GHULE.search(dikhe))
            return [{"ginti": naam, "par": tak, "pehle": 0 if bana else 1, "kitne": (kitne(p, bola=True) or 1) if bana else 0}], ""
        if not a or abs(a[0] - b[0]) + abs(a[1] - b[1]) < 6:            # no place is told from which it comes, or the picture has the two as one: light and drops come from above, all else from beside
            if what in ("light", "drop") and b[1] > 30:
                se = f"{tak} ke upar"
                w["apni"].setdefault(norm(se), {"at": [round(b[0] + (7 if b[0] < 60 else -7), 1), round(max(9.0, b[1] - 36), 1)]})
                self.jagah_likho(row, se, w["apni"][norm(se)])
            else:
                se = self.nayi(w, row, naam if norm(naam) != norm(tak) else f"{naam} ka raasta", paas=tak)
            a = tasveer_karo.kahan(w, se)
        few = 5 if what in tasveer_karo.BAHTE else 1                    # what flows or blows never goes as one alone, unless the line says so
        if few == 1 and what not in EK_AKELA and self.sukshm(naam) and (LAUTE.search(dikhe) or ATKE.search(dikhe)):      # nor does a gas come to a shut door as one molecule
            few = 3
        n = kitne(p, bola=True) or (1 if EK_HI.search(dikhe) else 2 if KAM.search(dikhe) else EK_SAATH if DHAAR.search(dikhe) or BAHUT.search(dikhe) else 3 if CHEEZEIN.search(f"{dikhe} {naam}") or norm(naam) in ("bhaap", "hawa", "vapour", "gas") else few)
        ulta = LAUTE.search(re.sub(r"(?i)\bwapas\b", "", dikhe) if p.get("se") and p.get("tak") else dikhe)      # "paudhe se O₂ wapas hawa mein": both ends are told, and it goes there; it is not turned back
        phir = "laute" if ulta or re.search(r"(?i)\bwapas\b", str(row.get("raasta") or "")) and p is self.mukhya else "ghul" if GHULE.search(dikhe) else "atke" if ATKE.search(dikhe) else "rahe"
        e = {"chale": naam, "se": se, "tak": tak, "kitne": max(1, min(tasveer_karo.EK, n)), "phir": phir}
        through = [x for x in raah[1:-1] if norm(x) not in (norm(se), norm(tak))] if len(raah) > 2 and norm(raah[0]) == norm(se) and norm(raah[-1]) == norm(tak) else []
        if through:
            e["raah"] = through[:3]
        if TEZ.search(dikhe) or DHEEMA.search(dikhe):
            e["chaal"] = "tez" if TEZ.search(dikhe) else "dheema"
        self.mool.setdefault((place, what), se)
        self.wahan[(place, what)] = self.abhi[what] = se if phir == "laute" else tak
        more = []
        if what == "light" and (m := BAAKI.match(str(p.get("dikhe") or ""))) and p.get("tak"):      # some of it falls on this, and the rest goes by: "kiranein sirf us hisse par, baaki patti ke paar zameen par"
            on_it = kahan_bola(m.group(1), w, [naam, tak]) or next((x for x in [self.roshan, *(e.get("raah") or [])] if x and norm(x) != norm(tak) and tasveer_karo.kahan(w, x)), "")
            if on_it:
                e.pop("raah", None)
                e.update(kitne=4)
                q = tasveer_karo.kahan(w, on_it)
                if abs(q[0] - b[0]) < 15:                # they go by beside it, and not through it
                    e["tak"] = f"{tak} ({on_it} ke bagal mein)"
                    door = lambda x: min([((x - h[0]) ** 2 + ((b[1] - h[1]) * .5625) ** 2) ** .5 for h in (tasveer_karo.kahan(w, n) for n in jagahen(w) if norm(n) not in (norm(tak), norm(on_it))) if h] or [99.0])      # on the side where nothing that has a name stands
                    w["apni"].setdefault(norm(e["tak"]), {"at": [round(max([x for x in (q[0] + 17, q[0] - 17) if 4 <= x <= 96] or [q[0]], key=door), 1), b[1]]})
                    self.jagah_likho(row, e["tak"], w["apni"][norm(e["tak"])])
                more.append({"chale": naam, "se": se, "tak": on_it, "kitne": 2, "phir": "rahe"})
        if SAWAAL.search(dikhe) or SAWAAL.search(str(p.get("dikhe") or "")):
            more.append({"likho": "?", "par": tak})
        if place in self.sau and LAGBHAG_SAB.search(str(p.get("dikhe") or "")):      # nearly all of the hundred in the corner goes with it
            who, lit, _ = self.sau[place]
            self.sau[place] = (who, lit, 99 - lit)
            more.append({"sau": who[:24], "kitne": lit, "gaye": 99 - lit})
        return [e, *more], ""

    def faile(self, p: dict, w: dict, row: dict) -> tuple:
        """Something spreads from where it is into the place round it: several of it go, one after the other, to the middle of that place."""
        naam, dikhe = self.kaun(p, w), str(p.get("dikhe") or "")
        if not naam:
            return None, f"{p.get('cheez')}: BIE has no drawing of what spreads"
        place, what = norm(row.get("duniya")), tasveer_karo.kya(naam, self.kosh, w)[0]
        tak = self.jagah(p.get("tak"), w, row) or kahan_bola(dikhe, w, [naam, p.get("cheez")])
        se = self.jagah(p.get("se"), w, row) or (str(p.get("cheez")) if norm(naam) != norm(p.get("cheez")) and tasveer_karo.kahan(w, p.get("cheez")) else "") or self.mool.get((place, what), "") or (naam if tasveer_karo.kahan(w, naam) else "")
        a = tasveer_karo.kahan(w, se) if se else []
        if not a:                                        # not told from where: from where there is room
            se = self.nayi(w, row, naam)
            a = tasveer_karo.kahan(w, se)
        b = tasveer_karo.kahan(w, tak) if tak else []
        if not b or abs(a[0] - b[0]) + abs(a[1] - b[1]) < 12:            # into all that is round it
            tak = f"{se} ke aas-paas"
            w["apni"][norm(tak)] = {"at": [round(a[0] + (24 if a[0] < 50 else -24), 1), round(min(max(a[1] + 12, 14), 62), 1)]}
            self.jagah_likho(row, tak, w["apni"][norm(tak)])
        self.mool.setdefault((place, what), se)
        return [{"chale": naam, "se": se, "tak": tak, "kitne": 6, "phir": "rahe", "chaal": "dheema"}], ""

    def ginti(self, p: dict, w: dict, row: dict) -> tuple:
        naam, dikhe = str(p.get("cheez") or ""), str(p.get("dikhe") or "")
        if sau := self.sau_mein(p, w, row):
            return sau, ""
        if not self.drawn(naam, w):
            many = next((v for k, v in (w.get("at") or {}).items() if norm(k) == norm(naam) and v and isinstance(v[0], list) and len(v) > 1), None)
            if not many:
                return None, f"{naam}: BIE has no drawing of it that can be counted"
            out = []                                     # painted more than once: each is pointed at
            for i, q in enumerate(many[:4], 1):
                name = f"{naam} {i}"
                w["apni"].setdefault(norm(name), {"at": q})
                self.jagah_likho(row, name, {"at": q})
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
        if (re.search(r"(?i)\b(ghat\w*|hat\s+ja\w*|kam\s+ho\w*|nikal\s+ja\w*)\b", dikhe) or n <= 2 and not pehle and re.search(r"(?i)\b(kam\s+(?:pad|ho)\w*|ghat\s+(?:ja|ga)\w*)\b", self.bol)) and pehle <= n:
            pehle = min(ZYADA, max(n + 3, 2 * n))
        line = int(row.get("n") or 0)
        e, slow = {"ginti": naam, "par": par, "pehle": pehle, "kitne": n}, 0
        if CHAMAK.search(dikhe) and n > 2:                # they work on each other
            e.update(chaal="tez", chamak=1)
            slow = self.dheema_hoga(line)
            if slow:
                self.tez[norm(row.get("duniya"))] = dict(e)
        if slow or self.phir_bhi(line, naam):
            self.khade[key], self.tab_tak[key] = n, max(slow, line + 1)
            e["rahe"] = self.tab_tak[key]                # to that line and no longer: twelve of them stood in the air for the rest of the film (11.10.4d, lines 19 to 32)
        else:
            self.khade.pop(key, None)
        return [e], ""

    def dikhe(self, p: dict, w: dict, row: dict, text: str) -> tuple:
        """What lights, is named or is asked on the picture."""
        naam, dikhe = str(p.get("cheez") or ""), str(p.get("dikhe") or "")
        if sau := self.sau_mein(p, w, row):
            return sau, ""
        if (got := self.paimana(p, w, row)) and re.search(r"(?i)\b(sui|paara|nishaan|star|level)\b|\bbhar\w*|\bkhaali\b", dikhe):
            return got, ""
        out, here, hai = [], naam if norm(naam) in {norm(x) for x in jagahen(w)} and tasveer_karo.kahan(w, naam) else "", self.drawn(naam, w)
        if (m := BADAL.match(dikhe)) and re.search(r"(?i)\bsoch\b", naam + " " + dikhe[:24]):
            words = re.sub(r"(?i)^teer\s*:\s*", "", m.group(1)).strip(" .")
            words = re.sub(r"\s*→\s*", "→", words) if len(words) > soch_badal.LAMBAI else words
            if len(words) > soch_badal.LAMBAI:
                return None, f"the thought is too long to be read at a glance: {words}"
            self.soch = (words, norm(row.get("duniya")))
            return [{"soch": words, "rahe": 1}], ""
        if m := BADE.search(dikhe):
            words = m.group(1).strip(" .'\"")
            first, _, more = words.partition(",")
            if len(words) > 24 and first.strip() and 0 < len(more.strip()) <= LAMBA_LIKHO:      # "bade shabd: TEST TUBE, kaanch ki nali"
                out.append({"bada": first.strip()[:24]})
                out += [{"likho": more.strip(), "par": here}] if here else []
            elif len(words) <= 24:
                out.append({"bada": words})
        for m in [*LABEL.finditer(dikhe), *CARD.finditer(dikhe), *LIKHA.finditer(dikhe)]:
            words = m.group(1).strip(" .'\"")
            if 0 < len(words) <= LAMBA_LIKHO:
                out.append({"likho": words, **({"par": here or kahan_bola(dikhe[:m.start()], w)} if here or kahan_bola(dikhe[:m.start()], w) else {})})
        if m := BUBBLE.search(dikhe):                    # someone says it aloud
            if here and len(m.group(1)) <= LAMBA_LIKHO:
                out.append({"bole": m.group(1).strip(" .'\""), "par": here})
        bare = LABEL.sub("", BADE.sub("", CARD.sub("", BUBBLE.sub("", LIKHA.sub("", dikhe))))).strip(" ,;")
        if self.drawn(naam, w) and CHEEZEIN.search(bare) and kitne(p) and (kitne(p) or 0) > 2:
            got, why = self.ginti(p, w, row)
            return ([*(got or []), *out], "") if got else (None, why)
        if hai and not here and (out and "likho" in out[-1] or re.search(r"(?i)\bkone\b|\bcham\w*", bare) or SAWAAL.search(bare)):      # BIE draws it, and it has no place here: it is given one, and what is said of it is said there
            spot = re.search(r"(?i)^(.*?)\s+ke\s+paas\b", bare)
            inside = kahan_bola(bare, w, [naam]) if not spot else ""
            here = inside or self.nayi(w, row, naam, self.kona(bare), kahan_bola(spot.group(1), w, [naam]) if spot else "")
            was = self.pichhli == (int(row.get("n") or 0) - 1, norm(naam), norm(here))
            self.pichhli = (int(row.get("n") or 0), norm(naam), norm(here))
            if self.ghol(naam, bare, w):
                self.ghola[(norm(row.get("duniya")), norm(naam))] = here
            return [{"ginti": naam, "par": here, "pehle": int(was), "kitne": 3 if tasveer_karo.kya(naam, self.kosh, w)[0] in tasveer_karo.BAHTE else 5 if self.ghol(naam, bare, w) else 1}, *([{"likho": "?", "par": here}] if SAWAAL.search(bare) else []), *({**e, "par": here} if "likho" in e else e for e in out)], ""
        if SAWAAL.search(bare) and (here or kahan_bola(bare, w)):
            out.append({"likho": "?", "par": here or kahan_bola(bare, w)})
        elif bare and re.search(r"(?i)\bcham\w*|\broshan\b|\bghere\b|\bjal\w*|\bchamak\b", bare) or p.get("kriya") == "chamakna" or bare and not out:
            spot = kahan_bola(bare, w, [] if here else [naam]) if not here or p.get("kriya") == "chamakna" and re.search(r"(?i)\b(ke andar|ka ghol|deewar\w*)\b", bare) else here
            spot = spot or here
            if not spot and norm(naam) == norm(row.get("duniya")) and not out:      # the whole picture is this very thing: it is seen, all of it
                out.append({"camera": "poora"})
            if spot and set(norm(spot).split()) & set(norm(row.get("duniya")).split()) and not re.search(r"(?i)\bcham\w*|\bghere\b", bare):      # the very place that is seen: all of it is looked at, and no ring stands on an empty wall
                out.insert(0, {"camera": "poora"})
            elif spot:
                out.insert(0, {"chamke": spot})
        if DEEWAR.search(dikhe) and here and len(tasveer_karo.ghera_ka(w, here)) >= 3:
            out = [{"dabaav": here, "disha": "bahar", "zor": 2}]
        if not out and hai and not here:                 # BIE draws it and the picture has no place for it: it comes, and stands there
            what = tasveer_karo.kya(naam, self.kosh, w)[0]
            there = kahan_bola(bare, w, [naam])
            if what == "light":
                return [{"chale": naam, "se": self.nayi(w, row, f"{naam} ka raasta", kona=True), "tak": there or self.nayi(w, row, naam), "kitne": 3, "phir": "rahe"}], ""
            many = re.search(r"(?i)\b(daane|kiranein|kirnein|boondein|moti|bulbule|cheezein)\b|\bke\s+(?:\w+\s+){0,2}molecules?\b", bare)
            return [{"ginti": naam, "par": there or self.nayi(w, row, naam), "pehle": 0, "kitne": min(kitne(p, bola=True) or (4 if many or what in tasveer_karo.BAHTE else 1), ZYADA)}], ""
        return (out, "") if out else (None, f"{naam}: {dikhe or 'nothing is said of what is seen'}")

    def bate(self, p: dict, w: dict, row: dict) -> list:
        """A thing that divides, one into two and these into four, in the place where it is; [] when the moment tells of no dividing, or of what is too large to be drawn so."""
        naam, dikhe = str(p.get("cheez") or ""), str(p.get("dikhe") or "")
        if not BATE.search(dikhe) or not (JEEV_CELL.search(naam) or str((self.kosh.get(norm(naam)) or {}).get("scale")) == "koshika"):
            return []
        said = [ANK[x] for x in re.findall(r"[a-z]+", dikhe.lower()) if x in ANK] + [int(x) for x in re.findall(r"(?<![\w.])(\d{1,2})(?![\w.])", f"{dikhe} {p.get('tak') or ''}")]
        par = kahan_bola(dikhe, w, [naam]) or (naam if tasveer_karo.kahan(w, naam) else "") or self.nayi(w, row, naam)
        key = (norm(row.get("duniya")), norm(naam), norm(par))
        shuru = [ANK[x] for x in re.findall(r"[a-z]+", dikhe[:BATE.search(dikhe).start()].lower()) if x in ANK]      # how many there are before they divide is said before it: "do jeevanu do mein bantein"
        pehle = self.khade.get(key, 0) or next((n for n in reversed(shuru) if n in (1, 2, 4)), 1)
        kitne = max([n for n in said if n <= ZYADA and n > pehle] or [min(8, pehle * 2)])
        kitne = next(k for k in (pehle * 2, pehle * 4, pehle * 8) if k >= min(kitne, 8))
        if kitne > ZYADA:
            return []
        line = int(row.get("n") or 0)
        e = {"ginti": naam, "par": par, "pehle": pehle, "kitne": kitne, "phoote": 1}
        if self.phir_bhi(line, naam):
            self.khade[key] = kitne
            e["rahe"] = self.tab_tak[key] = line + 1
        return [e]

    def jeev(self, p: dict, w: dict, row: dict) -> list:
        """Cilia, a flagellum or an amoeba that the moment lets move; [] for anything else."""
        naam, dikhe = str(p.get("cheez") or ""), str(p.get("dikhe") or "")
        kya = next((k for words, k in JEEV if words.search(naam)), "")
        if not kya or not HILE.search(dikhe):
            return []
        par = self.jagah(p.get("se"), w, row) or (naam if tasveer_karo.kahan(w, naam) else "") or kahan_bola(dikhe, w, [naam]) or self.nayi(w, row, naam)
        tak = self.jagah(p.get("tak"), w, row) if kya != "cilia" else ""
        e = {"jeev": kya, "par": par, "naam": naam}
        if tak and norm(tak) != norm(par):
            e["tak"] = tak
        if re.search(r"(?i)\b(baayein|left)\b", dikhe):
            e["disha"] = "left"
        return [e]

    def rang_badle(self, p: dict) -> list:
        """What is in a vessel takes another colour, in a test tube in the corner; [] when the moment does not say both colours."""
        said = f"{p.get('se') or ''} {p.get('dikhe') or ''} {p.get('tak') or ''}"
        rang = list(dict.fromkeys(tasveer_karo.rang_ka(x) for x in RANG_BOL.findall(said) if tasveer_karo.rang_ka(x)))
        if PATTI_PAR.search(str(p.get("dikhe") or "")) or not BARTAN.search(f"{p.get('cheez') or ''} {p.get('dikhe') or ''}") or len(rang) < 2:
            return []
        words = [x for x in RANG_BOL.findall(said) if tasveer_karo.rang_ka(x)]
        return [{"paimana": str(p.get("cheez"))[:24], "roop": "parakhnali", "kitne": .75, "rang": [words[0], next(x for x in words if tasveer_karo.rang_ka(x) == rang[1])]}]

    def lau(self, p: dict, w: dict, row: dict) -> list:
        """The flame of what burns on this picture, when the moment speaks of it: it burns, grows small, goes out or is lit again; [] otherwise, and where the flame is painted (a painted one cannot go out)."""
        naam, dikhe = str(p.get("cheez") or ""), str(p.get("dikhe") or "")
        if not LAU.search(f"{naam} {dikhe}") or re.search(r"(?i)\bsoch\b", naam):
            return []
        burns = [n for n in jagahen(w) if JALTI.search(n) and tasveer_karo.kahan(w, n) and not tasveer_karo.lau_chitra_mein(w, n)]
        thing = next((n for n in burns if norm(n) == norm(naam)), "") or next((n for n in burns if re.search(rf"(?<!\w){re.escape(norm(n))}(?!\w)", norm(dikhe))), "") or (burns[0] if len(burns) == 1 and (JALTI.search(naam) or re.search(r"(?i)\b(lau|flame)\b", dikhe)) else "")
        if not thing:
            return []
        key = (norm(row.get("duniya")), norm(thing))
        was = self.lau_hai.get(key)
        again = bool(re.search(r"(?i)\b(jal|sulag)\s+uth\w*|\b(dobara|phir\s+se)\s+jal", dikhe))
        out = bool(BUJHI.search(dikhe)) and not JALE.search(dikhe)
        to = 0.0 if BUJHE.search(BUJHI.sub("", dikhe)) or out else 1.0 if JALE.search(dikhe) else .4 if CHHOTI_LAU.search(dikhe) else None
        if to is None:                                   # it burns, and nothing becomes of it
            to = 1.0 if was is None else was
            if was == 0.0:                               # out it was, and the line sees it burn: another time of the same trial
                to = 1.0
            was = to
        before = (0.0 if again or BUJHI.search(dikhe) else 1.0) if was is None else was
        if out:
            before = 0.0
        elif to == 0.0 and before == 0.0:                  # it goes out once more: the trial is made again, and so it burns as the line begins
            before = 1.0
        self.lau_hai[key] = to
        return [{"lau": thing, "pehle": before, "kitni": to}, *([{"likho": "?", "par": thing}] if SAWAAL.search(dikhe) else [])]

    def ek(self, p: dict, w: dict, row: dict, text: str) -> tuple:
        """([entries], "") for a moment that code can write, ([], "") for one that the drawn states show already, (None, why) for what it cannot."""
        k, n, naam = str(p.get("kriya") or ""), int(row.get("n") or 0), str(p.get("cheez") or "")
        if got := self.lau(p, w, row):
            if k in ("dikhna", "bas dikhana", "chamakna") and norm(got[0]["lau"]) != norm(naam):      # the flame burns in what else is shown
                more, _ = self.dikhe(p, w, row, text)
                got += [e for e in more or [] if "likho" not in e or e.get("likho") != "?"]
            return got, ""
        if not (k in ROOP and self.sthir(n, p, w)) and (got := self.jeev(p, w, row)):
            return got, ""
        if k != "aana-jaana" and not (k in ROOP and self.sthir(n, p, w)):
            if got := self.bate(p, w, row) or self.rang_badle(p):
                return got, ""
        if k in CHALNA:
            return self.chale(p, w, row)
        if k == "ginna":
            return self.ginti(p, w, row)
        if k == "failna":
            return self.faile(p, w, row)
        if k in ROOP:
            if not self.sthir(n, p, w) and (got := self.paimana(p, w, row)):
                return got, ""
            if not self.sthir(n, p, w) and UTHE.search(str(p.get("dikhe") or "")) and self.kaun(dict(p, cheez=""), w):      # "deewar ka paani bhaap ban kar uthe": what it becomes goes up from there
                return self.faile(dict(p, cheez="", se=p.get("se") or kahan_bola(p.get("dikhe"), w) or self.nayi(w, row, naam)), w, row)
            if not self.sthir(n, p, w) and k == "bharna-khaali" and (got := self.ghol_badle(p, w, row)):
                return got, ""
            if not self.sthir(n, p, w) and SAWAAL.search(str(p.get("dikhe") or "")) and tasveer_karo.kahan(w, naam):      # what it will do is asked, and not shown: "?" stands by it
                return [{"likho": "?", "par": naam}], ""
            return ([], "") if self.sthir(n, p, w) else (None, f"{naam}: no drawn state of this picture shows it ({p.get('dikhe')})")
        if k == "ghoomna":
            crowd = self.tez.pop(norm(row.get("duniya")), None) if DHEEMA.search(str(p.get("dikhe") or "")) else None
            if crowd:                                    # the work that went on fast goes on slowly, and a needle says how much of it there is
                return [{**{k: v for k, v in crowd.items() if k != "rahe"}, "pehle": crowd["kitne"], "chaal": ["tez", "dheema"]}, {"paimana": f"{naam} ka kaam"[:24], "roop": "meter", "pehle": .85, "kitne": .2}], ""
            if DHEEMA.search(str(p.get("dikhe") or "")):      # painted, and no part of its own: that its work slows is read on a needle
                return [{"paimana": f"{naam} ka kaam"[:24], "roop": "meter", "pehle": .85, "kitne": .2}], ""
            return ([{"ghoome": naam}], "") if part_of(w, naam) and not self.haalat.get(n) and not DHEEMA.search(str(p.get("dikhe") or "")) else (None, f"{naam}: it is no cut part of this picture that can turn, or slow down")
        if k == "pakadna-chhodna" and part_of(w, naam) and not self.drawn(naam, w):      # it is put on, or taken off
            if HATE.search(str(p.get("dikhe") or "")):
                self.hate[(norm(row.get("duniya")), norm(naam))] = naam
                return [{"hatao": naam}], ""
            return self.chale(p, w, row) if p.get("tak") else ([{"laao": naam}], "")
        if k == "dhoondhna":                             # a glass goes to where it is looked for
            tak = self.jagah(p.get("tak"), w, row) or kahan_bola(p.get("dikhe"), w, [naam]) or (naam if tasveer_karo.kahan(w, naam) else "")
            if tak:
                return [{"chale": "Magnifier", "se": self.nayi(w, row, "khoj", kona=True), "tak": tak, "kitne": 1, "phir": "rahe", "chaal": "dheema"}, *([{"likho": "?", "par": tak}] if SAWAAL.search(str(p.get("dikhe") or "")) else [])], ""
        if k == "naapna" and SATEH.search(f"{p.get('dikhe') or ''} {p.get('shabd') or ''}") and tasveer_karo.kahan(w, naam):      # how much room it takes: its surface, in little squares; and where that grows less, a gauge that falls
            kam = {"paimana": str(p.get("shabd"))[:24], "roop": "meter", "pehle": .9, "kitne": .4} if CHHOTA.search(str(p.get("dikhe") or "")) and p.get("shabd") else {}
            return [{"chamke": naam, "khane": 1}, *([kam] if kam else [])], ""
        if k == "naapna" and re.search(r"(?i)\b(ghera|rang)\b", str(p.get("dikhe") or "")) and tasveer_karo.kahan(w, naam):
            return [{"chamke": naam}], ""
        if k == "tootna" and self.soch and re.search(r"(?i)\bsoch\b", naam + " " + str(p.get("dikhe") or "")):
            self.soch = ()
            return [{"soch_toot": 1}], ""
        if k in ("tootna", "judna", "mitna") and not (k == "mitna" and not GHULE.search(f"{p.get('dikhe') or ''} {text}")) and (got := self.hisaab(p, w, row, text)):
            return got, ""
        if k == "tootna" and self.drawn(naam, w) and GHULE.search(f"{p.get('dikhe') or ''} {text}") and not BANE.search(text):      # it is used up there; what comes of it the line does not say, and so nothing of that is shown
            tak = self.jagah(p.get("tak"), w, row) or kahan_bola(p.get("dikhe"), w, [naam]) or next((n for n in sorted(jagahen(w), key=len, reverse=True) if norm(n) != norm(naam) and re.search(rf"(?<!\w){re.escape(norm(n))}(?!\w)", norm(row.get("duniya")))), "")
            if tak:
                return [{"chale": naam, "se": naam if tasveer_karo.kahan(w, naam) and norm(naam) != norm(tak) else self.nayi(w, row, naam, paas=tak), "tak": tak, "kitne": 2, "phir": "ghul"}], ""
        if k == "mitna" and re.search(r"(?i)\bsoch\b", naam + " " + str(p.get("dikhe") or "")):
            (was, there), self.soch = self.soch or ("", ""), ()
            if not was:
                return None, f"{naam}: no thought stands there"
            opening = re.match(r"\W*([\w'-]+)", text or "")           # told at another place of the film, it stands there again as the line begins, and breaks as it is denied
            return [*([{"soch": was, "shabd": opening[1] if opening else ""}] if there != norm(row.get("duniya")) else []), {"soch_toot": 1, "shabd": p.get("shabd") if opening and norm(p.get("shabd")).split()[:1] != [norm(opening[1])] else row.get("shabd") or ""}], ""
        if k == "mitna":
            mine = [q for q in self.khade if q[0] == norm(row.get("duniya")) and q[1] == norm(naam) and self.khade[q]]
            denied = NAHI.search(text) if "✕" in str(p.get("dikhe") or "") else None
            if not mine and denied:                      # what the line denies is written, and struck out on its "nahi"
                return [{"likho": denied.group(1).strip(), "par": self.nayi(w, row, "nahi wali baat"), "kaata": "nahi", "shabd": denied.group(1).split()[0]}], ""
            if not mine and "✕" in str(p.get("dikhe") or "") and (at := naam if tasveer_karo.kahan(w, naam) else kahan_bola(p.get("dikhe"), w)):      # what is painted there is struck out
                return [{"kaato": at}], ""
            if not mine and part_of(w, naam) and not self.drawn(naam, w):      # it is painted, and is taken away: its place stands empty
                if (norm(row.get("duniya")), norm(naam)) in self.hate:
                    return [], ""
                self.hate[(norm(row.get("duniya")), norm(naam))] = naam
                return [{"hatao": naam}], ""
            if not mine and self.drawn(naam, w):              # of what BIE draws some stand there as the line begins, and then none
                at = (naam if tasveer_karo.kahan(w, naam) else "") or kahan_bola(p.get("dikhe"), w, [naam]) or self.nayi(w, row, naam)
                n = kitne(p, bola=True) or (1 if re.search(r"(?i)\bk[ai]\s+(?:\w+\s+)?(?:molecule|boond|moti|kan|daana)\b", str(p.get("dikhe") or "")) else 4)
                return [{"ginti": naam, "par": at, "pehle": min(n, ZYADA), "kitne": 0}], ""
            if not mine:
                return None, f"{naam}: none of it stands there ({p.get('dikhe')})"
            was, self.khade[mine[-1]] = self.khade[mine[-1]], 0
            return [{"ginti": naam, "par": next(x for x in jagahen(w) if norm(x) == mine[-1][2]) if any(norm(x) == mine[-1][2] for x in jagahen(w)) else mine[-1][2], "pehle": was, "kitne": 0}], ""
        if k in ("dikhna", "bas dikhana", "chamakna"):
            got, why = self.dikhe(p, w, row, text)
            if k == "chamakna" and (at := next((e["chamke"] for e in got or [] if "chamke" in e), "")):
                self.roshan = at
            if teer := self.teer(p, w, row):
                got, why = [*(e for e in got or [] if "chamke" not in e), *teer], ""
            return got, why
        return None, f"{naam}: {k} is shown from its sum or its model, not from here"

    def naam_bhar(self, p: dict, w: dict) -> tuple:
        """What cannot be shown but has its words ("do chammach, label: 30 ml"): the words by it."""
        words, naam = LABEL.search(str(p.get("dikhe") or "")).group(1).strip(" .'\""), str(p.get("cheez") or "")
        at = naam if tasveer_karo.kahan(w, naam) else kahan_bola(p.get("dikhe"), w)
        return ([{"likho": words, "par": at}], "") if at and 0 < len(words) <= LAMBA_LIKHO else (None, f"{naam}: {p.get('dikhe')}")

    def ishara(self, row: dict, p: dict) -> str:
        """The step that a word only points at ("yahi kadam"), as the form has it ("kise": "stomata band karne ka kadam"), short enough to be read on the picture; "". What points at things, or at two of them ("dono photosystems"), is no name of the one that it lights."""
        for word, what in ((self.rows.get(int(row.get("n") or 0)) or {}).get("kise") or {}).items():
            if norm(word) and re.search(rf"(?<!\w){re.escape(norm(word))}(?!\w)", norm(p.get("shabd"))):
                m = re.match(r"(?i)^(.*?\w*)ne\s+k[aie]\s+(?:kadam|kaam|tareeka)$", str(what).strip())
                said = f"{m.group(1)}na" if m else ""
                return said if 0 < len(said) <= LAMBA_LIKHO else ""
        return ""

    # ---- one line --------------------------------------------------------------------------------------------------------------
    def line(self, row: dict, pal: list, text: str) -> tuple:
        """(the line's entries, [what could not be written]); ([], why) when its main happening is among these: then it is shown as before."""
        w = self.worlds.get(norm(row.get("duniya")))
        if not w or not pal:
            return [], ["no picture or no moments"]
        out, baaki, main = [], [], False
        self.bol = text
        states = self.haalat.get(int(row.get("n") or 0)) or []
        self.abhi, self.roshan = {}, ""
        was, self.bade_the = self.bade_the, ()
        self.khade = {k: v for k, v in self.khade.items() if self.tab_tak.get(k, 0) >= int(row.get("n") or 0)}
        self.mukhya = next((p for p in pal if p.get("kriya") == row.get("kriya")), None)
        here = norm(row.get("duniya"))
        self.hate = {k: v for k, v in self.hate.items() if k[0] == here}      # another picture has come between: it stands there whole again
        wapas = [v for k, v in list(self.hate.items()) if any(norm(p.get("cheez")) == k[1] and p.get("kriya") != "mitna" and not HATE.search(str(p.get("dikhe") or "")) for p in pal)]
        for v in wapas:                                  # what was taken away is spoken of again: it is back
            self.hate.pop((here, norm(v)))
        said = [(p, *self.ek(p, w, row, text)) for p in pal]
        if was and was[:2] == (int(row.get("n") or 0) - 1, here) and (p0 := next((p for p, got, _ in said if got and re.search(rf"(?<!\w){re.escape(was[2])}(?!\w)", str(p.get("dikhe") or "")) and not BADE.search(str(p.get("dikhe") or ""))), None)):      # the big word of the line before is spoken of again ("REACTANTS ke neeche 'paani' chamke"): it stands over this line too
            opening = re.match(r"\W*([\w'-]+)", text or "")
            next(got for p, got, _ in said if p is p0).insert(0, {"bada": was[2], "shabd": opening[1] if opening else ""})
        said = [(p, *(self.naam_bhar(p, w) if got is None else (got, why))) if got is not None or LABEL.search(str(p.get("dikhe") or "")) else (p, got, why) for p, got, why in said]
        word = next((p.get("shabd") for p, got, _ in said if p.get("kriya") in ROOP and got is not None), "") or row.get("shabd")
        poori = str(w.get("picture") or "")
        if len({*states}) == 1 and poori and states[0] != poori and "matlab" in (row.get("kaam") or []) and not any(p.get("kriya") in ROOP for p in pal) and any("khane" in e for _, got, _ in said for e in got or []):
            states = [poori]                             # what a surface is, is seen on the thing while it is whole and open: on a leaf that has rolled itself up there is none to fill with squares (11.10.4 b, line 32)
        if states:
            kiska = next((p.get("cheez") for p in pal if p.get("kriya") in ROOP and tasveer_karo.kahan(w, p.get("cheez"))), "") or next((p.get("cheez") for p in pal if tasveer_karo.kahan(w, p.get("cheez"))), "")
            out += [{"haalat": states[0], "shabd": pal[0].get("shabd") or ""}] + ([{"haalat": states[-1], "shabd": word}] if states[-1] != states[0] else [])
            if not any(p.get("kriya") in ROOP for p in pal):             # nothing of it changes on this line: so it stands, from the line's first word; and where the picture stood otherwise on the line before, that is no event of this one (a stoma that had just shut opened again before the eyes, 11.10.4 b line 15)
                opening = re.match(r"\W*([\w'-]+)", text or "")
                out = [{"haalat": states[-1], "shabd": opening[1] if opening and len(out) > 1 else pal[0].get("shabd") or "", "jhat": 1}]
            out[-1].update({"kiska": kiska} if kiska else {})      # where the eye is while the word is waited for
        kiska_hai = {}
        for p, got, why in said:
            if got is None:
                baaki.append(why)
                continue
            main = main or p.get("kriya") == row.get("kriya") or bool(got) and row.get("kriya") in ROOP      # (no other way of showing has more for a painted thing that stays as it is)
            out += [{**e, "shabd": e.get("shabd") or p.get("shabd") or ""} for e in got]
            kiska_hai.update({id(e): norm(p.get("cheez")) for e in out[-len(got):]} if got else {})
            if p.get("kriya") == "chamakna" and (lit := next((e["chamke"] for e in got if "chamke" in e), "")) and not any("likho" in e for e in got) and not any(q.get("kriya") in ROOP for q in pal[:pal.index(p)]) and (kaha := self.ishara(row, p)):      # "yahi kadam": what the word points at is written on what it lights
                out.append({"likho": kaha, "par": lit, "shabd": p.get("shabd") or ""})
        opening = re.match(r"\W*([\w'-]+)", text or "")
        out = [*({"laao": v, "shabd": opening[1] if opening else ""} for v in wapas), *(e for e in out if not ("laao" in e and e["laao"] in wapas))]
        seen = []
        for e in out:                                                    # the same thing said twice is done once
            if on_word(text, e.get("shabd") or "") == "":
                e.pop("shabd", None)
            if {k: v for k, v in e.items() if k != "shabd"} not in [{k: v for k, v in x.items() if k != "shabd"} for x in seen]:
                seen.append(e)
        paas = lambda a, b: bool(a and b) and sum(abs(p - q) for p, q in zip(tasveer_karo.kahan(w, a) or [-99, -99], tasveer_karo.kahan(w, b) or [99, 99])) < 18
        for i, e in enumerate(list(seen)):                               # the same thing going the same way twice goes once, as the line first says it
            twin = next((f for f in seen[:seen.index(e)] if "chale" in e and "chale" in f and norm(f["chale"]) == norm(e["chale"]) and all(paas(f.get(k), e.get(k)) for k in ("se", "tak"))), None)
            if twin:
                seen.remove(e)
        for e in [e for e in seen if "ginti" in e]:                      # two things counted at one place stand side by side
            twin = next((f for f in seen[:seen.index(e)] if "ginti" in f and norm(f["ginti"]) != norm(e["ginti"]) and norm(f["par"]) == norm(e["par"])), None)
            if twin and not e.get("rahe") and not twin.get("rahe"):
                e["par"] = self.nayi(w, row, f"{e['par']} par {e['ginti']}", paas=twin["par"])
        for e in [e for e in seen if "bada" in e and not e.get("par")]:      # a big word that names a small thing which stands there already stands over that thing: over the middle of the picture it was read as the name of the large one that is painted there (11.10.4 b, lines 3 and 4)
            at = next((f["par"] for f in (seen if e["bada"] == (was[2:] or [""])[0] else seen[:seen.index(e)]) if "ginti" in f and f.get("kitne") and norm(f["ginti"]) == kiska_hai.get(id(e), "?") and not f.get("rahe")), "")
            if at:
                e["par"] = at
        self.naam_aaya |= {norm(e[k]) for e in seen for k in ("likho", "bada") if k in e}
        self.bade_the = next(((int(row.get("n") or 0), here, e["bada"]) for e in seen if "bada" in e), ())
        for e in [e for e in seen if "chamke" in e][:2]:                 # what lights for the first time in the film, and is named by the line, has its name by it: a ring alone does not say what it is to one who does not know (a clock or a leaf everyone knows)
            naam = re.sub(r"\s+\d$", "", str(e["chamke"]))
            if str((self.kosh.get(norm(naam)) or {}).get("scale")) in ANJAANI and norm(naam) not in self.naam_aaya and spoken(text, naam) and len(naam) <= LAMBA_LIKHO and not any("likho" in f or "bada" in f for f in seen) and len(seen) < 6 and norm(naam) not in norm(row.get("duniya")):
                self.naam_aaya.add(norm(naam))
                seen.append({"likho": naam, "par": e["chamke"], **({"shabd": e["shabd"]} if e.get("shabd") else {})})
        named = [e for e in seen if "likho" in e and e.get("par")]
        for i, e in enumerate(named):                                    # two words at one place: what the second says with the first is said once, and another stands under it
            for f in named[:i]:
                close = lambda a, b: bool(a and b) and abs(a[0] - b[0]) < 24 and abs(a[1] - b[1]) < 9
                if f in seen and (norm(f["par"]) == norm(e["par"]) or close(tasveer_karo.kahan(w, f["par"]), tasveer_karo.kahan(w, e["par"]))):
                    if norm(f["likho"]) in norm(e["likho"]):
                        if f.get("shabd") and e.get("shabd") and norm(f["shabd"]) != norm(e["shabd"]):      # said at two words: the first stands till the second comes ("stoma", and then "stoma = muh")
                            f["hate"] = e["shabd"]
                        else:
                            seen.remove(f)
                    elif (at := tasveer_karo.kahan(w, e["par"])):
                        name = f"{e['par']} ke neeche"
                        w["apni"].setdefault(norm(name), {"at": [round(at[0], 1), round(min(at[1] + 13, 74), 1)]})
                        self.jagah_likho(row, name, w["apni"][norm(name)])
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
    w, lines, baaki = Likhne({"worlds": tasveer_karo.naapwali(maps, tags)}, kosh, at, {int(r.get("n") or 0): {"duniya": (rows.get(int(r.get("n") or 0)) or {}).get("duniya"), "pal": r.get("pal"), "kise": r.get("kise")} for r in soch_form.get("lines") or []}), {}, {}
    for r in sorted(soch_form.get("lines") or [], key=lambda r: int(r.get("n") or 0)):
        n = int(r.get("n") or 0)
        row = rows.get(n) or {}
        place = str(row.get("duniya") or "")
        if not 0 < n <= len(texts) or not place or norm(place) in abstract or place.startswith(chhaya_film.APNI) or row.get("karo"):
            continue
        entries, why = w.line(row, [p for p in r.get("pal") or [] if isinstance(p, dict)], texts[n - 1])
        if sirf is not None and n not in sirf:           # shown by another hand; what it leaves standing is known all the same
            continue
        if entries:
            bad = chhaya_film.karo_problems({"jagah": w.jagahein, "lines": {str(n): entries}}, chhaya_film.clean_part_ids(maps), {**tags, "vastu_kosh": kosh}, [{"roman": t} for t in texts], sirf={n}, haalatein=drawn or {})
            if bad:
                entries, why = [], [*why, *bad]
        if entries:
            lines[str(n)] = entries
        if why:
            baaki[n] = why
    used = {e.get(k) for es in lines.values() for e in es for k in ("par", "tak", "se", "chamke", "aaye", "jaaye")} | {x for es in lines.values() for e in es for x in [*(e.get("raah") or []), *(e.get("teer") or [])]}
    return {"lines": lines, "baaki": baaki, "jagah": {d: mine for d, names in w.jagahein.items() if (mine := {n: v for n, v in names.items() if n in used})}}


def naam_do(karo: dict, tags: dict, maps: dict, texts: list) -> dict:
    """The lines of the form (``karo``: {line: its entries}) with the names of what no one knows by sight: a cell, a part of one, a large molecule that is painted there has its name pinned to it on the word on which the voice says it, and for that line (F-0a, TG-87: no name
    before its word). Nothing is added where the line has words of its own by that thing, nor again within five lines, and never more than two."""
    rows, kosh = {int(r.get("n") or 0): r for r in tags.get("lines") or []}, {norm(v.get("naam")): v for v in tags.get("vastu_kosh") or []}
    worlds, out, kab = {norm(k): v for k, v in (maps.get("worlds") or {}).items()}, dict(karo), {}      # kab: the line on which it last had its name
    naye = sorted((str(v.get("naam")) for v in kosh.values() if str(v.get("scale")) in ANJAANI), key=len, reverse=True)
    for n in sorted(int(k) for k in karo if str(k).isdigit()):
        es, here = karo[str(n)], norm((rows.get(n) or {}).get("duniya"))
        w = worlds.get(here) or {}
        if not isinstance(es, list) or not es or not 0 < n <= len(texts) or not w.get("at") or w.get("vastu"):
            continue
        bole = [x for x in naye if re.search(rf"(?<!\w){re.escape(norm(x))}s?(?!\w)", norm(texts[n - 1]))]
        likhe = [(norm(e[k]), tasveer_karo.kahan(w, e.get("par")) if e.get("par") else []) for e in es for k in ("likho", "bada", "bole", "soch", "paimana") if isinstance(e.get(k), str)]
        kab.update({norm(x): n for x in bole if any(re.search(rf"(?<!\w){re.escape(norm(x))}(?!\w)", words) for words, at in likhe if at or words == norm(x))})      # its own words name it here (not a gauge's: "Enzymes ka kaam" says of none which it is)
        more = []
        for naam in bole:
            at, key = tasveer_karo.kahan(w, naam), norm(naam)
            if not at or not part_of(w, naam) and tasveer_karo.kya(naam, kosh, w)[0] or tasveer_karo.JAGAH_BADI.search(naam) or key in here or len(naam) > 24:
                continue
            if n - kab.get(key, -99) <= 5 or len(more) > 1 or any(q and abs(q[0] - at[0]) < 12 and abs(q[1] - at[1]) < 12 for _, q in likhe):
                continue
            more.append({"likho": naam, "par": naam, "pin": 1})
            kab[key] = n
        if more:
            out[str(n)] = [*es, *more]
    return out
