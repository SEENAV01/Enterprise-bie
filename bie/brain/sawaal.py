"""The sawaal-suchi: BIE's closed lists for what each teacher line shows, a heading's line tags checked against them, and a
film's sentences read back into the same words so a writer's tags can be compared with a film that was made (design v2,
padav 2; Navin, 5 December 2026: "kya dikhana hai perfect ... ai ka andaja completely kam").

A heading's tags (schema ``bie.line-tags/1``) hold three things the writer answers and nothing BIE's code can work out:

* ``vastu_kosh``: every thing the heading shows, once: its name, real shape, colour, moving parts, world, scale, real size;
* ``duniya``: every picture world, once: its scale, its places, where things sit, how a misaal maps to the science, and
  what keeps moving behind its lines (``peeche_chalti``: H⁺ across the membrane, water in the dam; empty if nothing);
* ``lines``: per teacher line ``n`` (1-based), ``kaam`` (one or two), ``shape``, ``duniya``, ``cheezein`` (1-4 names from the
  vastu-kosh), ``kriya`` with ``shabd`` (the line's own word it happens on), ``raasta`` ("A → B", when something goes),
  ``badlaav`` (the state after, when something forms, breaks, is counted or stops) and ``dekhna`` (what the learner must see);
  only when no name of the lists fits its showing, ``naya`` (the new saancha the line needs: the script never changes for
  the lists, BIE learns the new way; Navin, 6 December 2026).

``check`` lists every way a heading's tags break the lists. ``film_did`` reads one film sentence into the same words
(was there a card, big words, a trip, a change; which kriya), and ``compare`` sets a writer's tags beside a film line by
line. A film is one good way of showing a line, not the only one, so a difference is a question for a person, not a fault.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from bie.brain import daave, molecule_hisaab

LISTS_PATH = Path(__file__).with_name("sawaal_suchi.json")
NAMUNA_TAGS = Path(__file__).with_name("namuna_tags")
SCHEMA = "bie.line-tags/1"
MOVING = ("aana-jaana", "le jaana")
LIGHT = ("dikhna", "bas dikhana", "chamakna")
MAX_DEKHNA_WORDS = 30
MAKING = re.compile(r"(?i)\bban(?:ta|ti|te) (?:hai|hain)\b")         # "NADPH bhi banta hai": something is made here
NOT_NOW = re.compile(r"(?i)\b(?:kaise|kahan|kis|kyun|kya|dekhenge|aage)\b|\?")  # a question or a look ahead
MIN_TRIP = 3.0          # a move shorter than this (screen percent) is a nudge in place, not a trip
TRIP_ACTS = ("push", "go", "carry", "arrive", "back", "try")     # a part that itself goes somewhere
CARD_KAAM = ("sawaal", "yaad", "daava", "ishaara", "naya shabd", "matlab")   # what a written card can carry
CHANGE_KRIYA = ("khulna-band", "pakadna-chhodna", "roop badalna")   # acts that leave a thing in a new state (a spin,
                                                                   # a push or a glow does not)

# BIE's film actions in the sawaal-suchi's kriya words (studio_film.DOES, EFFECTS, WORD_DOES, SKETCH_KINDS)
ACT_KRIYA = {"spin": "ghoomna", "turn": "ghoomna", "swing": "ghoomna", "open": "khulna-band", "loose": "khulna-band",
             "tight": "khulna-band", "squeeze": "khulna-band", "suck": "khulna-band", "grab": "pakadna-chhodna",
             "carry": "pakadna-chhodna", "stick": "pakadna-chhodna", "leave": "pakadna-chhodna",
             "arrive": "pakadna-chhodna", "glow": "chamakna", "push": "aana-jaana", "try": "aana-jaana",
             "back": "aana-jaana", "go": "aana-jaana", "nod": "bas dikhana", "shake": "bas dikhana",
             "stretch": "roop badalna", "stop": "bas dikhana"}
EFFECT_KRIYA = {"rise": "bharna-khaali", "level": "bharna-khaali", "rain": "aana-jaana", "glow": "chamakna",
                "spin": "ghoomna", "spread": "failna", "diffuse": "failna", "smoke": "failna", "haze": "failna"}
WORD_KRIYA = {"show": "dikhna", "split": "dikhna", "fly": "dikhna", "join": "dikhna", "count": "ginna", "gone": "mitna"}
SKETCH_KRIYA = {"lens": "dhoondhna", "measure": "naapna", "sparkle": "chamakna", "burst": "chamakna", "ring": "chamakna",
                "shake": "bas dikhana"}


def load(path: Path | None = None) -> dict:
    return json.loads(Path(path or LISTS_PATH).read_text(encoding="utf-8"))


def names(lists: dict, key: str) -> list:
    return [entry["naam"] for entry in lists.get(key) or []]


def _plain(text: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^\w⁺⁻₀-₉²³+\-]+", " ", str(text or "").lower())).strip()


_ANK = r"\d+(?:[.,]\d+)*"
HISAAB = re.compile(rf"{_ANK}[^\d=.?!]{{0,24}}?(?:[×÷*/]|\b(?:bata|guna|minus|into|bhaag|ghata|jod\w*)\b|\s[+−-]\s)[^\d=.?!]{{0,14}}?{_ANK}", re.I)
AARAMBH = re.compile(r"(?i)\b(?:plus|positive|zero)\s+(?:lo|lekar|maano|maan kar|rakho)\b|\bko\s+(?:plus|positive)\s+(?:lo|lekar|maano|rakho)\b|\b(?:wahi|wahin|yahi|yahin|(?:us|is) pal ko|ise)\s+t\s*=\s*0\b")
MIN_ROWS = 12


def kaam_problems(given: list, lines: list) -> list:
    """A line's job named too vaguely. Code cannot name every job (it tells 7 of 18 sums, 27 December 2026), so it speaks
    only where the line itself leaves no doubt: a sum with its figures, a zero or a plus being set, and a film most of whose
    lines are called samjhaana."""
    out, vague = [], []
    for row in given:
        n, k = row.get("n"), row.get("kaam")
        k = [k] if isinstance(k, str) else list(k or [])
        if not isinstance(n, int) or not 1 <= n <= len(lines):
            continue
        text = str(lines[n - 1] or "")
        if k == ["samjhaana"]:
            vague.append(n)
            if HISAAB.search(text) and len(re.findall(_ANK, text)) >= 3:
                out.append(f"line {n}: kaam: the line works a number out: hisaab, not samjhaana")
        if AARAMBH.search(text) and "sthiti" not in k:
            out.append(f"line {n}: kaam: the line sets where zero is or which way is plus: sthiti")
    if len(given) >= MIN_ROWS and 2 * len(vague) > len(given):
        out.append(f"kaam: {len(vague)} of {len(given)} lines are only samjhaana ({vague}): read the list again (hisaab, tulna, sthiti, kyun, daava, matlab) "
                   "and name what each line does")
    return out


def _words(text: str) -> int:
    return len(str(text or "").split())


def check(tags: dict, lines: list, lists: dict | None = None) -> list:
    """Every way ``tags`` breaks the sawaal-suchi for a heading whose teacher lines are ``lines`` (their text, in order)."""
    lists = lists or load()
    kaam, shape, scale, kriya = (set(names(lists, k)) for k in ("kaam", "shape", "scale", "kriya"))
    problems = []
    if tags.get("schema") != SCHEMA:
        problems.append(f"schema: {SCHEMA}")
    kosh = tags.get("vastu_kosh") or []
    worlds = tags.get("duniya") or []
    kosh_names = [str(t.get("naam") or "").strip() for t in kosh]
    world_names = [str(w.get("naam") or "").strip() for w in worlds]
    if not kosh:
        problems.append("vastu_kosh: empty; every thing the heading shows goes here once")
    if not worlds:
        problems.append("duniya: empty; every picture world goes here once")
    for label, seen in (("vastu_kosh", kosh_names), ("duniya", world_names)):
        dup = sorted({n for n in seen if seen.count(n) > 1})
        if dup:
            problems.append(f"{label}: names twice: {', '.join(dup)}")
        if "" in seen:
            problems.append(f"{label}: an entry without naam")
    for thing in kosh:
        name = thing.get("naam") or "?"
        for field in ("asli_shakal", "rang", "duniya", "scale", "asli_naap"):
            if not str(thing.get(field) or "").strip():
                problems.append(f"vastu_kosh {name}: {field} empty")
        if thing.get("scale") and thing["scale"] not in scale:
            problems.append(f"vastu_kosh {name}: scale {thing['scale']!r} is not in the list")
        if thing.get("duniya") and thing["duniya"] not in world_names:
            problems.append(f"vastu_kosh {name}: duniya {thing['duniya']!r} is not one of the worlds")
    problems += molecule_hisaab.kosh_problems(kosh)     # a molecule's smiles and sutra (21 December 2026)
    for world in worlds:
        name = world.get("naam") or "?"
        if world.get("scale") not in scale:
            problems.append(f"duniya {name}: scale {world.get('scale')!r} is not in the list")
        if not world.get("jagahen"):
            problems.append(f"duniya {name}: jagahen empty (the places things go between)")
        if not str(world.get("cheezon_ki_jagah") or "").strip():
            problems.append(f"duniya {name}: cheezon_ki_jagah empty (where things sit)")
    given = tags.get("lines") or []
    numbers = [row.get("n") for row in given]
    want = list(range(1, len(lines) + 1))
    missing = [n for n in want if n not in numbers]
    extra = [n for n in numbers if n not in want]
    if missing:
        problems.append(f"lines missing: {missing}")
    if extra:
        problems.append(f"lines that are not teacher lines: {extra}")
    dup = sorted({n for n in numbers if numbers.count(n) > 1 and n in want})
    if dup:
        problems.append(f"lines twice: {dup}")
    film = str(tags.get("film") or "").strip()
    problems += [p if p.startswith("line") or not film else f"{film} {p}" for p in kaam_problems(given, lines)]
    for row in given:
        n = row.get("n")
        if n not in want:
            continue
        text = lines[n - 1]
        where = f"line {n}"
        k = row.get("kaam")
        k = [k] if isinstance(k, str) else (k or [])
        if not 1 <= len(k) <= 2 or any(x not in kaam for x in k):
            problems.append(f"{where}: kaam must be one or two of the list, got {k}")
        if row.get("shape") not in shape:
            problems.append(f"{where}: shape {row.get('shape')!r} is not in the list")
        if row.get("duniya") not in world_names:
            problems.append(f"{where}: duniya {row.get('duniya')!r} is not one of the worlds")
        things = row.get("cheezein") or []
        if not 1 <= len(things) <= 4:
            problems.append(f"{where}: cheezein must name 1 to 4 things")
        for thing in things:
            if thing not in kosh_names:
                problems.append(f"{where}: {thing!r} is not in the vastu-kosh")
        verb = row.get("kriya")
        if verb not in kriya:
            problems.append(f"{where}: kriya {verb!r} is not in the list")
        word = _plain(row.get("shabd"))
        if not word:
            problems.append(f"{where}: shabd empty (the line's own word the kriya happens on)")
        elif word not in _plain(text):
            problems.append(f"{where}: shabd {row.get('shabd')!r} is not in the line")
        trip = str(row.get("raasta") or "").strip()
        if verb in MOVING and not trip:
            problems.append(f"{where}: kriya {verb} needs raasta (from → to)")
        if trip and ("→" not in trip or not all(part.strip() for part in trip.split("→"))):
            problems.append(f"{where}: raasta must read 'from → to', got {trip!r}")
        if verb in LIGHT and MAKING.search(text) and not NOT_NOW.search(text):
            problems.append(f"{where}: the line says something is made ('banta'); show it being made (judna, roop "
                            f"badalna or tootna), not kriya {verb}")
        if not str(row.get("dekhna") or "").strip():
            problems.append(f"{where}: dekhna empty (what the learner must see)")
        elif _words(row.get("dekhna")) > MAX_DEKHNA_WORDS:
            problems.append(f"{where}: dekhna longer than {MAX_DEKHNA_WORDS} words")
        problems += [f"{where}: {p}" for p in daave.problems(row.get("daave"))]   # the line's claims (B, 18 December)
        # what a line breaks or joins, in a fixed form the film code draws (no list of names per chapter; 21 December)
        if molecule_hisaab.needs_hisaab(row, kosh) and not row.get("hisaab"):
            problems.append(f"{where}: kriya {verb} on a molecule needs hisaab "
                            '{"pehle": {name: count}, "baad": {name: count}} (a list of them for two changes)')
        problems += [f"{where}: {p}" for p in molecule_hisaab.line_problems(row, kosh)]
        new = row.get("naya")
        if new is not None and not isinstance(new, str):
            problems.append(f"{where}: naya must be a sentence (the new saancha the line needs) or left out")
        elif _words(new) > MAX_DEKHNA_WORDS:
            problems.append(f"{where}: naya longer than {MAX_DEKHNA_WORDS} words")
    return problems


def _trip(move: dict) -> bool:
    """A move that takes its thing somewhere: a trip or a flow along a path (a looping move whose ends are apart), or a
    single there-and-back; not a looping drift in place (ends together), not a nudge."""
    if move.get("to"):
        return True
    points = move.get("points") or []
    if len(points) < 2:
        return False
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    straight = ((points[-1][0] - points[0][0]) ** 2 + (points[-1][1] - points[0][1]) ** 2) ** 0.5
    if straight >= MIN_TRIP:
        return True
    return not move.get("loop") and max(max(xs) - min(xs), max(ys) - min(ys)) >= 8


def _timed_unsketch(sentence: dict) -> list:
    """Sketches taken away on a word or broken (a fade with no word only clears the screen)."""
    return [u for u in sentence.get("unsketch") or [] if u.get("on") or u.get("how") == "shatter"]


def film_did(sentence: dict, background=()) -> dict:
    """One film sentence read into the sawaal-suchi's words: the kriya it shows, whether something made a trip or changed,
    and the signs of a line's kaam (a card, big words, people's voices, a thought broken, a lens). ``background`` names
    things whose looping flow runs on under the lines of one world (H⁺ across the membrane, water in the dam): their
    flow is the world's, not this line's trip, and is reported apart."""
    kriya, kaam = set(), set()
    behind = sorted({m.get("what") for m in sentence.get("moves") or []
                     if m.get("loop") and m.get("what") in background and _trip(m)})
    trips = [m for m in sentence.get("moves") or [] if _trip(m) and not (m.get("loop") and m.get("what") in background)]
    for move in trips:
        kriya.add("le jaana" if move.get("by") else "aana-jaana")
    trips += [a for a in sentence.get("acts") or [] if a.get("do") in TRIP_ACTS]
    if sentence.get("fuses"):
        kriya.add("judna")
    for react in sentence.get("reacts") or []:
        inputs, outputs = react.get("inputs") or [], react.get("outputs") or []
        kriya.add("tootna" if len(outputs) > len(inputs) else "judna")
    if sentence.get("cycles"):
        kriya.add("ghoomna")
    if sentence.get("grows"):
        kriya.add("bharna-khaali")
    for act in sentence.get("acts") or []:
        if act.get("do") in ACT_KRIYA:
            kriya.add(ACT_KRIYA[act["do"]])
    for effect in sentence.get("effects") or []:
        if effect.get("type") in EFFECT_KRIYA:
            kriya.add(EFFECT_KRIYA[effect["type"]])
    words = sentence.get("words") or []
    for word in words:
        kriya.add(WORD_KRIYA.get(word.get("do"), "dikhna"))
    sketches = sentence.get("sketch") or []
    for sketch in sketches:
        kriya.add(SKETCH_KRIYA.get(sketch.get("kind"), "dikhna"))
    gone = _timed_unsketch(sentence)
    for sketch in gone:                     # broken on its word (a wrong idea) or faded on its word
        kriya.add("tootna" if sketch.get("how") == "shatter" else "mitna")
    groups = (sentence.get("count") or {}).get("groups") or []
    if groups:
        kriya.add("ginna")
    if isinstance(sentence.get("to_step"), int) and sentence["to_step"] >= 0:
        kriya.add("roop badalna")
    if sentence.get("pins") or sentence.get("arrows"):
        kriya.add("dikhna")
    if sentence.get("focus"):
        kriya.add("chamakna")
    if not kriya:
        kriya.add("bas dikhana")
    card = any(p.get("card") for p in sentence.get("pins") or [])
    if card:
        kaam.update(CARD_KAAM)
    big = [w for w in words if w.get("do") in ("show", "split", "fly", "join")]
    if big:                                 # a new term, its meaning, or a claim said big ("APNE AAP NAHI")
        kaam.update({"naya shabd", "matlab", "daava"})
    # a story's people speak; a thing's feeling at a turn (part 6, step 3: its bubble "bhaav..", its own voice) is not a story
    people = [v for v in sentence.get("voices") or [] if v.get("who") not in ("electron", "proton", "wall")]
    if people or any(s.get("kind") == "bubble" and not str(s.get("id") or "").startswith("bhaav") for s in sketches):
        kaam.add("kahani")
    if any(u.get("how") == "shatter" for u in gone) or \
            any(s.get("kind") == "cloud" and s.get("style") == "thought" for s in sketches):
        kaam.add("galatfahmi")
    changed = bool(sentence.get("fuses") or sentence.get("reacts") or sentence.get("cycles") or sentence.get("grows")
                   or groups or any(ACT_KRIYA.get(a.get("do")) in CHANGE_KRIYA for a in sentence.get("acts") or [])
                   or any(e.get("type") in ("rise", "level", "spread", "diffuse") for e in sentence.get("effects") or [])
                   or "roop badalna" in kriya or any(u.get("how") == "shatter" for u in gone))
    on = sorted({_plain(x.get("on")) for key in ("sketch", "unsketch", "words", "voices", "sounds")
                 for x in sentence.get(key) or [] if _plain(x.get("on"))})
    return {"kriya": sorted(kriya), "trip": bool(trips), "change": changed, "card": card, "big_words": bool(big),
            "kaam_signs": sorted(kaam), "on": on, "background": behind}


def film_sentences(film: dict) -> list:
    """A film form's sentences in order, each with its picture world: the shot's place (two shots of one place are one
    world), or the shot's id when it names no place."""
    return [dict(sentence, _shot=str(shot.get("place") or shot.get("id") or "").strip().lower())
            for shot in film.get("shots") or [] for sentence in shot.get("sentences") or []]


