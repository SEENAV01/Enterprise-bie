"""A molecule's electron-dot structure built before the learner, step by step, asked for in the line form (1 January 2027, work 7 of docs/roadmap/MISSION.md).

    "lewis": {"<the world's name>": {"molecule": "NO2-", "kosh": "NO₂⁻"}}        or {"atom": [...], "jude": [[0, 1], ...], "charge": 0, "kosh": ...} for one without a single middle atom

Code does the whole of it (``saancha/lewis``): how many valence electrons, one pair in every bond, the octets, which pairs become a second bond, the formal charges, every canonical form. A line says only how far it has come, in words
("valence electron gino", "ek-ek jodi ka bandh", "octet poora", "double bond", "formal charge", "doosra roop", "asli molecule"), and may name an atom ("pehla O", "N") or "lone pair". The electrons seen are counted again after every step: what
is in bonds, on atoms and still in the counter is always the molecule's own number."""
from __future__ import annotations

import math
import re

from . import vastu
from .kahe import CHAMAK, GAYA, saada
from .saancha import lewis

RANG = {"O": "red", "N": "blue", "C": "#d9dde2", "H": "white", "S": "gold", "P": "#ff9d3b", "F": "green", "Cl": "green", "Br": "#ff8a65", "I": "purple", "B": "#f2a6a6", "Be": "#b9e06a"}
DOOR, UPAR = 13.5, 6.4                         # from atom to atom, and what an atom's pairs and charge need round it
GINTI = "Bache electron"
# how far a line has come: (stage, the words)
KADAM = ((8, r"\bhybrid|\basli (?:molecule|anu|roop)|\b1\.5\b|\bbarabar\b|\baadh[aei]\b"), (7, r"\bdoosr[aei] roop|\bteesr[aei] roop|\bagla roop|\bresonance|\bcanonical"), (6, r"\bformal"), (5, r"\bdouble|\btriple|\b(?:do|teen) (?:bandh|bond|jod)|\bmultiple|=|≡"),
         (4, r"\boctet|\blone pair|\bakel[aei]|\bbache|\bbaaki electron"), (3, r"\bsingle|\bek[- ]ek (?:jod|bandh|bond)|\bek (?:jod|bandh|bond)|\bbond(?:ing)? pair|\bbandh ban"), (1, r"\bvalence|\bgin(?:o|e|na|ti)|\bkul electron"), (2, r"\bdhaanch|\bskeleton|\bbeech mein|\bcentral"))
KRAM_KA = {"pehl": 0, "doosr": 1, "teesr": 2, "chauth": 3, "baay": 0, "daay": 1}


def _laao(spec: dict) -> dict:
    got = lewis.ek(str(spec.get("molecule") or ""), spec.get("atom"), spec.get("jude"), int(spec.get("charge") or 0), bool(spec.get("phaila")), spec.get("beech"))
    wrong = lewis.jaanch(got)
    if wrong:
        raise lewis.Galat("; ".join(wrong))
    return got


