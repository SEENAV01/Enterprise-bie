"""A sum on a board is seen as the things themselves, counted into their places (31 December 2026).

Why. "Har turn mein 3 ATP, toh chhe turns mein 6 × 3 = 18 ATP": fifteen lines of 11.7.2 were writing on an empty board. The learner reads eighteen and does not see why: six turns, in each of them three. The form had written every such sum out
("6 × 3 = 18 ATP", "2 × (1 ATP + 1 NADPH)", "Reduction | 2 ATP | 2 NADPH"), and nobody read it.

One picture does for them all: rows and columns, and in each place just as many things as are said, set down one after the other while the voice says so.
- "6 × 3 = 18 ATP": a column for each turn, a row for the ATP; the count at the row's end grows with each column that is full (``guna``);
- "Reduction | 2 ATP | 2 NADPH", "Kul | 3 ATP | 2 NADPH": a row for each entry of the bill; what is in the rows comes down into the last one, and is the sum (``suchi``);
- "andar chhe CO₂, bahar ek glucose": what goes in on the left goes through, and what comes out lies on the right (``aarpaar``).

A sum is drawn only when it is right and its units are things that lie there to be counted: a molecule, a coin, a bead. Kilograms and seconds are no such things. Nothing here knows a subject, and no AI is asked. ``bie/brain/khel/ghatna_ganana.js`` draws it."""
from __future__ import annotations

import re

from .anu_manch import kab, pal_ke
from .khep import GINE, _norm, _rang, kism
from .sawaal import _plain

SCHEMA = "bie.ganana/1"
KHAANE, EK_MEIN, KUL_ZYADA = 12, 20, 60         # so many columns, so many of one thing in one place, so many in the whole picture: what an eye can still count
KUL = re.compile(r"\b(?:kul|total|sab milakar|jod)\b")
ANDAR, BAHAR = re.compile(r"\b(?:in|andar|input|aaya|jama)\b"), re.compile(r"\b(?:out|bahar|output|gaya|nikla)\b")
SOCH = re.compile(r"\bsoch\w*|galat|✕|✗")
TATVA = (("C", r"carbon(?: moti)?|carbon atoms?"), ("O", r"oxygen atoms?"), ("H", r"hydrogen atoms?"), ("N", r"nitrogen atoms?"), ("P", r"phosphorus atoms?"))
NAAP = re.compile(r"^(?:%|°|m|cm|mm|km|g|kg|mg|s|sec|second|seconds|minute|minutes|ghante|ghanta|din|saal|mahine|n|j|kj|w|v|a|l|ml|mol|k|hz|nm|m/s\S*|turns?|baar|guna|kadam|percent)$")      # a measure, a time or a round: no thing that lies there


def _shabd_ank(text: str) -> str:
    """Number words in figures ("chhe CO₂" → "6 CO₂"), and nothing else changed."""
    return re.sub(rf"(?i)\b(?:{'|'.join(GINE)})\b(?=\s)", lambda m: str(GINE[m.group().lower()]), str(text or ""))


def _pad(text: str) -> tuple | None:
    """One term: (how many times, how many, of what)."""
    m = re.match(r"^\s*(?:(\d{1,3})\s*×\s*)?(\d{1,3})(?![\d-])\s*([^\d\s=→+×|()][^=→+×|()]*|\d-\S[^=→+×|()]*)?\s*$", text)
    return None if not m else (int(m[1] or 1), int(m[2]), (m[3] or "").strip(" .,;:"))


def _taraf(text: str) -> list | None:
    """One side of a sum as its terms, a bracket multiplied out."""
    m = re.match(r"^\s*(\d{1,3})\s*×\s*\((.+)\)\s*$", text)
    got = [_pad(x) for x in re.split(r"\+", m[2] if m else text)]
    if not got or any(g is None for g in got):
        return None
    return [(int(m[1]) * a, n, u) for a, n, u in got] if m else got


def _kul(terms: list) -> dict:
    out: dict = {}
    for a, n, u in terms:
        out[_plain(u)] = out.get(_plain(u), 0) + a * n
    return out


