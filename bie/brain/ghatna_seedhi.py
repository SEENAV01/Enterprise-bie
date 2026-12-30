"""A chain's world opened step by step, each part set going by the child's own hand (Navin, 30 December 2026, 11:55, on the electron game: "cheejen itni fast huyi ... khichdi si pak jaati hai us
duniya mein (na bahut jyada, na bahut kam, progressive way)"; "Game was meant to teach student and help them revise things by doing").

The world was right and it was all there at once: five at work, eight places, seven kinds of things. Here only one part is awake at first and all else stands dim and still. The child brings it what
it works on; it works, slowly and from near; what comes of it lies where the next one takes it from, and that one wakes. At the end the same world goes by itself, one after another, and nothing in it is new.

Nothing is made up for this: it is one run of the same world in which only one works at a time (``ghatna.chalao(ek_ek=...)``), and a step is the first turn of a part in it. So every step is true, what
is still to come is only not looked at yet, and the order is the world's own. ``kadam`` gives the step as data for the page (khel/ghatna_seedhi.js):

- ``padaav``: one for each part, in the order in which they first work: {"f", "a": when its turn begins, "b": when the last of what it gives has come, "lena": [[number, "thing@place"]], "maang":
  what it wants, "poochho": the same without the answer, "nahi": what it says to a thing it cannot use, "kaho": beats of what happens, "beech": what goes on by itself before it can begin, or None, "roshni": light sets it going: the child lets it fall};
- how much it is helped goes down: the first two are told what they want, the later ones are asked (register 222, 224).

For now a world with no carts, on a picture. No AI is asked, no subject is known here."""
from __future__ import annotations

from . import ghatna_khel
from .saancha import ghatna

BATAO = 2                        # so many steps say what is wanted; after them the child is asked
KAM, ZYADA = 3, 7                # fewer parts need no ladder; more are too long a one
LAMBA = 120.0
PAL = 6                          # so many quiet moments after the ladder are tried for shutting a part: where everything has gathered on one side no fair ask is left
BAAD = ("ginti", "raaste", "barabar", "jama", "kaise", "pakdo")      # what is asked once the world is known, one of each kind: first what this lesson's own writer asked for


def _aaya(run, f: str, e: dict) -> float:
    """When the last thing of this turn has come to its place."""
    after = min([x["t0"] for x in run.kaam if x["k"] == "kaam" and x["f"] == f and x["t0"] > e["t0"]] or [run.T])
    return max([e["t1"] or e["t0"], *[x["t1"] for x in run.kaam if x["k"] == "do" and x["f"] == f and e["t0"] <= x["t0"] < after]])


def hilta(run, a: float, b: float) -> float:
    """For how long something moves between two moments (the rest of the while passes at once on the page)."""
    out, now = 0.0, a
    for p, q in sorted((max(a, e["t0"]), min(b, e["t1"] or b)) for e in run.kaam if (e["t1"] or b) > a and e["t0"] < b):
        out, now = out + max(0.0, q - max(p, now)), max(now, q)
    return out


def kadam(p: dict, model: dict) -> tuple | None:
    """(the step, {"ek": its run}, the same world in which only one works at a time, once for each quiet moment at which a part can be shut, for what is asked after it: nothing there is faster or fuller than what he knows), or None where such a ladder is not for this world. ``p`` as ``ghatna_khel.ek_ling`` gives it."""
    parts = {h["id"]: h for h in model["hisse"]}
    if p.get("duniya") == "jeeti" or not KAM <= len(parts) <= ZYADA or any(h.get("gaadi") or h.get("chalata") or not h["leta"] for h in parts.values()):
        return None
    light = {h["id"] for h in parts.values() if "roshni" in (next((r.get("bina") for r in p["hisse"] if r["naam"] == h["naam"]), None) or [])}
    here = lambda h: all(model["jagah"][ghatna._todo(k)[1]]["hai"].get(ghatna._todo(k)[0], 0) >= n for k, n in h["leta"].items())
    pehla = next((f for f in sorted(light) if here(parts[f])), True)
    run = ghatna.chalao(model, T=LAMBA, ek_ek=pehla)      # where light can begin it, it begins with light
    turns = [e for e in run.kaam if e["k"] == "kaam" and e["t1"] and not e.get("ruki")]
    pehli = {}
    for e in turns:
        pehli.setdefault(e["f"], e)
    if set(pehli) != set(parts) or ghatna.sach(run):
        return None
    b, rows, out, was = ghatna_khel.Bol(p, model), {h["naam"]: h for h in p["hisse"]}, [], 0.0
    big = ghatna_khel.bada
    said = lambda row: " aur ".join([", ".join(x[:-1]), x[-1]] if len(x := [f"{n} {b.bahut(k)}" if n > 1 else b.cheez(k) for k, n in row]) > 1 else x)
    for e in sorted(pehli.values(), key=lambda e: e["t0"]):
        h, f = parts[e["f"]], e["f"]
        beech = None
        if any(was - 1e-6 <= x["t0"] < e["t0"] - 1e-6 and x is not e for x in turns):      # before it can begin, those before it have to work once more
            k, n = next(((k, n) for k, n in h["leta"].items() if run.ginti(k, was) < n), (None, 0))
            have = run.ginti(k, was) if k else 0
            gate = h.get("kab")
            beech = {"a": round(was, 2), "b": round(e["t0"], 2), "bol": f"{big(b.se(f))} ko {n} {b.bahut(k)} chahiye. Abhi {have or 'ek bhi nahi'}{' hai' if have else ''}. Dekho, baaki kaise aate hain." if k else f"{big(b.se(f))} ka kaam tab shuru hota hai jab {b.mein(gate['kya'])} {b.bahut(gate['kya'])} kaafi ho jaayein. Dekho, ginti kaise badhti hai." if gate and gate["se"][0] == ">" else "",
                     **({"gino": [f"@{ghatna._todo(gate['kya'])[1]}", gate["kya"], b.cheez(gate["kya"]), b.bahut(gate["kya"])]} if gate and not k else {})}
        kaho = ghatna_khel.ek_kaam(p, model, h, e, light=any(ghatna._todo(k)[0] == "photon" for k in h["leta"]))
        out.append({"f": f, "a": round(e["t0"], 2), "b": round(_aaya(run, f, e), 2), "lena": [[nag, k] for nag, k, _ in e["liya"]], "maang": f"Ise chahiye: {said(list(h['leta'].items()))}.",
                    "poochho": "Ise kya chahiye? Khud laao." if len(out) >= BATAO else "", "nahi": f"Yeh mere kaam ka nahi. Mujhe {said(list(h['leta'].items()))} chahiye.",
                    "kaho": [{x: q[x] for x in ("bol", "se", "tak", "der", "dekho", "nag")} for q in kaho], "beech": beech, **({"roshni": True} if f in light else {})})
        was = out[-1]["b"]
    ends = [_aaya(run, e["f"], e) for e in turns if e["t0"] > was - 1e-6]
    pal = [was + 0.4, *[t + 0.4 for t in ends][:PAL - 1]]             # the moments at which all is quiet, and one can be shut
    return {"kism": "seedhi", "run": "ek", "padaav": out, "chalo": [round(was, 2), round(run.T - 0.5, 2)]}, {"ek": run}, [{**model, "ek_ek": pehla, "warm": round(t, 2), "_waits": {}} for t in pal]
