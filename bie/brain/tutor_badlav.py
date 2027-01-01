"""Compile a finite set of checked interventions into the existing tutor (Astra's Kaam 42 and its second part, 1 and 2 January 2027; joined by Claude, NIYAM K-7).

A learner stops a film and asks "PC na ho to?", "hawa nikal jaaye to?", "chand pe phenku to?": the true world and the changed one run side by side, every number from BIE's own
models (``saancha``), every state from the film's own pictures. ``taiyar`` builds the pack from a film's folder alone; ``jodo`` lays it over a page; the film itself is never changed.
It is laid on no film yet: how well a question in a child's own words is understood is not enough (SEEKH_LOG, 2 January 2027: 23 of 40 and 13 of 26 on papers it had not seen).

Open text selects an action. Only a new run or an exact compiled action can
supply an answer. No question bank, generated prose or client result is input.
"""
from copy import deepcopy
import json
from pathlib import Path

from . import ghatna_khel, vastu, tutor_bandhan
from .saancha import ghatna, gati, dhaara
from .shak import KISM

BOLI = Path(__file__).with_name("tutor_boli.json")       # how things, states and units are said; no film, line or question
SCHEMA = "bie.badlav/1"
NA = "iska jaancha hua jawab abhi nahi hai"


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _chain(p, items):
    m = ghatna.se_parchi(deepcopy(p))
    parts = m["hisse"]
    by_name = {h["naam"]: h for h in parts}
    labels = {x["kis"]: x.get("label", x["kis"]) for x in items}
    names = {h["id"]: labels.get(h["naam"], h["naam"]) for h in parts}
    for x in items:
        x["part"] = by_name[x["kis"]]["id"]

    def links(h, incoming):
        take, give = ("leta", "deta") if incoming else ("deta", "leta")
        return [{"id": a["id"], "naam": names[a["id"]], "key": k,
                 "what": p["cheez"].get(k.split("@")[0], {}).get("naam", k.split("@")[0])}
                for k in h[take] for a in parts if k in a[give] and a != h]

    graph = {h["id"]: {"naam": names[h["id"]], "in": links(h, True),
                       "out": links(h, False)} for h in parts}
    records, runs, duration = [], {}, 0
    for x in items:
        f, name = x["part"], names[x["part"]]
        run = ghatna.ruki_duniya(m, f)
        duration = max(duration, run.T)
        ruka = ghatna.kaun_ruka(m, f)
        order = sorted(ruka, key=ruka.get)
        why = {names[q]: ghatna.kyun(m, f, q, run=run, ruka=ruka) for q in order}
        effect = ghatna.farq_se(m, run, ruka)
        keys = list(dict.fromkeys(k for k in [*by_name[x["kis"]]["leta"], *by_name[x["kis"]]["deta"]]))
        n = {"naam": name, "part": f, "band_se": run.band_se,
             "ruke": {names[q]: round(ruka[q], 2) for q in order}, "kyun": why,
             "alag": {q: effect[q]["t"] for q in order if q in effect},
             "seats": {k: {"levels": run.levels.get(k, []), "end": run.ginti(k),
                           "naam": m["jagah"][k.split("@")[1]]["naam"]} for k in keys}}
        bol = [f'{n["naam"]} ko model time {n["band_se"]:g} s par band kiya.']
        for q, path in why.items():
            if path and path[0].get("se") == f:
                word = "khaali" if path[0]["wajah"] == "khaali" else "bhari"
                bol.append(f'{q} rukta hai. {path[0]["key"].split("@")[0]} ki jagah {word} hai.')
        runs[f] = ghatna_khel.diary(run)
        records.append(_row(x, "band", n, bol, "Switch off " + name))
        records.append(_row(x,"asli",{"part":f,"naam":name,"links":graph[f]["out"] or graph[f]["in"]},
                            [f"{name} asli chaal mein hai."],"Keep "+name+" on"))
        for target in items:
            tid=target["part"]
            if tid not in effect or not why.get(names[tid]):
                continue
            reason=why[names[tid]][0]
            word="khaali" if reason["wajah"]=="khaali" else "bhari"
            focus=dict(n,focus=tid)
            records.append(_row(target,"kyun",focus,[bol[0],
                f'{names[tid]} mein {reason["key"].split("@")[0]} ki jagah {word} hai. Pehla farak {effect[tid]["t"]} s par hai.'],
                "Why "+names[tid]+" stops",se=name))
        for side in ("in", "out"):
            route = graph[f][side]
            if not route:
                continue
            n = {"part": f, "naam": name, "links": route}
            bol = [f'{name} {a["naam"]} se {a["what"]} leta hai.' if side == "in"
                   else f'{name} {a["naam"]} ko {a["what"]} deta hai.' for a in route]
            records.append(_row(x, "raasta", n, bol, ("Into " if side == "in" else "From ") + name, disha=side))
        for y in items:
            if y is x:
                continue
            ids = [f, y["part"]]
            n = {"pair": ids, "parts": [graph[t] for t in ids]}
            bol = [f'{a["naam"]} ko {a["in"][0]["naam"]} se {a["in"][0]["what"]} milta hai.'
                   if a["in"] else f'{a["naam"]} se shuruaat hoti hai.' for a in n["parts"]]
            records.append(_row(x, "tulna", n, bol, name + " / " + names[ids[1]], saath=y["kis"]))
    runs["base"] = ghatna_khel.diary(ghatna.chalao(m, T=duration))
    return records, {"runs": runs, "graph": graph}


