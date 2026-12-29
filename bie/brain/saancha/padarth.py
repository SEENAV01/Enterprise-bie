"""What things are made of: the measures of common stuffs, each with where it is from (29 December 2026).

A writer who wants copper beside wood should name them, not look for their numbers: a number from his memory is a number nobody
checked, and the book often gives one of the three a model asks. So the slip says "copper" and code fills in what the law needs
(``jaal``: heat's ``K`` and ``garmi_m3``, sound's ``dabaav``, ``gamma``, ``ghanatva`` in a gas, ``B`` in a liquid, ``Y`` in a rod).

Every row of ``dhwani`` also has ``chaal``: the speed of sound somebody measured in it. It is not given to the model. It is the witness: a
test runs the model with the other numbers and asks whether it comes to this speed (within 2 in a hundred, all seven). Heat has no such
witness here; its two numbers were read in tables. All of them were looked up on 29 December 2026."""
from __future__ import annotations

HP, WP = "HyperPhysics (Georgia State University)", "Wikipedia, table of specific heat capacities"
YOUNG = f"{HP}, thermal conductivity, from Young, University Physics, 7th ed., table 15-5"
GAS = ["density at 0 °C and one atmosphere: Engineering ToolBox, gas densities, and HyperPhysics, densities", "gamma: Citizendium, heat capacity ratio", "chaal: OpenStax University Physics, speed of sound in various media"]
METAL = [f"Young's modulus: {HP}, elastic properties", f"density and chaal (a thin rod): {HP}, sound speeds in metals, from the Handbook of Chemistry and Physics, 65th ed."]