def vakya(text: str) -> dict | None:
    """A written sum as {"op": "=", "→" or "|", "l": [(times, how many, of what)], "r": the same, "label": of an entry}; None when it is no sum, or a wrong one."""
    s = re.sub(r"->|=>", "→", str(text or "")).replace("*", "×").strip()
    if "|" in s:
        head, *rest = [x.strip() for x in s.split("|")]
        got = [_pad(x) for x in rest if x]
        return None if re.match(r"^\d", head) or not got or any(g is None or not g[2] for g in got) else {"op": "|", "label": head, "l": got, "r": []}
    parts = re.split(r"(=|→)", s)
    sides = [_taraf(x) for x in parts[::2]]
    if len(parts) not in (1, 3) or any(x is None for x in sides) or len(parts) == 1 and all(a == 1 for a, _, _ in sides[0]):
        return None
    left, right = sides[0], sides[1] if len(sides) > 1 else []
    if len(parts) == 3 and parts[1] == "=":
        if len({_plain(u) for _, _, u in right}) == 1:                   # "6 × 3 = 18 ATP": the three are ATP too
            left = [(a, n, u or right[0][2]) for a, n, u in left]
        if _kul(left) != _kul(right):
            return None
    return None if any(not u for _, _, u in [*left, *right]) else {"op": parts[1] if len(parts) == 3 else "", "l": left, "r": right, "label": "", "likha": s}


def gine_hue(text: str) -> list:
    """What the voice counts here: [(1, how many, of what)] ("3 ATP aur 2 NADPH")."""
    out = []
    for m in re.finditer(r"(?<![\w.,×-])(\d{1,3})(?![\w.,-])\s+((?:\d-)?[^\s\d,;:.!?]\S*)", _shabd_ank(text)):
        if (u := m[2].strip(" .,;:!?")) and _plain(u) not in ("aur", "ka", "ki", "ke", "mein", "se", "hi", "×"):
            out.append((1, int(m[1]), u))
    return out


class Cheez:
    """The things that a film's form and BIE's kit know, by any word for them."""

    def __init__(self, kosh: list, kit: dict):
        self.kosh = [v for v in kosh or [] if v.get("naam")]
        self.kit, self.mila = kit or {}, {}

    def kaun(self, unit: str) -> str:
        """The name under which this unit's thing is drawn, or ""."""
        from .ghatna_khel import _anu
        u = _plain(unit).strip()
        if not u or NAAP.match(u):
            return ""
        if u in self.mila:
            return self.mila[u]
        name, row = "", None
        if _anu(unit, self.kit):
            name = str(unit)
            row = {"kism": "anu", "col": _rang(str(next((v.get("rang") for v in self.kosh if _norm(v["naam"]) == _norm(unit)), "") or ""))}
        elif el := next((e for e, rx in TATVA if re.fullmatch(rx, u)), None):
            name, row = str(unit), {"kism": "tatva", "el": el}
        elif v := next((v for v in self.kosh if _norm(v["naam"]) == _norm(unit) or f" {_norm(unit)} " in f" {_norm(v['naam'])} "), None):
            k = kism(v["naam"], v)
            name, row = str(v["naam"]), {"kism": "tatva", "el": "C"} if re.search(r"\bcarbon\b", _plain(v["naam"])) else {"kism": k, "col": _rang(str(v.get("rang") or ""))}
        elif re.fullmatch(r"rupay\w*|rupaya|sikk\w+|coins?", u):
            name, row = "₹", {"kism": "sikka", "col": "#e8ac28"}
        self.mila[u] = name
        if row:
            self.mila.setdefault("=", {})[name] = row                    # (how it is drawn)
        return name

    def saaman(self) -> dict:
        return self.mila.get("=", {})

    def sab(self, terms: list) -> list | None:
        """The same terms with their things' names, or None when one of them is no thing."""
        got = [(a, n, self.kaun(u)) for a, n, u in terms]
        return None if any(not u for _, _, u in got) else got