def _row(x, op, result, bol, label, **kw):
    where = {"band":"saath","value":"saath","andar":"andar","state":"saath","kyun":"saath","shak":"phir"}.get(op, "upar")
    action = {"kya": op, "kis": x["kis"], **kw}
    return {"action": action, "allowed": sorted(allowed(action)), "label": label,
            "dikhao": where, "nateeja": result, "bol": bol}


def taiyar(film, *, folder, spec=None, parchi=None, model=None):
    """Public build hook: the pack of one film, from its folder (film.json, maps.json, flips.json, chhaya.json, soch.json, dhaara.json; what is not there gives nothing)."""
    folder = Path(folder)
    cfg = deepcopy(spec) if spec is not None else tutor_bandhan.auto(folder,parchi=parchi,model=model)
    parchi = parchi or cfg.get("_parchi")
    model = model or cfg.get("_model")
    cues = read(folder / "film.json")["cheezein"] if (folder / "film.json").exists() else {}
    items = cfg["things"]
    for x in items:
        c = cues.get(x["id"], {})
        x.setdefault("lines", c.get("lines", []))
        x.setdefault("label", x["kis"])
        x.setdefault("aliases", []).extend(c.get("names", []))
        x["aliases"] = list(dict.fromkeys([x["kis"], x["label"], *x["aliases"]]))
    pack = {"schema": SCHEMA, "film": film, "things": items, "tips": cfg.get("tips", []),
            "terms": cfg.get("terms", []), "extra_terms": cfg.get("extra_terms", []), "rows": [], "line": cfg.get("line", 1)}
    lex=read(BOLI)
    pack["stateNames"]=lex.get("display",{})
    pack["language"]=lex.get("language",{})
    for k in ("photos","state_words","where","tab"):
        pack[k]=cfg.get(k,{})
    chain = [x for x in items if x["kind"] == "ghatna"]
    if chain:
        if parchi is None:
            parchi = read(folder / "dhaara.json")["khel"][cfg["parchi"]]["parchi"]
        pack["rows"], pack["chain"] = _chain(parchi, chain)
    for x in items:
        kind = x["kind"]
        if kind == "gati":
            pack["rows"].extend(_motion(x, model or gati.lao(cfg["model"])))
        elif kind == "trajectory":
            pack["rows"].extend(_trajectory(x,model or gati.lao(cfg["model"])))
        elif kind == "vastu":
            pack["rows"].extend(_states(x))
        elif kind == "kit":
            pack["rows"].extend(_parts(x))
        elif kind not in ("ghatna","photo","lesson"):
            raise ValueError(kind)
        if x.get("photo"):
            w=x["photo"]
            photo=pack["photos"][w]
            for state,ref in photo["refs"].items():
                data=dict(naam=x["label"],photo=w,avastha=state,ref=ref,id=x["id"])
                label=x["label"]+" · "+_english(state)
                pack["rows"].append(_row(x,"state",data,[f'{data["naam"]} ki haalat ab {state} hai.'],label,avastha=state))
    byid={x["id"]:x for x in items}
    for src in cfg.get("sources",[]):
        x=byid[src["id"]]
        n=dict(src,naam=x["label"])
        w=n["frame"]["world"]
        if w in pack["photos"]:
            n["photo"]=w
        row=_row(x,n["op"],n,[n["answer"]],("Why · " if n["op"]=="kyun" else "Explore · ")+x["label"],n=n["n"])
        row["allowed"]=[n["kism"]]
        pack["rows"].append(row)
    if not pack.get("tips"):
        _tips(pack)
    return pack


