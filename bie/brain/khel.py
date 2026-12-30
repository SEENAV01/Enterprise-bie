"""Part 6, step 5: the section's revision game (khel), on the section's own film picture (Navin, 12 December 2026).

Navin's verdict on Claude's demo v2 of 11.6 ("excellent work buddy I feel everything is fine", 21:01) and his choice at
21:09 ("Pehle game, phir kitabein"): BIE makes the same kind of game itself. The demo is the target, never copied: a game
is a *form* (``bie.khel/1``) that a brain writes from the section's book text, script and film maps, that this module
checks, voices and turns into one self-contained page played by the khel player (``bie/brain/khel/``).

What a game is (the demo's lessons, kept as rules here):
- every protein or thing with a part in the process is a character with a face; it wakes at its turn and says its NCERT
  line on a card (``book``: the exact words, checked against the book), while its own voice says the meaning in Hinglish;
- the child decides before the world moves: no process move without a question since the last one (a move the form
  marks ``auto`` says why);
- every wrong choice has its own reason (a drag's wrong thing, a choice's wrong option), and every question a hint;
  help is a ladder (hint, a shown example, the same question changed), and own answers count more;
- "why" questions at the main causal turns; round 1 with names and book lines, round 2 from memory with a "what if",
  round 3 mirrored; a final challenge with no help (order, directions, the book's own sentence with a word missing, a
  what-if), whose mistakes come first next time;
- the counts on screen are the form's own: beads are taken, carried and dropped, never made from nothing.

``problems(form, book_text)`` names everything wrong exactly; ``build(form, out_html, ...)`` writes the page.
``naya(form)`` lists the lines the maker marked as its own (a fact, an example or a reason that is not in the heading's
script or book: Navin, 14 December 2026, "game jaise sochta hai ab waise bnta rahe, game se nikli baatein bhi script mein
add ho jaayein"); BIE's code registers check each (seconds, no AI) and ``naya_record`` writes them for the heading's
script record and its living notes, which come last (script, film, game, notes).
"""
from __future__ import annotations

import base64
import json
import re
import unicodedata
from pathlib import Path

SCHEMA = "bie.khel/1"
HERE = Path(__file__).resolve().parent
PLAYER = HERE / "khel"
KIT = HERE / "molecule_kit.json"
ASKS = ("drag", "choose", "multi", "predict", "arrow", "gate", "basket")
# how a question is played (its "as"; Navin, 13 December 2026: gulel, bandook, and more): the same question, the same
# answers, another mechanism in the player (bie/brain/khel/khel_mech.js)
STYLES = {"drag": ("sling", "launcher", "conveyor"), "basket": ("catch", "balance"), "gate": ("switch",),
          "choose": ("debate", "sachjhooth", "sling", "launcher", "conveyor"),
          # Navin, 14 December 2026: "mechanism ke questions abhi bhi bahut kam hai": a tick question whose options are
          # things is caught as they float past; one whose options are statements is marked true or false
          "multi": ("catch", "sachjhooth")}
TWISTS = ("raat", "ghadi")                 # a round's twist besides the rounds' own (names gone, the mirrored world)
CHALLENGE_STYLES = ("plain", "boss", "tez")
BOOK_STYLES = ("card", "speech")
# no line, label or title names the book (Navin, 13 December 2026: "Never mention book name when explaining something")
BOOK_NAME = re.compile(r"\bbook\b|\bncert\b|\btextbook|\bkitaab|\bkitab\b|किताब|पुस्तक", re.I)
ACTS = {"wake": ("place",), "light": ("place",), "hop": ("to",), "bring": ("thing", "to"), "split": ("thing", "at"),
        "carry": ("carrier", "to"), "join": ("at",), "flow": ("n", "from", "via", "to"), "leak": ("at", "n", "from", "to"),
        "seal": ("at", "thing"), "cam": ()}
MOVES = set(ACTS) - {"cam", "light"}
# rule D1-06 (bie/brain/rulebook/visual_verbs.json): caution and fact-check words live in the records, never on screen
OFF_SCREEN = ("मान लीजिए", "maan lijiye", "illustrative", "the source does not say", "source nahi kehta")
# the game's own voices, added to BIE's character voices the way bie.brain.studio_voice adds them (Kokoro, free)
VOICES = {
    "deep": {"en": ("am_michael", "en-us"), "hi": ("hm_omega", "hi"), "pitch": 0.97, "speed": 1.0},
    "bright": {"en": ("af_sky", "en-us"), "hi": ("hf_beta", "hi"), "pitch": 1.12, "speed": 1.06},
    "quick": {"en": ("am_puck", "en-us"), "hi": ("hm_psi", "hi"), "pitch": 1.0, "speed": 1.1},
    "low": {"en": ("am_onyx", "en-us"), "hi": ("hm_omega", "hi"), "pitch": 0.88, "speed": 1.0},
    "warm": {"en": ("af_bella", "en-us"), "hi": ("hf_alpha", "hi"), "pitch": 0.96, "speed": 1.0},
    "calm": {"en": ("af_nova", "en-us"), "hi": ("hf_beta", "hi"), "pitch": 0.92, "speed": 1.0},
    "big": {"en": ("am_fenrir", "en-us"), "hi": ("hm_omega", "hi"), "pitch": 0.8, "speed": 0.95},
}


def norm(s: str) -> str:
    """Book text and a quoted line compared as words: PDF hyphen breaks, quotes, spaces and super/subscripts do not
    count, and "x + y" is "x+y" either way."""
    s = unicodedata.normalize("NFKC", str(s or ""))
    s = re.sub(r"-\s*\n\s*", "", s)
    s = re.sub(r"[\u2018\u2019\u201c\u201d'\"`]", "", s)
    s = s.replace("−", "-").replace("–", "-").replace("—", "-")
    s = re.sub(r"[ \t]*\+[ \t]*", "+", s)   # within a line only: a label's "+" at a line end is not glued to the next line
    s = re.sub(r"\s+", " ", s).strip().lower()
    return s


def _words(s: str) -> list:
    """Words without inner hyphens ("energy-packed" broken at a line end reads "energypacked"), the books' misprints
    read as the register's right forms (``bie.brain.naam.MISPRINTS``)."""
    from .naam import MISPRINTS
    out = []
    for w in re.findall(r"[a-z0-9+\-]+", norm(s)):
        w = w.replace("-", "") if len(w) > 2 else w
        if w:
            out.append(MISPRINTS.get(w, (w,))[0].lower() if w in MISPRINTS else w)
    return out


