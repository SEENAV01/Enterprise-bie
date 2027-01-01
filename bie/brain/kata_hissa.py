"""A piece of an area that is cut out and put into an empty place of the same shape (1 January 2027; NIYAM TG-197).

"Pehle aadhe time mein velocity 10 se jitni upar thi, baad ke aadhe mein utni hi neeche rahi. Dono barabar kat gaye": that two areas are alike is
seen when the one is laid in the other, and by no number. The form had listed the two as slope triangles (``naap.tikona``): they stood on the
wrong side of the line, with "Δt" and "Δv" on them, and nothing could move. Here such a triangle becomes a piece (``naap.kata``) whose corner is on
the side that the words say, and a piece that goes to another is turned half round or moved along, only when it then covers it corner by
corner: two areas that are not alike never come to lie on each other."""
from __future__ import annotations

import re

HISSA = re.compile(r"(?i)\btriangle\b|\bhiss\w*|\btukd\w*")
AREA_KI = re.compile(r"(?i)\bbhar\w*|\bkhaali\b|\bkat(?:\s|$|kar|ta|ti|a\b)|\bghoom\w*|\bkhisk\w*")
DHALAAN = re.compile(r"(?i)\bslope\b|\bdhalaan\b|Δ|\bjhuk\w*|\btangent\b")
NEECHE, UPAR = re.compile(r"(?i)\b(?:line|lakeer|curve|rekha)\s+ke\s+neeche\b"), re.compile(r"(?i)\b(?:line|lakeer|curve|rekha)\s+ke\s+upar\b")
CARD = "naap.kata"


def pehchano(cheezein: list, rows: list) -> list:
    """The listed things, each triangle whose words are of an area and not of a slope as a piece of it, its corner under the line or over it as they say."""
    out = []
    for x in cheezein:
        m = x.get("maan") or {}
        says = " ; ".join([str(x.get("naam")), *(str(p.get("dikhe") or "") for r in rows for p in r.get("pal") or [] if p.get("cheez") == x["naam"])])
        if x.get("card") != "naap.tikona" or x.get("saath") or not {"x1", "y1", "x2", "y2"} <= set(m) or not (HISSA.search(says) and AREA_KI.search(says)) or DHALAAN.search(says) or bool(NEECHE.search(says)) == bool(UPAR.search(says)):
            out.append(x)
            continue
        (x1, y1), (x2, y2) = (float(m["x1"]), float(m["y1"])), (float(m["x2"]), float(m["y2"]))
        kona = next(c for c, over in (((x2, y1), y1 > y2), ((x1, y2), y2 > y1)) if over == bool(UPAR.search(says)))      # of the two right angles on this slanting side, the one on the side that is said
        out.append({**{k: v for k, v in x.items() if k != "maan"}, "card": CARD, "maan": {"x1": x1, "y1": y1, "x2": kona[0], "y2": kona[1], "x3": x2, "y3": y2, "kone": 3,
                    **({"khaali": 1} if re.search(r"(?i)\bkhaali\b", str(x.get("naam"))) else {}), **({"rang": m["rang"]} if m.get("rang") else {})}})
    return out


def kone(maan: dict) -> list:
    return [(float(maan[f"x{i}"]), float(maan[f"y{i}"])) for i in range(1, 1 + int(float(maan.get("kone") or 3)))]


def _ek_se(a: list, b: list, tol: tuple) -> bool:
    """Two sets of corners are the same corners, in any order."""
    return len(a) == len(b) and all(any(abs(p[0] - q[0]) <= tol[0] and abs(p[1] - q[1]) <= tol[1] for q in b) for p in a) and all(any(abs(p[0] - q[0]) <= tol[0] and abs(p[1] - q[1]) <= tol[1] for p in a) for q in b)