def padho(spec: dict) -> dict:
    """One molecule laid out: {"got" (the whole of it), "vastu", "naam": {what a line may call it: things}, "pal": [the numbers of every thing at each stage]}."""
    got = _laao(spec)
    atoms, bonds, at = got["atom"], got["jude"], lewis.jagah(got)
    xs, ys = [p[0] for p in at], [p[1] for p in at]
    wide, high = (max(xs) - min(xs)) * DOOR + 2 * UPAR, (max(ys) - min(ys)) * DOOR + 2 * UPAR
    k = min(1.35, 88 / wide, 36 / high)
    place = [(50 + k * DOOR * (x - (max(xs) + min(xs)) / 2), 29.5 - k * DOOR * (y - (max(ys) + min(ys)) / 2)) for x, y in at]
    many = {a: atoms.count(a) for a in atoms}
    names, seen = [], {}
    for a in atoms:
        seen[a] = seen.get(a, 0) + 1
        names.append(a if many[a] == 1 else f"{a} {seen[a]}")
    sides = [lewis.khaali_taraf(got, at, i, 4 if got["roop"][0]["akele"][i] > 6 or got["akele"][i] > 6 else max(1, math.ceil(max([got["akele"][i], *(r["akele"][i] for r in got["roop"]), 0]) / 2))) for i in range(len(atoms))]
    things = []
    for i, a in enumerate(atoms):
        bond = [math.degrees(math.atan2(at[q][1] - at[i][1], at[q][0] - at[i][0])) % 360 for b in bonds if i in b for q in b if q != i]
        gap = lambda d: min(min((d - t) % 360, (t - d) % 360) for t in [*bond, *sides[i]] or [0])
        dc = max(range(0, 360, 15), key=lambda d: (gap(d), d == 45))
        things.append({"naam": names[i], "card": "anu.parmanu", "x": round(place[i][0], 2), "y": round(place[i][1] * 100 / vastu.HIGH, 2), "maan": {"naam": a, "akele": 0, **{f"d{n}": d for n, d in enumerate(sides[i][:4], 1)}, "dc": dc, "rang": RANG.get(a, "white"), "dikhe": 0, **({"size": round(k, 3)} if abs(k - 1) > .02 else {})}})
    for n, (a, b) in enumerate(bonds, 1):
        (x1, y1), (x2, y2) = place[a], place[b]
        things.append({"naam": f"bandh {n}", "card": "anu.bandh", "x": round((x1 + x2) / 2, 2), "y": round((y1 + y2) / 2 * 100 / vastu.HIGH, 2), "maan": {"lambai": round(math.hypot(x2 - x1, y2 - y1) / k, 3), "kon": round(math.degrees(math.atan2(y1 - y2, x2 - x1)) % 360, 3), "kram": 0, "bindu": 1, "dikhe": 1, **({"size": round(k, 3)} if abs(k - 1) > .02 else {})}})
    things.append({"naam": GINTI, "card": "naap.ank", "x": 50, "y": 9, "maan": {"maan": got["kul"], "naam": "valence e⁻ left", "ikai": "", "rang": "gold", "poore": 1, "dikhe": 0}})
    forms, zero = got["roop"], [0] * len(atoms)
    state = lambda akele, kram, left, charge=None, dots=1: {**{names[i]: {"akele": akele[i], **({"charge": charge[i], "charge_dikhe": 1} if charge else {"charge_dikhe": 0})} for i in range(len(atoms))}, **{f"bandh {n}": {"kram": o, "bindu": dots} for n, o in enumerate(kram, 1)}, GINTI: {"maan": left}}
    last = forms[0]
    pal = {1: state(zero, [0] * len(bonds), got["kul"]), 2: state(zero, [0] * len(bonds), got["kul"]), 3: state(zero, got["ek_bandh"], got["bache"]), 4: state(got["akele"], got["ek_bandh"], 0), 5: state(last["akele"], last["bandh"], 0, None, 0),
           6: state(last["akele"], last["bandh"], 0, last["charge"], 0)}
    mean = lambda key, n: sum(f[key][n] for f in forms) / len(forms)
    pal[8] = state([mean("akele", i) for i in range(len(atoms))], [round(mean("bandh", n), 4) for n in range(len(bonds))], 0, None, 0)
    kosh = {saada(spec.get("kosh") or spec.get("molecule") or ""): names, "bandh": [f"bandh {n}" for n in range(1, len(bonds) + 1)], "bond": [f"bandh {n}" for n in range(1, len(bonds) + 1)], "valence electron": [GINTI], saada(GINTI): [GINTI]}
    return {"got": got, "vastu": {"tasveer": "neela", "cheezein": things}, "atom": names, "kosh": {k: v for k, v in kosh.items() if k}, "pal": pal, "roop": [state(f["akele"], f["bandh"], 0, f["charge"], 0) for f in forms]}