def _find(q: list, b: list, start: int = 0):
    """Where the words q occur in b in order, from ``start``: figure labels printed in the middle of a sentence may sit
    between them (at most 10 stray words in a gap, 24 in all). Returns the index after the last word, or -1."""
    for i in range(start, len(b)):
        if b[i] != q[0]:
            continue
        j, k, gap, stray = i + 1, 1, 0, 0
        while j < len(b) and k < len(q):
            if b[j] == q[k]:
                k, gap = k + 1, 0
            else:
                gap, stray = gap + 1, stray + 1
                if gap > 10 or stray > 24:
                    break
            j += 1
        if k == len(q):
            return j
    return -1


def in_book(quote: str, book_text: str) -> bool:
    """True when the quote is the book's words: each part between elision marks (… or ...) found in order."""
    b = _words(book_text)
    parts = [_words(p) for p in re.split(r"\u2026|\.\.\.", unicodedata.normalize("NFC", str(quote or "")))]
    parts = [p for p in parts if p]
    if not parts:
        return False
    at = 0
    for p in parts:
        at = _find(p, b, at)
        if at < 0:
            return False
    return True


def _line_refs(form: dict) -> list:
    """Every (where, line id) the form uses."""
    out = []
    for r in form.get("rounds") or []:
        for i in r.get("intro") or []:
            out.append((f"round {r.get('n')} intro", i))
    for n, b in enumerate(form.get("beats") or []):
        where = f"beat {n + 1}"
        for k in ("say", "book", "eq", "q", "hint", "demo", "target"):
            if b.get(k):
                out.append((f"{where} {k}", b[k]))
        if b.get("judge"):
            out += [(f"{where} judge ok", b.get("ok")), (f"{where} judge no", b.get("no"))]
        for k, v in (b.get("wrong") or {}).items():
            out.append((f"{where} wrong {k}", v))
        for k, v in (b.get("decoys") or {}).items():
            out.append((f"{where} decoy {k}", v))
        for k, v in (b.get("missing") or {}).items():
            out.append((f"{where} missing {k}", v))
        for k, v in (b.get("extra") or {}).items():
            out.append((f"{where} extra {k}", v))
        for o in b.get("options") or []:
            if o.get("x"):
                out.append((f"{where} option {o.get('id')}", o["x"]))
    for q in form.get("challenge") or []:
        for k in ("line", "after"):
            if q.get(k):
                out.append((f"challenge {q.get('key')} {k}", q[k]))
    return out


def _game_terms(form: dict) -> set:
    """The words that name the game's own things: its terms, its things' labels and its kit's molecules."""
    names = {t[0] for t in form.get("terms") or [] if isinstance(t, (list, tuple)) and t}
    names |= {str(v.get("label")) for v in (form.get("things") or {}).values() if isinstance(v, dict) and v.get("label")}
    names |= set(((form.get("kit") or {}).get("molecules") or {}))
    return {n for n in names if len(n) >= 2}


def _lone_terms(question: str, options: list, form: dict) -> list:
    """The game's terms that the question says and only its right options repeat (the right option can be picked
    from the words alone). A term counts where it stands as a word of its own (PEP, not the PEP of PEPcase)."""
    def has(text, term):
        return re.search(r"(?<![\w])" + re.escape(term) + r"(?![\w])", text or "") is not None
    right = [o.get("t") or "" for o in options if o.get("ok")]
    wrong = [o.get("t") or "" for o in options if not o.get("ok")]
    if not right or not wrong:
        return []
    return sorted(t for t in _game_terms(form) if has(question, t) and any(has(r, t) for r in right)
                  and not any(has(w, t) for w in wrong))


def _places(form: dict) -> set:
    w = form.get("world") or {}
    pair = w.get("pair") or {}
    return set(w.get("places") or {}) | set(w.get("regions") or {}) | set((pair.get("spots") or {}))


# Navin's card after the second AI review (13 December 2026): "Jawab na batana" (a question or hint must not hand over
# its answer) and "Challenge sikhaya hua hi" (the challenge asks only what the play taught, each item with three
# options at least). Words are compared as content words: small words dropped, a plural "s" dropped, CO₂ read as co2.
_STOP = set("""the a an of in on to and or is are was were be been it its this that these those what which who whom how
why where when for by with from at as into out up down not no all any one two three only just so then than more less
our your my me we but you they them their he she his her do does did make makes made get gets go goes going here
there each every same other some own very too also can will would""".split())
_SUB = str.maketrans("₀₁₂₃₄₅₆₇₈₉⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻", "01234567890123456789  ")


def _cw(s) -> list:
    """Content words, in order."""
    s = unicodedata.normalize("NFKC", str(s or "")).translate(_SUB).lower()
    out = []
    for w in re.findall(r"[a-z]+|[0-9]+", s):
        if w in _STOP or (len(w) < 3 and not w.isdigit()):
            continue
        out.append(w[:-1] if len(w) > 4 and w.endswith("s") and not w.endswith("ss") else w)
    return out


def _says_name(text, names) -> bool:
    """True when the text says one of the names whole ("PS I" is not said by "PS II" or by "I")."""
    t = " " + " ".join(re.findall(r"[a-z]+|[0-9]+", unicodedata.normalize("NFKC", str(text or "")).translate(_SUB).lower())) + " "
    for n in names:
        w = re.findall(r"[a-z]+|[0-9]+", unicodedata.normalize("NFKC", str(n or "")).translate(_SUB).lower())
        if w and " " + " ".join(w) + " " in t:
            return True
    return False