def baithe(a: dict, b: dict) -> dict | None:
    """How the piece ``a`` comes to lie in the place ``b``: {"ghoom": 1, "gx", "gy"} by half a turn, {"khiska": 1, "jx", "jy"} along; None when they are not alike."""
    A, B = kone(a), kone(b)
    if len(A) != len(B):
        return None
    wide = [max(abs(p[i] - q[i]) for p in B for q in B) for i in (0, 1)]
    tol = (1e-3 * wide[0] + 1e-9, 1e-3 * wide[1] + 1e-9)
    mid = lambda P, i: sum(p[i] for p in P) / len(P)
    d = (mid(B, 0) - mid(A, 0), mid(B, 1) - mid(A, 1))
    if _ek_se([(p[0] + d[0], p[1] + d[1]) for p in A], B, tol):
        return {"khiska": 1, "jx": round(d[0], 6), "jy": round(d[1], 6)}
    c = ((mid(A, 0) + mid(B, 0)) / 2, (mid(A, 1) + mid(B, 1)) / 2)
    if _ek_se([(2 * c[0] - p[0], 2 * c[1] - p[1]) for p in A], B, tol):
        return {"ghoom": 1, "gx": round(c[0], 6), "gy": round(c[1], 6)}
    return None


def par_hai(world: dict, rekha: str, piece: str) -> bool:
    """A side of the piece lies along this level or upright line of its graph."""
    i = {"naap.leti": 1, "naap.khadi": 0}.get(world[rekha]["card"]["id"])
    if i is None or world[rekha]["par"] != world[piece]["par"]:
        return False
    at = float(world[rekha]["maan"]["maan"])
    return sum(abs(q[i] - at) < 1e-6 * (1 + abs(at)) for q in kone(world[piece]["maan"])) >= 2


def tika_hai(world: dict, rekha: str) -> bool:
    """A piece that stands in the picture lies along this line: the line stays as long as the piece does, spoken of or not."""
    return any(x["card"]["id"] == CARD and x["maan"].get("dikhe") and par_hai(world, rekha, c) for c, x in world.items())


def chalo(world: dict, pal: list) -> tuple:
    """(the line's moments, why not): a piece that goes to another's place by its name; and as a piece comes, the level or upright line that one of its sides lies on
    comes with it, and an area that was filled under the same line goes: with it there, the cut piece and the empty place are not seen."""
    out, why, aaye = [], [], {c for c, x in world.items() if x["maan"].get("dikhe")}
    for p in pal:
        c = p.get("cheez")
        if c not in world or world[c]["card"]["id"] != CARD or p.get("kriya") == "mitna":
            out.append(p)
            continue
        others = [k for k, x in world.items() if k != c and x["par"] == world[c]["par"]]
        where = str(p.get("tak") or "").strip().lower() if isinstance(p.get("tak"), str) else ""
        there = next((k for k in others if world[k]["card"]["id"] == CARD and where and k.lower() in where), "")
        if c not in aaye:
            for k in others:
                if world[k]["card"]["id"] == "naap.kshetra" and k in aaye:
                    out.append({"shabd": p.get("shabd"), "cheez": k, "kriya": "mitna"})
                    aaye.discard(k)
                if k not in aaye and par_hai(world, k, c):
                    out.append({"shabd": p.get("shabd"), "cheez": k, "kriya": "dikhna"})
                    aaye.add(k)
            aaye.add(c)
        if there:
            how = baithe(world[c]["maan"], world[there]["maan"])
            if how is None:
                why.append(f"{p.get('shabd')!r}: {c} is to lie in {there} and the two are not alike: give their corners anew")
                continue
            out.append({**{k: v for k, v in p.items() if k not in ("tak", "se")}, "kriya": "roop badalna", "tak": how})
            continue
        out.append({**{k: v for k, v in p.items() if k not in ("tak", "se")}, "kriya": "dikhna" if p.get("kriya") in ("bharna-khaali", "aana-jaana", "judna", "roop badalna") else p.get("kriya")})
    return out, why