def allowed(action):
    return {"asli":{"agar_na"},"kyun":{"kyun","kyun_nahi"},"shak":set(KISM),"band": {"agar_na"}, "state": {"agar_na"}, "value": {"agar_na"},
            "tulna": {"farak", "kya"}, "andar": {"kya"}, "dheere": {"kya"},
            "raasta": {"kahan_se" if action.get("disha") == "in" else "kahan_gaya"},
            "gino": {"number", "kya", "kyun", "kyun_nahi"}}[action["kya"]]


def ai_form(task, answer, pack):
    """Allow only a partial form with an offered action. Context stays with the caller."""
    if set(answer) != {"schema", "samjha", "badlav"} or answer["schema"] != SCHEMA:
        raise ValueError("partial form only")
    sm = answer["samjha"]
    if set(sm) != {"kism", "cheez", "pakka", "ya"} or sm["ya"] or type(sm["pakka"]) not in (int, float):
        raise ValueError("classification only")
    if len(answer["badlav"]) != 1 or answer["badlav"][0] not in task["actions"] + [{"kya": "kuchh_nahi"}]:
        raise ValueError("unlisted action")
    return chalao(dict(answer, kahan=task["kahan"], sawaal=task["sawaal"]), pack)


def chalao(form, pack):
    """Run a form against BIE or an offline compilation, discarding untrusted outputs."""
    if form.get("schema") != SCHEMA:
        raise ValueError("schema")
    k = form["kahan"]
    if k["jagah"] not in ("film", "game", "notes", "3D", "3d", "khel", "panna") or type(k["n"]) is not int or k["n"] < 1:
        raise ValueError("kahan")
    sm = form["samjha"]
    if sm["kism"] not in KISM or len(form["badlav"]) != 1:
        raise ValueError("intent")
    action = form["badlav"][0]
    result = {"schema": SCHEMA, "sawaal": str(form.get("sawaal", "")), "kahan": deepcopy(k),
              "samjha": deepcopy(sm), "wapas": k["n"], "badlav": [{"kya": "kuchh_nahi"}],
              "bol": [NA], "nateeja": {}, "dikhao": "phir"}
    if type(sm["pakka"]) not in (int, float) or not 0.8 <= sm["pakka"] <= 1 or action.get("kya") == "kuchh_nahi":
        return result
    if k["film"] != pack["film"]:
        raise ValueError("film")
    row = next((r for r in pack["rows"] if action == r["action"]), None)
    if row and sm["kism"] in row["allowed"]:
        names = {x["kis"]: x["id"] for x in pack["things"]}
        ids = [names[action["kis"]]]
        if action.get("saath") in names:
            ids.append(names[action["saath"]])
        if ids == sm["cheez"]:
            result.update({a: deepcopy(row[a]) for a in ("nateeja", "dikhao", "bol")})
            result["badlav"] = [deepcopy(action)]
    return result


def _trajectory(x,model):
    """For other motion diagrams show the actual x(t) on a shared axis."""
    name=x['kis']
    seg=model["gati"][name]
    lo,hi=(float(gati.num(t)) for t in (seg[0]["t"][0],seg[-1]["t"][-1]))
    if hi<=lo:
        return
    times=sorted({lo+(hi-lo)*j/96 for j in range(97)} | {float(gati.num(v)) for r in seg for v in r['t']})
    samples=[]
    for t in times:
        values=[gati.nikalo(model,{kind:name,"t":t}) for kind in ("x","v","a")]
        if any(v is None for v in values):
            continue
        samples.append([t,*map(float,values)])
    if len(samples)<2:
        return
    n=dict(naam=x["label"],samples=samples,units=model.get("ikai",{}))
    for gun,title,col in (("x","Position",1),("v","Velocity",2),("a","Acceleration",3)):
        yield _row(x,"gino",dict(n,col=col),[f'{n["naam"]} ki shuru ki {title.lower()} {samples[0][col]:g} hai.'],
                   title+" · "+x["label"],gun=gun)
    yield _row(x,"dheere",dict(n,col=1),[n["naam"]+" ki chaal dheere dekho."],"Slow motion")


def _english(s):
    lex=read(BOLI)
    return lex.get("display",{}).get(s,s.title())