def _giveaways(form: dict) -> list:
    """Questions and hints that hand over the answer, and questions that ask what the game has just said (kh2 and kh3,
    13 December 2026: "PS I needs its own light. Drag the sunlight to it."; "Why did I have to stop?" right after the
    board said "no RuBP is left to hold it")."""
    P, lines, world = [], form.get("lines") or {}, form.get("world") or {}
    places, things = world.get("places") or {}, form.get("things") or {}
    said = lambda lid: str((lines.get(lid) or {}).get("en") or "") if isinstance(lid, str) else ""
    # a place by its name, or a name with a number in it (P680); a looser alias ("ATP synthase") may name a whole
    pnames = lambda pl: [places.get(pl, {}).get("name")] + [a for a in places.get(pl, {}).get("aliases") or [] if re.search(r"\d", a)]
    tnames = lambda t: [(things.get(t) or {}).get("label"), (things.get(t) or {}).get("what")]
    ns = [r.get("n") for r in form.get("rounds") or []]
    for i, b in enumerate(form.get("beats") or []):
        kind, where = b.get("ask"), f"beat {i + 1} ({b.get('key')})"
        texts = (("question", said(b.get("q"))), ("hint", said(b.get("hint"))))
        if kind in ("choose", "multi"):
            opts = b.get("options") or []
            wrong = {w for o in opts if not o.get("ok") for w in _cw(o.get("t"))}
            for o in opts:
                own = sorted(set(_cw(o.get("t"))) - wrong) if o.get("ok") else []
                for part, text in texts:
                    if own and set(own) <= set(_cw(text)):
                        P.append(f"{where}: the {part} already says the right option's own words {own} ({o.get('t')!r}); "
                                 "it may point the way, never hand over the answer")
            # GPT-6.3 Astra's review for Navin (15 December 2026): "Which enzyme fixes HCO₃⁻ onto PEP?" is answered from
            # the words alone when only the right option says PEP; the passed 11.8 game kept a wrong one that says it
            # too ("PEP itself")
            for term in _lone_terms(said(b.get("q")), opts, form):
                P.append(f"{where}: only the right option repeats the question's {term!r}, so it can be picked from the "
                         f"words alone; let a wrong option say {term!r} too, or ask without it")
        elif kind == "drag":
            right, wrong = b.get("right") or [], b.get("wrong") or {}
            rp, rt = {pl for _, pl in right}, {t for t, _ in right}
            wp = {k.split("@", 1)[1] for k in wrong if "@" in k} - rp
            wt = set(b.get("tray") or []) - rt
            for part, text in texts:
                if wp and any(_says_name(text, pnames(p)) for p in rp) and not any(_says_name(text, pnames(p)) for p in wp):
                    P.append(f"{where}: the {part} names the right place {sorted(rp)} and no wrong one; the child "
                             "must find where it goes")
                if wt and any(_says_name(text, tnames(t)) for t in rt) and not any(_says_name(text, tnames(t)) for t in wt):
                    P.append(f"{where}: the {part} names the right thing {sorted(rt)} and no other in the tray; the "
                             "child must find what goes")
    # a choose or multi question whose right answer the game said since the last question (every right option, for multi)
    for n in ns:
        heard = []
        for i, b in enumerate(form.get("beats") or []):
            if b.get("rounds") and n not in b["rounds"]:
                continue
            if b.get("ask") in ("choose", "multi"):
                opts = b.get("options") or []
                wrong = {w for o in opts if not o.get("ok") for w in _cw(o.get("t"))}
                h = {w[:5] for text in heard for w in _cw(text)}
                owns = [sorted(set(_cw(o.get("t"))) - wrong) for o in opts if o.get("ok")]
                if owns and all(own and all(w[:5] in h for w in own) for own in owns):
                    P.append(f"beat {i + 1} ({b.get('key')}, round {n}): asks what the game has just said "
                             f"({', '.join(' '.join(o) for o in owns)}); ask something the child must recall")
            if b.get("ask"):
                heard = []
                continue
            heard += [said(b.get(k)) for k in ("say", "book", "eq", "target") if b.get(k)]
            if b.get("judge"):
                heard += [said(b.get("ok")), said(b.get("no"))]
    return P


def _challenge_taught(form: dict) -> list:
    """The challenge asks only what the play taught: a pick's answer is said in the play (a what-if is reasoned, not
    recalled), a blank's words around the gap were on a book card in the play, and every item has three options at
    least (kh2 asked "ketose", kh3 the mitochondria's "intermembrane space", neither said in the play; two options are
    a coin toss)."""
    P, lines, world = [], form.get("lines") or {}, form.get("world") or {}
    said = lambda lid: str((lines.get(lid) or {}).get("en") or "") if isinstance(lid, str) else ""
    heard = set()
    for where, lid in _line_refs(form):
        if not where.startswith("challenge"):
            heard |= set(_cw(said(lid)))
    for b in form.get("beats") or []:
        for o in b.get("options") or []:
            heard |= set(_cw(o.get("t")))
    for p in (world.get("places") or {}).values():
        heard |= set(_cw(p.get("name"))) | {w for a in p.get("aliases") or [] for w in _cw(a)}
    for t in (form.get("things") or {}).values():
        heard |= set(_cw(t.get("label"))) | set(_cw(t.get("what")))
    cards = [" ".join(_cw(said(b["book"]))) for b in form.get("beats") or [] if isinstance(b.get("book"), str)]
    for q in form.get("challenge") or []:
        t, w, o, a = q.get("t"), f"challenge {q.get('key')}", q.get("o") or [], q.get("a")
        if t not in ("pick", "blank") or not isinstance(a, int) or not 0 <= a < len(o):
            continue
        if len(o) < 3:
            P.append(f"{w}: {len(o)} options; a challenge item has three at least (two are a coin toss)")
        if t == "pick" and q.get("kind") != "what if":
            unheard = [x for x in _cw(o[a]) if x not in heard]
            if unheard:
                P.append(f"{w}: its answer {o[a]!r} is never said in the play ({', '.join(unheard)}); the challenge "
                         "asks what the play taught")
        if t == "blank":
            before, ans = _cw((q.get("p") or "").split("____")[0]), _cw(o[a])
            words = _cw((q.get("p") or "").replace("____", o[a]))
            near = " ".join(words[max(0, len(before) - 4):len(before) + len(ans) + 4])
            if near and not any(near in c for c in cards):
                P.append(f"{w}: the book's words around its gap ({near!r}) are on no book card in the play; a blank is "
                         "a card the child has seen, with one word gone")
    return P


def _simulate(form: dict, n: int, problems: list):
    """Counts through one round: what an act takes must be there."""
    c = dict(form.get("counts") or {})
    def take(region, k, where):
        if region not in c:
            problems.append(f"{where}: region {region!r} has no count (counts: {sorted(c)})")
            return
        if c[region] < k:
            problems.append(f"{where}: takes {k} from {region} but round {n} has only {c[region]} there")
        c[region] = max(0, c[region] - k)
    def give(region, k, where):
        if region not in c:
            problems.append(f"{where}: region {region!r} has no count (counts: {sorted(c)})")
            return
        c[region] += k
    for i, b in enumerate(form.get("beats") or []):
        if b.get("rounds") and n not in b["rounds"]:
            continue
        for a in b.get("do") or []:
            name, arg = next(iter(a.items()))
            where = f"beat {i + 1} {name} (round {n})"
            if name == "split":
                for o in arg.get("out") or []:
                    give(o.get("to"), int(o.get("n") or 0), where)
            elif name == "carry" and arg.get("take"):
                take(arg["take"].get("from"), int(arg["take"].get("n") or 0), where)
                if arg.get("drop"):
                    give(arg["drop"], int(arg["take"].get("n") or 0), where)
            elif name == "join" and arg.get("take"):
                take(arg["take"].get("from"), int(arg["take"].get("n") or 0), where)
            elif name in ("flow", "leak"):
                take(arg.get("from"), int(arg.get("n") or 0), where)
                give(arg.get("to"), int(arg.get("n") or 0), where)
    return c


