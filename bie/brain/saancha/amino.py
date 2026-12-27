"""How amino acids enter respiration, as a shared model made by code from their structures (heading 12.6; Navin, 24
December 2026, 08:05: "alag molecules alag jagah kyun pahunchte hain").

NCERT 12.6 says the amino acids, "after deamination, depending on their structure", enter as pyruvic acid, acetyl CoA or
a stage of Krebs' cycle. Here that is worked out, not written: an amino acid's alpha amino group goes and C=O comes
(``molecule_badlaav.bina_amino``), and what is left is the pathway's own molecule when the two structures are one
(``molecule_badlaav.pehchaan_ek``). Each step is written with its whole hisaab (the water, the NAD⁺, the ammonia), so
``saancha.jaanch`` checks that every atom and charge is kept; the film, the game, the notes and the tutor read one model
(register 2.2, L.18). The step is the net change: in the body most amino groups first go to α-ketoglutarate
(transamination) and leave from glutamate as ammonia; the skeleton left is the same.

- ``bano``: the model from {name: smiles} of the amino acids and of the pathway's molecules;
- ``pravesh``: where each amino acid enters, {amino acid id: pathway molecule id};
- ``socho``: two questions whose answers the model works out: "pehle socho" (an amino acid's carbons, before its change
  is shown: which station?) and "ulta socho" (a station's molecule takes NH₂: which amino acid?), the use of the idea
  on an example the film has not shown.
No AI is asked.
"""
from __future__ import annotations

from .. import molecule_badlaav, pehchaan
from . import SCHEMA

PLACE = "koshika.koshika"
CARRIERS = {
    "anu.water": {"naam": "H₂O", "sutra": "H2O", "charge": 0, "aaya": "koshika ka paani"},
    "anu.nad-plus": {"naam": "NAD⁺", "sutra": "C21H28N7O14P2", "charge": 1, "aaya": "koshika mein rehta hai; NADH ETS mein phir NAD⁺ banta hai"},
    "anu.nadh": {"naam": "NADH", "sutra": "C21H29N7O14P2", "charge": 0},
    "kan.h-plus": {"naam": "H⁺", "sutra": "H", "charge": 1},
}
AMMONIA = {"naam": "NH₃ (ammonia)", "sutra": "H3N", "charge": 0, "smiles": "N"}


def _id(name: str, smiles: str) -> str:
    return pehchaan.cid(name, smiles=smiles, kind="anu")


def bano(amino: dict, raasta: dict, heading: str = "12.6") -> dict:
    """A bie.saancha/1 model of the amino acids of ``amino`` ({name: smiles}) entering the pathway whose molecules are
    ``raasta`` ({name: smiles}). An amino acid whose skeleton is none of the pathway's molecules gets no step."""
    from rdkit.Chem.rdMolDescriptors import CalcMolFormula
    from rdkit import Chem
    things = {k: dict(v) for k, v in CARRIERS.items()}
    nh3 = _id("ammonia", "N")
    things[nh3] = dict(AMMONIA)
    steps, start = [], {f"anu.water@{PLACE}": 0, f"anu.nad-plus@{PLACE}": 0}
    stations = {_id(n, s): (n, s) for n, s in raasta.items()}
    for sid, (name, smiles) in stations.items():
        things[sid] = {"naam": name, "sutra": CalcMolFormula(Chem.MolFromSmiles(smiles)), "charge": 0, "smiles": smiles,
                       "carbon": molecule_badlaav.carbons(smiles), "padaav": True}
    for name, smiles in amino.items():
        left = molecule_badlaav.bina_amino(smiles)
        station = next((sid for sid, (_, s) in stations.items() if left and molecule_badlaav.pehchaan_ek(s, left)), "")
        aid = _id(name, smiles)
        things[aid] = {"naam": name, "sutra": CalcMolFormula(Chem.MolFromSmiles(smiles)), "charge": 0, "smiles": smiles,
                       "carbon": molecule_badlaav.carbons(smiles), "aaya": "protein ke tootne se (protease)"}
        if not station:
            continue
        start[f"{aid}@{PLACE}"] = 1
        for k in ("anu.water", "anu.nad-plus"):          # one for each amino acid: with one in all, only the first ever ran
            start[f"{k}@{PLACE}"] += 1
        steps.append({"id": f"pravesh-{aid.split('.', 1)[1]}", "naam": f"{name} se NH₂ hata",
                      "leta": {f"{aid}@{PLACE}": 1, f"anu.water@{PLACE}": 1, f"anu.nad-plus@{PLACE}": 1},
                      "deta": {f"{station}@{PLACE}": 1, f"{nh3}@{PLACE}": 1, f"anu.nadh@{PLACE}": 1,
                               f"kan.h-plus@{PLACE}": 1},
                      "kehna": f"{name} ka amino group (NH₂) jaata hai aur uski jagah C=O aata hai; "
                               f"{things[aid]['carbon']} carbon ka dhaancha wahi rehta hai, jo {stations[station][0]} hai."})
    return {"schema": SCHEMA, "id": "amino_pravesh", "naam": "Amino acid respiration ke raaste mein kaise aate hain",
            "heading": [heading],
            "srot": {"kitab": "NCERT Class 11 Biology, Chapter 12, 12.6 (amino acids after deamination enter as pyruvic "
                              "acid, acetyl CoA or a stage of Krebs' cycle, by their structure)",
                     "vigyan": "the net change of oxidative deamination; transamination leaves the same keto acid "
                               "(Lehninger Principles of Biochemistry, amino acid oxidation)"},
            "had": "Net badlaav likha hai: sharir mein zyaadatar amino group pehle α-ketoglutarate ko diya jaata hai "
                   "(transamination), phir glutamate se NH₃ nikalta hai. Bacha dhaancha wahi rehta hai.",
            "jagahen": {PLACE: {"naam": "Koshika"}}, "cheezein": things, "shuru": start, "kadam": steps,
            # what the book says comes out: each amino acid's own station, its NH₃, and the NADH of the oxidation
            "nateeja": sorted({k for s in steps for k in s["deta"]}),
            "agar": [], "kitab": []}