def _label(bol: str, shabd: str) -> str:
    """Whose number it is: "reduction ke 2 ATP" → "reduction"; "har CO₂ ka kharcha 3 ATP" → "har CO₂"; "ek glucose ka 18 ATP" → "ek glucose"."""
    s, w = _shabd_ank(bol), _shabd_ank(shabd)
    first = re.search(r"(?<![\w-])\d{1,3}(?![\w-])", w)
    at = s.lower().find(w.lower())
    if at < 0 or not first:
        return ""
    before = re.split(r"[,;:]\s*(?:aur\s+)?|\baur\b", s[:at + first.start()])[-1]
    m = re.search(r"(\S+(?:\s\S+)?)\s+(?:ka|ke|ki|par|mein|ko)(?:\s+(?:kharcha|hisaab|bill))?\s*$", before)
    words = m[1].split() if m else []
    if words and words[0].isdigit():                                      # in the voice's own words again: "ek glucose", not "1 glucose"
        words[0] = next((w for w, n in GINE.items() if n == int(words[0]) and re.search(rf"(?i)\b{w}\s+{re.escape(words[1])}" if len(words) > 1 else "$^", bol)), words[0])
    return " ".join([words[0].lower(), *words[1:]] if len(words) > 1 and (words[0].isdigit() or words[0].lower() in (*GINE, "har")) else words[-1:])


def _sir(bol: str, a: int) -> str:
    """What the groups of a product are: "har turn mein 3", "chhe turns mein" → "turn"."""
    s = _shabd_ank(bol)
    m = re.search(r"(?i)\bhar\s+(?:pakde gaye\s+)?(\S+)", s) or re.search(rf"(?<![\w-]){a}(?![\w-])\s+(?!×)([^\W\d]\S*)", s)
    return re.sub(r"^(turn|cycle|chakkar|packet|box|group)s$", r"\1", m[1].strip(" .,;:?!")) if m else ""