def naya_faults(text: str) -> list:
    """What BIE's code registers say about a fact the maker wrote itself: a known book error, a dated fact, a
    misconception, a confused term, a misprint, a number or unit slip (``naam``, ``taaza``, ``tathya``, ``ank``). Code
    only: seconds, no AI (Navin, 14 December 2026: no AI time for this)."""
    from bie.brain import ank, naam, taaza, tathya
    out = []
    for f in naam.check(text) + taaza.check(text) + tathya.check(text) + ank.check(text, formulas=False):
        out.append(f"{f.get('kind', '?')}: {str(f.get('says', ''))[:60]!r}: {str(f.get('why', ''))[:160]}")
    return out


def naya(form: dict) -> list:
    """The lines the maker marked as its own (``"naya": true``), in the form's order: [{"id", "who", "en"}]."""
    return [{"id": lid, "who": L.get("who", ""), "en": L.get("en", "")}
            for lid, L in (form.get("lines") or {}).items() if L.get("naya")]


def naya_record(form: dict, heading: str = "") -> str:
    """The game's own new facts as a page for the heading's script record and its living notes: each line, who says
    it, and that BIE's code registers found nothing in it (a game with a fault there does not pass its check)."""
    got = naya(form)
    head = f"# The game's own facts{(' — ' + heading) if heading else ''}\n\n"
    if not got:
        return head + "The game added nothing of its own: every line is the heading's script or book.\n"
    body = "\n".join(f"- `{x['id']}` ({x['who']}): {x['en']}" for x in got)
    return (head + "Facts, examples and reasons the game's maker wrote that are not in the heading's script or book. "
            "BIE's code registers checked each (no AI). They go into the heading's script record, for a later version of "
            "the heading, and into its living notes, which are made last (script, film, game, notes).\n\n" + body + "\n")


