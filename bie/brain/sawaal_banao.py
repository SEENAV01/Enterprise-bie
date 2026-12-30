"""Sawaal banao: the imtihaan's questions made by code from a heading's chhaya, for every heading (padav 5, 9 December
2026).

Navin, 9 December 2026: "ek video to baatcheet krke golden banwa leta hun par agli bhi golden hogi iski surity nhi
rehati". The 30 questions of job k7 were written by hand, for one heading. What the chhaya asks of each line is already
written in it (kaam, kriya, raasta, badlaav, dekhna); this module turns it into imtihaan checks, judged on the film form
against the eyes' areas, so a new heading has its own exam before Navin sees the film and a line that does not do what
its chhaya asked is found by code. Measured on 11.6.3b: job k7 (before kadam 8) 21 of 35, k8 32, k9 34; 11.6.3a's
golden film 45 of 45 on questions from its own chhaya.

``unchecked`` lists the dekhna's clauses no question covers: the instructions BIE cannot yet check (and so may not yet
show), the backlog of ways of showing to build once."""
from __future__ import annotations

import re

from bie.brain import imtihaan
from bie.brain.chhaya_film import actor, bare, norm

INSIDE = re.compile(r"(?i)\b(lumen|andar|inside|beech|intermembrane|matrix|gubbar|thaili|space|jagah)\b")
QUOTED = re.compile(r"[\"“”']([^\"“”']{2,60})[\"“”']")
MEMBRANE = re.compile(r"(?i)\bmembrane\b")


def area_name(world: dict, words: str, only=None, most: float = 35) -> str | None:
    """The name of a place with an area (0.4 to 35 % of the picture, or ``most``) that the words name, the longest
    name first."""
    best = None
    low = norm(words)
    for k, a in (world.get("areas") or {}).items():
        if (only and not only(k)) or actor(k) or not 0.4 <= float((a or {}).get("share") or 0) <= most:
            continue
        for w in {norm(k), bare(k)}:
            if w and len(w) >= 4 and re.search(r"(?<!\w)" + re.escape(w) + r"(?!\w)", low):
                if best is None or len(w) > len(best[1]):
                    best = (k, w)
    return best[0] if best else None


