"""Scene planner: what each line of a script shows, which way of showing and which tool, before the director draws.

Navin, 1 December 2026, after the golden film of 11.6.3 part a (job g1): "sab tools honge par director ko pata hi nhi
hoga is scene ko kaise dikhana hai konsi cheej use karni konsa tool to film achhi kaise banegi"; "agar har vakya ek screen
par nhi dikhaya ja sakta to us vakya ke liye alag se shot bane ... yeh tab possible hai jo scene planner achha ho".

1. ``kitaab``: the book of ways of showing (``rulebook/dikhane_ki_kitaab.json``), written from the demos Navin passed and
   his comments on the 11.6.3 films: an event at its place, a machine's inner working, people and a story, an everyday
   example, physics (height, energy, slope), a crowd, a wrong idea crossed out, a term, a question, a comparison, a
   linking line; each with when it applies, how it is shown, the tools of BIE that show it and the passed example.
2. ``messages``: the maker plans the heading part's film line by line: the shots (a new shot whenever a line cannot be
   shown on the picture before it), each line's way and exactly what is seen happening on it.
3. ``problems``: code checks the plan (every line once, a way from the book, a shot that exists, a story on a picture of
   people, an everyday example on a real photo, what is seen said concretely); the maker mends what is named.
4. ``to_plan``: the plan becomes the films stage's screen plan (the same form as Navin's golden plan,
   ``vm_studio.with_golden_plan``): each line's note says its shot, its way and what is seen; the brief carries the shots
   and the full "how" of every way used, so the director has, on every line, the way and the tool.

Joined to the earlier showing parts (the review of 1 December 2026, ``docs/roadmap/REVIEW_2026-12-01.md``): every line
names its relation from the closed list of ``rulebook/visual_verbs.json`` (reject → a cross, compulsory → a stamp, ...)
and its cue word (the word its change lands on, as in the scene-plan language ``bie.scene-plan/1`` of
``bie/brain/video/showplan.py``); and the dikhaya-bola rule of 5 November (``bie/brain/video/shown_said.py``: what a line
names is on screen during that line, 95 % of the lines) is checked on the plan: a technical name the line says (NADP+,
ATP, H+, PS II, CO2 ...) must be in what the line shows.
"""
from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path

PATH = Path(__file__).resolve().parent / "rulebook" / "dikhane_ki_kitaab.json"
VERBS = Path(__file__).resolve().parent / "rulebook" / "visual_verbs.json"
SAID_SHOWN = 0.95        # the agreement's target for "said = shown" (shown_said.TARGET), here on the plan
GOAL = ("script ke hisab se usme hone wali ghatnayein, cheejen, kriya, processes, mechanism, physics process jitne jeevant "
        "tarike se dikha sako, bina galti ke aur precision ke saath")
TYPES = ("photo", "cutaway", "diagram")
MIN_SEEN = 30            # characters: what a line shows, said concretely (not "the picture stays")


@lru_cache(maxsize=1)
def kitaab() -> dict:
    return json.loads(PATH.read_text(encoding="utf-8"))


def ways() -> dict:
    return {w["id"]: w for w in kitaab()["ways"]}


@lru_cache(maxsize=1)
def relations() -> dict:
    """The closed list of relations (``visual_verbs.json``, 2 November 2026): id -> how it is shown."""
    data = json.loads(VERBS.read_text(encoding="utf-8"))
    return {r["id"]: r for r in data["relations"]}


RELATION_NONE = "none"


def known_tools() -> set:
    """Every tool word the film director can really use (the film schema's fields, acts and effects, and the player's own
    cards): a way of showing may name only these, so the planner never plans with a tool BIE does not have (the review
    of 1 December 2026: the book named an inset before BIE had one)."""
    from bie.brain import studio_film as film
    shot = film.SCHEMA["properties"]["shots"]["items"]["properties"]
    words = set(film.SENTENCE["properties"]) | set(shot) | set(shot["visual"]["properties"])
    words |= set(film.SENTENCE["properties"]["moves"]["items"]["properties"]) | set(film.DOES) | set(film.EFFECTS)
    words |= {"card", "cards", "data-from", "question", "photo", "diagram", "cutaway", "seen", "points", "loop"}
    return words


def unknown_tools() -> list:
    """The book's tools that name no tool BIE has: [(way id, tool text)]."""
    known = known_tools()
    out = []
    for way in kitaab()["ways"]:
        for tool in way.get("auzaar") or []:
            if not set(re.findall(r"[a-z][a-z_\-]*", tool.lower())) & known:
                out.append((way["id"], tool))
    return out