def problems(form: dict, book_text: str | None = None, *, voice_text: bool = True) -> list:
    """Everything wrong with a game form, each named exactly so the writer can fix it without guessing. With
    ``voice_text=False`` a line's Hinglish and Devanagari may still be empty (BIE's language step writes them)."""
    P = []
    if form.get("schema") != SCHEMA:
        P.append(f"schema must be {SCHEMA!r}")
    for k in ("id", "title", "world", "cast", "lines", "rounds", "beats"):
        if not form.get(k):
            P.append(f"{k} is missing or empty")
    if P:
        return P
    lines, cast, world = form["lines"], form["cast"], form["world"]
    places, things = _places(form), set(form.get("things") or {})
    pair = (world.get("pair") or {}).get("id")
    faces = set(world.get("faces") or {}) | set(form.get("thing_faces") or {}) | ({pair} if pair else set())
    faces |= {p.get("who", k) for k, p in (world.get("parts") or {}).items() if p.get("face")}
    # lines: a speaker that exists and has a face; English on screen, Hinglish meaning, Devanagari for the voice
    for lid, L in lines.items():
        who = L.get("who")
        if who not in cast:
            P.append(f"line {lid}: speaker {who!r} is not in cast")
        elif who not in faces:
            P.append(f"line {lid}: speaker {who!r} has no face on the picture (world.faces, a carrier's face, thing_faces or the pair)")
        for k in ("en", "hi", "dev") if voice_text else ("en",):
            if not str(L.get(k) or "").strip():
                P.append(f"line {lid}: {k} is empty")
        if L.get("dev") and not re.search(r"[ऀ-ॿ]", L["dev"]):
            P.append(f"line {lid}: dev must be written in Devanagari (it is what the voice says)")
        text = " ".join(str(L.get(k) or "") for k in ("en", "hi", "dev")).lower()
        for w in OFF_SCREEN:
            if w.lower() in text:
                P.append(f"line {lid}: {w!r} is a caution word; it belongs in the records, not on the screen (D1-06)")
        if L.get("book"):
            if book_text is not None and not in_book(L["en"], book_text):
                P.append(f"line {lid}: book line is not the book's words: {L['en'][:90]!r}")
        elif len(L.get("en") or "") > 190:
            P.append(f"line {lid}: {len(L['en'])} characters is too long for a bubble (190 at most; a book line goes on a card)")
        if L.get("naya"):
            if L.get("book"):
                P.append(f"line {lid}: a book line is the book's own sentence, so it cannot be naya (the maker's own)")
            for f in naya_faults(L.get("en") or ""):
                P.append(f"line {lid} (naya): {f}")
        if not L.get("book") and BOOK_NAME.search(text):
            P.append(f"line {lid}: names the book ({BOOK_NAME.search(text).group(0)!r}); the character says it in its own words, "
                     "never \"the book says\" (Navin, 13 December 2026)")
    card = form.get("title_card") or {}
    for k in ("kicker", "text", "note"):
        if BOOK_NAME.search(str(card.get(k) or "")):
            P.append(f"title_card.{k}: names the book ({BOOK_NAME.search(str(card[k])).group(0)!r}); no label names it")
    if form.get("book_style") not in (None, *BOOK_STYLES):
        P.append(f"book_style {form.get('book_style')!r}: one of {', '.join(BOOK_STYLES)}")
    for where, lid in _line_refs(form):
        if lid not in lines:
            P.append(f"{where}: line {lid!r} does not exist")
    # rounds
    ns = [r.get("n") for r in form["rounds"]]
    if len(set(ns)) != len(ns):
        P.append(f"rounds: numbers repeat ({ns})")
    if not any(r.get("names") for r in form["rounds"]):
        P.append("rounds: the first round must show the names (names: true)")
    if not any(r.get("mirror") for r in form["rounds"]):
        P.append("rounds: one round should change the world (mirror: true) so answers are not remembered by place")
    for r in form["rounds"]:
        if r.get("twist") not in (None, *TWISTS):
            P.append(f"round {r.get('n')}: twist {r.get('twist')!r} is not one of {', '.join(TWISTS)}")
    if form.get("challenge_style") not in (None, *CHALLENGE_STYLES):
        P.append(f"challenge_style {form.get('challenge_style')!r}: one of {', '.join(CHALLENGE_STYLES)}")
    for q in form.get("challenge") or []:
        if q.get("as") not in (None, "domino", "factory") or (q.get("as") in ("domino", "factory") and q.get("t") != "order"):
            P.append(f"challenge {q.get('key')}: as {q.get('as')!r} (only an order can be a domino or a factory line)")
    # beats
    asks_by_round = {n: [] for n in ns}
    for i, b in enumerate(form["beats"]):
        where = f"beat {i + 1}"
        kind = b.get("ask")
        for n in (b.get("rounds") or ns):
            if n not in ns:
                P.append(f"{where}: round {n} does not exist")
        if b.get("do"):
            for a in b["do"]:
                if not isinstance(a, dict) or len(a) != 1:
                    P.append(f"{where}: each act is one {{name: args}} object")
                    continue
                name, arg = next(iter(a.items()))
                if name not in ACTS:
                    P.append(f"{where}: unknown act {name!r} (acts: {', '.join(ACTS)})")
                    continue
                if name == "cam":
                    if arg not in (world.get("cams") or {}) and arg != "all":
                        P.append(f"{where}: camera {arg!r} is not in world.cams")
                    continue
                for req in ACTS[name]:
                    if req not in (arg or {}):
                        P.append(f"{where}: {name} needs {req!r}")
                for k in ("place", "to", "at", "via", "from", "drop", "rider_to"):
                    v = (arg or {}).get(k)
                    if isinstance(v, str) and v not in places:
                        P.append(f"{where}: {name}.{k} {v!r} is not a place, region or pair spot")
                for k in ("thing",):
                    v = (arg or {}).get(k)
                    if v and v not in things:
                        P.append(f"{where}: {name}.{k} {v!r} is not in things")
                if name == "carry" and arg.get("carrier") not in (world.get("parts") or {}):
                    P.append(f"{where}: carry.carrier {arg.get('carrier')!r} is not a part of the world")
                if name in ("flow", "leak") and arg.get("turn") and arg["turn"] not in (world.get("parts") or {}):
                    P.append(f"{where}: {name}.turn {arg['turn']!r} is not a part of the world")
                if isinstance(arg, dict) and "eq" in arg:
                    if name not in ("join", "split"):
                        P.append(f"{where}: only a join or a split shows a reaction (eq)")
                    P += [f"{where}: {name}.eq: {x}" for x in reaction_problems(arg["eq"])]
        if not kind:
            continue
        if kind not in ASKS:
            P.append(f"{where}: unknown question kind {kind!r} (kinds: {', '.join(ASKS)})")
            continue
        style = b.get("as")
        styles = ({style} | set((b.get("as_by_round") or {}).values())) - {None, kind}
        for st in sorted(styles):
            if st not in STYLES.get(kind, ()):
                P.append(f"{where} ({b.get('key')}): a {kind} cannot be played as {st!r} (it can be: "
                         f"{', '.join(STYLES.get(kind, ())) or 'only itself'})")
        if styles & {"sling", "launcher", "conveyor"}:
            if kind == "choose" and not (b.get("right") and b.get("tray")):
                P.append(f"{where} ({b.get('key')}): a choose question played as a delivery needs right and tray (BIE's "
                         "code writes them when every option is a thing)")
            for it, _ in b.get("right") or []:
                if it != "sun" and it not in things:
                    P.append(f"{where} ({b.get('key')}): a sling, launcher or conveyor sends things; {it!r} is not in things")
        if "conveyor" in styles and len({t for _, t in b.get("right") or []}) != 1:
            P.append(f"{where} ({b.get('key')}): a conveyor sends to one place; right names {len({t for _, t in b.get('right') or []})}")
        if kind == "multi" and "catch" in styles:
            if not (b.get("need") and b.get("tray")):
                P.append(f"{where} ({b.get('key')}): a tick question caught as things float needs need and tray (BIE's "
                         "code writes them when every option is a thing)")
            for it in (b.get("tray") or []):
                if it not in things:
                    P.append(f"{where} ({b.get('key')}): a catch floats things; {it!r} is not in things")
        # what makes a way teach (Navin, 14 December 2026, 13:09): a debate's proof is one of the book's own sentences;
        # a false statement's fix swaps one of its words for the right one
        if b.get("proof") is not None and not (b["proof"] in form.get("lines", {}) and form["lines"][b["proof"]].get("book")):
            P.append(f"{where} ({b.get('key')}): proof {b['proof']!r} must be a book line (the sentence that settles it)")
        for o in b.get("options") or []:
            fx = o.get("fix")
            if fx is None:
                continue
            if o.get("ok") or not isinstance(fx, dict) or not fx.get("word") or not fx.get("right") \
                    or not isinstance(fx.get("wrong"), list) or not fx["wrong"]:
                P.append(f"{where} ({b.get('key')}): fix goes on a wrong option as {{word, right, wrong: [...]}}")
            elif fx["word"] not in (o.get("t") or ""):
                P.append(f"{where} ({b.get('key')}): fix.word {fx['word']!r} is not in its option {o.get('t')!r}")
        if styles & {"debate", "sachjhooth"} and len([o for o in b.get("options") or [] if not o.get("ok")]) < 1:
            P.append(f"{where} ({b.get('key')}): a debate or true-false needs a wrong option")
        if "switch" in styles and b.get("from") is None:
            P.append(f"{where} ({b.get('key')}): a switch needs from (where its track starts: a place, region or [x, y])")
        if "switch" in styles and b.get("token") and b["token"] not in things:
            P.append(f"{where} ({b.get('key')}): switch token {b['token']!r} is not in things")
        for k in ("key", "label", "q"):
            if not b.get(k):
                P.append(f"{where}: a question needs {k!r}")
        if kind != "predict" and not b.get("hint"):
            P.append(f"{where} ({b.get('key')}): every question needs a hint line")
        # Navin's blind A/B of 13 December 2026: the demo's hint was often its wrong answer's line, or the question, said
        # again; help climbs (a wrong answer says why it is wrong, the hint helps a step further), it does not repeat
        hint = b.get("hint")
        if hint:
            said = lambda lid: " ".join(str((lines.get(lid) or {}).get("en") or "").lower().split()) if isinstance(lid, str) else ""
            if hint == b.get("q") or (said(hint) and said(hint) == said(b.get("q"))):
                P.append(f"{where} ({b.get('key')}): the hint {hint!r} is the question said again; a hint helps a step further")
            wrong_lines = [o.get("x") for o in b.get("options") or [] if not o.get("ok")]
            for k in ("wrong", "decoys", "missing", "extra"):
                wrong_lines += list((b.get(k) or {}).values())
            if any(w == hint or (said(w) and said(w) == said(hint)) for w in wrong_lines if w):
                P.append(f"{where} ({b.get('key')}): the hint {hint!r} is also a wrong answer's line; a wrong answer says why it is wrong, the hint helps a step further")
        for n in (b.get("rounds") or ns):
            asks_by_round.setdefault(n, []).append(b.get("key"))
        if kind == "drag":
            right = b.get("right") or []
            if not right:
                P.append(f"{where} ({b.get('key')}): a drag needs right: [[thing, place], ...]")
            for it, tg in right:
                if tg not in places:
                    P.append(f"{where} ({b.get('key')}): right place {tg!r} is not a place")
            wrong = b.get("wrong") or {}
            ok_items = {it for it, _ in right}
            for it in b.get("tray") or []:
                if it not in things:
                    P.append(f"{where} ({b.get('key')}): tray thing {it!r} is not in things")
                elif it not in ok_items and not (it in wrong or any(k.startswith(it + "@") for k in wrong)):
                    P.append(f"{where} ({b.get('key')}): wrong thing {it!r} needs its own reason in wrong")
            if not wrong:
                P.append(f"{where} ({b.get('key')}): a drag needs wrong lines (a wrong place or thing says why)")
            for k in wrong:
                tg = k.split("@", 1)[1] if "@" in k else None
                if tg and tg not in places:
                    P.append(f"{where} ({b.get('key')}): wrong key {k!r} names an unknown place")
        elif kind in ("choose", "multi", "predict"):
            opts = b.get("options") or []
            if len(opts) < 2:
                P.append(f"{where} ({b.get('key')}): at least two options")
            oks = [o for o in opts if o.get("ok")]
            if kind == "multi" and not oks:
                P.append(f"{where} ({b.get('key')}): a multi question needs at least one right option")
            if kind in ("choose", "predict") and len(oks) != 1:
                P.append(f"{where} ({b.get('key')}): exactly one right option ({len(oks)} now)")
            if kind == "choose":
                for o in opts:
                    if not o.get("ok") and not o.get("x"):
                        P.append(f"{where} ({b.get('key')}): wrong option {o.get('t')!r} needs its own reason (x)")
            if kind in ("choose", "multi"):
                # Navin's blind A/B of 13 December 2026: the demo's "why" questions answered every wrong option with one
                # "Not quite. One more try."; BIE's game gave each its own reason, and that is what teaches
                xs = [o.get("x") for o in opts if not o.get("ok") and o.get("x")]
                for x in sorted({x for x in xs if xs.count(x) > 1}):
                    P.append(f"{where} ({b.get('key')}): wrong options share one reason ({x!r}); each wrong option says why it is wrong")
            if b.get("why") and kind != "choose":
                P.append(f"{where} ({b.get('key')}): a why question is a choose question")
        elif kind in ("arrow", "gate"):
            pads = {p.get("id") for p in b.get("pads") or []}
            for p in b.get("pads") or []:
                if not all(isinstance(p.get(k), (int, float)) for k in ("x", "y")):
                    P.append(f"{where} ({b.get('key')}): pad {p.get('id')!r} needs a place (at: a place, region or spot) or x and y")
            if len(pads) < 2:
                P.append(f"{where} ({b.get('key')}): at least two pads")
            right = b.get("right")
            if kind == "arrow" and (not isinstance(right, list) or len(right) != 2 or not set(right) <= pads):
                P.append(f"{where} ({b.get('key')}): an arrow's right is [from pad, to pad]")
            if kind == "gate":
                if right not in pads:
                    P.append(f"{where} ({b.get('key')}): a gate's right is one pad id")
                for p in pads - {right}:
                    if p not in (b.get("wrong") or {}):
                        P.append(f"{where} ({b.get('key')}): wrong gate {p!r} needs its own reason in wrong")
        elif kind == "basket":
            if b.get("at") not in places:
                P.append(f"{where} ({b.get('key')}): basket.at {b.get('at')!r} is not a place")
            need_n = b.get("need_n") or {}
            if "balance" in styles or need_n:
                if not need_n or not all(isinstance(v, int) and v >= 1 for v in need_n.values()):
                    P.append(f"{where} ({b.get('key')}): a balance needs need_n: {{thing: how many (1 or more)}}")
                for it in need_n:
                    if it not in (b.get("extra") or {}):
                        P.append(f"{where} ({b.get('key')}): extra {it!r} needs its own line (said when too many are put on)")
            need, tray = b.get("need") or list(need_n), b.get("tray") or []
            if not need or not set(need) <= set(tray):
                P.append(f"{where} ({b.get('key')}): need must be things from the tray")
            for it in tray:
                if it not in need and it not in (b.get("decoys") or {}):
                    P.append(f"{where} ({b.get('key')}): decoy {it!r} needs its own reason in decoys")
            for it in need:
                if it not in (b.get("missing") or {}):
                    P.append(f"{where} ({b.get('key')}): missing {it!r} needs its own line in missing")
    # the child decides before the world moves
    for n in ns:
        asked = False
        for i, b in enumerate(form["beats"]):
            if b.get("rounds") and n not in b["rounds"]:
                continue
            if b.get("ask"):
                asked = True
            moves = [next(iter(a)) for a in (b.get("do") or []) if isinstance(a, dict) and a]
            if any(m in MOVES for m in moves):
                if not asked and not b.get("auto"):
                    P.append(f"beat {i + 1} (round {n}): the world moves ({', '.join(moves)}) with no question since the last move; ask first, or mark the beat auto with a reason")
                if b.get("auto") and not str(b.get("why_auto") or "").strip():
                    P.append(f"beat {i + 1}: an auto move needs why_auto")
                asked = False
        _simulate(form, n, P)
    # a book card once a round: job kh2 (13 December 2026) showed "Regeneration of the CO₂ acceptor ... RuBP is crucial"
    # twice in round 2, once after the what-if and again after regeneration (found by the second AI reviewer)
    for n in ns:
        shown = {}
        for i, b in enumerate(form["beats"]):
            if not b.get("book") or (b.get("rounds") and n not in b["rounds"]):
                continue
            text = " ".join(str((lines.get(b["book"]) or {}).get("en") or b["book"]).lower().split())
            if text in shown:
                P.append(f"beat {i + 1} (round {n}): the same book card as beat {shown[text] + 1}; a book card is shown once a round")
            else:
                shown[text] = i
    # keys unique within a round; "why" questions at the causal turns
    for n, keys in asks_by_round.items():
        dup = {k for k in keys if keys.count(k) > 1}
        if dup:
            P.append(f"round {n}: question keys repeat: {sorted(dup)}")
    if not any(b.get("why") for b in form["beats"]):
        P.append("no why question: ask why at the main causal turns (why: true on a choose question)")
    # goals are made by acts
    outs = [v.get("out") for beat in form["beats"] for a in (beat.get("do") or []) if isinstance(a, dict)
            for v in a.values() if isinstance(v, dict)]
    made = {o.get("key") or o.get("label") for o in outs if isinstance(o, dict)}
    for g in form.get("goals") or []:
        if (g.get("key") or g.get("label")) not in made:
            P.append(f"goal {g.get('label')!r} is never made by an act's out")
    # the challenge: no help; a book blank is the book's own sentence
    keys = [q.get("key") for q in form.get("challenge") or []]
    if len(set(keys)) != len(keys):
        P.append("challenge: keys repeat")
    for q in form.get("challenge") or []:
        t, w = q.get("t"), f"challenge {q.get('key')}"
        if t == "order":
            if len(q.get("items") or []) < 3:
                P.append(f"{w}: order needs at least three items")
        elif t in ("pick", "blank"):
            o, a = q.get("o") or [], q.get("a")
            if len(o) < 2 or not isinstance(a, int) or not 0 <= a < len(o):
                P.append(f"{w}: needs options o and the right index a")
            if t == "blank":
                if "____" not in (q.get("p") or ""):
                    P.append(f"{w}: a blank sentence has ____ where the word goes")
                elif book_text is not None and o and isinstance(a, int) and 0 <= a < len(o) and not in_book(q["p"].replace("____", o[a]), book_text):
                    P.append(f"{w}: with the right word filled in, the sentence is not the book's: {q['p'][:80]!r}")
        else:
            P.append(f"{w}: unknown kind {t!r} (order, pick, blank)")
        if not q.get("label"):
            P.append(f"{w}: needs a label")
    P += _giveaways(form)
    P += _challenge_taught(form)
    return P


