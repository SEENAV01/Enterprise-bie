"""One thing of many pieces, seen on a real picture (29 December 2026).

``saancha/jaal`` finds what every bit of a string, of the air, of a rod or of the sea does; this lays it on one of BIE's own pictures.
The writer says only where the thing is on the picture, how it looks (``roop``), which bits are watched and what each step says. How far
to enlarge a move that is too small for the eye, what each bit does at each moment, and whether a step's words are what the picture
does: all that is worked out here.

``dikhao`` is the whole form:
- ``roop``: "dori" (a line whose bits go across it), "parat" (bits crowded and spread along a way), "taap" (light on a painted bar, stronger
  where there is more), "paani" (water, its top moved);
- ``kahan``: where it is, {"se": [x, y], "tak": [x, y]} in percent of the picture's sides, or the name of a place on the picture's map (its
  length from left to right); ``mota``: how thick or wide there (a rod: one number for each of its stretches); ``tal``: the bed under
  the water, [[x, y], ...] in percent, or a place's name;
- ``nishaan``: {a nishaan of the model: {"naam": what is written, "rang", "nx", "ny"}}: the bits that are watched;
- ``kadam``: the steps, each {"tak": the model's moment it runs to, "der": seconds on the screen, "bol": the line said, "kahe": {who:
  what it does}}; who is a nishaan or "lehar" (the wave itself), what is one of ``KARE``. Code looks whether it is so: another AI's
  page said a bit went to and fro while it went up and down (its fifteenth task), and said a thing moved that stood (its fourteenth).

Nothing here knows a subject or a picture. No AI is asked.
"""
from __future__ import annotations

from . import vastu
from .saancha import jaal

GHADI = "Ghadi"
ROOP = {"dori": "jaal.dori", "parat": "jaal.parat", "taap": "jaal.taap", "paani": "jaal.paani"}
KARE = ("upar", "neeche", "daayein", "baayein", "wapas", "ruka", "badha", "ghata", "ulta", "seedha")
DIKHE = 2.0                          # of 100: a move smaller than this is not seen
RUKA = 0.8                           # and one smaller than this is no move
UNCHA = {"dori": 9.0, "paani": 7.5}      # how far, at the most, a line's bit and the water's top go on the picture
PASS = 0.6                           # in a way of bits: the most that a gap may close or open, of itself
AAGE = 12.0                          # how far a watched bit of water goes along


class Galat(ValueError):
    """The picture cannot show this run, and why."""


class Samay:
    """The screen's seconds and the model's, step by step."""

    def __init__(self, kadam, T):
        self.rows, u, t = [], 0.0, 0.0
        for i, k in enumerate(kadam, 1):
            der, tak = float(k.get("der") or 4), float(k.get("tak", t))
            if der <= 0 or not t - 1e-12 <= tak <= T * (1 + 1e-9):
                raise Galat(f"kadam {i}: tak {tak:g} is before the step before it or after the run's end ({T:g})")
            self.rows.append((u, u + der, t, min(tak, T)))
            u, t = u + der, tak
        self.U = u

    def t(self, u):
        for a, b, t0, t1 in self.rows:
            if u <= b:
                return t0 + (t1 - t0) * max(0.0, (u - a) / (b - a))
        return self.rows[-1][3]


def _jagah(where, world) -> tuple:
    """The thing's two ends on the picture, in the player's unit."""
    if isinstance(where, str):
        rows = [a for a in (world or {}).get("areas") or [] if a.get("name") == where]
        if not rows:
            raise Galat(f"kahan: the picture's map has no place {where!r}")
        pts = rows[0].get("poly") or [rows[0]["at"]]
        left, right = min(pts), max(pts)
        mid = lambda x: [y for px, y in pts if abs(px - x) < 2]
        where = {"se": [left[0], sum(mid(left[0])) / len(mid(left[0]))], "tak": [right[0], sum(mid(right[0])) / len(mid(right[0]))]}
    try:
        (x1, y1), (x2, y2) = where["se"], where["tak"]
        return float(x1), float(y1) * vastu.HIGH / 100, float(x2), float(y2) * vastu.HIGH / 100
    except (KeyError, TypeError, ValueError):
        raise Galat("kahan: {\"se\": [x, y], \"tak\": [x, y]} in percent, or a place's name on the map") from None