def schema() -> dict:
    ids = list(ways())
    return {"type": "object", "additionalProperties": False, "required": ["brief", "look", "shots", "lines"], "properties": {
        "brief": {"type": "string"},
        "look": {"type": "string"},
        "shots": {"type": "array", "items": {"type": "object", "additionalProperties": False,
                                             "required": ["id", "type", "picture", "same_as"],
                                             "properties": {"id": {"type": "string"},
                                                            "type": {"type": "string", "enum": list(TYPES)},
                                                            "picture": {"type": "string"},
                                                            "same_as": {"type": "string"}}}},
        "lines": {"type": "array", "items": {"type": "object", "additionalProperties": False,
                                             "required": ["n", "shot", "way", "relation", "cue", "seen", "tools"],
                                             "properties": {"n": {"type": "integer"}, "shot": {"type": "string"},
                                                            "way": {"type": "string", "enum": ids},
                                                            "relation": {"type": "string",
                                                                         "enum": list(relations()) + [RELATION_NONE]},
                                                            "cue": {"type": "string"},
                                                            "seen": {"type": "string"}, "tools": {"type": "string"}}}}}}


def way_text(way: dict) -> str:
    return (f"[{way['id']}] {way['naam']}\n  WHEN: {way['kab']}\n  HOW: {way['kaise']}\n  TOOLS: {'; '.join(way['auzaar'])}"
            f"\n  RELATIONS IT USUALLY SHOWS: {', '.join(way.get('rishte') or [])}\n  PASSED EXAMPLE: {way['namuna']}")


def relation_text() -> str:
    return "\n".join(f"- {rid}: {r.get('show', '')}" for rid, r in relations().items())


INSTRUCTIONS = """You are BIE's scene planner for one part of a heading's film ({course}). The director will draw the film
from your plan, line by line, so plan exactly what the screen shows on every line.
The goal, in the words of the course's owner: "{goal}". In English: on every line show the events, things, actions,
processes, mechanisms and physical processes the line speaks of, as lively as possible, without mistakes and with precision.

THE BOOK OF WAYS (written from the demos the owner passed; give every line one way and plan it the way's HOW):
{ways}

THE RELATIONS (BIE's closed list; when a line says one of them, show it this way):
{relations}

How to plan:
- shots: the pictures of this part, in order. id "G1", "G2", ...; type photo (real things, places, people, everyday
  examples), cutaway (the inside of living things, membranes, proteins) or diagram (a drawn graph or a simple drawn
  scene); picture: what the picture shows, fully (the place, every structure a line will need in it, from which side,
  the colours of the look); same_as: the id of an earlier shot whose picture this one is again (the same place seen
  again keeps the same picture and colours), else "".
- A line gets a NEW shot whenever what it shows cannot be shown on the picture before it: another place, another scale
  (a dive closer, a top view), a story of people after the science, an everyday example, the science again after the
  example. Never squeeze a line onto a picture that does not have what the line needs.
- lines: every line once, in order: n (its number), shot, way (an id from the book), seen (exactly what is seen
  happening on this line, from its first word to its last: which thing moves from where to where, which part turns or
  opens and how, what appears and where, what lights; concrete, never "the picture stays" alone; every technical name
  the line says, such as NADP+, ATP, H+, PS II, is in what is seen), relation (the relation the line says, from THE
  RELATIONS, or "none"), cue (the one word of the line, copied exactly, on which the line's main change happens), tools
  (the BIE tools that make it, from the way's TOOLS).
- Keep the facts exact (only what is true in the subject; a structure a line needs is in the picture: ATP synthase
  wherever ATP is made). Keep the script's order: nothing of a later line is on the screen before that line.
- brief: two or three sentences on the part's whole film; look: the colour of every structure seen in more than one
  picture (every picture keeps them).
Answer JSON: {{"brief", "look", "shots": [{{"id", "type", "picture", "same_as"}}], "lines": [{{"n", "shot", "way",
"relation", "cue", "seen", "tools"}}]}}.

Heading part: {title}
Lines:
{lines}"""

PROBLEMS_PROMPT = "Your plan has these problems. Send the whole plan again with them mended:\n- "


def messages(lines: list, title: str, course: str = "") -> list:
    """``lines``: the script's lines (Roman text) in order."""
    table = "\n".join(f"{n}. {text}" for n, text in enumerate(lines, 1))
    return [{"role": "system", "content": INSTRUCTIONS.format(course=course or "school", goal=GOAL, title=title, lines=table,
                                                              ways="\n".join(way_text(w) for w in kitaab()["ways"]),
                                                              relations=relation_text())},
            {"role": "user", "content": "Plan the film now."}]