def _tips(pack):
    items=pack["things"]
    if not items:
        return
    mode=lambda kind:[x for x in items if x["kind"]==kind]
    photos=mode("photo")
    turns=[x for x in mode("kit") if x.get("rotate")]
    if photos:
        # A reversible pair with one clear subject is the easiest first touch.
        x=min(photos,key=lambda o:(sum(y["photo"]==o["photo"] for y in photos),len(o["lines"]),-len(o["kis"])))
        pack["line"]=(x["lines"] or [1])[0]
        pack["tips"]=[x["label"]+" · "+_english(s) for s in x["states"]]
        for o in photos:
            for st in o["states"]:
                if st not in x["states"] and len(o["states"])>2 and o["lines"] and not any(y["photo"]==o["photo"] and len(y["kis"])<len(o["kis"]) for y in photos):
                    pack["tips"].append(o["label"]+" · "+_english(st))
    elif mode("gati"):
        x=mode("gati")[0]
        pack["line"]=(x["lines"] or [1])[max(0,(len(x["lines"])*2)//3-1)]
        pack["tips"]=["Throw on the "+x["values"][0]["label"],"Throw at "+str(x["speeds"][2])+" m/s","Compare roof and ground"]
    elif mode("vastu") and turns:
        x=mode("vastu")[0]
        pack["line"]=(x["lines"] or [1])[0]
        pack["tips"]=["Close the "+x["label"],"Half open "+x["label"],"Rotate "+turns[0]["label"]]
    elif mode("ghatna"):
        chain=mode("ghatna")
        picks=[x for x in chain if x["lines"] and pack["chain"]["graph"][x["part"]]["in"]]
        x=max(picks or chain,key=lambda o:len(o["lines"])*int(len(o["kis"])<=2))
        pack["line"]=(x["lines"] or [1])[-1]
        related=next(((a,b) for a in chain for b in chain if a!=b and a["kis"].split()[0]==b["kis"].split()[0]),None)
        pack["tips"]=["Switch off "+x["label"],"Where does "+x["label"]+" get input from?"]
        if related:
            pack["tips"].append("Compare "+related[1]["label"]+" and "+related[0]["label"])
    for row in pack["rows"]:
        if len(pack["tips"])>=3:
            break
        pack["tips"].append(row["nateeja"].get("en") or row["label"])
    pack["tips"]=pack["tips"][:3]


def _flight(m, name, label):
    def get(q, **params):
        return gati.nikalo(m, {q: name, **params})
    top = get("rukna")
    if top is None and get("v", t=0) == 0:
        top = 0
    hit = get("kab", x=0)
    if top is None or hit is None or top > hit:
        raise ValueError("No complete upward flight in this interval")
    peak = float(get("ucchtam"))
    # Include the exact apex in every trace. Only interpolate for display.
    times = sorted({round(hit * i / 96, 9) for i in range(96)} | {top})
    samples = [[t, round(float(get("x", t=t)), 7), round(float(get("v", t=t)), 7)] for t in times]
    samples.append([hit, 0, float(get("v", t=hit))])
    return {"naam": label, "ucchtam": peak, "kab": hit, "top": top,
            "v": float(get("v", t=top)), "a": float(get("a", t=top)),
            "v0": float(get("v", t=0)), "x0": float(get("x", t=0)),
            "rise": peak - float(get("x", t=0)), "samples": samples}


def _motion(x, model):
    name = x["kis"]
    first = _flight(model, name, x["base"])
    before = {"asli": first}
    vs = x["values"] + [{"gun": "v0", "maan": str(v), "label": f"{v} m/s"} for v in x["speeds"]]
    for preset in vs:
        # The scalar patch is applied to a copy of the chosen segment only.
        g, val = preset["gun"], preset["maan"]
        if g not in ("v0", "a"):
            raise ValueError(g)
        edited = deepcopy(model)
        seg = edited["gati"][name][0]
        edited["gati"][name][0] = dhaara.agar(seg, {g: val, "t": [seg["t"][0], x["horizon"]]})
        after = _flight(edited, name, preset["label"])
        n = {**before, "badla": after}
        bol = [f'{d["naam"]} par acceleration {d["a"]:g} m/s² hai. Maximum height ground se {d["ucchtam"]:g} m hai.'
               for d in n.values()]
        yield _row(x, "value", n, bol, first["naam"] + " / " + after["naam"], gun=g, maan=val)
    why = [f'Acceleration {first["a"]:g} m/s² hai. Velocity upar se neeche ki taraf badalti hai.',
           f'Top par velocity {first["v"]:g} m/s hai. Acceleration tab bhi wahi hai.']
    ht = [f'Ground se {first["ucchtam"]:g} m. Roof se {first["rise"]:g} m aur upar.']
    timing = [f'Top tak {first["top"]:g} s. Ground tak total {first["kab"]:g} s.']
    for gun, label, bol in [("ucchtam", "Maximum height", ht), ("rise", "Rise above roof", ht),
                            ("kab", "Time to ground", timing), ("v", "Velocity at the top", why),
                            ("a", "Acceleration at the top", why)]:
        yield _row(x, "gino", before, bol, label, gun=gun)
    yield _row(x, "tulna", before, ht, "Two starting levels", saath="height")
    yield _row(x, "dheere", before, timing, "Slow motion")


def _states(x):
    name = x["kis"]
    card = vastu.cards()[x["id"]]
    web = vastu.cards_of([x["id"]])[x["id"]]
    src = next(iter(web["khulna"]))
    x["window"] = {"image": web["tasveer"][src], "reach": web["khulna"][src]["reach"], "profile": web["khulna"][src]["openings"][0]["profile"]}
    for label, state in x["states"].items():
        world = vastu.things({"cheezein": [{"naam": name, "card": x["id"], "avastha": x["start"]}]})
        old = vastu.state(card, x["start"])
        new = vastu.change(world, name, avastha=state)["maan"]
        n = {"naam": name, "asli": old, "badla": new, "opening": [old[x["field"]], new[x["field"]]]}
        yield _row(x, "state", n, [f'{n["naam"]} ki opening {n["opening"][0]:g} se {n["opening"][1]:g} hui.'],
                   name + " · " + {"half": "Half open", "close": "Closed", "open": "Open"}.get(label,_english(state)), avastha=state)


def _parts(x):
    kit = read(Path(__file__).with_name("molecule_kit.json"))
    record = kit["molecules"][x["model"]]
    atoms = [r[1:] for r in record["parts"] if r[0] == "a"]
    x["geometry"] = {"parts": record["parts"], "colors": {e: kit["elements"][e] for e, *_ in atoms}}
    all_atoms = {"naam": record["tag"], "count": len(atoms), "indices": list(range(len(atoms)))}
    if x.get("rotate"):
        yield _row(x, "andar", all_atoms, [f'{all_atoms["naam"]} ko side se dekho. Ab {len(atoms)} atoms dikh rahe hain.'],
                   "Turn " + x["label"])
        yield _row(x, "gino", all_atoms, [f'{all_atoms["naam"]} mein {len(atoms)} atoms hain.'],
                   x["label"] + " · Count atoms", gun="atom")
    for e in x["count"]:
        indices = [i for i, a in enumerate(atoms) if a[0] == e]
        if indices:
            n = {"naam": record["tag"], "count": len(indices), "indices": indices, "element": e}
            yield _row(x, "gino", n, [f'{n["naam"]} mein {n["element"]} ke {n["count"]} atoms hain.'],
                       x["label"] + " · Count " + e, gun=e)


def jodo(page, pack, folder=None, host="film"):
    """Overlay notes, a prepared game or an existing film with the same tutor."""
    from . import tutor
    if host not in ("notes", "game", "film"):
        raise ValueError(host)
    if host == "notes":
        import re
        page = re.sub(r'<link\b[^>]*href="https?://[^"]+"[^>]*>', '', page, flags=re.I)
    if host != "film":
        things = [{"id": x["id"], "naam": x["label"], "lines": x["lines"], "sawaal": []}
                  for x in pack["things"]]
        return tutor.page_par(page, dict(schema=tutor.SCHEMA, host=host, badlav=pack, cheez=things,
                                         sawaal=[], kahan={}, duniya={}, kitni=tutor.KITNI, aage=tutor.AAGE))
    folder = Path(folder)
    old = tutor.padho(page) or (read(folder / "tutor.json") if (folder / "tutor.json").exists() else {"duniya":pack["where"],"sawaal":[],"cheez":[]})
    data = tutor.banao(read(folder / "film.json"), read(folder / "maps.json"),
                       {int(k): v for k, v in old["duniya"].items()}, [], badlav=pack)
    data["sawaal"] = old["sawaal"]
    known = {x["id"]: x for x in old["cheez"]}
    for x in data["cheez"]:
        if x["id"] in known:
            x["sawaal"] = known[x["id"]]["sawaal"]
    return tutor.page_par(page, data)
