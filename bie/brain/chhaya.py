"""The chhaya (shadow) of a heading: BIE's blueprint of what every teacher line shows, written after the script and never
changing it (design v2, padav 2, route B).

Navin, 6 December 2026, 09:26: "Chhaya sirf padhne ka note nahi, balki BIE ke engines ka pakka blueprint honi chahiye,
jisse film banne se pehle hi code galtiyan pakad le, Almaari se purani tasveerein reuse ho sakein, aur aage film banane
wale AI ko bilkul andaaza na lagana pade ... Hamesha Script ki aatma ... Agar script ka koi visual aaj ke saanchon mein
fit nahi hota, toh script nahi badlegi, BIE ko uske liye naya saancha ya tareeka seekhna hoga ... Chhaya extra bojh na
bane balki aage ka poora time aur tokens bachaye."

A chhaya is a heading's sawaal-suchi tags (``bie.line-tags/1``, ``bie/brain/sawaal.py``), one file per film of the
heading. The writer of a whole heading writes the heading's things and worlds once (``kosh``, schema
``bie.chhaya-kosh/1``) and one lines file per film (``bie.chhaya-lines/1``); ``films`` joins them into the per-film tags
that ``sawaal.check`` and ``sawaal.compare`` read, and ``check_heading`` checks them all. Three readings of a chhaya:

* ``jaan``: the life meter: lines where something goes, changes or acts against lines where nothing moves, worlds where
  something keeps moving behind the lines, questions asked by an action, the misaal and story lines;
* ``almaari``: for each thing of the vastu-kosh, whether BIE already draws it by code (a molecule of the kit, from its
  real structure) or an earlier film painted it (rule D8: a painted picture is memory to learn from, not to copy), or it
  is new;
* ``naye``: the new saanche the lines asked for (their ``naya`` field): what BIE has to learn, the script unchanged.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from . import sawaal

HERE = Path(__file__).parent
KOSH_SCHEMA = "bie.chhaya-kosh/1"
LINES_SCHEMA = "bie.chhaya-lines/1"
STILL_KRIYA = ("dikhna", "bas dikhana", "chamakna", "naapna")   # nothing goes, changes or acts: a thing is shown or lit
CARD_ONLY = ("bas dikhana", "dikhna")                             # a question with these is asked by a card, not an act
GOLDEN = sawaal.NAMUNA_TAGS / "11.6.3a.json"                       # Navin's golden namuna, the level a chhaya is set beside

# other names a script uses for a molecule BIE's kit draws by code (bie/brain/molecule_kit.json)
KIT_ALIASES = {
    "CO2": ("carbon dioxide",), "H2O": ("paani", "water"), "O2": ("oxygen",), "H+": ("proton", "hydrogen ion"),
    "e-": ("electron",), "Pi": ("phosphate", "inorganic phosphate"), "NADP+": ("nadp",),
    "3-PGA": ("pga", "phosphoglycerate", "3-phosphoglycerate", "phosphoglyceric acid", "3-phosphoglyceric acid"),
    "G3P": ("triose phosphate", "pgal", "glyceraldehyde 3-phosphate", "glyceraldehyde-3-phosphate", "gap"),
    "RuBP": ("ribulose bisphosphate", "ribulose 1,5-bisphosphate", "ribulose-1,5-bisphosphate"),
    "glucose": ("c6h12o6",), "PEP": ("phosphoenolpyruvate",), "OAA": ("oxaloacetate", "oxaloacetic acid"),
    "malate": ("malic acid",), "pyruvate": ("pyruvic acid",),
}
# what the golden film's pictures show (bie/brain/namuna_film/<heading>/pictures/<id>.jpg)
PICTURE_ALIASES = {
    "v2-chloroplast": ("chloroplast",), "v2-membrane": ("thylakoid membrane", "thylakoid", "membrane", "jhilli"),
    "v2-atp": ("atp synthase",), "v2-ps2": ("ps ii", "photosystem ii", "p680"), "d-dam-section": ("baandh", "dam"),
    "mitchell-1": ("peter mitchell", "mitchell"), "nobel-1": ("nobel",),
}
# words that say what kind of thing a name is, not which: "CO₂ molecule" is the kit's CO₂
GENERIC = {"molecule", "molecules", "anu", "ion", "ions", "ka", "ki", "ke", "ek", "gola", "gole", "the", "a"}
SUB = str.maketrans("₀₁₂₃₄₅₆₇₈₉⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻ᵢ", "01234567890123456789+-i")


def _norm(text: str) -> str:
    text = re.sub(r"\([^)]*\)", " ", str(text or "")).translate(SUB).lower()
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9+\- ]+", " ", text)).strip()


def _key(text: str) -> str:
    """A name without spaces, dashes or generic words: "CO₂ molecule" and "co2" meet."""
    return "".join(w for w in _norm(text).replace("-", " ").split() if w not in GENERIC)


def films(kosh: dict, parts: dict) -> dict:
    """{film id: ``bie.line-tags/1``} from a heading's kosh (vastu-kosh and worlds, once) and its lines file per film. Each
    thing carries the id it has in every output of BIE (``pehchaan``, register L.18), given by code."""
    from . import pehchaan
    ids = pehchaan.of_chhaya(kosh)
    kosh = dict(kosh, vastu_kosh=[dict(v, id=ids[str(v.get("naam"))]) if isinstance(v, dict) and str(v.get("naam")) in ids else v
                                  for v in kosh.get("vastu_kosh") or []])
    return {film: {"schema": sawaal.SCHEMA, "film": film, "heading": kosh.get("heading") or "",
                   "vastu_kosh": kosh.get("vastu_kosh") or [], "duniya": kosh.get("duniya") or [],
                   "lines": (part or {}).get("lines") or []}
            for film, part in parts.items()}


def check_heading(kosh: dict, parts: dict, texts: dict, lists: dict | None = None) -> list:
    """Every way a heading's chhaya breaks the sawaal-suchi: the kosh's problems once, each film's lines with its id.
    ``texts`` is {film id: [teacher line, ...]}."""
    lists = lists or sawaal.load()
    problems, seen = [], set()
    for film in texts:
        if film not in parts:
            problems.append(f"{film}: its lines file was not written")
    for film, tags in films(kosh, parts).items():
        if film not in texts:
            problems.append(f"{film}: not a film of this heading")
            continue
        for p in sawaal.check(tags, texts[film], lists):
            if p.startswith("line"):
                problems.append(f"{film} {p}")
            elif p not in seen:
                seen.add(p)
                problems.append(p.replace("schema: " + sawaal.SCHEMA, "kosh schema: " + KOSH_SCHEMA))
    return problems


def happening(row: dict) -> bool:
    """Something goes, changes or acts on this line (not only shown, lit or measured)."""
    return bool(str(row.get("raasta") or "").strip() or str(row.get("badlaav") or "").strip()
                or row.get("kriya") not in STILL_KRIYA)


def _kaam(row: dict) -> list:
    k = row.get("kaam")
    return [k] if isinstance(k, str) else list(k or [])


def jaan(tags_list) -> dict:
    """The life meter of one or more films' tags: how many lines show something happening, how many worlds keep something
    moving behind their lines, how questions are asked, and how many lines are a misaal, a story or an experiment."""
    if isinstance(tags_list, dict):
        tags_list = [tags_list]
    rows = [row for tags in tags_list for row in tags.get("lines") or []]
    used = {row.get("duniya") for row in rows}
    worlds = {}
    for tags in tags_list:
        for w in tags.get("duniya") or []:
            if w.get("naam") in used:
                worlds[w.get("naam")] = w
    asks = [row for row in rows if "sawaal" in _kaam(row)]
    kinds = {}
    for row in rows:
        kinds[row.get("kriya")] = kinds.get(row.get("kriya"), 0) + 1
    count = len(rows)
    live = sum(1 for row in rows if happening(row))
    return {
        "lines": count,
        "happening": live,
        "happening_percent": round(100 * live / count, 1) if count else 0.0,
        "still": count - live,
        "trips": sum(1 for row in rows if str(row.get("raasta") or "").strip()),
        "changes": sum(1 for row in rows if str(row.get("badlaav") or "").strip()),
        "worlds": len(worlds),
        "worlds_flowing": sum(1 for w in worlds.values() if str(w.get("peeche_chalti") or "").strip()),
        "asks": len(asks),
        "asks_by_action": sum(1 for row in asks if row.get("kriya") not in CARD_ONLY),
        "misaal": sum(1 for row in rows if "misaal" in _kaam(row)),
        "kahani": sum(1 for row in rows if "kahani" in _kaam(row)),
        "prayog": sum(1 for row in rows if "prayog" in _kaam(row)),
        "kriya": dict(sorted(kinds.items(), key=lambda kv: (-kv[1], str(kv[0])))),
        "naye": sum(1 for row in rows if str(row.get("naya") or "").strip()),
    }


def golden_jaan() -> dict:
    """The life meter of Navin's golden namuna (11.6.3a, 48 lines), the level a new chhaya is set beside."""
    return jaan(json.loads(GOLDEN.read_text(encoding="utf-8")))