def parse(text) -> dict:
    data = json.loads(text) if isinstance(text, str) else text
    return data if isinstance(data, dict) else {}


PEOPLE = re.compile(r"(?i)\b(scientist|scientists|vaigyanik|person|people|man|woman|crowd|figure|figures|researcher|"
                    r"researchers|teacher|student|students|lab|laboratory|mitchell|helmont|bheed|log)\b")


NAMED = re.compile(r"(?<![A-Za-z0-9])(?:PS ?I{1,2}(?![A-Za-z])|Pi(?![A-Za-z])"
                   r"|[A-Z][A-Za-z]{0,5}[0-9\u2080-\u2089]*[+\u207a]"
                   r"|[A-Z][A-Za-z]{0,5}[0-9\u2080-\u2089]+[A-Za-z0-9\u2080-\u2089]*[+\u207a]?"
                   r"|[A-Z]{2,6}[a-z]?(?![A-Za-z0-9]))")
NOT_THINGS = {"NCERT", "NEET", "CBSE", "JEE", "ICSE", "UPSC", "OK", "TV", "DNA test", "PDF", "MCQ"}
SUB = str.maketrans("\u2080\u2081\u2082\u2083\u2084\u2085\u2086\u2087\u2088\u2089\u207a", "0123456789+")


def flat(text: str) -> str:
    return re.sub(r"\s+", "", str(text or "").translate(SUB)).lower()


def named_things(line: str) -> list:
    """The technical names a line says (NADP+, ATP, H+, PS II, CO2, FNR): dikhaya-bola wants each of them seen."""
    found = []
    for m in NAMED.finditer(str(line or "")):
        name = m.group(0).strip()
        if name not in found and name not in NOT_THINGS:
            found.append(name)
    return found


def unshown(row: dict, line: str) -> list:
    """The names ``line`` says that the plan row's ``seen`` does not show."""
    seen = flat(row.get("seen"))
    return [name for name in named_things(line) if flat(name) not in seen]


def problems(plan: dict, count: int, lines: list | None = None) -> list:
    """What is wrong with the plan for ``count`` lines (``lines``: their texts, for the cue word and dikhaya-bola), in
    words the maker can mend."""
    out = []
    known = ways()
    shots = {str(s.get("id") or ""): s for s in plan.get("shots") or [] if isinstance(s, dict)}
    if not shots:
        return ["the plan has no shots"]
    for sid, shot in shots.items():
        same = str(shot.get("same_as") or "")
        if same and (same not in shots or list(shots).index(same) >= list(shots).index(sid)):
            out.append(f"shot {sid}: same_as {same!r} is not an earlier shot")
        if len(str(shot.get("picture") or "")) < 40:
            out.append(f"shot {sid}: say fully what its picture shows")
    rows = [r for r in plan.get("lines") or [] if isinstance(r, dict)]
    numbers = [r.get("n") for r in rows]
    if sorted(n for n in numbers if isinstance(n, int)) != list(range(1, count + 1)):
        missing = sorted(set(range(1, count + 1)) - set(n for n in numbers if isinstance(n, int)))
        extra = sorted({n for n in numbers if numbers.count(n) > 1 or not isinstance(n, int) or not 1 <= n <= count},
                       key=str)
        out.append(f"every line exactly once, 1 to {count}" + (f"; missing {missing[:12]}" if missing else "")
                   + (f"; repeated or unknown {extra[:12]}" if extra else ""))
    order = list(shots)
    last = -1
    for r in rows:
        n, sid, way = r.get("n"), str(r.get("shot") or ""), str(r.get("way") or "")
        if sid not in shots:
            out.append(f"line {n}: shot {sid!r} is not in shots")
            continue
        if way not in known:
            out.append(f"line {n}: way {way!r} is not in the book")
        if len(str(r.get("seen") or "").strip()) < MIN_SEEN:
            out.append(f"line {n}: say concretely what is seen happening on it")
        index = order.index(sid)
        if index < last:
            out.append(f"line {n}: shot {sid} comes back after a later shot; a place seen again is a new shot with same_as")
        last = max(last, index)
        shot = shots[sid]
        picture = str(shot.get("picture") or "")
        if way == "kahani" and (shot.get("type") == "cutaway" or not PEOPLE.search(picture)):
            out.append(f"line {n}: a story of people is shown on a picture of the people (shot {sid} shows none)")
        if way == "misaal" and shot.get("type") != "photo":
            out.append(f"line {n}: an everyday example is shown on its own real photo (shot {sid} is a {shot.get('type')})")
        relation = str(r.get("relation") or RELATION_NONE)
        if relation != RELATION_NONE and relation not in relations():
            out.append(f"line {n}: relation {relation!r} is not in the list")
    if lines:
        said = []
        for r in rows:
            n = r.get("n")
            if not isinstance(n, int) or not 1 <= n <= len(lines):
                continue
            text = str(lines[n - 1] or "")
            cue = str(r.get("cue") or "").strip()
            if not cue or flat(cue) not in flat(text):
                out.append(f"line {n}: cue {cue!r} is not a word of the line; copy the word the change lands on")
            missing = unshown(r, text)
            said.append((n, missing))
        missed = [(n, m) for n, m in said if m]
        if said and (len(said) - len(missed)) / len(said) < SAID_SHOWN:
            out += [f"line {n}: it says {', '.join(m)} but what is seen does not show {'it' if len(m) == 1 else 'them'}"
                    for n, m in missed]
    return out