def kaun(text: str, laid: dict) -> list:
    """The atoms that a phrase names: "N", "pehla O", "dono O", "O 2"."""
    out, low = [], saada(text)
    atoms = laid["got"]["atom"]
    for a in dict.fromkeys(atoms):
        mine = [n for n, x in zip(laid["atom"], atoms) if x == a]
        for m in re.finditer(rf"(?:(\w+?)(?:[aei]|[aei]in)?\s+(?:wal[aei]\s+)?)?(?<![A-Za-z]){a}(?:\s?(\d))?(?![A-Za-z\d])", str(text)):
            which = KRAM_KA.get(next((k for k in KRAM_KA if (m[1] or "").lower().startswith(k)), ""))
            pick = [mine[int(m[2]) - 1]] if m[2] and int(m[2]) <= len(mine) else [mine[which]] if which is not None and which < len(mine) else mine
            out += [n for n in pick if n not in out]
    for said, things in laid["kosh"].items():
        if re.search(rf"(?<!\w){re.escape(said)}(?!\w)", low) and not out:
            out += things
    return out


def kadam(text: str) -> int:
    low = str(text or "").lower()
    return next((n for n, words in KADAM if re.search(words, low)), 0)


def ek_duniya(spec: dict, rows: list) -> dict:
    """One such world: {"vastu", "n": {line: entries}, "baaki": {line: [why]}}."""
    laid = padho(spec)
    got, now, shown = laid["got"], {x["naam"]: dict(x["maan"]) for x in laid["vastu"]["cheezein"]}, set()
    out, baaki, at, form, lit = {}, {}, 0, 0, []
    for r in rows:
        n, mine, why = int(r["n"]), [], []
        for k in lit:
            mine.append({"badlo": k, "maan": {"roshan": 0}, "shabd": ""})
        lit = []

        def put(name: str, maan: dict, word: str, jhat: bool = False) -> None:
            new = {k: v for k, v in maan.items() if now[name].get(k) != v}
            if new:
                now[name].update(new)
                mine.append({"badlo": name, "maan": new, "shabd": word, **({"jhat": 1} if jhat else {})})

        def dikhao(word: str, everything: bool = True) -> None:
            for k in laid["atom"]:
                if k not in shown:
                    shown.add(k)
                    put(k, {"dikhe": 1}, word)
        for p in r.get("pal") or []:
            word, kriya, cheez = str(p.get("shabd") or ""), str(p.get("kriya") or ""), str(p.get("cheez") or "")
            who = kaun(cheez, laid)
            step = kadam(p.get("tak")) or kadam(f"{cheez} {p.get('dikhe') or ''}")
            if kriya in GAYA and who == [GINTI]:
                put(GINTI, {"dikhe": 0}, word)
                continue
            if not who and not step:
                why.append(f"'{word}': {cheez or p.get('tak')} is no atom, bond or step of this molecule (its atoms: {', '.join(laid['atom'])}; steps: valence electron, ek-ek jodi ka bandh, octet, double bond, formal charge, doosra roop, asli molecule)")
                continue
            dikhao(word)
            if not step:
                for k in who:
                    put(k, {"roshan": 1}, word)
                    lit.append(k)
                continue
            if step == 7:                                # the next canonical form: another drawing of the same molecule
                if len(laid["roop"]) < 2:
                    why.append(f"'{word}': this molecule has one form only")
                    continue
                form = (form + 1) % len(laid["roop"]) if at >= 5 else 0
                want = laid["roop"][form]
            else:
                want = laid["pal"][step]
            if step == 1:
                put(GINTI, {"dikhe": 1}, word)
                mine.append({"likho": f"{got['ginti']} = {got['kul']}", "shabd": word})
            if step == 5 and at < 5:                     # which pair becomes the second bond: an arrow from it to the bond
                for i, (a, b) in enumerate(got["jude"]):
                    more = got["roop"][0]["bandh"][i] - got["ek_bandh"][i]
                    giver = a if b == got["beech"] else b
                    if more > 0 and got["akele"][giver] > got["roop"][0]["akele"][giver]:
                        mine.append({"teer": [f"{laid['atom'][giver]}: jodi{max(1, (got['akele'][giver] + 1) // 2)}", f"bandh {i + 1}: beech"], "shabd": word})
            for name, maan in want.items():
                own = {k: v for k, v in maan.items() if k != "bindu"}
                if "bindu" in maan and now[name].get("bindu") != maan["bindu"]:
                    put(name, {"bindu": maan["bindu"]}, word, True)
                put(name, own, word)
            if step >= 4 and now[GINTI].get("dikhe") and step != 4:
                put(GINTI, {"dikhe": 0}, word)
            at = max(at, step) if step != 7 else max(at, 6)
        if mine:
            out[str(n)] = mine
        if why or not mine:
            baaki[n] = why or ["nothing happens on the screen"]
    return {"vastu": laid["vastu"], "n": out, "baaki": baaki}