def questions(chhaya: dict, maps: dict) -> list[dict]:
    """The questions a chhaya asks of its film: each with id, line, kism "niyam", why, checks, auto True."""
    worlds = {norm(k): v for k, v in (maps.get("worlds") or {}).items()}
    out: list[dict] = []
    for r in chhaya.get("lines") or []:
        n, kaam, kriya = int(r["n"]), list(r.get("kaam") or []), str(r.get("kriya") or "")
        dek, said, road = str(r.get("dekhna") or ""), str(r.get("badlaav") or ""), str(r.get("raasta") or "")
        world = worlds.get(norm(r.get("duniya"))) or {}
        thing = next((actor(c) for c in r.get("cheezein") or [] if actor(c) and actor(c) not in ("ATP", "ADP")), "")
        checks: list[tuple[str, dict, str]] = []
        clauses = [x.strip() for x in str(dek).split(";") if x.strip()]

        def clause_of(*words: str) -> str:
            # the dekhna clause a check was read from (the first holding all the words)
            got = next((x for x in clauses if all(norm(w) in norm(x) for w in words if w)), "")
            return got

        class _List(list):
            def append(self, item):               # (why, check) or (why, check, clause)
                super().append(item if len(item) == 3 else (item[0], item[1], ""))
        checks = _List()
        if "sawaal" in kaam and not re.search(r"(?i)\bchaal\s+se\b", dek):
            checks.append(("a question waits (its flow pauses, or nothing new sets off)", {"kind": "waits"}))
        if "exam" in kaam and not str(r.get("duniya") or "").startswith("Dhaara: "):      # on a chain's own world its card wears the star (``ghatna_kahani.shabd_card``)
            checks.append(("an exam line carries the exam mark", {"kind": "has", "sketch": "icon", "icon": "star"}))
        for q in QUOTED.finditer(dek):
            word = q.group(1).strip()
            if word in ("=", "?") or not re.search(r"[A-Za-zऀ-ॿ]", word) or re.match(r"\s+par\b", dek[q.end():]):
                continue                     # "'nahi' par ✕": the word a mark comes on, not a word on the screen
            checks.append((f"'{word}' is on the screen", {"kind": "shows", "word": word}, clause_of(word)))
        if kriya == "aana-jaana" and thing and "→" in road:
            place = area_name(world, road.split(";")[0].split("→")[-1], only=lambda k: bool(INSIDE.search(k)))
            if place:
                checks.append((f"{thing} ends in {place}, where its road ends", {"kind": "ends_in", "thing": thing, "area": place, "min": 1}))
        grows = re.search(r"\bmein\s+([\w+]+)\s+(?:badh|bhar|jama)", norm(said))
        if grows and actor(grows.group(1)):
            thing = actor(grows.group(1))      # "lumen mein H⁺ badhe": H⁺ gathers, not the water it came from (job b1, L15)
        if thing and (kriya in ("bharna-khaali", "ginna") or re.search(r"\b(bhar|jama)", norm(said))):
            place = area_name(world, said + " " + dek, only=lambda k: bool(INSIDE.search(k)))
            if place:
                # the line's other places that fill too ("baayein ... lumen mein bharein, daayein do membranes ke beech"):
                # what gathers there is not counted against this place (job k13, L14: 4 of 8 counted, 4 were in the lumen)
                both = norm(said + " " + dek)
                others = [k for k in (world.get("areas") or {}) if INSIDE.search(k) and norm(k) != norm(place)
                          and re.search(r"(?<!\w)" + re.escape(norm(k)) + r"(?!\w)", both)]
                check = {"kind": "ends_in", "thing": thing, "area": place, "min": 2}
                if others:
                    check["with"] = others
                checks.append((f"{thing} gathers in {place}", check))
        word_breaks = re.search(r"[\"“”'][^\"“”']+[\"“”']\s+toot", dek) or re.search(r"\bshabd\b[^;]*\btukd", norm(said))
        if re.search(r"\btoot", norm(said + " " + dek)) and INSIDE.search(dek) and not word_breaks:
            place = area_name(world, dek, only=lambda k: bool(INSIDE.search(k)))
            if place:
                checks.append((f"the split happens in {place}", {"kind": "react_in", "area": place}, clause_of("toot")))
        m = re.search(r"([\w⁺ ]{3,40}?)\s+chama?k", norm(dek))
        if m:
            words = m.group(1)
            if re.search(r"\b(beech|jagah)\b", words):   # "dono membrane ke beech ki patli jagah": the space between
                place = area_name(world, words + " " + said + " " + dek,
                                  only=lambda k: bool(INSIDE.search(k)) and not MEMBRANE.search(k))
            else:
                place = area_name(world, words)
            if place:
                checks.append((f"{place} lights as a whole", {"kind": "lit", "area": place}, clause_of(words.split()[-1], "chamak" if "chamak" in norm(dek) else "chamk")))
        t = re.search(r"\bteer\s+((?:[\w⁺]+\s){0,2}?[\w⁺]+)\s+ki\s+(?:or|taraf)\b", norm(dek))
        if t:
            # "teer lumen se stroma ki taraf": the arrow points to stroma, the place after "se" (job b1, L30)
            toward = re.split(r"\s+se\s+", t.group(1))[-1]
            place = area_name(world, toward, most=45)     # a side may be half the picture (the lumen below PS II)
            if place:
                checks.append((f"the arrow points into {place}", {"kind": "arrow_into", "area": place}, clause_of("teer")))
        if re.search(r"(?i)\btable\s*:", dek):
            checks.append(("the comparison ends on its table", {"kind": "table"}, clause_of("table")))
        if str(r.get("shape")) == "tulna" and re.search(r"\bdono\b", norm(dek)) and re.search(r"\bbheed\b", norm(dek)):
            for k, a in (world.get("areas") or {}).items():
                if INSIDE.search(k) and not MEMBRANE.search(k) and 0.4 <= float((a or {}).get("share") or 0) <= 35:
                    checks.append((f"a crowd in {k}", {"kind": "crowd_in", "area": k}, clause_of("bheed")))
        light = re.search(r"\broshni\s+([\w⁺ ]{3,40}?)\s+(?:ke\s+)?([\w⁺ ]{3,30}?)\s+par\s+(?:gir|pad)", norm(dek))
        if light:
            # a whole name, the longest the clause holds: "PS I" is not in "PS II ke reaction centre" (job k13, L18:
            # the exam asked whether the light fell on PS I while the line and the film had it fall on PS II)
            said = norm(light.group(0))
            names = [k for k in (world.get("at") or {}) if norm(k) and not actor(k)
                     and re.search(r"(?<!\w)" + re.escape(norm(k)) + r"(?!\w)", said)]
            target = max(names, key=lambda k: len(norm(k))) if names else None
            if target:
                checks.append((f"light falls onto {target}", {"kind": "falls_on", "to": f"at:{target}"}, clause_of("roshni")))
        if re.search(r"\bchhot[aie]\s+ho\s*(?:kar|ke)?\s+(?:\w+\s+){0,2}(kinare|kone)", norm(dek)):
            checks.append(("the picture goes small into a corner", {"kind": "shrinks"}, clause_of("chhot")))
        if re.search(r"\bcamera\b[^;]{0,50}\bpaas\b", norm(dek)):
            checks.append(("the camera comes close", {"kind": "close", "scale": 1.25}, clause_of("camera")))
        if re.search(r"\braasta\s+khaali", norm(dek)):
            checks.append(("the empty road is drawn", {"kind": "has", "sketch": "arrow"}, clause_of("raasta")))
        if re.search(r"\blevel\b[^;]{0,30}\b(upar|chadh)", norm(dek)):
            checks.append(("the level rises", {"kind": "any_of", "checks": [{"kind": "effect", "type": "level"},
                                                                             {"kind": "plays"}]}, clause_of("level")))
        for why, c, clause in checks:
            out.append({"id": f"auto-L{n}-{len(out) + 1}", "line": n, "kism": "niyam", "why": why, "checks": [c],
                        "auto": True, "clause": clause})
    return out


def unchecked(chhaya: dict, asked: list[dict]) -> list[str]:
    """The dekhna's clauses no question was read from ("L12: electron ... ek-ek kar guzrein"): what BIE cannot yet
    check, the ways of showing still to be built once."""
    covered = {(int(q["line"]), norm(q.get("clause") or "")) for q in asked}
    out = []
    for r in chhaya.get("lines") or []:
        n = int(r["n"])
        for clause in str(r.get("dekhna") or "").split(";"):
            if clause.strip() and (n, norm(clause.strip())) not in covered:
                out.append(f"L{n}: {clause.strip()}")
    return out


def judge(film: dict, maps: dict, chhaya: dict) -> dict:
    """The chhaya's own exam on a film form: {"asked", "passed", "failed": ["L10: why — what was found"], "unchecked"}."""
    asked = questions(chhaya, maps)
    result = imtihaan.ask(film, maps, asked)
    by_id = {q["id"]: q for q in asked}
    failed = [f"L{by_id[i]['line']}: {by_id[i]['why']} — {why}" for i, why in result["failed"].items()]
    return {"asked": len(asked), "passed": len(result["passed"]), "failed": failed,
            "unchecked": unchecked(chhaya, asked)}