FORMULA = re.compile(r"([A-Z][a-z]?)(\d*)")
PARTICLES = {"H+": ({"H": 1}, 1), "e-": ({}, -1)}


def formula_count(formula: str) -> tuple[dict, int]:
    """A Hill formula as the kit writes it ("C21H29N7O17P3+", "HO4P-2"): its atoms and its charge."""
    m = re.fullmatch(r"(.*?)([+-])(\d*)", formula)
    body, charge = (m.group(1), int(m.group(3) or 1) * (1 if m.group(2) == "+" else -1)) if m else (formula, 0)
    atoms: dict = {}
    for el, n in FORMULA.findall(body):
        atoms[el] = atoms.get(el, 0) + int(n or 1)
    return atoms, charge


def reaction_problems(eq) -> list:
    """A reaction the game shows (a join's or split's ``eq``: {"left": [[n, kit molecule], ...], "right": [...]}) is
    written with the kit's formulas, which RDKit wrote from each structure, and must balance, atom by atom and in charge
    (Navin, 14 December 2026: "reactions ka text with their chemical formulae")."""
    kit = json.loads(KIT.read_text(encoding="utf-8"))["molecules"]
    if not isinstance(eq, dict) or not isinstance(eq.get("left"), list) or not isinstance(eq.get("right"), list) \
            or not eq["left"] or not eq["right"]:
        return ['needs {"left": [[n, molecule], ...], "right": [...]}']
    out, sums = [], []
    for side in ("left", "right"):
        atoms: dict = {}
        charge = 0
        for term in eq[side]:
            if not (isinstance(term, list) and len(term) == 2 and isinstance(term[0], int) and term[0] > 0):
                out.append(f"{side}: each term is [count, molecule], not {term!r}")
                continue
            n, k = term
            if k in PARTICLES:
                a, c = PARTICLES[k]
            elif (kit.get(k) or {}).get("formula"):
                a, c = formula_count(kit[k]["formula"])
            else:
                out.append(f"{side}: {k!r} is not a molecule of the kit with a formula")
                continue
            for el, x in a.items():
                atoms[el] = atoms.get(el, 0) + n * x
            charge += n * c
        sums.append((atoms, charge))
    if out:
        return out
    (la, lc), (ra, rc) = sums
    for el in sorted(set(la) | set(ra)):
        if la.get(el, 0) != ra.get(el, 0):
            out.append(f"does not balance: {el} {la.get(el, 0)} on the left, {ra.get(el, 0)} on the right")
    if lc != rc:
        out.append(f"does not balance: charge {lc:+d} on the left, {rc:+d} on the right")
    return out