def almaari_index(root: Path | None = None) -> list:
    """What BIE can already show without painting anew: every molecule of the kit (drawn by code from its real structure)
    and every golden picture whose subject is known (painted for that film; D8: learn from it, do not copy it)."""
    root = Path(root or HERE)
    kit = json.loads((root / "molecule_kit.json").read_text(encoding="utf-8")).get("molecules") or {}
    entries = [{"id": name, "kind": "code", "where": "molecule kit: BIE draws it by code",
                "aliases": sorted({_key(name), *(_key(a) for a in KIT_ALIASES.get(name, ()))})} for name in kit]
    for folder in sorted((root / "namuna_film").glob("*/pictures")):
        heading = folder.parent.name
        for picture in sorted(folder.glob("*.jpg")):
            aliases = PICTURE_ALIASES.get(picture.stem)
            if aliases:
                entries.append({"id": picture.stem, "kind": "picture",
                                "where": f"golden {heading}: painted picture {picture.stem} (D8: seekhne ke liye, copy nahi)",
                                "aliases": [_norm(a) for a in aliases]})
    return entries


def almaari(kosh_or_tags: dict, index: list | None = None) -> list:
    """For each thing of the vastu-kosh: where BIE already has it (``code``: the molecule kit draws it, only at the scale of
    atoms and molecules; ``picture``: a golden film painted it) or ``naya``."""
    index = almaari_index() if index is None else index
    out = []
    for thing in kosh_or_tags.get("vastu_kosh") or []:
        name = str(thing.get("naam") or "")
        small = thing.get("scale") in ("kan", "anu")
        hit = None
        if small:
            key = _key(name)
            hit = next((e for e in index if e["kind"] == "code" and key in e["aliases"]), None)
        if hit is None:
            words = f" {_norm(name)} "
            hit = next((e for e in index if e["kind"] == "picture" and any(f" {a} " in words for a in e["aliases"])), None)
        out.append({"naam": name, "kind": hit["kind"] if hit else "naya", "id": hit["id"] if hit else "",
                    "where": hit["where"] if hit else "nayi tasveer ya naya saancha banana hoga"})
    return out


def naye(tags_by_film: dict) -> list:
    """The new saanche the lines asked for: [{film, n, naya, dekhna}]."""
    return [{"film": film, "n": row.get("n"), "naya": str(row.get("naya")).strip(), "dekhna": row.get("dekhna") or ""}
            for film, tags in tags_by_film.items() for row in tags.get("lines") or [] if str(row.get("naya") or "").strip()]