GARMI = {     # K in W/(m K), garmi_m3 in J/(m3 K): how much one cubic metre takes to be one degree warmer; rang: how a bar of it looks
    "chaandi": {"naam": "Chaandi", "K": 406.0, "garmi_m3": 2.44e6, "rang": "#d5dbe1", "srot": [YOUNG, WP]},
    "copper": {"naam": "Copper", "K": 385.0, "garmi_m3": 3.45e6, "rang": "#a65f3a", "srot": [YOUNG, WP]},
    "aluminium": {"naam": "Aluminium", "K": 205.0, "garmi_m3": 2.42e6, "rang": "#b9c2ca", "srot": [YOUNG, WP]},
    "peetal": {"naam": "Peetal", "K": 109.0, "garmi_m3": 3.27e6, "rang": "#cfa23f", "srot": [YOUNG, f"{HP}: 380 J/(kg K) and 8600 kg/m3"]},
    "loha": {"naam": "Loha", "K": 79.5, "garmi_m3": 3.54e6, "rang": "#6f767d", "srot": [YOUNG, WP]},
    "steel": {"naam": "Steel", "K": 50.2, "garmi_m3": 3.76e6, "rang": "#98a1a9", "srot": [YOUNG, WP]},
    "seesa": {"naam": "Seesa", "K": 34.7, "garmi_m3": 1.44e6, "rang": "#7b8088", "srot": [YOUNG, WP]},
    "kaanch": {"naam": "Kaanch", "K": 0.8, "garmi_m3": 2.1e6, "rang": "#a9cfc9", "srot": [YOUNG, WP]},
    "lakdi": {"naam": "Lakdi", "K": 0.12, "garmi_m3": 8.9e5, "rang": "#a4723f", "srot": [f"{YOUNG} (0.04 to 0.12: the most is used)", f"{WP}: 1.7 J/(g K); {HP}, elastic properties: 525 kg/m3"]},
}
DHWANI = {
    "hawa": {"naam": "Hawa", "dabaav": 1.013e5, "gamma": 1.40, "ghanatva": 1.293, "chaal": 331.0, "srot": GAS},
    "helium": {"naam": "Helium", "dabaav": 1.013e5, "gamma": 1.66, "ghanatva": 0.1786, "chaal": 965.0, "srot": GAS},
    "hydrogen": {"naam": "Hydrogen", "dabaav": 1.013e5, "gamma": 1.41, "ghanatva": 0.0899, "chaal": 1290.0, "srot": GAS},
    "co2": {"naam": "CO₂", "dabaav": 1.013e5, "gamma": 1.30, "ghanatva": 1.977, "chaal": 259.0, "srot": GAS},
    "paani": {"naam": "Paani", "B": 2.18e9, "ghanatva": 998.0, "chaal": 1482.0, "srot": [f"{HP}: compressibility 45.895 per Mbar at 20 °C; density 0.998 g/cm3", f"chaal: {HP}, sound speed in liquids, 20 °C"]},
    "aluminium": {"naam": "Aluminium", "Y": 7.0e10, "ghanatva": 2700.0, "chaal": 5000.0, "srot": METAL},
    "steel": {"naam": "Steel", "Y": 2.0e11, "ghanatva": 7900.0, "chaal": 5000.0, "srot": METAL},
}
OSX = "OpenStax, University Physics vol. 1, table 6.1 (approximate coefficients of friction)"
FARSH = {     # what stands on what: pakad (the grip before a slip), ghisav (during it); roop: what is looked across, what the ground is close by, what is far behind it, in English, for its picture
    "sookhi sadak": {"naam": "Sookhi sadak", "pakad": 1.0, "ghisav": 0.7, "roop": ("an empty asphalt village road in India on a clear morning", "plain grey dry asphalt", "green fields, a few trees, a pale sky filling the upper half"), "srot": [f"{OSX}: rubber on dry concrete"]},
    "geeli sadak": {"naam": "Geeli sadak", "pakad": 0.6, "ghisav": 0.4, "roop": ("an empty asphalt village road in India just after rain", "dark wet asphalt with a thin film of water that shines a little", "green fields, a few trees, a grey sky filling the upper half"), "srot": [f"{OSX}: rubber on wet concrete, 0.5 to 0.7 and 0.3 to 0.5: the middle is used"]},
    "lakdi ka farsh": {"naam": "Lakdi ka farsh", "pakad": 0.9, "ghisav": 0.7, "roop": ("the empty wooden floor of a large school hall", "plain polished wooden boards", "a plain light wall and a few tall windows filling the upper half"), "srot": [f"{OSX}: shoes on wood"]},
    "barf": {"naam": "Barf", "pakad": 0.1, "ghisav": 0.05, "roop": ("a wide frozen lake in the mountains on a cloudy morning", "smooth white-blue ice with a little frost on it", "snowy slopes and a pale sky filling the upper half"), "srot": [f"{OSX}: shoes on ice", "Hsu et al. 2015 measured 0.08 on wet ice and 0.20 on dry"]},
    "bilkul chikni barf": {"naam": "Bilkul chikni barf", "pakad": 0.0, "ghisav": 0.0, "roop": ("a wide frozen lake in the mountains on a clear morning", "smooth pale blue glassy ice with a few fine cracks", "snowy slopes and a pale sky filling the upper half"), "srot": ["chosen: no friction at all, as a law is thought through to its end; no real ice is so"]},
}
RAGAD = {"lakdi": (0.5, 0.3), "dhaatu": (0.5, 0.3)}      # a thing of this on a floor: OpenStax, the same table: wood on wood, metal on wood
AUR_NAAM = {"tamba": "copper", "taamba": "copper", "iron": "loha", "wood": "lakdi", "glass": "kaanch", "brass": "peetal", "silver": "chaandi", "lead": "seesa", "air": "hawa",
            "water": "paani", "carbon dioxide": "co2", "co₂": "co2", "aluminum": "aluminium"}


def farsh(naam: str) -> dict | None:
    """The ground of this name, or None when BIE has no checked number for it."""
    row = FARSH.get(str(naam or "").strip().lower())
    return None if row is None else dict(row, id=str(naam).strip().lower())


def kaun(naam: str, kaam: str) -> dict | None:
    """The row of this stuff for "garmi" or "dhwani", by any of its names; None when BIE has no checked number for it."""
    key = str(naam or "").strip().lower()
    rows = GARMI if kaam == "garmi" else DHWANI
    row = rows.get(AUR_NAAM.get(key, key))
    return None if row is None else dict(row, id=AUR_NAAM.get(key, key))


def naap(row: dict) -> dict:
    """Only what the law asks of it."""
    return {k: row[k] for k in ("K", "garmi_m3", "dabaav", "gamma", "B", "Y", "ghanatva") if k in row}


def suchi(kaam: str) -> str:
    return ", ".join(GARMI if kaam == "garmi" else DHWANI)