def _jaali(value, U: float, nx: int = 91, har: int = 14) -> dict:
    """value(part of the length, screen second) as a net a card can read."""
    nt = max(2, min(400, 40000 // nx, round(U * har) + 1))
    rows = [value(i / (nx - 1), U * j / (nt - 1)) for j in range(nt) for i in range(nx)]
    top = max(max(map(abs, rows)), 1e-300)
    return {"x": [0.0, 1.0], "t": [0.0, U], "nx": nx, "nt": nt, "k": top / 9999, "v": [round(9999 * v / top) for v in rows]}


def _dhaaga(value, U: float, har: int = 14) -> list:
    """value(screen second) as one thread."""
    n = max(2, min(380, round(U * har) + 1))
    v = [value(U * i / (n - 1)) for i in range(n)]
    h = U / (n - 1)
    return [[round(U * i / (n - 1), 4), round(v[i], 4), round((v[min(i + 1, n - 1)] - v[max(i - 1, 0)]) / (h * (min(i + 1, n - 1) - max(i - 1, 0))), 4)] for i in range(n)]


def drishya(model: dict, dikhao: dict, world: dict | None = None, *, jaancho: bool = True) -> dict:
    """The world of one run on one picture: {"tasveer", "cheezein", "kadam": [{"bol", "badlo", "ms"}], "khabar": what each watched thing does
    in each step, "bada": how many times each move is enlarged beside the thing's own length}. Galat when the form, the model or a
    step's words are not right."""
    roop = dikhao.get("roop")
    if roop not in ROOP:
        raise Galat(f"roop: one of {', '.join(ROOP)}, not {roop!r}")
    if not dikhao.get("kadam"):
        raise Galat("kadam: the steps")
    run = jaal.chalao(model)
    fits = {"dori": run.kism == "lehar" and jaal.kaanoon(dict(model["hisse"][0], bhaar_m=1) if "tanaav" in model["hisse"][0] else model["hisse"][0]) not in jaal.SAATH,
            "parat": run.kism == "lehar" and "beha" not in run.__dict__, "taap": run.kism == "behav", "paani": "beha" in run.__dict__}
    if not fits[roop]:
        raise Galat(f"roop: {roop} is not how this run ({run.kism}) looks: " + {"dori": "its bits do not go across it", "parat": "it is not a wave along a way", "taap": "it is not a level along a bar", "paani": "it is not water"}[roop])
    samay = Samay(dikhao["kadam"], model["T"])
    x1, y1, x2, y2 = _jagah(dikhao.get("kahan"), world)
    lamb, L = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5, run.x[-1]
    if lamb < 10:
        raise Galat(f"kahan: the thing is only {lamb:.0f} of 100 long on the picture; nothing along it could be seen")
    ex, ey = (x2 - x1) / lamb, (y2 - y1) / lamb
    beha = jaal.Chaal(model, "lehar", run.x, run.t, run.beha) if roop == "paani" else None
    field = (lambda s, u: -beha.dhaal(s * L, samay.t(u))) if roop == "paani" else (lambda s, u: run.u_par(s * L, samay.t(u)))
    net = _jaali(field, samay.U)
    top, kad = net["k"] * 9999, dict(dikhao.get("bada") or {})
    if roop == "parat":                  # the gap between two bits may close by PASS at the most, and the bit's own move is as great as that lets it
        steep = max(abs(net["v"][j * 91 + i + 1] - net["v"][j * 91 + i]) for j in range(net["nt"]) for i in range(90)) * net["k"] * 90 / lamb
        k = float(kad.get("k") or min(PASS / steep if steep else 1e30, 14 / top))
    elif roop == "taap":
        k = 1.0
    else:
        k = float(kad.get("k") or UNCHA[roop] / top)
    seen = [abs(v) for name in dikhao.get("nishaan") or {} if name in (model.get("nishaan") or {}) for v in run.samay_par(name)] if roop == "paani" else []
    aage = float(kad.get("aage") or 0) or (AAGE / max(seen) if seen and max(seen) else 0)        # by the bits that are watched: in shallow water a bit goes much farther
    clock = f"{{{GHADI}.pal}}"
    out = [{"naam": GHADI, "card": "naap.ghadi", "x": 90, "y": 14, "maan": {"pal": 0, "dikhe": 0}}]
    maan = {"x1": round(x1, 3), "y1": round(y1, 3), "x2": round(x2, 3), **({"y2": round(y2, 3)} if roop != "paani" else {}), **({"k": k} if roop != "taap" else {})}
    taar = {"kh": net}
    mota = dikhao.get("mota")
    if roop == "dori" and mota:
        maan["mota"] = float(mota)
    if roop == "parat" and mota:
        maan["h"] = float(mota)
    if roop == "taap":
        wide = mota if isinstance(mota, list) else [mota or 6]
        ends = [e.get("kitna", 0) for e in model["sire"] if e["kya"] == "bandha"] + [(model.get("shuru") or {}).get("kitna", 0)]
        maan.update(h1=float(wide[0]), h2=float(wide[-1]), jod=model["hisse"][0]["tak"] / L if len(model["hisse"]) > 1 else 2, kam=float(min(ends)), zyada=float(max(max(ends), net["k"] * 9999)))
    if roop == "paani":
        bed = dikhao.get("tal")
        if isinstance(bed, str):
            bed = next((a["poly"] for a in (world or {}).get("areas") or [] if a.get("name") == bed and a.get("poly")), None)
        if not bed or len(bed) < 2:
            raise Galat("tal: the bed under the water, [[x, y], ...] in percent, or a place's name on the map")
        rows, bed = sorted([(float(a) - x1) / (x2 - x1), float(b) * vastu.HIGH / 100] for a, b in bed), []
        for (a, p), (b, q) in zip(rows, rows[1:]):          # straight between its points: two knots at each corner
            if b > a:
                bed += [[round(a, 6), round(p, 3), round((q - p) / (b - a), 4)], [round(b, 6), round(q, 3), round((q - p) / (b - a), 4)]]
        taar["tal"] = bed
    if dikhao.get("rang") and roop != "taap":
        maan["rang"] = dikhao["rang"]
    out.append({"naam": dikhao.get("naam") or model.get("naam") or "Cheez", "card": ROOP[roop], "x": 0, "y": 0, "taar": taar, "maan": maan, "jod": {"u": clock}})
    marks, chalan = dikhao.get("nishaan") or {}, {}
    for name, how in marks.items():
        if name not in (model.get("nishaan") or {}):
            raise Galat(f"nishaan: the model marks no {name!r} (it has {', '.join(model.get('nishaan') or {}) or 'none'})")
        s = model["nishaan"][name] / L
        shift = lambda u, s=s: run.u_par(s * L, samay.t(u))
        if roop == "dori":
            along, across = (lambda u: 0.0), (lambda u, f=shift: k * f(u))
        elif roop == "parat":
            along, across = (lambda u, f=shift: k * f(u)), (lambda u: 0.0)
        elif roop == "paani":
            along, across = (lambda u, f=shift: aage * f(u)), (lambda u, s=s: k * field(s, u))
        else:
            along = across = lambda u: 0.0
        ax, ay = (lambda u, a=along, b=across: ex * a(u) + ey * b(u)), (lambda u, a=along, b=across: ey * a(u) - ex * b(u))
        chalan[name] = (ax, ay, (lambda u, s=s: field(s, u)) if roop == "taap" else None)
        way = {"dori": (ey, -ex), "parat": (ex, ey)}.get(roop, (0, 0))
        out.append({"naam": how.get("naam") or name, "card": "jaal.tukda", "x": 0, "y": 0, "jod": {"u": clock}, "taar": {"ax": _dhaaga(ax, samay.U), "ay": _dhaaga(ay, samay.U)},
                    "maan": {"x": round(x1 + (x2 - x1) * s, 3), "y": round(y1 + (y2 - y1) * s, 3), "wx": round(way[0], 4), "wy": round(way[1], 4), "peeche": {"paani": float(how.get("peeche", 6))}.get(roop, 0.0),
                             "naam": str(how.get("naam") or ""), **{k_: how[k_] for k_ in ("rang", "nx", "ny", "aks", "r") if k_ in how}}})
    vastu.things({"cheezein": out})
    told = khabar(net, chalan, samay, dikhao, k, (x1, y1, ex, ey, lamb), roop)
    faults = _kahe_galat(dikhao["kadam"], told) if jaancho else []
    if faults:
        raise Galat("; ".join(faults[:6]))
    kadam = [{"bol": str(s.get("bol") or ""), "badlo": [{"thing": GHADI, "maan": {"pal": b}, "ms": round((b - a) * 1000)}], "ms": round((b - a) * 1000)} for (a, b, _, _), s in zip(samay.rows, dikhao["kadam"])]
    unit = lamb / L
    return {"tasveer": (world or {}).get("picture"), "cheezein": out, "kadam": kadam, "khabar": told,
            "bada": {} if roop == "taap" else {"across" if roop in ("dori", "paani") else "along": round(k / unit, 1), **({"along": round(aage / unit, 1)} if roop == "paani" else {})}}


# ---- what each one does, and whether the words say so ----------------------------------------------------------------
def khabar(net: dict, chalan: dict, samay: Samay, dikhao: dict, k: float, jagah: tuple, roop: str) -> list:
    """In each step, of each watched bit and of the wave itself: how far it goes to each side of where the step finds it, where it ends,
    and the words of ``KARE`` that are true of it."""
    out, nx, nt = [], net["nx"], net["nt"]
    x1, y1, ex, ey, lamb = jagah
    for (a, b, t0, t1), step in zip(samay.rows, dikhao["kadam"]):
        us, row = [a + (b - a) * i / 48 for i in range(49)], {}
        for name, (ax, ay, level) in chalan.items():
            if level:
                v = [level(u) for u in us]
                span = max(1e-300, net["k"] * 9999)
                row[name] = {"se": v[0], "tak": v[-1], "sach": [w for w, ok in (("badha", v[-1] - v[0] > 0.04 * span), ("ghata", v[0] - v[-1] > 0.04 * span), ("ruka", max(v) - min(v) < 0.015 * span)) if ok]}
                continue
            X, Y = [ax(u) for u in us], [-ay(u) for u in us]
            far = max((x * x + y * y) ** 0.5 for x, y in zip(X, Y))
            end = (X[-1] ** 2 + Y[-1] ** 2) ** 0.5
            say = {"daayein": max(X) - X[0], "baayein": X[0] - min(X), "upar": max(Y) - Y[0], "neeche": Y[0] - min(Y)}
            true = [w for w, d in say.items() if d >= DIKHE] + (["wapas"] if far >= DIKHE and end < 0.25 * far else []) + (["ruka"] if max(max(X) - min(X), max(Y) - min(Y)) < RUKA else [])
            row[name] = {"kitna": {w: round(d, 2) for w, d in say.items()}, "tak": [round(X[-1], 2), round(Y[-1], 2)], "sach": true}
        if roop != "taap":                     # the wave: where its strongest place is, and which way up
            def crest(u):
                j = min(nt - 1, max(0, round(u / samay.U * (nt - 1))))
                line = net["v"][j * nx: (j + 1) * nx]
                i = max(range(nx), key=lambda i: abs(line[i]))
                return i / (nx - 1), line[i] / 9999
            (s0, v0), (s1, v1) = crest(a + 0.12 * (b - a)), crest(b - 0.02 * (b - a))
            gone = (s1 - s0) * lamb
            seen = abs(v0) > 0.12 and abs(v1) > 0.12
            true = [w for w, d in (("daayein", gone * ex), ("baayein", -gone * ex), ("neeche", gone * ey), ("upar", -gone * ey)) if seen and d >= DIKHE] + ([] if abs(v1) < 0.12 else ["ulta" if v1 < 0 else "seedha"]) + (["ruka"] if t1 <= t0 else [])
            row["lehar"] = {"se": round(s0, 3), "tak": round(s1, 3), "sach": true}
        out.append(row)
    return out


def _kahe_galat(kadam: list, told: list) -> list:
    out = []
    for i, (step, row) in enumerate(zip(kadam, told), 1):
        for who, what in (step.get("kahe") or {}).items():
            if who not in row:
                out.append(f"kadam {i}: kahe: nobody here is {who!r} (there are {', '.join(row)})")
                continue
            for word in what if isinstance(what, list) else [what]:
                if word not in KARE:
                    out.append(f"kadam {i}: {who}: one of {', '.join(KARE)}, not {word!r}")
                elif word not in row[who]["sach"]:
                    out.append(f"kadam {i}: it is said that {who} does {word!r}; on the picture it does {', '.join(row[who]['sach']) or 'nothing that is seen'}")
    return out