def pravesh(model: dict) -> dict:
    """{amino acid id: the pathway molecule it enters as}."""
    out = {}
    for step in model.get("kadam") or []:
        aid = next(k.split("@")[0] for k in step["leta"] if (model["cheezein"].get(k.split("@")[0]) or {}).get("aaya", "").startswith("protein"))
        out[aid] = next(k.split("@")[0] for k in step["deta"] if (model["cheezein"].get(k.split("@")[0]) or {}).get("padaav"))
    return out


def _with_carbons(model: dict, thing: str) -> str:
    t = model["cheezein"][thing]
    return f"{t['naam']} ({t['carbon']} carbon)"


def socho(model: dict, pehle: str = "", ulta: str = "") -> dict:
    """{"pehle": question, "ulta": question} for the amino acid ``pehle`` (an id; its change not yet shown) and the
    amino acid ``ulta`` whose station takes NH₂ back; each {"sawaal", "options", "sahi", "kyun"} as saancha.sawaal's."""
    from .sawaal import _one
    goes = pravesh(model)
    stations = sorted({v for v in goes.values()}, key=lambda s: model["cheezein"][s]["carbon"])
    out = {}
    if pehle in goes:
        a = model["cheezein"][pehle]
        right = _with_carbons(model, goes[pehle])
        q = _one("pehle-socho", pehle, f"Pehle tum socho: {a['naam']} mein {a['carbon']} carbon hain. Iska NH₂ hate aur "
                 "uski jagah C=O aaye, to yeh raaste ke kis padaav jaisa ban jaayega?", right,
                 [_with_carbons(model, s) for s in stations if s != goes[pehle]],
                 f"NH₂ jaata hai, carbon wahi rehte hain: {a['carbon']} carbon ka dhaancha "
                 f"{model['cheezein'][goes[pehle]]['naam']} jaisa hai.")
        if q:
            out["pehle"] = q
    if ulta in goes:
        st = model["cheezein"][goes[ulta]]
        right = model["cheezein"][ulta]["naam"]
        q = _one("ulta-socho", ulta, f"Ab ulta socho: {st['naam']} ({st['carbon']} carbon) ke C=O ki jagah NH₂ lag jaaye, "
                 "to kaun sa amino acid banega?", right,
                 [model["cheezein"][a]["naam"] for a in goes if a != ulta],
                 f"Dhaancha wahi {st['carbon']} carbon ka rehta hai, sirf C=O ki jagah NH₂ aata hai: {right}. "
                 "Yahi raasta ulta chalkar koshika amino acid banati bhi hai (amphibolic).")
        if q:
            out["ulta"] = q
    return out