def kosh_naam(spec: dict) -> dict:
    """{a name the lines may use: what it is}, for the heading's list of things."""
    laid = padho(spec)
    return {str(spec.get("kosh") or spec.get("molecule")): "a molecule's electron-dot structure", **{k: "an atom of it" for k in dict.fromkeys([*laid["got"]["atom"], *laid["atom"]])}, "Bandh": "its bonds", "Lone pair": "its electrons that are in no bond",
            "Valence electron": "how many electrons are still to be placed"}


def problems(soch_form: dict, tags: dict) -> list:
    """What is missing or wrong in the molecules a film's form gives."""
    said = soch_form.get("lewis")
    if not said:
        return []
    if not isinstance(said, dict):
        return ["lewis: an object with the molecule of each such world"]
    where, out = {int(r.get("n") or 0): str(r.get("duniya") or "") for r in tags.get("lines") or []}, []
    for world, spec in said.items():
        rows = [r for r in soch_form.get("lines") or [] if where.get(int(r.get("n") or 0)) == world]
        if not rows:
            out.append(f"lewis: {world}: no line stands in this world")
            continue
        try:
            got = ek_duniya(spec if isinstance(spec, dict) else {}, rows)
            out += [f"lewis: {world}: {x} leaves the picture" for x in vastu.outside(vastu.things(got["vastu"]))]
        except (lewis.Galat, vastu.VastuError, KeyError, TypeError, ValueError, IndexError) as exc:
            out.append(f"lewis: {world}: {exc}")
            continue
        out += [f"line {n}: {w}" for n, why in got["baaki"].items() for w in why]
    return out


TASK = """
AN ELECTRON-DOT (LEWIS) STRUCTURE is built by BIE, step by step, with every electron counted: give only the molecule, in that film's soch file:
"lewis": {"<the world's name>": {"molecule": "NO2-" (or "CO3^2-", "NH3", "CO2"), "kosh": the name your lines use}}; for one with no single atom in the middle
{"atom": ["C", "C", "H", "H", "H", "H"], "jude": [[0, 1], [0, 2], [0, 3], [1, 4], [1, 5]], "charge": 0, "kosh": ...}; "phaila": true where the book lets a third-period atom
take more than eight (H₂SO₄). One molecule in one world (scale "abstract"); it has no saamaan. A line says only how far it has come, in "tak": "valence electron gino", "dhaancha", "ek-ek
jodi ka bandh", "octet poora", "double bond" (or triple), "formal charge", "doosra roop" (the next canonical form), "asli molecule" (the one real molecule, with its partial bonds). It may light an
atom ("N", "pehla O", "dono O"). Never write a count of electrons or a formal charge yourself: BIE has worked it out, and your line must agree with it.
"""