def _data_uri(path: Path) -> str:
    mime = {".png": "image/png", ".webp": "image/webp", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".mp3": "audio/mpeg",
            ".svg": "image/svg+xml"}[path.suffix.lower()]
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()


def _kit_subset(form: dict) -> dict:
    kit = json.loads(KIT.read_text(encoding="utf-8"))
    want = {"H+", "e-", "O"} | {t.get("what") for t in (form.get("things") or {}).values() if t.get("what")} | \
        {r.get("bead") for r in ((form.get("world") or {}).get("regions") or {}).values() if r.get("bead")} | \
        {o.get("what") for b in form.get("beats") or [] for a in b.get("do") or [] if isinstance(a, dict)
         for v in a.values() if isinstance(v, dict) for o in (v.get("out") if isinstance(v.get("out"), list) else [])
         if isinstance(o, dict) and o.get("what")} | \
        {t[1] for b in form.get("beats") or [] for a in b.get("do") or [] if isinstance(a, dict)
         for v in a.values() if isinstance(v, dict) and isinstance(v.get("eq"), dict)
         for side in ("left", "right") for t in v["eq"].get(side) or [] if isinstance(t, list) and len(t) == 2}
    return {"elements": kit["elements"], "molecules": {k: v for k, v in kit["molecules"].items() if k in want}}