def to_plan(plan: dict, qid: str, lines: list) -> dict:
    """The films stage's screen plan (``vm_studio.with_golden_plan``): a note per line and a brief with the shots and the
    HOW of every way used."""
    known = ways()
    shots = {str(s.get("id")): s for s in plan.get("shots") or []}
    used = []
    notes, first = {}, set()
    for r in sorted((r for r in plan.get("lines") or [] if isinstance(r.get("n"), int)), key=lambda r: r["n"]):
        sid = str(r.get("shot") or "")
        shot = shots.get(sid) or {}
        way = known.get(str(r.get("way") or "")) or {}
        if way and way["id"] not in used:
            used.append(way["id"])
        head = ""
        if sid not in first:
            first.add(sid)
            same = f", the same picture as {shot['same_as']}" if shot.get("same_as") else ""
            head = f"NEW SHOT {sid} ({shot.get('type', '')}{same}: {shot.get('picture', '')}). "
        relation = relations().get(str(r.get("relation") or ""))
        rel = f"RELATION {relation['id']}: {relation.get('show', '')}. " if relation and relation["id"] != "other" else ""
        cue = f"ON THE WORD {r['cue']!r}. " if str(r.get("cue") or "").strip() else ""
        notes[str(r["n"])] = (f"{head}WAY {way.get('id', '')} ({way.get('naam', '')}). ON SCREEN: {r.get('seen', '')} "
                              f"{cue}{rel}TOOLS: {r.get('tools', '')}").strip()
    shot_list = "; ".join(f"{sid} {s.get('type', '')}" + (f" = {s['same_as']}" if s.get("same_as") else "")
                          + f": {s.get('picture', '')}" for sid, s in shots.items())
    brief = (f"{plan.get('brief', '')}\nSHOTS, in this order (one per new place or view; merge or split only if a rule "
             f"makes it impossible): {shot_list}\nTHE WAYS OF SHOWING USED (from BIE's book of ways; each line's NOTE names "
             "its way):\n" + "\n".join(way_text(known[i]) for i in used))
    return {"about": "BIE's scene plan (bie/brain/dikhana.py), the screen of every line before the director draws",
            "brief": brief, "look": plan.get("look", ""), "parts": {qid: notes}, "lines": len(lines)}


def page(plan: dict, lines: list, title: str) -> str:
    """The plan as Markdown for Navin: every line with its shot, way and what is seen."""
    known = ways()
    shots = {str(s.get("id")): s for s in plan.get("shots") or []}
    rows = {r.get("n"): r for r in plan.get("lines") or [] if isinstance(r, dict)}
    out = [f"# Scene plan: {title}", "", plan.get("brief", ""), "", f"Rang: {plan.get('look', '')}", "", "## Shots", ""]
    for sid, s in shots.items():
        out.append(f"- **{sid}** ({s.get('type', '')}{', wahi tasveer ' + s['same_as'] if s.get('same_as') else ''}): "
                   f"{s.get('picture', '')}")
    out += ["", "## Har line", ""]
    for n, text in enumerate(lines, 1):
        r = rows.get(n) or {}
        way = known.get(str(r.get("way") or "")) or {}
        rel = str(r.get("relation") or "")
        extra = (f" · shabd: {r['cue']}" if r.get("cue") else "") + (f" · rishta: {rel}" if rel and rel != RELATION_NONE else "")
        out.append(f"{n}. **[{r.get('shot', '?')} · {way.get('naam', r.get('way', '?'))}{extra}]** {text}  \n"
                   f"   Screen par: {r.get('seen', '')}")
    return "\n".join(out) + "\n"
