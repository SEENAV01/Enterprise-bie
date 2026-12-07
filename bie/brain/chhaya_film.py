"""The film form written by code from a heading's chhaya (padav 4, 7 December 2026).

Job cf4 (7 December 2026) gave the AI film maker the chhaya of 11.6.3a: it kept the chhaya's worlds, but its plan step
still took 28.7 minutes, 70 turns and 180 k output tokens, because its time goes into writing the film form (every
place, timing and effect) and passing BIE's checks. The sawaal-suchi was made so that "BIE's code, not an AI's guess,
decides what a film shows" (Navin, 5 December 2026: "kya dikhana hai perfect ... ai ka andaja completely kam"); its
``code`` columns say what each kaam, shape and kriya shows. This module is that code.

In:
* the chhaya (``bie.line-tags/1``): per line kaam, shape, duniya, cheezein, kriya with shabd, raasta, badlaav, dekhna;
* the maps (``bie.world-map/1``): per world its picture and where each place and thing of the chhaya sits in it
  (``at``: name -> [x, y] percent, or a list of points for a stretch such as the electron chain), its people (face,
  mouth), cut parts (id, name, looks, box), background flow, boxes (a room's air) and levels (a dam's water);
* the script's lines (roman, and voice in Devanagari when it is known).

Out: BIE's film form (``studio_film.SCHEMA``): one shot per run of lines in one world, every line's moves, reacts,
pins, cards, big words, sketches, effects, acts, sounds and camera, decided by the tables below. The quoted words of
``dekhna`` (card "...", bade shabd "...", label "...", bubble "...") are the writer's own screen words and are used as
written. What a line needs and the tables cannot give is listed in ``report["gaps"]``, never guessed.

The maps are the one thing still read off a picture (today by a person or an AI looking once at each picture, not by a
70-turn session); everything else is code.
"""
from __future__ import annotations

import math
import re

from . import studio_film

MAP_SCHEMA = "bie.world-map/1"

# the chhaya's names for the things BIE's kit can draw and move (studio_film.ACTORS)
ACTORS = {"electron": "e-", "e-": "e-", "h+": "H+", "proton": "H+", "roshni": "light", "light": "light", "prakash": "light",
          "paani": "H2O", "h2o": "H2O", "atp": "ATP", "adp": "ADP", "pi": "Pi", "nadph": "NADPH", "nadp+": "NADP+",
          "o2": "O2", "oxygen": "O2", "co2": "CO2", "glucose": "glucose", "energy ki chingari": "spark",
          "chingari": "spark", "baandh ka paani": "water", "hydrogen atom": "H", "h": "H", "o": "O", "rubp": "RuBP",
          "3-pga": "3-PGA", "g3p": "G3P", "pep": "PEP", "pyruvate": "pyruvate", "oaa": "OAA", "malate": "malate"}
COLOUR = {"e-": "blue", "H+": "gold", "light": "gold", "spark": "gold", "water": "blue", "ATP": "gold", "ADP": "gold",
          "Pi": "gold", "NADPH": "gold", "NADP+": "gold", "H2O": "blue"}
# what a moving thing's vastu-kosh line says when it moves by itself
MOVES_ITSELF = re.compile(r"(?i)\b(chal\w*|beh\w*|gir\w*|ludhak\w*|ud\w*|aa\w*|jaat\w*|tair\w*|daud\w*|fail\w*|ghoom\w*)\b")
QUOTED = re.compile(r"[\"“”']([^\"“”']{1,60})[\"“”']")
SAYS_WORD = re.compile(r"(?i)\b(card|bade shabd|shabd|label|bubble|bole|teer|naksha)\b[^\"“”']{0,40}$")
SCENE_SOUND = (("paani", "water"), ("taaliyan", "applause"), ("taali", "applause"), ("bheed", "murmur"),
               ("aawaaz", "murmur"), ("pump", "pump"), ("toot", "glass"), ("nikal", "whoosh"), ("chamak", "chime"))
# what people in a story say back, in the golden's own words (vyakaran 8: a new idea gets a short bubble; 10: a crowd's
# praise or doubt in bubbles and voices after the teacher's line); used only when the writer quoted nothing for them
REACTIONS = ((re.compile(r"(?i)\b(nobel|prize|samman|puraskar|inaam)\b"), ("Badhaai ho!", "Bravo!"), "applause"),
             (re.compile(r"(?i)\b(nayi baat|naya vichaar|nayi soch|idea)\b"), ("Aha!",), ""),
             (re.compile(r"(?i)\b(nahi maani|nahi maana|inkaar)\b"), ("Nahi!", "Aisa kaise?"), "murmur"))
SAID = re.compile(r"(?i)\b(?:kaha|bole|boli|bola)\s+ki\s+(.+?)[.?!]*$")
AREA = re.compile(r"\b(stroma|lumen|ghol|bahar|andar|upar|neeche|kamra|hawa|cytoplasm|matrix|pani|paani)\b")
ASIDE_SCALES = ("roz", "lab")          # a story, an everyday example or an analogy is an aside from the science world
CARD_AT, CARD_Y = 50, 12
FIRST_ZOOM = {"x": 50, "y": 50, "scale": 1.0}


def norm(name) -> str:
    """A name as the maps and the chhaya both write it: lower case, sub- and superscripts as plain characters."""
    text = str(name or "").lower()
    for a, b in (("⁺", "+"), ("⁻", "-"), ("₁", "1"), ("₀", "0"), ("₂", "2"), ("ᵢ", "i"), ("₃", "3"), ("’", "'")):
        text = text.replace(a, b)
    return re.sub(r"\s+", " ", text).strip()


def bare(name) -> str:
    """The name without what stands in brackets ("PS I (P 700)" -> "ps i")."""
    return re.sub(r"\s*\([^)]*\)", "", norm(name)).strip()


def points_of(value) -> list:
    """A map entry as a list of points: [x, y] -> [[x, y]]; [[x, y], ...] stays."""
    if isinstance(value, (list, tuple)) and len(value) == 2 and all(isinstance(v, (int, float)) for v in value):
        return [[float(value[0]), float(value[1])]]
    if isinstance(value, (list, tuple)):
        return [[float(p[0]), float(p[1])] for p in value if isinstance(p, (list, tuple)) and len(p) == 2]
    return []


def find(world: dict, name) -> list:
    """Where a chhaya name sits in a world's picture: the map's own key, the same name without brackets, or the longest
    key one name holds inside the other ("electron kadi" for "kadi"); [] when the map does not have it."""
    at = world.get("at") or {}
    want, plain = norm(name), bare(name)
    if not want:
        return []
    keyed = {norm(k): v for k, v in at.items()}
    for key in (want, plain):
        if key in keyed:
            return points_of(keyed[key])
    bare_keyed = {bare(k): v for k, v in at.items()}
    if plain in bare_keyed:
        return points_of(bare_keyed[plain])
    near = [k for k in keyed if len(k) >= 3 and (k in want or want in k)]
    if near:
        return points_of(keyed[max(near, key=len)])
    return []


def centre(points: list) -> list:
    return [sum(p[0] for p in points) / len(points), sum(p[1] for p in points) / len(points)] if points else [50.0, 50.0]


def actor(name) -> str:
    """BIE's kit thing for a chhaya name, or "" when the kit has none."""
    return ACTORS.get(norm(name)) or ACTORS.get(bare(name)) or ""


def on_word(line_text: str, shabd: str) -> str:
    """The line's own word an action happens on: the chhaya's shabd if it is in the line, else its first word that is."""
    words = re.findall(r"[\w⁺₁₀ᵢ'-]+", line_text or "")
    lower = [w.lower() for w in words]
    for w in re.findall(r"[\w⁺₁₀ᵢ'-]+", shabd or ""):
        if w.lower() in lower:
            return words[lower.index(w.lower())]
    return ""


def spoken(line_text: str, label: str) -> bool:
    """dikhaya = bola: a label shares a word with its line (studio_film's own test)."""
    return bool(studio_film._tokens(label) & studio_film._tokens(line_text))


def seconds(line_text: str) -> float:
    """About how long the voice takes (0.31 s a word and 1.4 s; tools/film_check.line_seconds)."""
    return 0.307 * len(re.findall(r"\S+", line_text or "")) + 1.44