def family(verb: str) -> str:
    return "chalna" if verb in MOVING else "roshni" if verb in LIGHT else verb


def compare(tags: dict, film: dict) -> dict:
    """A writer's tags beside a made film, line by line, and how often they agree on each question the film can answer:
    a trip (raasta), a change (badlaav), the kriya (exactly, or in the same family: going, or light and labels), the
    kaam where the film shows a sign of it, a card on a "sawaal" line and a world's background flow (both reported, not
    counted), and the worlds (lines in one film picture in one world). A line agrees when trip, change, kriya family
    and kaam (where signed) all agree."""
    sentences = film_sentences(film)
    rows_by_n = {row.get("n"): row for row in tags.get("lines") or []}
    worlds = {str(w.get("naam") or ""): w for w in tags.get("duniya") or []}
    rows, tally = [], {k: [0, 0] for k in ("raasta", "badlaav", "kriya", "kriya_family", "kaam", "card", "duniya",
                                           "background", "line")}
    loops = [{m.get("what") for m in s.get("moves") or [] if m.get("loop") and _trip(m)} for s in sentences]
    for n, sentence in enumerate(sentences, 1):
        i = n - 1
        near = set()
        for j in (i - 1, i + 1):            # a flow that runs on into a neighbouring line of the same picture
            if 0 <= j < len(sentences) and sentences[j]["_shot"] == sentence["_shot"]:
                near |= loops[j]
        if i + 1 < len(sentences) and sentences[i + 1]["_shot"] == sentence["_shot"]:
            near |= loops[i]                # the player keeps a shot's actors to its end: a flow given once runs on
            # under the shot's next lines (code's form gives a world's flow once, job cf5r's review)
        did = film_did(sentence, background=loops[i] & near)
        row = rows_by_n.get(n) or {}
        kaam = row.get("kaam") or []
        kaam = [kaam] if isinstance(kaam, str) else kaam
        verb = row.get("kriya") or ""
        spreads = verb == "failna" and "failna" in did["kriya"]      # a spread carries its own from → to
        flowing = bool(did["background"]) and not did["trip"]         # only the world's flow moves: a raasta is optional
        shown = set(did["kriya"]) | (set(MOVING) if did["background"] else set())
        got = {
            "raasta": spreads or flowing or bool(str(row.get("raasta") or "").strip()) == did["trip"],
            "badlaav": bool(str(row.get("badlaav") or "").strip()) == did["change"],
            "kriya": verb in shown,
            "kriya_family": family(verb) in {family(v) for v in shown},
        }
        if did["kaam_signs"]:
            got["kaam"] = bool(set(kaam) & set(did["kaam_signs"]))
        if "sawaal" in kaam:                # BIE's rule "a sawaal line gets a card": did the film give one?
            got["card"] = did["card"]
        if did["background"]:               # the writer named this world's background flow (reported, not counted)
            got["background"] = bool(str((worlds.get(str(row.get("duniya") or "")) or {}).get("peeche_chalti") or "").strip())
        got["line"] = got["raasta"] and got["badlaav"] and got["kriya_family"] and got.get("kaam", True)
        got = {k: got[k] for k in tally if k in got}
        for key, ok in got.items():
            tally[key][0] += int(ok)
            tally[key][1] += 1
        rows.append({"n": n, "text": sentence.get("roman") or "", "shot": sentence["_shot"], "film": did,
                     "tags": row, "agree": got})
    pairs = [(a, b) for a, b in zip(rows, rows[1:])]
    for a, b in pairs:
        same_film = a["shot"] == b["shot"]
        same_tags = (a["tags"].get("duniya") or "") == (b["tags"].get("duniya") or "")
        tally["duniya"][0] += int(same_film == same_tags)
        tally["duniya"][1] += 1
    score = {key: {"agree": a, "of": b, "percent": round(100 * a / b, 1) if b else None} for key, (a, b) in tally.items()}
    return {"lines": rows, "score": score}