class Hisaab:
    """The lines of one board read as pictures of rows and columns (``scenes``), and what each word does to them (``lines``)."""

    def __init__(self, world: dict, rows: list, cheez: Cheez):
        self.c, self.scenes, self.lines = cheez, [], []
        places = [str(p) for p in world.get("jagahen") or []]
        self.do_taraf = places if len(places) == 2 and ANDAR.search(_norm(places[0])) and BAHAR.search(_norm(places[1])) else None
        for r in rows:
            moments = pal_ke(r["row"], r["bol"], r["pal"])
            line = {"n": r["n"], "scene": None, "bol": r["bol"], "pal": [{"shabd": p["shabd"]} for p in moments], "moments": moments}
            self.lines.append(line)
            if self.do_taraf:
                self.aarpaar(line)
                continue
            for i, p in enumerate(moments):
                if s := self.padho(p, (r["pal"] or [{}] * len(moments))[i] if r["pal"] else {}, r["bol"]):
                    self.rakho(line, i, s)
        for i, line in enumerate(self.lines):                            # what says no number stands in the picture that comes, else in the one that is there
            if line["scene"] is None:
                line["scene"] = next((x["scene"] for x in self.lines[i + 1:] if x["scene"] is not None), next((x["scene"] for x in reversed(self.lines[:i]) if x["scene"] is not None), None))
        for i, line in enumerate(self.lines):
            if line["scene"] is not None:
                self.baaki(i, line)
        hai: dict = {}
        for line in self.lines:                                          # what stands in its picture already when a line begins, for a shot that begins with it
            its = hai.setdefault(line["scene"], {"bhar": [], "kul": [], "pankti": []})
            line["hai"] = {k: list(v) for k, v in its.items() if v}
            for p in line["pal"]:
                for k in its:
                    its[k] += [j for j in p.get(k) or [] if j not in its[k]]

    # ---- a sum that is said
    def padho(self, p: dict, form: dict, bol: str) -> dict | None:
        """The sum of one moment: the form's own where it holds what the voice counts, else what the voice counts."""
        said, s = gine_hue(p["shabd"]), vakya(form.get("tak"))
        if s:
            l, r = self.c.sab(s["l"]), self.c.sab(s["r"])
            s = {**s, "l": l, "r": r} if l is not None and r is not None else None
        said = self.c.sab(said) or []
        if s and said:
            have = {(n, u) for a, n, u in [*s["l"], *s["r"]]} | {(a * n, u) for a, n, u in s["l"]} | {(a, u) for a, _, _ in s["l"] for u in [""]}
            if any((n, u) not in have for _, n, u in said):
                s = None
        return s or ({"op": "", "l": said, "r": [], "label": _label(bol, p["shabd"]), "likha": ""} if said else None)

    def nayi(self, scene: dict) -> int:
        self.scenes.append(scene)
        return len(self.scenes) - 1

    def ab(self) -> tuple:
        return (len(self.scenes) - 1, self.scenes[-1]) if self.scenes else (None, {})

    def rakho(self, line: dict, i: int, s: dict) -> None:
        """What this sum does to the picture that stands, or the new one that it begins."""
        at, scene = self.ab()
        pal = line["pal"][i]
        if s["op"] == "→" and len(s["l"]) == len(s["r"]) == 1 and s["l"][0][0] == s["r"][0][0] == 1 and s["r"][0][1] <= KHAANE and s["l"][0][1] <= 4:      # "1 CO₂ → 2 3-PGA": each of the two has its own column
            line["scene"] = self.nayi({"roop": "guna", "a": s["r"][0][1], "sir": {"naam": s["r"][0][2], "cheez": s["r"][0][2]}, "se": [s["l"][0][1], s["l"][0][2]], "parat": []})
            pal["sir"] = True
            return
        many = {a for a, _, _ in s["l"] if a > 1}
        if s["op"] in ("=", "") and len(many) == 1 and len({a for a, _, _ in s["l"]}) == 1:
            a = many.pop()
            if a > KHAANE or any(n > 9 for _, n, _ in s["l"]):
                return
            if scene.get("roop") != "guna" or scene["a"] != a:
                name = _sir(line["bol"], a)
                at = self.nayi({"roop": "guna", "a": a, "sir": {"naam": name, "cheez": self.c.kaun(name)}, "se": None, "parat": []})
                scene = self.scenes[at]
            line["scene"] = at
            js = []
            for _, n, u in s["l"]:
                j = next((j for j, x in enumerate(scene["parat"]) if x["u"] == u and x["n"] == n), None)
                if j is None:
                    scene["parat"].append({"u": u, "n": n})
                    j = len(scene["parat"]) - 1
                    pal.setdefault("bhar", []).append(j)
                    if m := re.search(rf"(?<![\w×.-])(?<!× )(?:{n}|{'|'.join(w for w, k in GINE.items() if k == n)})\s+{re.escape(u)}", line["bol"], re.I):
                        pal.setdefault("pehle_bola", m[0])               # "har turn mein 3 ATP, toh ...": they come from this word on, and the sum stands when it is said
                js.append(j)
            if s["op"] == "=":
                pal["kul"], pal["card"] = js, s["likha"]
            return
        if s["op"] == "=" and len(s["l"]) > 1 and len({u for _, _, u in [*s["l"], *s["r"]]}) == 1 and all(a == 1 for a, _, _ in s["l"]):
            u, c = s["r"][0][2], s["r"][0][1]
            j = next((j for j, x in enumerate(scene.get("parat") or []) if x["u"] == u and x["n"] * scene["a"] == c), None)
            first = s["l"][0][1]
            if j is not None and all(n % scene["a"] == 0 for _, n, _ in s["l"]):      # "12 + 6 = 18": of the three in each column two are the twelve
                line["scene"] = at
                for k, q in enumerate(line["moments"][:i]):
                    if [x[1] for x in gine_hue(q["shabd"])][:1] == [first]:
                        line["pal"][k]["hissa"], line["pal"][k]["galat"], line["pal"][k]["card"] = [j, first // scene["a"]], bool(SOCH.search(_plain(q["text"]))), f"{first} {u}"
                pal["hissa"], pal["card"] = [j, scene["parat"][j]["n"]], s["likha"]
                return
            words = [_label(line["bol"], f"{n} {x}") if f"{n} {_plain(x)}" in _plain(_shabd_ank(line["bol"])) else "" for (_, n, _), x in zip(s["l"], [u] * len(s["l"]))]
            at = self.nayi({"roop": "suchi", "pankti": [*({"label": w, "ham": [[n, u]]} for w, (_, n, _) in zip(words, s["l"])), {"label": "kul", "kul": True, "ham": [[c, u]]}]})
            line["scene"], pal["pankti"], pal["card"] = at, list(range(len(s["l"]) + 1)), s["likha"]
            return
        if s["op"] == "|" or s["op"] == "" and s["l"]:
            if s["op"] == "" and scene.get("roop") == "guna":            # numbers of what stands there are lit; others are not written over it
                hit = [j for j, x in enumerate(scene["parat"]) for _, n, u in s["l"] if x["u"] == u and n in (x["n"], x["n"] * scene["a"])]
                if hit:
                    line["scene"], pal["roshan"] = at, hit
                    return
            if s["op"] == "" and len(s["l"]) < 2 and scene.get("roop") != "suchi":
                return
            ham = [[n, u] for _, n, u in s["l"]]
            kul = bool(KUL.search(_plain(s["label"]))) and scene.get("roop") == "suchi"
            if kul:
                above: dict = {}
                for x in scene["pankti"]:
                    for n, u in x["ham"]:
                        above[u] = above.get(u, 0) + n
                if any(x.get("kul") for x in scene["pankti"]) or any(above.get(u) != n for n, u in ham):
                    kul = False
            if scene.get("roop") != "suchi" or (not kul and any(x.get("kul") for x in scene["pankti"])):
                at = self.nayi({"roop": "suchi", "pankti": []})
                scene = self.scenes[at]
            label = s["label"] if kul or not KUL.search(_plain(s["label"])) else _label(line["bol"], line["moments"][i]["shabd"]) or s["label"]
            scene["pankti"].append({"label": label, "ham": ham, **({"kul": True} if kul else {})})
            line["scene"] = at
            pal["pankti"] = [len(scene["pankti"]) - 1]

    def aarpaar(self, line: dict) -> None:
        """"Andar jaate hain chhe CO₂, aur bahar aata hai ek glucose": a row of what goes in and what comes out."""
        parts = {}
        for clause in re.split(r"[;,]|\baur\b(?=[^,;]*\b(?:andar|bahar|in|out)\b)", line["bol"]):
            got = self.c.sab(gine_hue(clause))
            side = "andar" if ANDAR.search(_plain(clause)) else "bahar" if BAHAR.search(_plain(clause)) else ""
            if got and side and len(got) == 1:
                parts[side] = [got[0][1], got[0][2]]
        if len(parts) < 2 or max(parts["andar"][0], parts["bahar"][0]) > EK_MEIN:
            return
        at, scene = self.ab()
        if scene.get("roop") != "aarpaar":
            at = self.nayi({"roop": "aarpaar", "sir": self.do_taraf, "pankti": []})
            scene = self.scenes[at]
        scene["pankti"].append(parts)
        line["scene"] = at
        line["pal"][0]["pankti"] = [len(scene["pankti"]) - 1]
        line["pal"][0]["bahar"] = "bahar"                                # (the word at which it comes out)

    # ---- what says no sum
    def baaki(self, at: int, line: dict) -> None:
        """What the other words of a line do in its picture: ask, name, bring the empty columns, or say that something is not there."""
        scene = self.scenes[line["scene"]]
        here = list(dict.fromkeys([*(x["u"] for x in scene.get("parat") or []), *(u for x in scene.get("pankti") or [] for u in ([x["andar"][1], x["bahar"][1]] if "andar" in x else [q[1] for q in x["ham"]]))]))
        come = any(p.get("sir") or p.get("bhar") for x in self.lines[:at] for p in x["pal"] if x["scene"] == line["scene"])
        full = {j for x in self.lines[:at] for p in x["pal"] for j in p.get("bhar") or [] if x["scene"] == line["scene"]}
        for p, m in zip(line["pal"], line["moments"]):
            full |= set(p.get("bhar") or [])
            if set(p) - {"shabd"}:
                come = come or bool(p.get("sir") or p.get("bhar"))
                continue
            text = f"{m['shabd']} ; {m['text']}"
            poocha = "?" in line["bol"] and re.search(r"\bkitn[aei]\b", _plain(line["bol"]))
            names = [n for n in here if re.search(rf"(?<![\w-]){re.escape(_plain(n))}(?![\w-])", _plain(line["bol"] if poocha else m["shabd"]))]
            if scene["roop"] == "guna" and not come and re.search(rf"(?<![\w-]){scene['a']}(?![\w-])", _shabd_ank(f"{m['shabd']} ")):
                p["sir"], come = True, True
            elif scene["roop"] == "aarpaar" and not come:
                p["sir"], come = True, True
            elif re.search(r"\b(?:nahi|kahin)\b", _plain(m["shabd"])) and (gone := next((k for w in re.findall(r"\S+", m["shabd"]) if (k := self.c.kaun(w.strip(".,;:?!"))) and k not in here), "")):
                p["nahi"] = gone
            elif names and "?" in line["bol"] and scene["roop"] == "guna" and not any(scene["parat"][j]["u"] in names for j in full):
                p["puchho"] = names
            elif "card:" in text and m["shabd"]:
                p["card"] = str(m["shabd"])
                if scene.get("se") and (u := scene["se"][1]) and _plain(u) in _plain(text):
                    p["roshan_se"] = True
            elif names and (hai := [j for j, x in enumerate(scene.get("parat") or []) if x["u"] in names and j in full]):
                p["roshan"] = hai


def banao(world: dict, chhaya: dict, lines: list, pal: dict | None = None, kit: dict | None = None) -> dict | None:
    """The lines of one board told as things that are counted, or None when there is no sum that can be, or when more than two in five of its lines would have nothing to show."""
    if str(world.get("scale")) != "abstract":
        return None
    rows = [{"n": int(r["n"]), "bol": str(lines[int(r["n"]) - 1]["roman"]), "row": r, "pal": (pal or {}).get(int(r["n"]))} for r in sorted(chhaya.get("lines") or [], key=lambda r: int(r.get("n") or 0))
            if str(r.get("duniya")) == str(world.get("naam")) and 0 < int(r.get("n") or 0) <= len(lines)]
    c = Cheez(chhaya.get("vastu_kosh") or [], kit or {})
    h = Hisaab(world, rows, c)
    shown = [x for x in h.lines if x["scene"] is not None and any(set(p) - {"shabd"} for p in x["pal"])]
    if not h.scenes or len(shown) < .6 * len(rows) or any(kitne(s) > KUL_ZYADA for s in h.scenes):
        return None
    used = set()
    for s in h.scenes:
        used |= {x["u"] for x in s.get("parat") or []} | ({s["se"][1]} if s.get("se") else set()) | ({s["sir"]["cheez"]} if s["roop"] == "guna" and s["sir"]["cheez"] else set())
        used |= {u for x in s.get("pankti") or [] for u in ([x["andar"][1], x["bahar"][1]] if "andar" in x else [q[1] for q in x["ham"]])}
    used |= {p["nahi"] for x in h.lines for p in x["pal"] if p.get("nahi")}
    return {"schema": SCHEMA, "cheez": {k: v for k, v in c.saaman().items() if k in used}, "scenes": h.scenes, "lines": [{k: x[k] for k in ("n", "scene", "hai", "pal")} for x in h.lines]}


def kitne(scene: dict) -> int:
    """How many things a picture has in all when it is full."""
    if scene["roop"] == "guna":
        return scene["a"] * sum(x["n"] for x in scene["parat"])
    return sum(max(x["andar"][0], x["bahar"][0]) if "andar" in x else sum(n for n, _ in x["ham"]) for x in scene["pankti"])


# ---- on the voice's seconds ----------------------------------------------------------------------------------------------
def for_player(d: dict, sentences: list) -> dict:
    """The pictures on the film's clock: when each single thing is set down, when a count grows, what is written; in the shape a chain's world has for the player ({"g", "film", "jaanch"})."""
    out = [{**{k: s.get(k) for k in ("roop", "a", "sir", "se", "parat", "pankti")}, "cheez": [], "sirt": None, "shuru": None, "ank": [], "card": [], "jale": [], "puchho": [], "nahi": [], "taraf": []} for s in d["scenes"]]
    rows, t = [], 0.0
    for line, s in zip(d["lines"], sentences):
        long, text = float(s["dur"]), s["text"]
        end = t + long + float(s.get("after") if s.get("after") is not None else 0.45)
        S = out[line["scene"]]
        if line["scene"] not in {r["scene"] for r in rows} and line["hai"]:
            _pehle(S, line["hai"], t - 9)
        if S["shuru"] is None:
            S["shuru"] = round(t + .15, 2)
        at = [kab(text, p.get("shabd"), i, len(line["pal"]), t, long) for i, p in enumerate(line["pal"])]
        for i, p in enumerate(line["pal"]):
            now, till = at[i], min([x for x in at[i + 1:] if x > at[i]] + [end]) - .15
            if (p.get("sir") or p.get("bhar") or p.get("hissa") or p.get("pankti") is not None and S["roop"] == "aarpaar") and S["sirt"] is None:
                bare = not any(r["scene"] == line["scene"] for r in rows) and not S["se"] and not (p.get("sir") and S["roop"] == "guna")      # a picture that begins with this line has its columns at once; a number that is the clue comes at its word
                S["sirt"] = S["shuru"] if bare else round(max(t, now - (.6 if p.get("bhar") else .1)), 2)
            if p.get("sir") and S["roop"] == "aarpaar":            # "what goes in and what comes out": each side on its own word, before anything lies in it (the two empty boxes stood for seven seconds: 11.7.2 e, line 21)
                sides = [(kab(text, m[0], i, len(line["pal"]), t, long), c) for c, own in enumerate(("andar", "bahar")) for m in [re.search(rf"(?i)\b(?:{own}|{re.escape(str(S['sir'][c]))})\b", str(text))] if m]
                S["taraf"] += [[round(a, 2), round(next((b for b, _ in sorted(sides) if b > a), end), 2), c] for a, c in sides]
            if p.get("pehle_bola"):
                now = min(now, kab(text, p["pehle_bola"], i, len(line["pal"]), t, long))
                x = S["parat"][p["bhar"][-1]]
                if (kul := f"{S['a'] * x['n']} {x['u']}").lower() in str(text).lower():      # the last one is there when the voice says how many
                    till = max(now + .9, min(till, kab(text, kul, i, len(line["pal"]), t, long) + .3))
            for j in p.get("bhar") or []:
                span = max(.9, min(3.6, till - now)) / len(p["bhar"])
                _bharo(S, j, now + span * p["bhar"].index(j), span)
            if p.get("kul"):
                last = max([c["t"] + .35 for c in S["cheez"] if c["r"] in p["kul"]] + [now])
                S["ank"] += [[round(max(last, now), 2), j, S["a"] * S["parat"][j]["n"], 1] for j in p["kul"]]
            if p.get("hissa"):
                S["jale"].append({"t": round(now, 2), "t1": round(end, 2), "r": p["hissa"][0], "tak": p["hissa"][1], **({"galat": True} if p.get("galat") else {})})
            if p.get("pankti") is not None:
                _pankti(S, p["pankti"], now, till, kab(text, p["bahar"], 1, 2, t, long) if p.get("bahar") else None, end)
            if p.get("card"):
                kaat = next((at[q] for q in range(i + 1, len(at)) if line["pal"][q].get("hissa")), None) if p.get("galat") else None
                last = max([x[0] for x in S["ank"] if x[1] in (p.get("kul") or [])] + [now])
                S["card"].append({"t": round(last, 2), "t1": round(kaat + .9 if kaat else end, 2), "likha": p["card"], **({"galat": round(kaat, 2)} if kaat else {})})
            if p.get("roshan"):
                S["jale"] += [{"t": round(now, 2), "t1": round(end, 2), "r": j, "tak": 99} for j in p["roshan"]]
            if p.get("roshan_se"):
                S["jale"].append({"t": round(now, 2), "t1": round(end, 2), "r": -1, "tak": 99})
            if p.get("puchho"):
                S["puchho"] += [[S["shuru"] if i == 0 and not S["cheez"] else round(now, 2), u] for u in p["puchho"]]
            if p.get("nahi"):
                S["nahi"].append([round(now, 2), p["nahi"]])
        rows.append({"n": line["n"], "t0": round(t, 2), "t1": round(end, 2), "scene": line["scene"], "pal": [round(x, 2) for x in at]})
        t = end
    for S in out:
        S["cheez"].sort(key=lambda c: c["t"])
        S["ank"].sort()
        S["card"].sort(key=lambda c: c["t"])
        for a, b in zip(S["card"], [*S["card"][1:], None]):               # a sum stands a moment into the next line, till another is written
            if not a.get("galat"):
                a["t1"] = round(min(a["t1"] + 1.6, b["t"] if b else 1e9), 2)
    kam = [f"line {r['n']}: nothing is counted on it" for r, x in zip(rows, d["lines"]) if not any(set(p) - {"shabd"} for p in x["pal"])]
    return {"g": {"duniya": "ganana", "cheez": {k: {} for k, v in d["cheez"].items() if v["kism"] == "anu"}, "hisse": [], "manch": {"tasveer": "", "jagah": {}}, "ganana": {"rows": rows, "scenes": out, "cheez": d["cheez"]}},
            "film": {"gaanth": [[0.0, 0.0, "ganana"], [round(t, 2), round(t, 2), "ganana"]], "nazar": [], "naye_naam": {}, "baaki": []}, "jaanch": kam}


def _pehle(S: dict, hai: dict, t: float) -> None:
    """What an earlier line, on another shot, has set down already."""
    S["sirt"] = round(t, 2)
    for j in hai.get("bhar") or []:
        _bharo(S, j, t, .5)
        if j in (hai.get("kul") or []):
            S["ank"].append([round(t + 1, 2), j, S["a"] * S["parat"][j]["n"], 1])
    for i in hai.get("pankti") or []:
        _pankti(S, [i], t, t + 1, t + 1, t + 3)


def _bharo(S: dict, j: int, t: float, span: float) -> None:
    """A row filled column by column: each column's share is set down, and the count at the end grows by it."""
    a, n, u = S["a"], S["parat"][j]["n"], S["parat"][j]["u"]
    step = span / a
    for c in range(a):
        for k in range(n):
            S["cheez"].append({"u": u, "r": j, "c": c, "k": k, "t": round(t + step * c + step * .5 * k / n, 2)})
        S["ank"].append([round(t + step * c + step * .5 + .2, 2), j, n * (c + 1), 0])


def _pankti(S: dict, which: list, t: float, till: float, bahar: float | None, end: float) -> None:
    """Rows of a bill set down, the sum from what lies above it; or a row of what goes in and comes out."""
    if S["roop"] == "aarpaar":
        i = which[0]
        (n, u), (m, v) = S["pankti"][i]["andar"], S["pankti"][i]["bahar"]
        go = max(t + 1.0, min(end - 1.3, bahar if bahar is not None else t + 1.2))
        for k in range(n):
            S["cheez"].append({"u": u, "r": i, "c": 0, "k": k, "t": round(t + min(.8, go - t - .3) * k / n, 2), "paar": round(go - .1 + .35 * k / n, 2)})
        S["cheez"] += [{"u": v, "r": i, "c": 1, "k": k, "t": round(go + .55 + .35 * k / m, 2), "se": "beech"} for k in range(m)]
        return
    span = max(.8, min(2.6, till - t)) / len(which)
    stambh = list(dict.fromkeys(u for x in S["pankti"] for _, u in x["ham"]))
    for q, i in enumerate(which):
        row, now = S["pankti"][i], t + span * q
        S["ank"].append([round(now, 2), i, 0, 0])                         # (the row's name comes)
        for n, u in row["ham"]:
            c, above = stambh.index(u), [(r, k) for r, x in enumerate(S["pankti"][:i]) for m, w in x["ham"] if w == u for k in range(m)] if row.get("kul") else []
            for k in range(n):
                S["cheez"].append({"u": u, "r": i, "c": c, "k": k, "t": round(now + .12 + min(1.0, span * .6) * k / n, 2), **({"se": list(above[k])} if k < len(above) else {})})