def quoted(dekhna: str) -> list:
    """The writer's screen words in ``dekhna``, each with the word before it that says what it is (card, bade shabd,
    label, bubble, teer) or "" when nothing says."""
    out = []
    for m in QUOTED.finditer(dekhna or ""):
        before = (dekhna or "")[max(0, m.start() - 48):m.start()]
        kind = SAYS_WORD.search(before)
        out.append({"text": m.group(1).strip(), "kind": (kind.group(1).lower() if kind else ""), "at": m.start(),
                    "end": m.end(), "before": before})
    return out


def route(world: dict, raasta: str) -> list:
    """A raasta ("paani → PS II → kadi → PS I → NADP⁺"; "a → b; c → wapas d") as one list of points per stretch; a named
    path in the map wins; a place the map does not have is skipped (and reported by the caller)."""
    paths = {norm(k): v for k, v in (world.get("paths") or {}).items()}
    out = []
    for stretch in [s.strip() for s in re.split(r"[;|]", raasta or "") if s.strip()]:
        if norm(stretch) in paths:
            out.append({"points": points_of(paths[norm(stretch)]), "missing": [], "back": False, "names": []})
            continue
        names = [n.strip() for n in re.split(r"→|->", stretch) if n.strip()]
        pts, missing, back = [], [], False
        for n in names:
            plain = re.sub(r"(?i)\(soch mein\)|\bwapas\b", "", n).strip()
            back = back or bool(re.search(r"(?i)\bwapas\b", n))
            found = find(world, plain) if plain else []
            if found:
                pts += found
            elif plain:
                missing.append(plain)
            if not plain and pts:           # "→ wapas": back to where it started
                pts.append(list(pts[0]))
        if back and pts and pts[-1] != pts[0] and len(names) >= 2 and not find(world, re.sub(r"(?i)\bwapas\b", "", names[-1]).strip()):
            pts.append(list(pts[0]))
        out.append({"points": pts, "missing": missing, "back": back, "names": names})
    return out


def mover(line: dict, vastu: dict) -> str:
    """The thing a line moves: a kit thing the dekhna says slides or runs ("chingari us par fisle"), else the first of
    its cheezein the kit can draw whose vastu-kosh line says it moves by itself, else the first the kit can draw."""
    said = re.search(r"(?i)\b(chingari|electron|proton)\b[^;]{0,24}\b(fisle|fisal\w*|chale|chal\w*|daude|ude)\b",
                     str(line.get("dekhna") or ""))
    if said and actor(said.group(1)) and not any(actor(c) == actor(said.group(1)) for c in line.get("cheezein") or []):
        return said.group(1)
    kit = [c for c in line.get("cheezein") or [] if actor(c)]
    for c in kit:
        if MOVES_ITSELF.search(str((vastu.get(norm(c)) or {}).get("hilte_hisse") or "")):
            return c
    return kit[0] if kit else ""


def part_of(world: dict, name) -> dict:
    for p in world.get("parts") or []:
        if norm(p.get("name")) == norm(name) or norm(p.get("id")) == norm(name) or bare(p.get("name")) == bare(name):
            return p
    return {}


def _clip(v: float, lo: float = 4.0, hi: float = 96.0) -> float:
    return round(max(lo, min(hi, v)), 1)


def sk(sid: str, kind: str, points: list, style: str = "ink", on: str = "", text: str = "", hand: bool = False) -> dict:
    """One sketch with only the keys it uses (a sketch's size, colour and icon are left to the player)."""
    out = {"id": sid, "kind": kind, "points": [[round(p[0], 1), round(p[1], 1)] for p in points], "text": text,
           "style": style, "on": on}
    if hand:
        out["hand"] = True
    return out


def thin(points: list, most: int = 6) -> list:
    """A path of at most ``most`` points (BIE's moves take 2 to 6): its ends kept, and the point whose leaving changes
    the path least taken out first, so its corners stay (job: the dam's pipe climbing and turning over the wall)."""
    pts = [list(p) for p in points]
    while len(pts) > most:
        def bend(i):
            (ax, ay), (bx, by), (cx, cy) = pts[i - 1], pts[i], pts[i + 1]
            return abs((bx - ax) * (cy - ay) - (cx - ax) * (by - ay))   # twice the triangle's area: 0 on a straight line
        pts.pop(min(range(1, len(pts) - 1), key=bend))
    return pts