def _terms(form: dict) -> list:
    """Words marked on screen, and the place each one lights while it is spoken (round 1)."""
    w = form["world"]
    out = []
    for k, p in (w.get("places") or {}).items():
        for name in [p.get("name")] + list(p.get("aliases") or []):
            if name:
                out.append([name, k])
    for k, r in (w.get("regions") or {}).items():
        for name in [r.get("name")] + list(r.get("aliases") or []):
            if name:
                out.append([name, k])
                out.append([name.lower(), k])
    for k, t in (form.get("things") or {}).items():
        if t.get("label") and len(t["label"]) > 1:
            out.append([t["label"], None])
    out += [[t, None] for t in form.get("terms_extra") or []]
    seen, uniq = set(), []
    for t in out:
        if t[0] not in seen:
            seen.add(t[0])
            uniq.append(t)
    return uniq


def voice_key(form: dict, lid: str) -> str:
    """What a line's voice file says, in whose voice: a file made for other words is made again."""
    L = form["lines"][lid]
    return f"{(form['cast'].get(L['who']) or {}).get('voice') or 'deep'}|{L.get('dev') or ''}"


def stale_voices(form: dict, out_dir: Path) -> set:
    """The lines whose voice file is missing, or was made for other words (a line the review rewrote kept its old
    voice before: job kh2, 13 December 2026, rebuilt in 0.4 minutes)."""
    out = set()
    for lid in form["lines"]:
        f, said = out_dir / f"{lid}.mp3", out_dir / f"{lid}.said"
        if not f.exists() or not said.exists() or said.read_text(encoding="utf-8") != voice_key(form, lid):
            out.add(lid)
    return out


def voices(form: dict, out_dir: Path, *, fetch: bool = False, only: set | None = None) -> dict:
    """Every line in its speaker's own voice (Kokoro through BIE's character voices): {line id: (file, seconds)}. Each
    file has a ``.said`` beside it naming the words and the voice it was made for."""
    from . import studio_voice as sv
    sv.CHARACTER_VOICES.update({k: v for k, v in VOICES.items() if k not in sv.CHARACTER_VOICES})
    out_dir.mkdir(parents=True, exist_ok=True)
    got = {}
    for lid, L in form["lines"].items():
        if only is not None and lid not in only:
            continue
        voice = (form["cast"].get(L["who"]) or {}).get("voice") or "deep"
        if voice not in sv.CHARACTER_VOICES:
            raise ValueError(f"line {lid}: voice {voice!r} is not a character voice ({', '.join(sv.CHARACTER_VOICES)})")
        said = sv.character_say(L["dev"], voice, fetch=fetch)
        data = base64.b64decode(said["uri"].split(",", 1)[1])
        f = out_dir / f"{lid}.mp3"
        f.write_bytes(data)
        (out_dir / f"{lid}.said").write_text(voice_key(form, lid), encoding="utf-8")
        got[lid] = (f, said["dur"])
    return got


def build(form: dict, out_html: Path, *, assets: Path, voice_dir: Path | None = None, kicker: str | None = None) -> dict:
    """The game as one page: the player, the form, the world's pictures and every voice inside it. ``assets`` is the
    folder the form's picture paths are relative to; ``voice_dir`` holds ``<line id>.mp3`` (a line without one plays
    silently for its length)."""
    form = json.loads(json.dumps(form))
    w = form["world"]
    w["picture"] = _data_uri(assets / w["picture"])
    for p in (w.get("parts") or {}).values():
        for k in ("src",):
            if p.get(k):
                p[k] = _data_uri(assets / p[k])
        for sub in ("plate", "strip"):
            if p.get(sub, {}).get("src"):
                p[sub]["src"] = _data_uri(assets / p[sub]["src"])
    spoken = 0
    for lid, L in form["lines"].items():
        L.pop("dev", None)
        f = voice_dir / f"{lid}.mp3" if voice_dir else None
        if f and f.exists():
            L["f"] = _data_uri(f)
            spoken += 1
            if not L.get("d"):
                L["d"] = round(f.stat().st_size / 6000, 2)   # 48 kbit/s; the player reads the real length when it decodes
        else:
            L["d"] = L.get("d") or round(max(1.6, len((L.get("hi") or L["en"]).split()) * .42), 2)
    form["kit"] = _kit_subset(form)
    form["terms"] = _terms(form)
    from . import pehchaan
    form["cheezein"] = pehchaan.of_game(_game_terms(form))      # the game's things by the ids the film and the notes use
    if kicker is not None:
        form.setdefault("title_card", {})["kicker"] = kicker
    page = _page(form)
    out_html.parent.mkdir(parents=True, exist_ok=True)
    out_html.write_text(page, encoding="utf-8")
    return {"page": str(out_html), "bytes": len(page.encode()), "lines": len(form["lines"]), "voiced": spoken}


FORM_START, FORM_END = "const KHEL_FORM = ", ";\nKhel.start(KHEL_FORM);"


def form_of(page_html: str) -> dict:
    """The form (with its pictures and voices inside) a built page carries."""
    a = page_html.index(FORM_START) + len(FORM_START)
    return json.loads(page_html[a:page_html.index(FORM_END, a)])


def rewrap(old_html: Path, out_html: Path, *, kicker: str | None = None) -> dict:
    """A page built earlier, played by today's player: its form, pictures and voices kept as they are (a player fix
    reaches a made game without making its world or voices again)."""
    form = form_of(old_html.read_text(encoding="utf-8"))
    if kicker is not None:
        form.setdefault("title_card", {})["kicker"] = kicker
    form["kit"] = _kit_subset(form)                      # today's kit: a formula's display, a reaction's molecules
    page = _page(form)
    out_html.parent.mkdir(parents=True, exist_ok=True)
    out_html.write_text(page, encoding="utf-8")
    return {"page": str(out_html), "bytes": len(page.encode()), "lines": len(form["lines"])}


def _page(form: dict) -> str:
    from .studio_marks import with_marks
    from . import aksar
    shell = aksar.bharo(with_marks((PLAYER / "khel_shell.html").read_text(encoding="utf-8")))
    return (shell.replace("__TITLE__", form["title"].replace("<", "&lt;"))
            .replace("/*__CSS__*/", (PLAYER / "khel.css").read_text(encoding="utf-8"))
            .replace("/*__ART__*/", (PLAYER / "khel_art.js").read_text(encoding="utf-8"))
            .replace("/*__WORLD__*/", (PLAYER / "khel_world.js").read_text(encoding="utf-8"))
            .replace("/*__MECH__*/", (PLAYER / "khel_mech.js").read_text(encoding="utf-8"))
            .replace("/*__CORE__*/", (PLAYER / "khel_core.js").read_text(encoding="utf-8"))
            .replace("/*__FORM__*/null", json.dumps(form, ensure_ascii=False).replace("<", "\\u003c")))
