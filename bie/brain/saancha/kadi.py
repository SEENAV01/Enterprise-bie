"""The why-how chain of a line, from the heading's shared model (register 2.10; Navin, 22 December 2026, 08:13: "film gehrayi
tak jaane wala idea ... why how chain ... ho nhi sakta agar script mein hi yeh na aaye"; a child asks "phosphate kahan se
aaya?" and the answer is there the same moment).

A step of the model already holds the whole chain: what happened, who did it, where each thing it took came from, where
each thing it made goes next, and why. ``kadi`` says it; ``kadam_of`` finds the step a teacher's line speaks of, by the
things it names; ``film_ki_kadiyan`` gives every line of a film its chain, or none where the line is about something else.
What the line does not say stays off the screen (Dikhaya = bola); it is for a tap, the tutor and the notes. No AI is asked.
"""
from __future__ import annotations

import re

from .. import pehchaan
from . import _at, kahan_jaata, kahan_se, naam


def _bare(model: dict, thing: str) -> str:
    return re.sub(r"\s*\([^)]*\)", "", naam(model, thing)).strip()


def _all(names: list, last: str = "aur") -> str:
    return names[0] if len(names) < 2 else ", ".join(names[:-1]) + f" {last} " + names[-1]


def kadi(model: dict, sid: str) -> dict:
    """{"kya", "kisne", "kahan_se": {thing: where from}, "kahan_gaya": {thing: where next}, "kyun", "kitab"} of a step."""
    step = next(s for s in model["kadam"] if s["id"] == sid)
    takes, gives = step.get("leta") or {}, step.get("deta") or {}
    from_, to = {}, {}
    for key in takes:
        thing = _at(key)[0]
        made = [m for s, m in kahan_se(model, thing) if s != sid]
        if made:
            from_[_bare(model, thing)] = _all([_bare(model, m) if m else "apne aap" for m in dict.fromkeys(made)], "ya") + " se"
        else:
            from_[_bare(model, thing)] = str(model["cheezein"][thing].get("aaya") or "")
    for key in gives:
        thing, place = _at(key)
        if key in takes:
            continue
        used = [m for s, m in kahan_jaata(model, thing) if s != sid]
        where = str((model["jagahen"].get(place) or {}).get("naam") or place)
        to[_bare(model, thing)] = f"{_all([_bare(model, m) for m in dict.fromkeys(used) if m], 'ya')} ke paas" if used and any(used) else f"{where} mein rehta hai"
    return {"kadam": sid, "kya": str(step.get("naam") or sid), "kisne": _bare(model, step["kaun"]) if step.get("kaun") else "",
            "kahan_se": from_, "kahan_gaya": to, "kyun": str(step.get("kehna") or ""), "kitab": step.get("kitab") or ""}


def _own(model: dict) -> dict:
    """Every name the model gives its things, with and without its bracket ("NADH dehydrogenase" of "Complex I (...)")."""
    out = {}
    for thing in model["cheezein"]:
        full = naam(model, thing)
        for name in [_bare(model, thing), *re.findall(r"\(([^)]*)\)", full)]:
            if len(name) > 2 and not re.search(r"\b(khaali|electron|Fe)", name):
                out.setdefault(name, thing)
    return out


def _sides(model: dict, step: dict) -> tuple:
    return ({_at(k)[0] for k in step.get("leta") or {}}, {_at(k)[0] for k in step.get("deta") or {}})


# a carrier loaded and empty are often one word in speech: "ubiquinone electron leta hai"
def _family(model: dict, thing: str) -> set:
    name = _bare(model, thing)
    return {t for t in model["cheezein"] if _bare(model, t) == name}


# what a line about a change says; without its machine a step is taken only from such a line ("gamle mein paani bhara rahe, to
# jadon ko O₂ kam milti hai" names oxygen and water and is not about the step that makes water of oxygen)
CHANGE = re.compile(r"(?i)\b(ban\w*|jud\w*|jod\w*|toot\w*|tod\w*|lekar|leti|leta|lete|dekar|deti|deta|dete|badal\w*)\b")
# a machine the line leaves out: "FADH₂ ke electron complex I se nahi guzarte", "complex I ko chhod kar"
LEFT_OUT = r"(?:\s+(?:se|ko|par|mein))?\s+(?:\w+\s+)?(?:nahi|chhod\w*)\b"


# "complex I, III aur IV" names three machines with one head word
SHARED = re.compile(r"\b([A-Za-z]+) ([IVX]{1,4})((?:\s*,\s*[IVX]{1,4})*\s+(?:aur|ya|and|or)\s+[IVX]{1,4})\b")


def _spread(text: str) -> str:
    return SHARED.sub(lambda m: f"{m[1]} {m[2]}" + re.sub(r"\b([IVX]{1,4})\b", rf"{m[1]} \1", m[3]), text)


def kadam_of(model: dict, text: str) -> str:
    """The step a line speaks of: the machine and at least one thing it takes or gives, or at least one of each side, named
    in the line; "" when no step is so named, or two are equally."""
    text = _spread(text)
    said, named = set(), pehchaan.in_text(text, _own(model))
    for thing, word in named.items():
        if thing in model["cheezein"]:
            if model["cheezein"][thing].get("machine") and re.search(re.escape(word) + LEFT_OUT, text):
                continue
            said |= _family(model, thing)
    many = len(said & {s.get("kaun") for s in model["kadam"]}) > 1      # a line about the whole road is about no one step
    scores = []
    for step in model["kadam"]:
        takes, gives = _sides(model, step)
        both = takes & gives                                    # carried across (H⁺): on both sides, so it tells neither
        a, b, who = len((takes - both) & said), len((gives - both) & said), step.get("kaun") in said
        carried = len(both & said)
        if (who and (a and b if many else a or b or carried)) or (a and b and CHANGE.search(text)):
            scores.append((2 * who + a + b + 0.5 * carried, step["id"]))
    scores.sort(key=lambda x: -x[0])
    if not scores or len(scores) > 1 and scores[0][0] == scores[1][0]:
        return ""
    return scores[0][1]


def film_ki_kadiyan(model: dict, lines: list) -> dict:
    """{line number: its chain} for the lines (texts, from 1) that speak of a step of the model."""
    out = {}
    for n, text in enumerate(lines, 1):
        sid = kadam_of(model, text)
        if sid:
            out[n] = kadi(model, sid)
    return out


def jawab(model: dict, thing_name: str, line: str = "") -> str:
    """The answer to "yeh kahan se aaya?" about a thing (of a line), in one sentence; "" when the model does not know it."""
    ids = [t for t in pehchaan.in_text(thing_name, _own(model)) if t in model["cheezein"]]
    if not ids:
        return ""
    name, sid = _bare(model, ids[0]), kadam_of(model, line)
    came = kadi(model, sid)["kahan_se"].get(name, "") if sid else ""
    made = [_bare(model, m) for _, m in kahan_se(model, ids[0]) if m]
    if not came and made:
        return f"{name} {_all(list(dict.fromkeys(made)), 'ya')} par banta hai."
    came = came or str(model["cheezein"][ids[0]].get("aaya") or "")
    return f"{name} {came}{' aata hai' if re.search(r'se$', came) else ''}." if came else ""