class Writer:
    """Writes one film: the shots, then each line's sentence."""

    RECIPE = re.compile(r"(?i)^(?P<a>.+?)\s+(?:aur\s+(?P<b>.+?)\s+)?(?:judkar|jud kar|se)\s+(?P<made>[\w⁺₁₀ᵢ+-]+)")
    PART_DOES = (("ghoom", "spin"), ("kas", "squeeze"), ("khul", "open"), ("band ho", "tight"), ("pakad", "grab"),
                 ("chhod", "leave"))

    def __init__(self, chhaya: dict, maps: dict, lines: list):
        self.chhaya, self.lines = chhaya, lines
        self.worlds = {norm(k): v for k, v in (maps.get("worlds") or {}).items()}
        self.duniya = {norm(d.get("naam")): d for d in chhaya.get("duniya") or []}
        self.vastu = {norm(v.get("naam")): v for v in chhaya.get("vastu_kosh") or []}
        self.rows = sorted(chhaya.get("lines") or [], key=lambda r: r.get("n") or 0)
        self.gaps: list = []
        self.here, self.wants = "", {}     # the world being written, and what each world's map must give
        self.thoughts: dict = {}           # a world's drawn wrong idea, broken on its denial (kaam galatfahmi)
        self.last_zoom = dict(FIRST_ZOOM)
        self.fading: list = []             # the last line's passing sketches (a claim, a pointer, a mark): faded next line
        self.on_screen: list = []          # the shot's big words still on screen, and the parts a split left
        self.shot_pins: list = []          # the names standing on the shot's picture, kept in the camera's view
        uses = [r for r in self.rows if {"niyam", "misaal"} & set(self.kaam(r)) and not self.is_last(r)]
        self.use_n = int(uses[-1].get("n") or 0) if uses else 0

    def world(self, name) -> dict:
        self.here = str(name or "")
        w = self.worlds.get(norm(name))
        if w is None:
            self.gaps.append(f"world {name!r}: no map")
            return {"at": {}}
        return w

    def need(self, what: str, value=True) -> None:
        """What this world's map must give, recorded as the form is written (``needs``)."""
        want = self.wants.setdefault(self.here, {"names": [], "people": False, "parts": [], "levels": False,
                                                 "air": False, "flow": "", "dive_from": "", "turn_after": ""})
        if isinstance(want[what], list):
            if value and value not in want[what]:
                want[what].append(value)
        else:
            want[what] = value

    def people(self, world: dict) -> list:
        """The people of a story's picture (face and mouth), recorded as a need of its map."""
        self.need("people")
        return list(world.get("people") or [])

    def find(self, world: dict, name) -> list:
        self.need("names", str(name or "").strip())
        return find(world, name)

    # -- shots ------------------------------------------------------------------------------------------------------
    def shots(self) -> list:
        runs, seen = [], {}
        for row in self.rows:
            if runs and norm(runs[-1]["world"]) == norm(row.get("duniya")) and \
                    sum(len(self.text(r)) for r in runs[-1]["rows"]) + len(self.text(row)) <= 2 * studio_film.MAX_SHOT_CHARS:
                runs[-1]["rows"].append(row)
            else:
                runs.append({"world": str(row.get("duniya") or ""), "rows": [row]})
        out, prev = [], None
        for i, run in enumerate(runs):
            w = self.world(run["world"])
            d = self.duniya.get(norm(run["world"])) or {}
            sid = f"S{i + 1}"
            first = seen.get(norm(run["world"]))
            seen.setdefault(norm(run["world"]), sid)
            kind = w.get("type") or ("photo" if str(d.get("scale")) in ASIDE_SCALES else "cutaway")
            dive = {"x": -1, "y": -1}
            came = w.get("from") or {}
            aside = str(d.get("scale")) in ASIDE_SCALES
            base = re.sub(r"(?i)\s*(paas se|kareeb se|ka model|ke andar|andar)\s*$", "", run["world"]).strip()
            if i and prev is not None and base != run["world"] and self.inside(base, prev["world"]):
                self.need("dive_from", prev["world"])        # a closer look at a thing of the world before
            if first and prev is not None and str((self.duniya.get(norm(prev["world"])) or {}).get("misaal_ka_mel") or ""):
                self.need("turn_after", prev["world"])       # back from an analogy: turned to line up with it?
            if i and prev is not None and came and norm(came.get("world")) == norm(prev["world"]):
                dive = {"x": float(came["at"][0]), "y": float(came["at"][1])}
                aside = aside or prev["aside"]
            turn = 0
            turned = w.get("turned") or {}
            if first and prev is not None and norm(prev["world"]) in [norm(x) for x in turned.get("after") or []]:
                # the turned picture's own places, and its own flow or none (the flat picture's flow runs the wrong way)
                turn, w = int(turned.get("turn") or 90), dict(w, at=dict(w.get("at") or {}, **(turned.get("at") or {})),
                                                             flow=turned.get("flow") or {})
            shot = {"id": sid, "title": run["world"], "key": self.key(run), "covers": [], "place": run["world"],
                    "aside": aside,
                    "visual": {"type": kind if kind in studio_film.VISUALS else "cutaway",
                               "image_prompt": self.prompt(run["world"], w, d, kind), "svg": "", "library": "",
                               "same_as": first or "", "turn": turn, "steps": [],
                               "parts": [{"id": p["id"], "name": p.get("name") or p["id"], "looks": p.get("looks") or "",
                                          "seen": p.get("seen") or "", "state": int(p.get("state") or 0)}
                                         for p in w.get("parts") or [] if not first]},
                    "dive": dive, "enter": "", "mood": "", "sentences": []}
            if i == len(runs) - 1 and any("ishaara" in self.kaam(r) for r in run["rows"]) and prev is not None:
                # the open question at the end: the camera comes out to the larger thing (vyakaran 18)
                inner = next((p for k in (prev["world"], "thylakoid") for p in self.find(w, k)), None)
                if inner:
                    shot["enter"], shot["enter_at"] = "zoom_out", {"x": round(inner[0]), "y": round(inner[1])}
            self.fading, self.on_screen, self.shot_pins = [], [], []   # a new picture starts clean
            for row in run["rows"]:
                shot["sentences"].append(self.sentence(row, w, d))
            self.unused_parts(shot)
            if any(x.get("to_step", -1) >= 0 for x in shot["sentences"]) and not first:
                shot["visual"]["steps"] = [str(x) for x in w.get("states") or []]
            out.append(shot)
            prev = dict(run, aside=aside)
        return out

    def inside(self, base: str, other: str) -> bool:
        """Whether a thing (the base of a closer world's name: "Mitchell" of "Mitchell ka model") is in another world:
        in its name, its places or its lines' things."""
        d = self.duniya.get(norm(other)) or {}
        things = [other] + list(d.get("jagahen") or []) + [c for r in self.rows if norm(r.get("duniya")) == norm(other)
                                                           for c in r.get("cheezein") or []]
        b = bare(base)
        return bool(b) and any(b in bare(t) or bare(t) in b for t in things if len(bare(t)) >= 3)

    def unused_parts(self, shot: dict) -> None:
        """A cut part nothing acts on is not cut (BIE's parts rule): it stays in the picture."""
        acted = {a.get("part") for s in shot["sentences"] for a in s.get("acts") or []} | \
                {a.get("with_part") for s in shot["sentences"] for a in s.get("acts") or []}
        shot["visual"]["parts"] = [p for p in shot["visual"]["parts"] if p["id"] in acted]

    def text(self, row: dict) -> str:
        n = int(row.get("n") or 0)
        return str((self.lines[n - 1] if 0 < n <= len(self.lines) else {}).get("roman") or row.get("says") or "")

    def kaam(self, row: dict) -> list:
        k = row.get("kaam") or []
        return [k] if isinstance(k, str) else list(k)

    def key(self, run: dict) -> str:
        """The shot's takeaway: its first line's own words (the script never changes)."""
        return self.text(run["rows"][0])[:120] or run["world"]

    def prompt(self, name: str, world: dict, duniya: dict, kind: str = "cutaway") -> str:
        """The picture's prompt: the map's own when it has one, else the chhaya's layout of the world; a cutaway says
        so, as BIE's aside rule reads it (studio_film.CUTAWAY_INSIDE)."""
        given = str(world.get("prompt") or "")
        if len(given) >= 60:
            return given
        things = [v for v in self.vastu.values() if norm(v.get("duniya")) == norm(name)]
        looks = "; ".join(f"{v.get('naam')}: {v.get('asli_shakal')}, {v.get('rang')}" for v in things[:8])
        how = "A photoreal cutaway, cut open so its inside shows" if kind == "cutaway" else "A real photograph"
        return (f"{how}: {name}. {duniya.get('cheezon_ki_jagah') or ''} {looks}. 16:9, nothing in the bottom eighth, "
                "no text, no labels.").strip()

    def is_last(self, row: dict) -> bool:
        return int(row.get("n") or 0) == len(self.rows)

    def part(self, row: dict) -> str:
        """The film's whole picture (studio_film.PARTS): a recall is what came before, a question opens, the rule put
        to use is the use, the open question at the end opens the next film."""
        kaam, n = self.kaam(row), int(row.get("n") or 0)
        if "yaad" in kaam:
            return "prerequisite"
        if "sawaal" in kaam and n <= len(self.rows) // 4 or self.is_last(row) and "ishaara" in kaam:
            return "hook"
        if n == self.use_n:
            return "use"
        return "concept"

    def places(self, row: dict, world: dict) -> list:
        return [(c, self.find(world, c)) for c in row.get("cheezein") or []]

    # -- one line -----------------------------------------------------------------------------------------------------
    def sentence(self, row: dict, world: dict, duniya: dict) -> dict:
        n = int(row.get("n") or 0)
        text = self.text(row)
        voice = str((self.lines[n - 1] if 0 < n <= len(self.lines) else {}).get("voice") or "")
        s = {"roman": text, "voice": voice, "pins": [], "arrows": [], "effects": [], "focus": [],
             "zoom": dict(FIRST_ZOOM), "moves": [], "grows": [], "fuses": [], "reacts": [], "cycles": [], "acts": [],
             "step": 0, "count": {"x": 50, "y": 86, "groups": [], "then": []}, "teaches": [], "beyond": "",
             "part": self.part(row), "real_time": "", "to_step": -1, "words": [], "sketch": [], "unsketch": [],
             "board": {"add": [], "lit": ""}, "sounds": [], "voices": []}
        kaam, kriya = self.kaam(row), str(row.get("kriya") or "")
        word = on_word(text, row.get("shabd") or "") or on_word(text, text.split(" ")[0])
        self.background(s, row, world, duniya)
        # what moves, joins or breaks: the line's kriya on its own word (E1, E4)
        if kriya in ("aana-jaana", "le jaana"):
            self.journey(s, row, world, kaam, text)
        elif kriya == "judna":
            self.joining(s, row, world, text)
        elif kriya == "tootna":
            self.breaking(s, row, world, text, word)
        elif kriya == "failna":
            self.spreading(s, row, world)
        elif kriya == "ghoomna":
            self.part_act(s, row, world, "spin", required=True)
        elif kriya == "dhoondhna":
            self.searching(s, row, world, word)
        elif kriya == "naapna":
            self.measuring(s, row, world, word)
        elif kriya == "chamakna":
            for c, ps in self.places(row, world):
                if ps:
                    s["sketch"].append(sk(f"chamak{n}", "sparkle", ps[:1], "gold", word))
                    break
        self.change(s, row, world, text, word, kriya)
        if "chamak" in norm(row.get("dekhna")) and not any(x["kind"] == "sparkle" for x in s["sketch"]):
            # a thing that shines gets the sparkle on it ("medal chamke"); a person's idea shines by the head
            persons = {k for k, v in self.vastu.items() if re.search(r"\b(sir|bol)", norm(v.get("hilte_hisse")))}
            dek = norm(row.get("dekhna"))
            shine = next((ps[0] for c, ps in self.places(row, world)
                          if ps and norm(c) not in persons and norm(c).split()[-1] in dek), None)
            if shine is None and any(norm(c) in persons for c in row.get("cheezein") or []):
                people = self.people(world)
                if people:
                    face = people[0]["face"]
                    shine = [_clip(face[0] + 18), _clip(face[1] - 12)]
            if shine:
                s["sketch"].append(sk(f"chamak{n}", "sparkle", [shine], "gold", word))
        self.part_act(s, row, world, "", required=False)     # a part the dekhna says acts ("uska sir ghoome")
        s["unsketch"] += [{"id": i, "how": "fade", "on": ""} for i in self.fading]
        self.screen_words(s, row, world, text, word, kaam)
        self.word_life(s, row, world, word)
        self.fading = sorted({x["id"] for x in s["sketch"] if re.match(r"(kabhi|naksha|cross|nishaan|sahi)", x["id"])})
        for spoken_word, sound in SCENE_SOUND:
            if spoken_word in norm(row.get("dekhna")):
                s["sounds"].append({"kind": sound, "on": word})
                break
        kinds = []
        s["sounds"] = [x for x in s["sounds"] if not (x["kind"] in kinds or kinds.append(x["kind"]))]
        own = {m["what"] for m in s["moves"] if not m.get("loop")}
        if own and s["reacts"]:
            s["moves"] = [m for m in s["moves"] if not (m.get("loop") and m["what"] in own)]
        self.shot_pins += s["pins"]
        s["zoom"] = self.camera(s, row, world, kaam)
        return s

    def change(self, s: dict, row: dict, world: dict, text: str, word: str, kriya: str) -> None:
        """The badlaav's change when the line's kriya did not show it (a line can move and make: "paani toota,
        electron nikla"; "ADP aur Pᵢ judkar ATP"); a joining with a raasta also sends its mover along it; a picture's
        next state ("tasveer agli haalat mein") is the shot's next step."""
        said = norm(row.get("badlaav"))
        if not said:
            return
        changed = bool(s["reacts"] or s["unsketch"] or s["to_step"] >= 0)
        if "agli haalat" in said and (world.get("states") or []):
            s["to_step"] = 1
            return
        if kriya == "judna" and str(row.get("raasta") or "").strip() and not [m for m in s["moves"] if not m.get("loop")]:
            self.journey(s, row, world, self.kaam(row), text)
        if changed:
            return
        if re.search(r"\btoot", said):
            self.breaking(s, row, world, text, word, quiet=True)
        elif re.search(r"judkar|jud kar|\bban(a|e|i|ta)\b", said):
            self.joining(s, row, world, text, quiet=True)

    def background(self, s: dict, row: dict, world: dict, duniya: dict) -> None:
        """What keeps moving behind a world's lines (peeche_chalti): the map's flow, from the line it names on."""
        flow = world.get("flow") or {}
        said = str(duniya.get("peeche_chalti") or "")
        if said:
            self.need("flow", said)
        if not flow or not said:
            return
        start = re.search(r"line\s*(\d+)", said)
        if start and int(row.get("n") or 0) < int(start.group(1)):
            return
        what = flow.get("what") or "H+"
        s["moves"].append({"what": what, "colour": COLOUR.get(what, "gold"), "label": "",
                           "points": thin(points_of(flow["points"])), "count": 7, "ms": 7000, "loop": True, "to": "",
                           "by": "", "size": 0})

    def journey(self, s: dict, row: dict, world: dict, kaam: list, text: str) -> None:
        """aana-jaana / le jaana: the thing goes along its raasta once, each stretch its own trip; ``to`` names the place
        only when the line says it (E1); a cut part of the picture goes as an act (push, try)."""
        who = mover(row, self.vastu)
        stretches = route(world, row.get("raasta") or "")
        for st in stretches:
            for m in st["missing"]:
                self.gaps.append(f"line {row.get('n')}: the map of {row.get('duniya')!r} has no place {m!r}")
        if not who:
            for c in row.get("cheezein") or []:
                if MOVES_ITSELF.search(str((self.vastu.get(norm(c)) or {}).get("hilte_hisse") or "")) or \
                        re.search(r"(?i)dhakel", str((self.vastu.get(norm(c)) or {}).get("hilte_hisse") or "")):
                    self.need("parts", c)            # a thing that is not a kit molecule moves as a cut part
        parts = [part_of(world, c) for c in row.get("cheezein") or [] if part_of(world, c)]
        if parts and not who:
            goal = stretches[0]["points"][-1] if stretches and stretches[0]["points"] else None
            back = any(st["back"] for st in stretches)
            pusher = parts[1] if len(parts) > 1 else {}
            do = "try" if back else ("push" if pusher else "go")
            if goal:
                s["acts"].append({"part": parts[0]["id"], "do": do, "toward": [_clip(goal[0]), _clip(goal[1])], "turns": 0,
                                  "rider": "", "with_part": pusher.get("id", "") if do == "push" else "",
                                  "follow": do == "push"})
            return
        if not who:
            self.gaps.append(f"line {row.get('n')}: aana-jaana, but none of {row.get('cheezein')} is a thing BIE can move")
            return
        what = actor(who)
        line_ms = seconds(text) * 1000
        for st in stretches:
            pts = thin([[_clip(p[0], 1, 99), _clip(p[1], 1, 99)] for p in st["points"]])
            if len(pts) < 2:
                continue
            back = st["back"] or (len(pts) >= 3 and pts[0] == pts[-1])
            end = re.sub(r"(?i)\(soch mein\)|\bwapas\b", "", st["names"][-1]).strip() if st["names"] else ""
            ms = max(1400.0, (0.45 if "yaad" in kaam else 0.8) * line_ms / max(1, len(stretches)))
            s["moves"].append({"what": what, "colour": COLOUR.get(what, "gold"), "label": "", "points": pts,
                               "count": 2 if back and "sawaal" in kaam else 1, "ms": round(ms), "loop": False,
                               "to": end if end and not back and spoken(text, end) else "", "by": "",
                               "size": 1.8 if what == "e-" else 0})
            target = next((n for n in st["names"][1:-1] if actor(re.sub(r"(?i)\bwapas\b", "", n).strip())), "") if back else ""
            if target and self.find(world, target):
                t = self.find(world, target)[0]
                s["moves"].append({"what": actor(target), "colour": COLOUR.get(actor(target), "gold"),
                                   "label": target if spoken(text, target) else "", "points": [t, [t[0] + 0.5, t[1]]],
                                   "count": 1, "ms": round(min(8000.0, line_ms)), "loop": False, "to": "", "by": "", "size": 1.4})

    def came(self, world: dict, row: dict, point: list) -> str:
        """Where a joining thing came from, in a few words: the world's nearest place ("stroma se") (E4)."""
        places = (self.duniya.get(norm(row.get("duniya"))) or {}).get("jagahen") or []
        areas = [p for p in places if AREA.search(norm(p))]          # a molecule comes from a space, not a protein
        places = areas or places
        best, dist = "", 1e9
        for name in places:
            for p in self.find(world, name):
                d = math.hypot(p[0] - point[0], p[1] - point[1])
                if d < dist:
                    best, dist = name, d
        return f"{bare(best)} se" if best else "ghol se"

    def joining(self, s: dict, row: dict, world: dict, text: str, quiet: bool = False) -> None:
        """judna: the things the badlaav names join into what it makes, where the line's raasta or cheezein put it."""
        made, inputs = self.recipe(row)
        if not made:
            if not quiet:
                self.gaps.append(f"line {row.get('n')}: judna, but its badlaav names nothing made ({row.get('badlaav')!r})")
            return
        site = None
        for k in ("CF₁ ka sir", "ATP synthase"):
            if made in ("ATP",) and self.find(world, k):
                site = self.find(world, k)[0]
                break
        if site is None:
            for st in route(world, row.get("raasta") or ""):
                if st["points"]:
                    site = st["points"][0]
                    break
        site = site or (self.find(world, made) or [None])[0] or \
            centre([p for c in row.get("cheezein") or [] for p in self.find(world, c)])
        ins = []
        for k, name in enumerate(inputs):
            from_at = (self.find(world, name) or [[site[0] - 12 + 6 * k, site[1] - 10]])[0]
            from_at = [_clip(from_at[0]), _clip(from_at[1])]
            ins.append({"what": actor(name), "from": from_at, "came": self.came(world, row, from_at), "road": []})
        if not ins:
            if not quiet:
                self.gaps.append(f"line {row.get('n')}: judna into {made!r}, but nothing it is made from is a kit thing")
            return
        out_to = (self.find(world, made) or [[site[0] + 10, site[1] - 12]])[0]
        s["reacts"].append({"inputs": ins, "at": [_clip(site[0]), _clip(site[1])],
                            "outputs": [{"what": actor(made), "to": [_clip(out_to[0]), _clip(out_to[1])]}],
                            "label": "", "ms": 3200, "loop": False, "leave": 0.5 if "yaad" in self.kaam(row) else 2.0,
                            "size": 0})

    def recipe(self, row: dict) -> tuple:
        """What a badlaav says is made, and from what: "ADP aur Pᵢ judkar ATP", "NADP⁺ se NADPH bana"."""
        text = str(row.get("badlaav") or "").split(",")[0].split(";")[0]
        m = self.RECIPE.search(text)
        if m and actor(m.group("made")):
            inputs = [x.strip() for x in (m.group("a"), m.group("b")) if x and actor(x.strip())]
            return m.group("made"), inputs
        kit = [c for c in row.get("cheezein") or [] if actor(c)]
        return (kit[-1], kit[:-1]) if len(kit) >= 2 else ("", [])

    def breaking(self, s: dict, row: dict, world: dict, text: str, word: str, quiet: bool = False) -> None:
        """tootna: a wrong idea drawn earlier breaks on its word (kaam galatfahmi); a thought said in the line itself is
        drawn and broken there ("unhone kaha ki ... hai hi nahi"); water splits into its parts."""
        n = row.get("n")
        thought = self.thoughts.pop(norm(row.get("duniya")), None)
        if thought:
            s["unsketch"].append({"id": thought, "how": "shatter", "on": word})
            return
        dek = norm(row.get("dekhna"))
        broken = re.match(r"\s*(.+?)\s+toot", norm(row.get("badlaav")))
        ghost = self.find(world, broken.group(1)) if broken else []
        if ghost and "khayal" in norm(broken.group(1)):        # an imagined thing drawn faint where it is looked for
            sid = f"khayal{n}"
            s["sketch"] += [sk(sid, "blob", ghost[:1], "thought", word),
                            sk(sid + "b", "blob", [[ghost[0][0] + 1.5, ghost[0][1] - 1]], "thought", word)]
            s["unsketch"] += [{"id": sid, "how": "shatter", "on": word}, {"id": sid + "b", "how": "shatter", "on": word}]
            return
        came_out = re.search(r"toot\w*,?\s+(.+?)\s+nikl", norm(row.get("badlaav")))
        if came_out and actor(came_out.group(1)) and re.search(r"\bpaani\b", norm(row.get("badlaav"))):
            # "paani toota, electron nikla": in a recall the water gives its electron (the golden's line 2)
            at = (self.find(world, "paani") or [[24, 80]])[0]
            site = (self.find(world, "PS II") or [at])[0]
            s["reacts"].append({"inputs": [{"what": "H2O", "from": [_clip(at[0]), _clip(at[1])], "came": "", "road": []}],
                                "at": [_clip(site[0]), _clip((at[1] + site[1]) / 2)],
                                "outputs": [{"what": actor(came_out.group(1)), "to": [_clip(site[0]), _clip(site[1])]}],
                                "label": "", "ms": 2400, "loop": False, "leave": 0.5, "size": 1.8})
            return
        if "paani toot" in dek or "paani toot" in norm(row.get("badlaav")) or "h2o" in dek:
            at = (self.find(world, "paani") or [[34, 80]])[0]
            h = (self.find(world, "hydrogen atom") or [[at[0] - 4, at[1] - 20]])[0]
            close = str((self.duniya.get(norm(row.get("duniya"))) or {}).get("scale")) == "kan"
            size, leave = (2.2, 0) if close else (0, 0.5 if "yaad" in self.kaam(row) else 0)
            mirror = [_clip(2 * at[0] - h[0] + 8), _clip(h[1])]
            s["reacts"].append({"inputs": [{"what": "H2O", "from": [_clip(at[0]), _clip(at[1])], "came": "", "road": []}],
                                "at": [_clip(at[0] + 4), _clip((at[1] + h[1]) / 2 - 10)],
                                "outputs": [{"what": "H", "to": [_clip(h[0]), _clip(h[1])]}, {"what": "H", "to": mirror},
                                            {"what": "O", "to": [_clip(at[0] + 4), _clip((at[1] + h[1]) / 2 + 2)]}],
                                "label": "", "ms": 3000, "loop": False, "leave": leave, "size": size})
            if re.search(r"electron nikl", norm(row.get("badlaav"))) and re.search(r"proton bach", norm(row.get("badlaav"))):
                # one H then loses its electron and the proton stays: the H⁺ the next line names
                plus = (self.find(world, "H⁺") or [[h[0] - 2, h[1] + 7]])[0]
                s["reacts"].append({"inputs": [{"what": "H", "from": [_clip(h[0]), _clip(h[1])], "came": "", "road": []}],
                                    "at": [_clip(h[0]), _clip(h[1])],
                                    "outputs": [{"what": "e-", "to": [_clip(h[0] + 5), _clip(h[1] - 24)]},
                                                {"what": "H+", "to": [_clip(plus[0]), _clip(plus[1])]}],
                                    "label": "", "ms": 2600, "loop": False, "leave": 0, "size": size or 1.8})
            return
        if "soch" in dek or "khayal" in dek or "galatfahmi" in self.kaam(row):
            people = self.people(world) or [{"face": [50, 30]}]
            face = people[0]["face"]
            sid = f"soch{n}"
            x0, x1 = (_clip(face[0] + 14, 1, 70), _clip(face[0] + 44, 30, 99)) if face[0] < 60 else \
                (_clip(face[0] - 44, 1, 70), _clip(face[0] - 14, 30, 99))
            s["sketch"].append(sk(sid, "cloud", [[x0, 3], [x1, 17], [face[0], _clip(face[1] - 4, 1, 99)]], "thought"))
            s["sketch"].append(sk(sid, "text", [[(x0 + x1) / 2, 11]], "thought", "", "e⁻ → ? → ADP"))
            s["unsketch"].append({"id": sid, "how": "shatter", "on": word})
            return
        if not quiet:
            self.gaps.append(f"line {n}: tootna with no wrong idea drawn before it and nothing BIE can split")

    def spreading(self, s: dict, row: dict, world: dict) -> None:
        """failna: smoke at the source and a haze through the space it fills (the room's air box)."""
        self.need("air")
        boxes = world.get("boxes") or {}
        for name, kind in (("dhuan", "smoke"), ("poora kamra", "haze")):
            b = boxes.get(name)
            if b:
                s["effects"].append({"type": kind, "x0": b[0], "x1": b[2], "y0": b[3], "y1": b[1]})
        src = next((ps for _, ps in self.places(row, world) if ps), [])
        if not s["effects"] and src:
            p = src[0]
            s["effects"].append({"type": "diffuse", "x0": p[0], "x1": min(99, p[0] + 60), "y0": p[1], "y1": max(5, p[1] - 40)})

    def part_act(self, s: dict, row: dict, world: dict, do: str, required: bool) -> None:
        """A cut part acts as the line or its dekhna says: "turbine ghoome" spins, "pump kase" squeezes."""
        dek = norm(row.get("dekhna"))
        for c in row.get("cheezein") or []:
            if actor(c):
                continue                             # a kit molecule is drawn by BIE, never cut from the picture
            after = dek.split(norm(c).split()[-1], 1)[1][:24] if norm(c) and norm(c).split()[-1] in dek else ""
            if do or any(w in after for w, _ in self.PART_DOES):
                self.need("parts", c)                # a thing the line turns, squeezes or opens is a cut part
        for c in list(row.get("cheezein") or []) + [p.get("name") for p in world.get("parts") or []]:
            p = part_of(world, c)
            if not p or any(a.get("part") == p["id"] for a in s["acts"]):
                continue
            how = do
            if not how:
                near = dek.split(norm(p.get("name")), 1)[1][:24] if norm(p.get("name")) in dek else \
                    (dek.split("sir", 1)[1][:16] if "sir " in dek and p.get("seen") == "side" else "")
                how = next((d for w, d in self.PART_DOES if w in near), "")
            if how:
                s["acts"].append({"part": p["id"], "do": how, "toward": [], "turns": 0,
                                  "rider": "", "with_part": "", "follow": False})
                return
        if required:
            self.gaps.append(f"line {row.get('n')}: ghoomna, but no cut part of {row.get('cheezein')} in the map")

    def searching(self, s: dict, row: dict, world: dict, word: str) -> None:
        pts = [p for _, ps in self.places(row, world) for p in ps] or [[50, 50]]
        path = pts[:4] if len(pts) >= 2 else [[_clip(pts[0][0] - 8), pts[0][1]], [_clip(pts[0][0] + 8), pts[0][1]]]
        s["sketch"].append(sk(f"lens{row.get('n')}", "lens", path, "ink", word))
        years = re.search(r"(\d{4})\D+(\d{4})", str(row.get("dekhna") or ""))
        if years:
            s["words"].append({"text": years.group(1), "do": "count", "on": word, "x": 88, "y": 86,
                               "parts": [years.group(1), years.group(2)], "to": [], "colour": ""})

    def measuring(self, s: dict, row: dict, world: dict, word: str) -> None:
        self.need("levels")
        levels = world.get("levels") or {}
        if len(levels) >= 2:
            (_, ya), (_, yb) = list(levels.items())[:2]
            s["sketch"].append(sk(f"naap{row.get('n')}", "measure", [[62, ya], [62, yb]], "gold", word, hand=True))
            return
        self.gaps.append(f"line {row.get('n')}: naapna, but the map gives no two levels to measure between")

    # -- the writer's screen words --------------------------------------------------------------------------------------
    def screen_words(self, s: dict, row: dict, world: dict, text: str, word: str, kaam: list) -> None:
        dek = str(row.get("dekhna") or "")
        n = int(row.get("n") or 0)
        placed = [p for _, ps in self.places(row, world) for p in ps]
        words = quoted(dek)
        last = ""
        told = [m.span() for pattern in (self.SPLIT, self.FLY) for m in pattern.finditer(dek)]
        for k, q in enumerate(words):
            t, kind = q["text"], q["kind"]
            after = dek[q["at"]:q["at"] + len(t) + 40].lower()
            if re.match(r"[\"“”']\s+par\b", dek[q["end"] - 1:q["end"] + 6]) and spoken(text, t):
                continue                                  # '"nahi" par toote': the moment, not screen words
            between = dek[words[k - 1]["end"]:q["at"]] if k else ""
            if not kind and last in ("label", "pair") and ";" not in between:
                kind = "label" if last == "label" else "pair2"                            # 'ek taraf "Bahut saare H⁺", doosri taraf "Thode-se"'
            if not kind and k + 1 < len(words) and re.match(r"\s*aur\s*$", dek[q["end"]:words[k + 1]["at"]]):
                kind = "pair"                             # '"Zyada" aur "Kam"': two ends of one thing
            last = kind
            if kind == "card":
                if spoken(text, t):
                    s["pins"].append({"label": t, "x": CARD_AT, "y": CARD_Y, "card": True, "bubble": False})
                else:
                    self.gaps.append(f"line {n}: card {t!r} is not said in the line (dikhaya = bola)")
            elif re.search(r"\b(Kis|Kya|Kaise|Kahan)\b", t) and kind in ("", "teer"):
                self.forward(s, row, world, word, [w["text"] for w in words if re.search(r"\b(Kis|Kya|Kaise|Kahan)\b", w["text"])])
                break
            elif any(a <= q["at"] < b for a, b in told):
                continue                                  # a word split or flown: word_life() reads these
            elif kind in ("bade shabd", "shabd") or (t.isupper() and len(t) > 3):
                s["words"].append({"text": t, "do": "show", "on": on_word(text, t) or word, "x": 50,
                                   "y": 14 if world.get("type") == "photo" or world.get("levels") else 36, "parts": [],
                                   "to": [], "colour": ""})
            elif kind == "label" or "label" in after:
                self.label(s, t, q, row, world, text, k)
            elif kind in ("pair", "pair2"):
                self.label(s, t, q, row, world, text, k, end=0 if kind == "pair" else 1)
            elif kind in ("bubble", "bole"):
                people = self.people(world)
                who = people[(n + k) % len(people)] if people else {"mouth": [50, 30]}
                mouth = who["mouth"]
                s["sketch"].append(sk(f"bol{n}-{k}", "bubble", [[_clip(mouth[0]), _clip(mouth[1] - 12, 4, 90)], mouth],
                                      "ink", "", t))
                if "aawaaz" in dek.lower():
                    s["voices"].append({"text": t, "who": ("man", "woman", "man2", "woman2")[len(s["voices"]) % 4], "on": ""})
            elif kind == "teer":
                a, b = (self.find(world, "zyada") or self.find(world, "zyada wali taraf") or [[20, 50]])[0], \
                    (self.find(world, "kam") or self.find(world, "kam wali taraf") or [[75, 30]])[0]
                s["sketch"].append(sk(f"teer{n}", "arrow", [a, b], "gold", word, hand=True))
                s["sketch"].append(sk(f"teer{n}", "text", [[_clip((a[0] + b[0]) / 2), _clip(min(a[1], b[1]) - 5)]],
                                      "gold", word, t))
            elif t.startswith(("✓", "✕")):
                at = centre(placed) if placed else [50, 30]
                s["sketch"].append(sk(f"nishaan{n}", "text", [[_clip(at[0]), _clip(at[1] - 12)]],
                                      "red" if t.startswith("✕") else "gold", word, t))
            elif "✕" in q["before"][-6:]:
                at = next((ps[0] for c, ps in self.places(row, world) if ps and norm(c)[:5] in norm(q["before"])), None)
                at = at or next((ps[0] for _, ps in self.places(row, world) if ps), [50, 20])
                s["sketch"].append(sk(f"cross{n}", "text", [[_clip(at[0]), _clip(at[1] + 2)]], "red", word, "✕"))
                if spoken(text, t):
                    s["pins"].append({"label": t, "x": _clip(at[0] + 6, 3, 97), "y": _clip(at[1] + 3, 3, 76), "card": False,
                                      "bubble": False})
            elif "daava" in kaam and re.search(r"(?i)\bnahi\b", t):
                self.never(s, row, world, word, t)
            elif "galatfahmi" in kaam:
                self.thought(s, t, row, world, word)
            elif re.search(r"\b(Kis|Kya|Kaise|Kahan)\b", t):
                self.forward(s, row, world, word, [w["text"] for w in words if re.search(r"\b(Kis|Kya|Kaise|Kahan)\b", w["text"])])
                break
            else:
                self.gaps.append(f"line {n}: screen words {t!r}: no table says how to show them")
        if "✕" in QUOTED.sub("", dek) and not any(x.get("style") == "red" for x in s["sketch"]):
            self.cross(s, row, world, word, dek)
        if "galatfahmi" in kaam and "soch" in dek.lower() and norm(row.get("duniya")) not in self.thoughts and \
                str(row.get("kriya")) != "tootna":
            self.thought(s, "", row, world, word)
        if "kahani" in kaam and "soch ka badal" in dek.lower():
            self.cloud(s, row, world, word, dek)
        if "✓" in dek and not any("✓" in str(x.get("text")) for x in s["sketch"]):
            at = centre(placed) if placed else [50, 30]
            s["sketch"].append(sk(f"sahi{n}", "text", [[_clip(at[0] + 10), _clip(at[1] - 14)]], "gold", word, "✓"))
        self.sides(s, row, world, text, word, dek)
        if "kahani" in kaam:
            self.people_say(s, row, world, text, word, dek)
        if not s["pins"] and str(row.get("kriya")) in ("dikhna", "bas dikhana") and "kahani" not in kaam:
            for c, ps in self.places(row, world):
                if ps and spoken(text, c) and len(s["pins"]) < 2:
                    s["pins"].append({"label": c, "x": _clip(ps[0][0], 3, 97), "y": _clip(ps[0][1] - 6, 3, 76),
                                      "card": False, "bubble": False})

    def sides(self, s: dict, row: dict, world: dict, text: str, word: str, dek: str) -> None:
        """More on one side and less on the other (shape tulna, the dam's lesson put on the membrane): the thing crowds
        where the line says "bahut" or "zyada" and is a few where it says "thode" or "kam"; "dhalaan ki lakeer" draws
        the slope between them and "beech mein teer" an arrow from more to less."""
        low = norm(text + " " + dek)
        if "lakeer" in low and "dhalaan" in low and str(row.get("raasta") or "").strip():
            pts = [p for st in route(world, row.get("raasta")) for p in st["points"]]
            if len(pts) >= 2:                          # the slope drawn along the line's own raasta
                sid = f"dhal{row.get('n')}"
                s["sketch"] += [sk(sid, "line", [pts[0], pts[-1]], "red", word, hand=True),
                                sk(sid, "text", [[_clip((pts[0][0] + pts[-1][0]) / 2 + 4),
                                                  _clip((pts[0][1] + pts[-1][1]) / 2 - 4)]], "ink", word, "dhalaan")]
                return
        if not re.search(r"\b(zyada|kam|bahut saare|thode|dhalaan)\b", low):
            return
        many = (self.find(world, "zyada wali taraf") or self.find(world, "zyada") or [None])[0]
        few = (self.find(world, "kam wali taraf") or self.find(world, "kam") or [None])[0]
        if many is None or few is None:
            return
        thing = next((actor(c) for c in row.get("cheezein") or [] if actor(c)), "")
        if thing and re.search(r"\bbahut saare\b", low) and re.search(r"\bthode", low):
            for at, count in ((many, 12), (few, 3)):
                loop = [[_clip(at[0] - 9), _clip(at[1] - 12)], [_clip(at[0] + 7), _clip(at[1] - 4)],
                        [_clip(at[0] - 5), _clip(at[1] + 10)], [_clip(at[0] - 9), _clip(at[1] - 12)]]
                s["moves"].append({"what": thing, "colour": COLOUR.get(thing, "gold"), "label": "", "points": loop,
                                   "count": count, "ms": 6000, "loop": True, "to": "", "by": "", "size": 0})
        if "dhalaan ki lakeer" in low or "lakeer" in low and "dhalaan" in low:
            # a slope runs down from the side with more to the side with less (the golden's line 46: high on the
            # left, low on the right), never level
            top, bottom = [_clip(many[0] - 12, 2, 98), _clip(many[1] - 33, 4, 90)], [_clip(few[0] + 14, 2, 98), _clip(few[1] + 40, 4, 92)]
            mid = [(top[0] + bottom[0]) / 2, (top[1] + bottom[1]) / 2]
            sid = f"dhal{row.get('n')}"
            s["sketch"] += [sk(sid, "line", [top, bottom], "red", word, hand=True),
                            sk(sid, "text", [[_clip(mid[0] + 5), _clip(mid[1] - 4)]], "ink", word, "dhalaan")]
        if "beech mein teer" in low:
            ends = [(p["x"], p["y"]) for p in s["pins"] if not p["card"]][:2]
            if len(ends) == 2:
                s["sketch"].append(sk(f"teer{row.get('n')}", "arrow", [list(ends[0]), list(ends[1])], "gold", word, hand=True))

    def people_say(self, s: dict, row: dict, world: dict, text: str, word: str, dek: str) -> None:
        """A story's people speak (sawaal-suchi kahani): what the line says someone said ("unhone kaha ki ...") in a
        bubble at their mouth; else, when the writer quoted nothing for them, the golden's few words for a new idea,
        a prize or a crowd's doubt, with their voices after the teacher's line."""
        if any(x.get("kind") == "bubble" for x in s["sketch"]):
            return
        people = self.people(world) or []
        said = SAID.search(text)
        lines = []
        if said:
            words_ = said.group(1).strip().split()[-5:]
            lines = [" ".join(words_)[:1].upper() + " ".join(words_)[1:] + "!"]
        else:
            for pattern, says, sound in REACTIONS:
                if pattern.search(text) or pattern.search(dek):
                    lines = list(says)
                    if sound and sound not in [x["kind"] for x in s["sounds"]]:
                        s["sounds"].append({"kind": sound, "on": word})
                    break
        for k, line in enumerate([l for l in lines if l][:2]):
            who = people[-1 - k] if len(people) > k else {"mouth": [60 - 30 * k, 40]}
            m = who["mouth"]
            s["sketch"].append(sk(f"bol{row.get('n')}-{k}", "bubble", [[_clip(m[0] + (8 if m[0] < 50 else -8)), _clip(m[1] - 12)], m],
                                  "ink", "", line))
            s["voices"].append({"text": line, "who": ("man", "woman2", "man2", "woman")[k % 4], "on": ""})

    def label(self, s: dict, t: str, q: dict, row: dict, world: dict, text: str, k: int, end: int = -1) -> None:
        """A label stands at the thing it names, or at the side the dekhna says ("ek taraf ... doosri taraf ..."); a pair
        ("Zyada" aur "Kam") stands at the two ends of what the line measures or spreads over."""
        before = q["before"].lower()
        if not spoken(text, t):
            self.gaps.append(f"line {row.get('n')}: label {t!r} is not said in the line")
            return
        at = (self.find(world, t) or [None])[0]
        levels = list((world.get("levels") or {}).values())
        if at is None and end >= 0 and len(levels) >= 2:
            at = [24 if end == 0 else 80, levels[end] + (6 if end == 0 else -4)]
        if at is None and ("ek taraf" in before[-24:] or "doosri taraf" in before[-24:] or "doosri" in before[-12:]):
            other = "doosri" in before[-24:]
            side = (self.find(world, "kam wali taraf" if other else "zyada wali taraf") or [[80 if other else 16, 8]])[0]
            at = [side[0], 8]
        if at is None:
            at = next((ps[0] for _, ps in self.places(row, world) if ps), [20 + 55 * (k % 2), 40])
        if any(math.hypot(p["x"] - at[0], p["y"] - at[1]) < studio_film.PIN_GAP for p in s["pins"] if not p["card"]):
            at = [at[0], at[1] + 10]
        s["pins"].append({"label": t, "x": _clip(at[0], 3, 97), "y": _clip(at[1], 3, 76), "card": False, "bubble": False})

    def never(self, s: dict, row: dict, world: dict, word: str, t: str) -> None:
        """A claim that something never happens (daava): a red line from one thing to the other, crossed, and the
        writer's words under it (vyakaran 2)."""
        ps = [ps[0] for _, ps in self.places(row, world) if ps]
        if len(ps) < 2:
            self.gaps.append(f"line {row.get('n')}: claim {t!r} needs two things in the picture")
            return
        a, b = ps[0], ps[-1]
        mid = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]
        sid = f"kabhi{row.get('n')}"
        s["sketch"] += [sk(sid, "line", [a, mid, b], "red", word),
                        sk(sid, "line", [[mid[0] - 2.5, mid[1] - 3], [mid[0] + 2.5, mid[1] + 3]], "red", word),
                        sk(sid, "line", [[mid[0] + 2.5, mid[1] - 3], [mid[0] - 2.5, mid[1] + 3]], "red", word),
                        sk(sid, "text", [[mid[0], _clip(mid[1] + 8)]], "red", word, t)]

    def forward(self, s: dict, row: dict, world: dict, word: str, questions: list) -> None:
        """A pointer forward (ishaara, vyakaran 3): a branching arrow on empty space, each branch a question; the
        questions stay on the board."""
        sid = f"naksha{row.get('n')}"
        s["sketch"].append(sk(sid, "arrow", [[6, 24], [20, 24]], "gold", word))
        for k, q in enumerate(questions[:3]):
            y = 16 + 14 * k
            s["sketch"].append(sk(sid, "arrow", [[20, 24], [32, y]], "gold", word))
            s["sketch"].append(sk(sid, "text", [[42, y]], "gold", word, q))
        s["board"]["add"] += questions[:3]

    def thought(self, s: dict, t: str, row: dict, world: dict, word: str) -> None:
        """A wrong idea drawn faint, as people think it (kaam galatfahmi): steps along the raasta the line names."""
        for st in route(world, row.get("raasta") or ""):
            for name in st["names"]:
                self.need("names", re.sub(r"(?i)\(soch mein\)|\bwapas\b", "", name).strip())
        pts = [p for st in route(world, row.get("raasta") or "") for p in st["points"]]
        sid = f"galat{row.get('n')}"
        if len(pts) < 2:
            if not world.get("at"):                  # writing with no maps (needs): the thought still waits for its break
                self.thoughts[norm(row.get("duniya"))] = sid
            return
        s["sketch"].append(sk(sid, "steps", thin(pts), "thought", word, hand=True))
        if t:
            s["sketch"].append(sk(sid, "text", [[_clip(pts[0][0] + 4), _clip(pts[0][1] - 8)]], "thought", word, t))
        self.thoughts[norm(row.get("duniya"))] = sid

    def cloud(self, s: dict, row: dict, world: dict, word: str, dek: str) -> None:
        people = self.people(world) or [{"face": [50, 30]}]
        face = people[len(people) // 2]["face"]
        inside = re.search(r"\(([^)]+)\)", dek)
        sid = f"soch{row.get('n')}"
        s["sketch"].append(sk(sid, "cloud", [[_clip(face[0] - 20, 1, 99), 1], [_clip(face[0] + 20, 1, 99), 15],
                                             [face[0], _clip(face[1] - 8, 1, 99)]], "thought", word))
        if inside:
            s["sketch"].append(sk(sid, "text", [[face[0], 8]], "thought", word, inside.group(1)))

    def cross(self, s: dict, row: dict, world: dict, word: str, dek: str) -> None:
        """A ✕ on the thing the dekhna puts it on ("band pankhe par ✕")."""
        target = next((ps[0] for c, ps in self.places(row, world) if ps and norm(c)[:5] in norm(dek).split("✕")[0][-30:]),
                      None) or next((ps[0] for _, ps in self.places(row, world) if ps), [50, 40])
        s["sketch"].append(sk(f"cross{row.get('n')}", "text", [[_clip(target[0]), _clip(target[1] + 2)]], "red", word, "✕"))

    SPLIT = re.compile(r"[\"“”']([^\"“”']+)[\"“”']\s+do tukdon mein toot\w*:?\s*[\"“”']([^\"“”']+)[\"“”']\s+aur\s+"
                       r"[\"“”']([^\"“”']+)[\"“”']")
    FLY = re.compile(r"[\"“”']([^\"“”']+)[\"“”']\s+ude\s+(.+?)\s+par\b")

    def word_life(self, s: dict, row: dict, world: dict, word: str) -> None:
        """Big words on a shot (vyakaran 12, 13): a word shown stays until the next line, which takes it away unless it
        splits it ("CHEMIOSMOTIC" do tukdon mein toote: "CHEMI" aur "OSMOTIC"), flies a part to where its meaning happens
        ("CHEMI" ude CF₁ ke sir par) or joins the parts into a new word (the golden's lines 20-26)."""
        dek = str(row.get("dekhna") or "")
        split, fly = self.SPLIT.search(dek), self.FLY.search(dek)
        new = [w for w in s["words"] if w["do"] == "show"]
        keep = set()
        if split:
            whole, a, b = split.group(1), split.group(2), split.group(3)
            if whole not in self.on_screen:
                s["words"].insert(0, {"text": whole, "do": "show", "on": on_word(s["roman"], whole) or word, "x": 50,
                                      "y": 36, "parts": [], "to": [], "colour": ""})
            s["words"].append({"text": whole, "do": "split", "on": word, "x": 50, "y": 14, "parts": [a, b], "to": [],
                               "colour": ""})
            keep |= {whole}
        if fly:
            part, place = fly.group(1), re.sub(r"\bke\s+", "ka ", fly.group(2))
            at = (self.find(world, place) or self.find(world, fly.group(2)) or [[50, 30]])[0]
            s["words"].append({"text": part, "do": "fly", "on": on_word(s["roman"], part) or word, "x": 50, "y": 14,
                               "parts": [], "to": [_clip(at[0], 8, 92), _clip(at[1], 8, 72)], "colour": ""})
            keep |= {part}
        split_parts = [p for w in self.on_screen if isinstance(w, tuple) for p in w]
        if new and split_parts and not split:          # a new word while a split's parts are on screen: they join into it
            for w in new:
                w.update(do="join", parts=list(split_parts))
        gone = [t for t in self.on_screen if isinstance(t, str) and t not in keep]
        s["words"] = [{"text": t, "do": "gone", "on": "", "x": 50, "y": 14, "parts": [], "to": [], "colour": ""}
                      for t in gone] + s["words"]
        on = [w["text"] for w in s["words"] if w["do"] in ("show", "join")]
        if split:
            self.on_screen = [(split.group(2), split.group(3))] + [t for t in on if t != split.group(1)]
        elif fly:
            self.on_screen = [t for t in self.on_screen if isinstance(t, tuple)] + on
        else:
            self.on_screen = on

    # -- the camera -----------------------------------------------------------------------------------------------------
    def camera(self, s: dict, row: dict, world: dict, kaam: list) -> dict:
        """The camera goes to the line's things and never holds still from line to line: the golden's camera is always
        a little in motion (job cf4: 22 lines still against the golden's 12, measured the same way)."""
        pts = [p for _, ps in self.places(row, world) for p in ps]
        for m in s["moves"]:
            if not m.get("loop"):
                pts += m["points"]
        for r in s["reacts"]:
            pts += [r["at"]] + [i["from"] for i in r["inputs"]]
        if not pts or s["words"] or any(p.get("card") for p in s["pins"]) or s["board"]["add"]:
            z = {"x": 50, "y": 50, "scale": 1.0}
        else:
            c = centre(pts)
            spread = max(max(p[0] for p in pts) - min(p[0] for p in pts), max(p[1] for p in pts) - min(p[1] for p in pts))
            scale = 1.0 if spread > 55 else 1.1 if spread > 30 else 1.25
            if "kareeb se" in kaam:
                scale = 1.5
            z = {"x": round(_clip(c[0], 20, 80)), "y": round(_clip(c[1], 25, 75)), "scale": scale}
        named = [(p["x"], p["y"]) for p in self.shot_pins if not p.get("card")]
        while z["scale"] > 1.0 and any(abs(x - z["x"]) > 50 / z["scale"] - 4 or abs(y - z["y"]) > 50 / z["scale"] - 4
                                       for x, y in named):
            z = dict(z, scale=round(max(1.0, z["scale"] - 0.1), 2))   # a name on the picture stays in the frame
        if z == self.last_zoom:                       # one step in or out, so the screen keeps moving
            z = dict(z, scale=round(z["scale"] + (0.06 if z["scale"] < 1.3 else -0.06), 2))
        self.last_zoom = z
        return z


def write(chhaya: dict, maps: dict, lines: list, title: str = "", look: str = "") -> tuple:
    """The film form for a chhaya on its maps, and a report: the gaps code could not fill, per line."""
    w = Writer(chhaya, maps, lines)
    shots = w.shots()
    film = {"title": title or str(chhaya.get("film") or ""), "look": look or str(maps.get("look") or
            "one look across the film: photoreal structural-biology cutaways for molecules, real photographs for people and "
            "everyday places, soft natural light"), "shots": shots}
    return film, {"gaps": w.gaps, "shots": len(shots), "lines": sum(len(s["sentences"]) for s in shots)}


def needs(chhaya: dict, lines: list) -> dict:
    """What the film's pictures must hold before code can write its form: the shots (id, world, lines) and, per world,
    what its map must give (``names`` to place, its ``people``, cut ``parts``, water ``levels``, the ``air`` a smell
    fills, a ``flow`` behind its lines, the world it is a closer look into, ``dive_from``, and the analogy it may turn
    to line up with, ``turn_after``). Worked out by writing the form once with no maps and recording every lookup."""
    w = Writer(chhaya, {"worlds": {}}, lines)
    shots = w.shots()
    outline = [{"id": sh["id"], "world": sh["place"], "same_as": sh["visual"]["same_as"],
                "lines": [int(r) for r in range(0)] or [w.rows.index(r) + 1 for r in w.rows
                                                         if norm(r.get("duniya")) == norm(sh["place"])
                                                         and w.text(r) in [x["roman"] for x in sh["sentences"]]]}
               for sh in shots]
    wants = {}
    for name, want in w.wants.items():
        want = dict(want, names=sorted({x for x in want["names"] if x}, key=str.lower))
        wants[name] = want
    return {"shots": outline, "worlds": wants}

