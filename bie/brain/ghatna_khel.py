"""The chain game of separate things: who stops, when, why, and what if it had not (29 December 2026).

Made from Navin's verdict on the first chain game ("Kaunsa hissa band hai", not accepted; rules TG-17 to TG-22 of NIYAM.md). From a chain slip
and its diary (``saancha/ghatna``) code makes, for any subject:

- ``dekho``: the world runs; the child may touch a part to hear its work, or one thing to go along with it;
- ``kaise``: one part is shut. For every other part he says how it will fare: it goes on, it stops with nothing to work on, or it stops with no room
  for what it has made. So "all of them" is no answer, and the reason is thought of before the run and not after it;
- ``pakdo``: a part is shut and nobody says which. A wrong guess is not judged: its own world is run, and then the child is asked a question that he can answer
  from what he sees ("there it would have piled up here; here it is empty: is the fault before this place or after it?");
- ``barabar``: in a cycle that gives something away in every round: how much may leave, so that it goes on? (``ghatna_barabar``);
- ``jama``: in a cycle, where in the end every part stops: one is shut; where will it gather, and what will run out? (``ghatna_jama``);
- after each, the ``kahani``: why one part stopped, as a string of events of the diary, each sentence with its own event ("PC ne ek electron le liya", "Isliye electron PC ke paas hi reh gaya",
  "Ab b6f agla electron kise de?"), and last what would have been, with the shut part opened again.

What code proves before a child sees it: every link of every ``kahani`` is a cause (``ghatna.kaato``: cut there and nowhere else, the part goes again); who stops
does not hang on the times code has chosen; no blind player wins (the same answer for all, the first of the list, all that can be
picked); and where the slip says what the source says of a shut part, the diary agrees. No AI is asked."""
from __future__ import annotations

import json
import math
import re
from pathlib import Path

from . import aksar, dhaara_drishya as dd
from . import dhaara_parchi as dp
from . import ghatna_barabar, ghatna_ginti, ghatna_jama, hisaab, jeeti, pind
from .saancha import ghatna

KHEL = Path(__file__).resolve().parent / "khel"

SCHEMA = "bie.ghatna-khel/1"
HAAL = ("chalega", "khaali", "bhara")           # how a part fares
KITNE = 3                                       # asks of each kind
SAFAR = 150.0                                   # s of the world with nothing shut
LING = {"m": {"a": "a", "e": "e", "liya": "liya", "gaya": "gaya", "gaye": "gaye", "agla": "agla", "naya": "naya", "tha": "tha", "di": "diya", "aaya": "aaya", "khada": "khada"},
        "f": {"a": "i", "e": "i", "liya": "li", "gaya": "gayi", "gaye": "gayi", "agla": "agli", "naya": "nayi", "tha": "thi", "di": "di", "aaya": "aayi", "khada": "khadi"}}


class KhelError(ValueError):
    """No fair game can be made of this, and why."""


class NahiKhel(KhelError):
    """The world stands, and there is no fair game in it: a film can still be told on it (30 December 2026)."""


SAADA = str.maketrans("⁺⁻₀₁₂₃₄₅₆₇₈₉", "+-0123456789")


MUDTA = re.compile(r"\b(\w*[Ww]al|[Pp]ehl|[Dd]oosr|[Dd]usr|[Tt]eesr|[Tt]isr|[Cc]hauth|[Bb]ad|[Cc]hhot|[Nn]ay|[Pp]uran|[Hh]iss|[Kk]amr|[Dd]arwaz|[Dd]ibb|[Dd]abb|[Tt]hail|[Tt]ukd|[Kk]haan|[Rr]aast|[Pp]audh|[Dd]aan|[Gg]hod|[Ll]adk)a\b")      # "wala", "pehla", "bada", and the common names of things ("hissa", "darwaza"): these bend wherever they stand; of other words in -a ("Tava", "Seema") nobody can tell from the word


def bend(naam: str) -> str:
    """What always bends, bent: before "ne", "ko" and "mein", and when he is called ("Lo Pehle acceptor, ...")."""
    return MUDTA.sub(lambda m: m[1] + "e", naam)


def tirchha(naam: str, row: dict | None = None) -> str:
    """A name before a word like "mein" or "ka": its own " ka " bends, and what always bends ("Paani todne wala" ne, "Pehla acceptor" mein), and nothing else of it unless the slip says how."""
    return str((row or {}).get("tirchha") or bend(naam.replace(" ka ", " ke ")))


def bada(s: str) -> str:
    """The beginning of a sentence: a sign keeps its own letters there too ("e⁻ acceptor", "pH", "mRNA")."""
    first = (s.split() or [""])[0].rstrip(".,:;!?")
    return s if not first[:1].isascii() or any(c.isupper() or not c.isascii() for c in first[1:]) else s[:1].upper() + s[1:]


def ek_ling(p: dict) -> dict:
    """The slip with one gender for one noun: where the writer has said that the place "Kadi" is "f", the part "Cytochrome kadi" is so too."""
    rows = lambda q: [(n if key == "cheez" else r.get("naam") or n, r) for key in ("cheez", "jagah") for n, r in q[key].items() if isinstance(r, dict)] + [(h["naam"], h) for h in q["hisse"]]
    last = lambda name: (str(name).lower().split() or [""])[-1]
    said = {last(r.get("naam") or n) for n, r in rows(p) if r.get("ling") == "f"} - {last(r.get("naam") or n) for n, r in rows(p) if r.get("ling") == "m"} - {""}
    out = {**p, **{key: {n: dict(r) if isinstance(r, dict) else r for n, r in p[key].items()} for key in ("cheez", "jagah")}, "hisse": [dict(h) for h in p["hisse"]]}
    for n, r in rows(out):
        if not r.get("ling") and last(r.get("naam") or n) in said:
            r["ling"] = "f"
    return out


class Bol:
    """The names of a slip, and the words that must agree with them."""

    def __init__(self, p: dict, model: dict):
        self.p, self.model = p, model
        self.hissa = {h["id"]: h["naam"] for h in model["hisse"]}
        self.gaadi = {h["id"] for h in model["hisse"] if h.get("gaadi")}

    def cheez(self, key: str) -> str:
        thing = ghatna._todo(key)[0]
        return str((self.p["cheez"].get(thing) or {}).get("naam") or (hisaab.KAN[thing][0] if thing in hisaab.AKELA_NAHI else thing))      # "e⁻" is written, "electron" is said

    def tir(self, key: str) -> str:
        """A thing's name before "ko", "ka" and "se": "doodh ke kanastar ko", "thaile ko"."""
        one, many, row = self.cheez(key), self.bahut(key), self.p["cheez"].get(ghatna._todo(key)[0]) or {}
        return str(row.get("tirchha") or (many if one.endswith("a") and many == one[:-1] + "e" else one.replace(" ka ", " ke ")))

    def bahut(self, key: str) -> str:
        """The name when there are many of it ("boriyan"), where the slip gives one."""
        return str((self.p["cheez"].get(ghatna._todo(key)[0]) or {}).get("bahut") or self.cheez(key))

    def ling(self, key: str) -> dict:
        return LING["f" if str((self.p["cheez"].get(ghatna._todo(key)[0]) or {}).get("ling") or "m") == "f" else "m"]

    def jling(self, key: str) -> str:
        return str(self.p["jagah"][ghatna._todo(key)[1]].get("ling") or "m")

    def hling(self, f: str) -> dict:
        return LING["f" if next((str(h.get("ling")) for h in self.p["hisse"] if h["naam"] == self.hissa[f]), "") == "f" else "m"]

    def jagah(self, key: str) -> str:
        return self.model["jagah"][ghatna._todo(key)[1]]["naam"]

    def me(self, key: str) -> str:
        """A place's name as it stands before "mein", "se", "tak" and "ke" ("Dukaan ka store", "Dukaan ke store mein")."""
        place = ghatna._todo(key)[1]
        return tirchha(self.model["jagah"][place]["naam"], self.p["jagah"][place])

    def se(self, f: str) -> str:
        """A part's name as it stands before "ka", "ko" and "se" ("FCI ka truck", "FCI ke truck ka kaam")."""
        return tirchha(self.hissa[f], next((h for h in self.p["hisse"] if h["naam"] == self.hissa[f]), {}))

    def mein(self, key: str) -> str:
        """In the place, or on it ("Dukaan ke counter par")."""
        return self.me(key) + (" par" if self.p["jagah"][ghatna._todo(key)[1]].get("par") else " mein")

    def row(self, f: str) -> dict:
        return next((h for h in self.p["hisse"] if h["naam"] == self.hissa[f]), {})

    def paar(self, f: str) -> str:
        """The name of what goes through a part by itself (a gas through a wall), or "": such a part takes nothing and carries nothing, and is not said to."""
        return self.cheez(next(iter(next(h for h in self.model["hisse"] if h["id"] == f)["leta"]))) if self.row(f).get("paar") else ""

    def kam(self, f: str) -> str:
        """Why it goes across: "O₂ kam hai", or by the measure the book names in the slip ("paar": "partial pressure"): "O₂ ka partial pressure kam hai"."""
        said = self.row(f).get("paar")
        return f"{self.paar(f)} ka {said} kam hai" if isinstance(said, str) else f"{self.paar(f)} kam hai"

    def kaam_ka(self, f: str) -> str:
        """What of a part goes on or stops: "Tractor ka kaam", "Alveolus ki deewar ke paar O₂ jaana"."""
        return f"{self.se(f)} ke paar {self.paar(f)} jaana" if self.paar(f) else f"{self.se(f)} ka kaam"

    def chhota(self, key: str) -> bool:
        return self.model["jagah"][ghatna._todo(key)[1]]["chhota"]


# ---- why, as a string of events --------------------------------------------------------------------------------
def _pichhla(run, f: str, key: str, side: str) -> dict | None:
    """The last event in which a part put a thing at a place (or took one from there)."""
    got = None
    for e in run.kaam:
        if e.get("f") != f:
            continue
        if side == "do" and e["k"] in ("utaar", "do") and e["key"] == key:
            got = e
        if side == "lo" and (e["k"] == "laad" and e["key"] == key or e["k"] == "kaam" and any(k == key for _, k, _ in e["liya"])):
            got = e
    return got


def _nag(e: dict | None, key: str, side: str) -> list:
    if not e:
        return []
    return [n for n, k, _ in e["liya"] if k == key] if e["k"] == "kaam" else [e["nag"]]


def kahani(p: dict, model: dict, band: str, f: str, run=None, ruka: dict | None = None, kab_se: dict | None = None) -> list:
    """The beats of why a part stopped: [{"bol", "se", "tak" (s of the diary that is shown), "der" (s on the screen), "dekho": [parts "f2", places "@PC"], "teer": [from, to] or None,
    "nishan": [[id, "band" | "ruka" | "khaali" | "bhara"]], "nag": [numbers of the things spoken of], "khula": in the world where the shut part goes again}]."""
    run = run or ghatna.ruki_duniya(model, band)
    ruka = ruka if ruka is not None else ghatna.kaun_ruka(model, band)
    b, links, out, marks = Bol(p, model), ghatna.kyun(model, band, f, run, ruka), [], [[band, "band"]]
    at, now = lambda key: "@" + ghatna._todo(key)[1], [run.band_se]
    parts, round_, sukshm = {h["id"]: h for h in model["hisse"]}, ghatna.bekaar(model, run), p.get("duniya") != "jeeti"      # too small to be seen: a place that gets nothing new is not said to be empty of it
    last = {f: max([e["t1"] for e in run.kaam if e.get("f") == f and e["k"] in ("laad", "utaar")] or [run.band_se]) for f in round_}

    def beat(bol, se=None, tak=None, der=2.6, dekho=(), teer=None, nag=(), **more):
        """Nothing goes back in time: a sentence stands where the one before it ended, or later."""
        se = now[0] if se is None else max(now[0], se)
        now[0] = max(se, tak if tak is not None else se)
        out.append({"bol": bol, "se": round(se, 2), "tak": round(now[0], 2), "der": der, "dekho": list(dict.fromkeys(dekho)), "teer": teer, "nishan": [list(m) for m in marks], "nag": list(nag), **more})
    def aur_bhi(link):
        """What it lacks besides: said once, of the part that is asked of."""
        for kind, k in (link.get("aur") or []) if link is links[0] else []:
            w, s2, same = b.ling(k), "@" + ghatna._todo(k)[1], kind == "khaali" and ghatna._todo(k)[0] == ghatna._todo(link["key"])[0]
            at_ = lambda q: b.me(q) + " ke paas" if b.chhota(q) else b.mein(q)
            marks.append([s2, kind])
            beat(f"Aur {at_(k)} bhi jagah nahi hai." if kind == "bhara" else f"Aur {at_(k)} bhi ab {b.cheez(k)} nahi hai: saar{w['e']} {b.bahut(k)} to {at_(link['key'])} hi {'atki' if w['a'] == 'i' else 'atke'} hain." if same else f"Aur {at_(k)} bhi {b.cheez(k)} nahi hai.", dekho=[link["f"], s2], der=3.4)
    chain = links[::-1]                                              # from the shut part outwards, as it happened
    for n, link in enumerate(chain):
        ends, se, key = link["f"], link["se"], link["key"]
        g, h, gg, hh, first, car, me = b.hissa[ends], b.hissa[se], b.se(ends), b.se(se), n == 0, bool(parts[ends].get("gaadi")), b.hling(ends)
        his = b.hling(se)
        gone = f"{h} to {'pehle se bhar' if round_.get(se) == 'bhara' else 'khaali aa rah'}{his['a']}{' hua' if round_.get(se) == 'bhara' and his['a'] == 'a' else ' hui' if round_.get(se) == 'bhara' else ''} hai" if se in round_ else f"{b.kaam_ka(se)} to ruk chuka hai"
        stopped = f"Lekin {h} band hai." if first else f"Lekin {gone}."
        when = max(ruka[ends] if ends in ruka else last[ends], run.band_se, 0 if car else ((kab_se or {}).get(ends) or {}).get("t") or 0)      # one that waited already has stopped when it would have gone on, and does not
        if link["wajah"] == "chalak":
            beat(f"{g} khud nahi chalt{me['a']}. Use {h} chalat{b.hling(se)['a']} hai.", dekho=[ends, se], teer=[se, ends])
            beat(stopped, dekho=[se], der=2.2)
            marks.append([ends, "ruka"])
            beat(f"Isliye {g} wahin ruk {me['gaya']}." if car else f"Isliye {b.kaam_ka(ends)} ruk gaya.", when, when + 1.5, dekho=[ends], der=3.0)
            held = [n for v in {v["g"] for v in run.kaam if v.get("f") == ends and v.get("g") is not None} for n in _lada(run, ends, v, now[0])] if car else []
            if held:                                                 # it has them, and they do not come on: nobody is to think that none is left in it
                beat(f"{gg} par {b.bahut(next(iter(parts[ends]['leta'])))} abhi bhi {'hain' if len(held) > 1 else 'hai'}, par woh aage nahi badh rahe.", dekho=[ends], nag=held, der=3.0)
            continue
        thing, many, place, pl, s, w, small = b.cheez(key), b.bahut(key), b.jagah(key), b.me(key), at(key), b.ling(key), b.chhota(key)
        pm, thru, ant = b.mein(key), b.paar(ends), n == len(chain) - 1
        if link["wajah"] == "bhara":
            e = _pichhla(run, ends, key, "do")
            t0, t1 = (max(now[0], e["t0"]), max(now[0], e["t1"])) if e else (when, when)
            nag = [e["nag"]] if e else []
            if t0 - now[0] > 2.5 and not first:                      # it went on filling while the next one already stood
                beat(f"Udhar {g} abhi chal rah{me['a']} {me['tha']}. {pm} {many} aat{w['e']} {w['gaye']}, aur jagah bhar gayi.", now[0], t1, der=min(8.0, max(4.5, 0.5 * (t1 - now[0]))), dekho=[ends, s])
            elif small:
                beat(f"{'Dekho, ' if first else ''}{place} ne ek {thing} le {w['liya']}.", t0, t1, der=3.0, dekho=[ends, s], nag=nag, khaas=ant)
            else:
                beat(f"{'Dekho, ' if first else ''}{pm} ek aur {thing} aa {w['gaya']}. " + (f"Ab wahan bhi utn{w['a']} hi {thing} hai." if thru else "Ab wahan jagah nahi bachi."), t0, t1, der=3.0, dekho=[ends, s], nag=nag, khaas=ant)
            full = _khade(run, key, now[0])
            stuck = f"{many if len(full) > 1 else thing} {pl + ' ke paas' if small else pm} hi reh {w['gaye'] if len(full) > 1 else w['gaya']}."
            if not first:                                            # the child has heard once how this goes: now in one breath
                marks.append([s, "bhara"])
                beat(f"{gone}, isliye {stuck}", dekho=[s, se], nag=full, der=3.4)
            else:
                beat(f"Ab {pl} ko yeh {hh} ko dena hai." if small else f"Yahan se {thing} {hh} ke paar hokar hi aage jaat{w['a']} hai." if b.paar(se) else f"Yahan se {many} aage le jaane ka kaam {hh} ka hai.", dekho=[s, se], teer=[s, se], nag=nag if small else ())
                beat(stopped, dekho=[se, s], der=2.2)
                marks.append([s, "bhara"])
                beat(f"Isliye {stuck}", dekho=[s], nag=full)
            wait = _khadi(run, ends, now[0]) if car else None
            if ends in round_:                                       # it does not wait: it goes round as it is
                turn = next((v for v in run.kaam if v["k"] == "lautna" and v["f"] == ends and v["bed"] and v["t0"] >= now[0] - 0.5), None)
                beat(f"Ab {g} apn{w['a']} {thing} kahan utaare?", now[0], turn["t0"] + 0.2 if turn else None, der=3.2, dekho=[ends, s], sawaal=True, nag=(turn or {}).get("bed", ()))
                beat(f"{bada(place)} bhar{'i' if b.jling(key) == 'f' else 'a'} hai. Isliye {g} {thing} wapas le jaat{me['a']} hai.", now[0], turn["t1"] if turn else now[0] + 3, der=4.2, dekho=[ends, s], nag=(turn or {}).get("bed", ()))
            elif thru:
                beat(f"To ab agl{w['a']} {thing} paar kyun jaaye?", when, dekho=[ends, s], teer=[ends, s], nag=full, der=3.0, sawaal=True, khaas=ant)
                marks.append([ends, "ruka"])
                beat(f"Dono taraf ka farq nahi bacha. Isliye {b.kaam_ka(ends)} ruk gaya.", dekho=[ends, s], khaas=ant)
            elif wait:                                                 # the next one comes, loaded, and finds no room
                same = e is not None and wait[1] == e["g"] and wait[0] < e["t1"] + 0.5 and e["seat"]
                beat(f"{gg} mein abhi {'ek' if same == 1 else same} {thing if same == 1 else many} aur hai{'' if same == 1 else 'n'}. Woh kahan utaare?" if same else f"Ab agl{me['a']} {g} {me['aaya']}. Woh {thing} kahan utaare?", now[0], max(now[0], wait[0]) + 0.4, der=min(7.0, max(3.4, 0.6 * (wait[0] - now[0]))), dekho=[ends, s], sawaal=True, khaas=ant)
                marks.append([ends, "ruka", wait[1]])                   # this one of them; the others may still be on their way
                beat(f"Kahin jagah nahi. Isliye {g} wahin {me['khada']} reh {me['gaya']}.", dekho=[ends, s], khaas=ant)
                behind = [v["t1"] for v in run.kaam if v["k"] == "jaana" and v["f"] == ends and v["g"] != wait[1] and v["bed"] and v["t1"] > now[0]]
                if behind:
                    beat(f"Uske peeche doosr{me['a']} {g} bhi aakar ruk {me['gaya']}.", now[0], behind[0] + 0.3, der=min(6.0, max(3.2, 0.5 * (behind[0] - now[0]))), dekho=[ends, s])
                if len(behind) < 2:
                    marks[-1] = [ends, "ruka"]                         # now all of them stand
            else:
                beat(f"Ab {gg} ka kaam aage kaise chale?" if link.get("aur") else f"Ab {g} {w['agla']} {thing} {'kise de' if small else 'kahan rakhe'}?", when, dekho=[ends, s], teer=[ends, s], nag=full, der=3.0, sawaal=True, khaas=ant)
                marks.append([ends, "ruka"])
                beat(f"Kahin jagah nahi. Isliye {gg} ka kaam bhi ruk gaya.", dekho=[ends], khaas=ant)
            aur_bhi(link)
        elif link["wajah"] == "khaali":
            e, need = _pichhla(run, ends, key, "lo"), 1 if car else parts[ends]["leta"][key]
            some = e is not None and e["t0"] >= now[0] - 0.05
            if first:
                beat(f"{gg} ke paar jaane wal{w['a']} {thing} {pl} se aat{w['a']} hai." if thru else f"{gg} ko {thing} chahiye. Woh {pl} se milt{w['a']} hai.", dekho=[ends, s], teer=[s, ends])
                beat(f"{pl} tak {thing} {hh} ke paar hokar hi pahunchat{w['a']} hai." if b.paar(se) else f"{pl} tak {thing} pahunchane ka kaam {hh} ka hai.", dekho=[se, s], teer=[se, s])
                beat(stopped, dekho=[se], der=2.2)
            else:
                beat(f"{gone}. Isliye {pl} tak {thing} nahi aa rah{w['a']}.", dekho=[se, s], teer=[se, s], der=3.4)
            if some:
                beat(f"Jo {thing} bach{w['a']} {w['tha']}, woh bhi paar chal{w['a']} {w['gaya']}." if thru else f"Jo {thing} bach{w['a']} {w['tha']}, woh {gg} ne le {w['liya']}.", e["t0"], e["t0"] + 1.0, der=3.0, dekho=[ends, s], nag=_nag(e, key, "lo"))
            left = _khade(run, key, run.T)
            marks.append([s, "kam" if left else "khaali"])
            if first or some or left or not sukshm:                  # said just now in as many words ("isliye wahan tak electron nahi aa raha"): not once more
                beat(f"Ab {pm} sirf {len(left)} {thing} hai, aur {gg} ko {need} chahiye. {w['naya'].capitalize()} {thing} aa hi nahi rah{w['a']}." if left else f"Ab {pl} tak {w['naya']} {thing} aa hi nahi rah{w['a']}." if sukshm else f"Ab {place} khaali hai. {w['naya'].capitalize()} {thing} aa hi nahi rah{w['a']}.", when, dekho=[s, se], nag=left, khaas=ant)
            if ends in round_:
                turn = next((v for v in run.kaam if v["k"] == "jaana" and v["f"] == ends and not v["bed"] and v["t0"] >= now[0] - 0.5), None)
                beat(f"Isliye {g} khaali hi aage jaat{me['a']} hai.", turn["t0"] if turn else None, turn["t1"] if turn else None, der=3.6, dekho=[ends])
                continue
            marks.append([ends, "ruka"])
            beat(f"Isliye {g} {'bhi ' if not first else ''}wahin {me['khada']} reh {me['gaya']}." if car else f"Isliye {b.kaam_ka(ends)} {'bhi ' if not first else ''}ruk gaya.", when, dekho=[ends], khaas=ant)
            aur_bhi(link)
        else:
            more = parts[ends]["kab"]["se"] in (">", ">=")
            beat(f"{g} tabhi chalt{me['a']} hai jab {pm} {many} {'zyada' if more else 'kam'} ho.", dekho=[ends, s], teer=[s, ends])
            beat(f"Yeh kaam {hh} ka tha. " + stopped, dekho=[se, s])
            marks.append([ends, "ruka"])
            beat(f"Isliye {gg} ka kaam ruk gaya.", when, dekho=[ends])
    # and if it had not been shut
    link = links[0]
    key, g, gg, me = link["key"], b.hissa[f], b.se(f), b.hling(f)
    marks[:] = []
    beat(f"Ab socho {b.hissa[band]} band na hot{b.hling(band)['a']}.", run.T, dekho=[band], der=2.0, khula=True)
    on = f"{g} chalt{me['a']} reht{me['a']}" if parts[f].get("gaadi") else f"{b.paar(f)} {gg} ke paar jaata rehta" if b.paar(f) else f"{gg} ka kaam chalta rehta"
    if link["wajah"] == "bhara":
        w = b.ling(key)
        said = f"{b.jagah(key)} apna {b.cheez(key)} de deta, uske paas jagah ho jaati, aur {on}." if b.chhota(key) else f"{b.me(key)} se {b.bahut(key)} aage jaat{w['e']}, jagah khaali hoti, aur {on}."
    elif link["wajah"] == "khaali":
        w = b.ling(key)
        said = f"{w['naya'].capitalize()} {b.cheez(key)} {b.me(key)} tak aat{w['a']} reht{w['a']}, aur {on}."
    else:
        said = f"{bada(on)}."
    after = khuli(model, band, run)
    first = min([e["t1"] for e in after.kaam if e.get("f") == f and e["t0"] > run.T - 0.1] or [run.T + 6])
    beat(said, run.T, min(after.T, max(first + 0.6, run.T + 5)), der=max(5.0, min(9.0, first + 0.6 - run.T)), dekho=[band, *[at(x["key"]) for x in links if x["key"]], f], khula=True)
    return out


def safar(p: dict, model: dict, run) -> list:
    """One thing's way from where it all begins to where it ends, as beats: each sentence with its own event of the diary, the eye going along with the thing ("#12").
    What it becomes on its way (a sack: bags) is followed on. The shortest such way of the run; [] when none goes all through."""
    b = Bol(p, model)
    made = {k for h in model["hisse"] for k in h["deta"]}
    used = {k for h in model["hisse"] for k in h["leta"]}
    chain = {}                                                       # {key: the most parts that can still come after it}
    def far(key, seen=()):
        if key not in chain:
            chain[key] = max([1 + max([far(k, (*seen, key)) for k in h["deta"] if k not in seen and k != key] or [0]) for h in model["hisse"] if key in h["leta"]] or [0])
        return chain[key]
    of = {}
    for e in run.kaam:
        for n in ([r[0] for r in e["liya"]] if e["k"] == "kaam" else e["bed"] if e["k"] == "jaana" else [e["nag"]] if "nag" in e else []):
            of.setdefault(n, []).append(e)
    best = None
    for e0 in run.kaam:
        if e0["k"] not in ("kaam", "laad"):
            continue
        for nag, key in ([(r[0], r[1]) for r in e0["liya"]] if e0["k"] == "kaam" else [(e0["nag"], e0["key"])]):
            if key in made or far(key) < max(far(k) for k in used - made):
                continue
            way, now, t = [], nag, e0["t0"]
            while True:
                e = next((x for x in of.get(now, []) if x["t0"] >= t - 1e-6 and x["k"] in ("kaam", "laad", "jaana", "utaar", "do") and (not way or x is not way[-1][0])), None)
                if e is None:
                    break
                way.append((e, now))
                t = e["t0"]
                if e["k"] == "kaam":
                    gives = [r for r in e["bana"] if r[0] == now] or sorted(e["bana"], key=lambda r: (-far(r[1]), r[2]))
                    if not gives:
                        break
                    now = gives[0][0]
            ends = way and way[-1][0]["k"] in ("do", "utaar") and not far(way[-1][0]["key"])
            if ends and (best is None or way[-1][0]["t1"] - e0["t0"] < best[0]):
                best = (way[-1][0]["t1"] - e0["t0"], way)
    out = []
    if not best:
        return out
    now = best[1][0][0]["t0"]

    def beat(bol, se, tak, nag, der=2.6, *dekho, **more):
        nonlocal now
        if se - now > 0.4 and out:                                   # it lies there a while: the time goes by quickly
            out.append(dict(out[-1], se=round(now, 2), tak=round(se, 2), der=round(min(2.6, max(0.8, 0.22 * (se - now))), 2), chup=True))
        out.append({"bol": bol, "se": round(se, 2), "tak": round(tak, 2), "der": der, "dekho": [f"#{nag}", *dekho], "teer": None, "nishan": [], "nag": [nag], **more})
        now = max(now, tak)
    was, pakka, has = "", "", lambda key: ghatna._todo(key)[0] in model["jagah"][ghatna._todo(key)[1]]["seat"]
    for e, nag in best[1]:
        f = e["f"]
        g, gg, me, key = b.hissa[f], b.se(f), b.hling(f), next((k for k in (e.get("key"), *([r[1] for r in e["liya"] if r[0] == nag] if e["k"] == "kaam" else [])) if k), None)
        w, thing = (b.ling(key), b.cheez(key)) if key else (None, "")
        walks = any(h["id"] == f and (h.get("paidal") or h.get("gaadi") and not h["gaadi"]["rukti"]) for h in model["hisse"])
        paidal = any(h["id"] == f and h.get("paidal") for h in model["hisse"])
        first = bada(thing) if thing else ""
        if e["k"] == "laad":
            beat(f"{gg} ne {b.me(key)} se {thing} le {w['liya']}." if walks else f"{first} {gg} par rakh{w['a']} {w['gaya']}.", e["t0"], e["t1"], nag, max(2.6, e["t1"] - e["t0"]))
        elif e["k"] == "jaana":
            to = next(iter(next(h for h in model["hisse"] if h["id"] == f)["deta"]))
            beat(f"{g} {b.me(to)} ki taraf chal{me['a']}.", e["t0"], e["t1"], nag, max(2.8, 0.75 * (e["t1"] - e["t0"])))
        elif e["k"] == "utaar":
            beat(f"{gg} ne {thing} {b.mein(key)} chhod {w['di']}." if walks and not paidal else f"{first} {b.mein(key)} {'pahunch' if paidal else 'utar'} {w['gaya']}.", e["t0"], e["t1"], nag, max(2.6, e["t1"] - e["t0"]))
        elif e["k"] == "kaam" and (banta := next((h["mashine"] for h in model["hisse"] if h["id"] == f and h.get("mashine")), None)):
            was, new = thing, next((b.cheez(r[1]) for r in e["bana"]), "")
            daala, nikla = e["t0"] + 1.3 + 1.25, e["t0"] + 1.3 + 1.2 + ghatna.BANANA[1] * banta["kitne"]
            what = banta.get("se") or thing
            beat(f"{bada(thing)} {g} mein daal{w['a']} {w['gaya']}.", e["t0"], daala, nag, 3.0, f, paas=True)
            beat(f"{gg} ne usi {what} ke {banta['kitne']} {banta['banta']} bhare.", daala, nikla, nag, 4.4, f, paas=True)
            beat(f"Wahi {banta['kitne']} {banta['banta']} {new} mein gire, aur {new} bhar gay{me['a'] if new == thing else 'a'}.", nikla, e["t0"] + 1.3 + sum(ghatna.BANANA) + ghatna.BANANA[1] * (banta["kitne"] - 1), nag, 3.0, f, paas=True)
            pakka = f"Bhara {new}"
        elif e["k"] == "kaam" and b.paar(f):
            was = thing
            beat(f"{first} {b.me(key)} se {gg} ke paar nikl{w['a']}, kyunki doosri taraf {b.kam(f)}.", e["t0"], e["t0"] + 1.1, nag, 3.4, f)
        elif b.paar(f):
            beat(f"{first} {b.mein(key)} pahunch {w['gaya']}.", e["t0"], e["t1"], nag, 2.6, f)
        elif e["k"] == "kaam":
            was = thing
            beat(f"{gg} ne {b.me(key)} se {thing} {w['liya']}.", e["t0"], e["t0"] + 1.1, nag, 2.6, f)
        else:
            new = b.cheez(key) != was
            said = f"{pakka} {b.mein(key)} rakh{w['a']} {w['gaya']}." if new and pakka else f"{gg} ne {thing} {b.me(key)} ko de {w['di']}." if b.chhota(key) else f"Usse {thing} ban{w['a']}. Woh {b.mein(key)} rakh{w['a']} {w['gaya']}." if new and has(key) else f"Usse {thing} ban{w['a']}, jo bahar chal{w['a']} {w['gaya']}." if new and not model["jagah"][ghatna._todo(key)[1]]["dikhe"] else f"Usse {thing} ban{w['a']}. Woh {b.mein(key)} {w['gaya']}." if new else f"{gg} ne {thing} {b.mein(key)} {'rakh' if has(key) else 'chhod'} {w['di']}."
            beat(said, e["t0"], e["t1"], nag, 2.6, f)
    return out


def ek_kaam(p: dict, model: dict, h: dict, e: dict, light: bool = False) -> list:
    """What is said of one turn ``e`` of the part ``h``, from near, as beats: what it takes, what becomes of it, where it goes. ``light``: light works it, though the slip has it as a thing (a photon)."""
    b, row, out = Bol(p, model), {h_["naam"]: h_ for h_ in p["hisse"]}[h["naam"]], []
    thing, big = lambda k: ghatna._todo(k)[0], bada
    said = lambda row: " aur ".join([", ".join(x[:-1]), x[-1]] if len(x := [f"{n} {b.bahut(k)}" if n > 1 else b.cheez(k) for k, n in row]) > 1 else x)
    left, right = h["leta"], h["deta"]
    gone, new = [(k, n) for k, n in left.items() if thing(k) not in {thing(z) for z in right}], [(k, n) for k, n in right.items() if thing(k) not in {thing(z) for z in left}]
    light, wheel = light or "roshni" in (row.get("bina") or []), row.get("ghoomta")
    fresh = {k for k, _ in new}
    first = min((q[2] for q in e["bana"] if q[1] in fresh), default=e["t1"])
    at, liya, ghoomi = e["t0"], *((0.4 * (first - e["t0"]), 0.74 * (first - e["t0"])) if wheel else (min(0.8, 0.4 * (first - e["t0"])) if gone and new else 0.8, 0.0))      # the same shares as in ghatna_sukshm.js (``chakra``, ``badal``)
    def beat(bol, se, tak, der, more=(), nag=(), kahan=None):
        out.append({"bol": bol, "se": round(se, 2), "tak": round(max(se, tak), 2), "der": der, "dekho": [kahan or h["id"], *more], "teer": None, "nishan": [], "nag": list(nag), "paas": True, "raasta": f"Paas se dekho: {h['naam']}"})
    beat((f"{big(b.se(h['id']))} par light padi. " if light else "") + f"{big(b.se(h['id']))} ne {said(list(left.items()))} {'liye' if sum(left.values()) > 1 else b.ling(next(iter(left)))['liya']}.", at, at + liya, 4.2)
    many, count = sum(n for _, n in gone) > 1, sum(n for _, n in new)
    became = f"{'Bane' if count > 1 else 'Bana' if new and b.ling(new[0][0])['a'] == 'a' else 'Bani'}: {said(new)}." if new else ""
    if wheel:                                                    # first what goes through turns it; by that turning the rest is joined
        goes, part = next((k for k in left if thing(k) in {thing(z) for z in right}), None), wheel[-1]
        beat(f"{big(b.cheez(goes))} {row.get('dwar') or 'iske andar'} se guzr{'e' if left[goes] > 1 else b.ling(goes)['a']}, aur {part} ghoomi." if goes else f"{big(part)} ghoomi.", at + liya, at + ghoomi, 5.6, kahan=h["id"] + "%")
        if gone and new:
            beat(f"Isi ghoomne ki energy se {said(gone)} {'jud gaye' if many else 'badal gaya'}. {became}", at + ghoomi, first, 5.2, kahan=h["id"] + "^")
    elif row.get("khulta") and (goes := next((k for k in left if thing(k) in {thing(z) for z in right}), None)):      # the way opens, the thing goes through, the way shuts behind it
        till = min((q[2] for q in e["bana"]), default=e["t1"])
        beat(f"Raasta khula, {b.cheez(goes)} guzr{'e' if left[goes] > 1 else b.ling(goes)['a']}, aur raasta phir band ho gaya.", at + 0.2 * (till - at), till + 0.3, 5.2)
    elif gone and new:
        end = min(at + 1.95, first - 0.05)
        if row.get("kam_zyada"):                                 # some of its atoms come from what this lesson does not show: it is not said to be all of it
            beat(f"{big(said(gone))} se {said(new)} {'bane' if count > 1 else 'bana'}.", at + liya, end, 5.2)
        else:
            broke = count + sum(right[k] for k in right if k not in fresh) > sum(left.values()) or len(right) > len(left)
            beat(f"{big(said(gone))} {'toot gaye' if broke and many else 'toot gaya' if broke else 'jud gaye' if many else 'badal gaya'}. {became}", at + liya, end, 5.2)
    seat = next((k for k in right if b.chhota(k)), None)
    if light and seat:
        q = next(q for q in e["bana"] if q[1] == seat)
        beat(f"Light ki energy se {b.cheez(seat)} uchhla, aur {b.me(seat)} ne use pakad liya.", q[2] - 0.05, q[2] + 0.55, 3.6, [f"@{ghatna._todo(seat)[1]}"], [q[0]])
    elif not wheel and right:                                    # where it goes: what is new and, where nothing is new, all that goes on (the electron back to its place, the ions across)
        goes = [(k, n) for k, n in (new[-1:] or list(right.items())[:2]) if model["jagah"][ghatna._todo(k)[1]]["dikhe"]]
        qs = [q for q in e["bana"] if q[1] in {k for k, _ in goes}]
        if goes:
            say = [f"{f'{n} {b.bahut(k)}' if n > 1 else b.cheez(k)} {b.mein(k)} {b.ling(k)['gaye' if n > 1 else 'gaya']}" for k, n in goes]
            beat(f"{big(', aur '.join(say))}.", min(q[2] for q in qs) - 0.05, max(q[2] for q in qs) + 0.55, 3.0 + 1.6 * (len(say) - 1) + 0.9 * (max(n for _, n in goes) - 1), [f"#{q[0]}" for q in qs[-1:]], [q[0] for q in qs])
    return out


def andar(p: dict, model: dict, run) -> list:
    """Each part at its work, from near and slowly: the light that falls on it, what it takes in, how that breaks or joins, what is thrown up and who catches it, what turns (Navin, 30 December
    2026: "light padi, electron activate hoke uchhalne ka effect, acceptor ka pakadna, ATPase ka ADP plus Pi ko pakadna, uski dandi ghumate"). Beats as of the tour; only of parts at which
    something becomes something else, or which light works, or which turn. ``dekho``: "f4%" is the wheel of f4, "f4^" where it does its work."""
    rows, out = {h["naam"]: h for h in p["hisse"]}, []
    thing, b = lambda k: ghatna._todo(k)[0], Bol(p, model)
    for h in model["hisse"]:
        row = rows[h["naam"]]
        if h.get("gaadi") or h.get("chalata") or b.paar(h["id"]) or not row.get("kahan"):
            continue
        left, right = h["leta"], h["deta"]
        gone, new = [(k, n) for k, n in left.items() if thing(k) not in {thing(z) for z in right}], [(k, n) for k, n in right.items() if thing(k) not in {thing(z) for z in left}]
        light, wheel = "roshni" in (row.get("bina") or []), row.get("ghoomta")
        if not (gone and new or light or wheel or row.get("khulta")):
            continue
        turns = [e for e in run.kaam if e["k"] == "kaam" and e["f"] == h["id"] and e["t1"] and e["t1"] < run.T - 0.5 and not e.get("ruki")]
        if not turns:
            continue
        out += ek_kaam(p, model, h, turns[min(1, len(turns) - 1)])
    return out


def _khadi(run, f: str, t: float) -> tuple | None:
    """(from when, which) of those that go, after a time, stands loaded before a full place, the first that does."""
    rows = [(a, who) for a, z, why, who in run.ruka[f] if who is not None and z >= run.T - 1e-6 and why and why[0][0] == "bhara"]
    return min(rows, default=None)


def khuli(model: dict, band: str, run) -> "ghatna.Diary":
    """The same world with its shut part opened again after it had come to rest."""
    return ghatna.chalao(model, band=band, kholo=run.T, T=run.T + 16, haath=run.haath)


def _lada(run, f: str, g: int, t: float) -> list:
    """The numbers of the things that lie on one of those that go, at a time."""
    on = []
    for e in sorted((e for e in run.kaam if e.get("f") == f and e.get("g") == g and e["k"] in ("laad", "utaar")), key=lambda e: e["t0"]):
        if e["k"] == "laad" and e["t1"] <= t + 1e-6:
            on.append(e["nag"])
        elif e["k"] == "utaar" and e["t0"] <= t + 1e-6 and e["nag"] in on:
            on.remove(e["nag"])
    return on


def _khade(run, key: str, t: float) -> list:
    """The numbers of the things that stand at a place at a time."""
    here = dict(run.shuru.get(key, {}))
    for when, kind, slot, nag in sorted([(e["t0"], 1, n, nag) for e in run.kaam if e["k"] == "kaam" for nag, k, n in e["liya"] if k == key] 
                                        + [(e["t0"], 1, e["slot"], e["nag"]) for e in run.kaam if e["k"] in ("laad", "kharch") and e["key"] == key] + [(e["t1"], 0, e["slot"], e["nag"]) for e in run.kaam if e["k"] in ("utaar", "do") and e["key"] == key]
                                        + [(e["t0"], 0, e["slot"], e["nag"]) for e in run.kaam if e["k"] == "aaya" and e["key"] == key]):
        if when > t + 1e-6:
            break
        if kind:
            here.pop(slot, None)
        else:
            here[slot] = nag
    return list(here.values())


# ---- the asks --------------------------------------------------------------------------------------------------
def haal(model: dict, band: str, run, ruka: dict) -> dict:
    """{part: the set of answers that are true of it when one is shut}: "chalega", "khaali" (nothing to work on), "bhara" (no room)."""
    out = {}
    for h in model["hisse"]:
        f = h["id"]
        if f == band:
            continue
        if f not in ruka:
            out[f] = {"chalega"}
            continue
        link = ghatna.kyun(model, band, f, run, ruka)[0]
        first, kinds = link["wajah"], {w[0] for w in ghatna.ant_ki_wajah(run, f)} & {"khaali", "bhara"}
        out[f] = kinds if (first in ("kab", "chalak") or link.get("aur")) and kinds else {first if first in ("khaali", "bhara") else "khaali"}
    return out


def _pehle_baad(model: dict, key: str) -> tuple:
    """The parts from which a thing comes to a place, and those to which it goes on from there."""
    def spread(start, side, other):
        seen, todo = set(), list(start)
        while todo:
            f = todo.pop()
            if f in seen:
                continue
            seen.add(f)
            part = next(h for h in model["hisse"] if h["id"] == f)
            todo += [g["id"] for k in part.get(side, {}) for g in model["hisse"] if k in g.get(other, {})]
        return seen
    up = spread([h["id"] for h in model["hisse"] if key in h.get("deta", {})], "leta", "deta")
    down = spread([h["id"] for h in model["hisse"] if key in h.get("leta", {})], "deta", "leta")
    for h in model["hisse"]:                                         # what drives one of them stands where it stands
        for side in (up, down):
            if side & set(h.get("chalata") or []):
                side.add(h["id"])
    return up, down


def farq_ka_sawaal(p: dict, model: dict, sach_: str, kaha: str, runs: dict) -> dict | None:
    """The question after a wrong guess: a place that would look otherwise had the guess been right, what is seen there in truth, and whether the fault is
    before it or after it. None when no place tells."""
    b, best = Bol(p, model), None
    a, g = runs[sach_], runs[kaha]
    for key in a.levels:
        thing, place = ghatna._todo(key)
        row = model["jagah"][place]
        if not row["dikhe"]:
            continue
        seats = row["seat"].get(thing)
        kind = lambda r: "khaali" if r.ginti(key, r.T) == 0 else "bhara" if seats and r.ginti(key, r.T) >= seats - 1 else ""
        real, his = kind(a), kind(g)
        up, down = _pehle_baad(model, key)
        side = "pehle" if sach_ in up and sach_ not in down else "baad" if sach_ in down and sach_ not in up else ""
        if real and side and real != his and (real == "khaali") == (side == "pehle"):
            score = (his != "", seats is not None, -abs(a.ginti(key, a.T) - g.ginti(key, g.T)))
            if best is None or score > best[0]:
                best = (score, key, real, his, side, sorted(up if side == "pehle" else down))
    if best is None:
        return None
    _, key, real, his, side, where = best
    w, thing, place, pl, pm = b.ling(key), b.cheez(key), b.jagah(key), b.me(key), b.mein(key)
    many, him = b.bahut(key), b.hling(kaha)
    first = many[0].upper() + many[1:] if many[0].isascii() and len(many) > 3 else many
    there = {"bhara": f"{pm} {many} jam jaat{w['e']}", "khaali": f"{pm} {thing} bacht{w['a']} hi nahi", "": f"{pm} {many} aat{w['e']}-jaat{w['e']} dikht{w['e']}"}[his]
    here = {"bhara": f"{pm} {many} jam {w['gaye']} hain", "khaali": f"{place} khaali hai"}[real]
    # the part that takes them on may stand in the place itself ("Dairy ki machine" in the dairy): then "after the dairy" would send the child past it (Navin, 29 December 2026)
    why = {"pehle": f"{first} {pl} tak pahunch hi nahi rah{w['e']}. Matlab rukaawat {pl} se pehle hai.",
           "baad": f"{first} {pl} tak to pahunch {w['gaye']}, par wahan se aage nahi badh{w['e']}. Matlab rukaawat {pm} hi hai, ya usse aage."}[side]
    return {"jagah": "@" + ghatna._todo(key)[1], "key": key, "kaha": f"Agar {b.hissa[kaha]} band hot{him['a']}, to {there}.", "sach": f"Asli mein {here}.", "poochho": f"To {many} kahan atke: {pl} tak pahunchne se pehle, ya pahunchne ke baad?", "sahi": side, "wajah": why, "yahan": where}


def sawaal(p: dict, model: dict, sab: list, kitne: int = KITNE, aur: int = 0) -> tuple:
    """(the game's steps, {part: the run with it shut}, {run id: a run after a hand's try}). ``sab``: every part that is asked of; one that is never shut itself (``band_nahi``: a family, a heart that is not the point) is asked how it fares.
    ``aur``: fair asks of this world that are made elsewhere (how many does it take, how much may leave). KhelError when no fair ask is in it."""
    never = {h["naam"] for h in p["hisse"] if h.get("band_nahi")}
    parts = [f for f in sab if next(h["naam"] for h in model["hisse"] if h["id"] == f) not in never]
    if len(parts) < 3:
        if aur < 2:
            raise NahiKhel(f"{len(parts)} parts that can be shut; a choice needs three")
        return [{"kism": "dekho", "safar": safar(p, model, ghatna.chalao(model, T=SAFAR))}], {}, {}
    runs, ruka, se, loose, whole = {}, {}, {}, [], None
    for f in parts:
        try:
            got = ghatna.pakka(model, f)
        except ghatna.Galat as exc:
            loose.append(str(exc))
            continue
        runs[f], ruka[f] = ghatna.ruki_duniya(model, f), got
        whole = whole if whole and whole.T >= runs[f].T + 50 else ghatna.chalao(model, T=runs[f].T + 80)
        se[f] = ghatna.farq_se(model, runs[f], got, whole)
        late = max([v["t"] for v in se[f].values()] or [0]) + 2.5
        if late > runs[f].T:
            runs[f] = ghatna.chalao(model, band=f, T=late)
        bad = ghatna.sach(runs[f])
        if bad:
            raise KhelError(bad[0])
    kadam, said = [{"kism": "dekho", "safar": safar(p, model, ghatna.chalao(model, T=SAFAR))}], [r["band"] for r in p.get("ruke") or []]
    names = {h["naam"]: h["id"] for h in model["hisse"]}
    first = [names[n] for n in said if n in names]
    ways, goes = {}, {h["id"] for h in model["hisse"] if h.get("gaadi")}      # those that go are seen to stop even when nobody is asked of them (a blood cell): the first stop is shown, whoever's it is
    for f in runs:
        stories = {}
        for g in ruka[f]:
            if g not in sab:
                continue
            for link in ghatna.kyun(model, f, g, runs[f], ruka[f]):
                if not ghatna.kaato(model, f, link, runs[f]):
                    raise KhelError(f"{link['f']} is said to stop for want of {link['key']}, and with it given there it does not go again")
            stories[g] = kahani(p, model, f, g, runs[f], ruka[f], se[f])
        ways[f] = {"se": {g: v for g, v in se[f].items() if g in sab}, "wajah": {g: wajah(p, model, runs[f], ruka[f], f, g, se[f]) for g in ruka[f] if g in sab or g in goes}, "haal": {g: sorted(v) for g, v in haal(model, f, runs[f], ruka[f]).items() if g in sab}, "ruka": {g: round(t, 2) for g, t in ruka[f].items()}, "kahani": stories}
    mixed = [f for f in runs if not any(all(state in v for v in ways[f]["haal"].values()) for state in HAAL)]      # nobody wins by one answer for all
    for f in sorted(mixed, key=lambda f: (f not in first, -len({tuple(v) for v in ways[f]["haal"].values()}), parts.index(f)))[:kitne]:
        kadam.append({"kism": "kaise", "band": f, "abhi": abhi(p, model, f, runs[f], ruka[f], sab, "bhara" if sum(k["kism"] == "kaise" for k in kadam) % 2 else "khaali")})
    if len(kadam) == 1:                                              # a cycle: in the end every part stops, and what parts the shut worlds is where things gather and what runs out
        asks = (ghatna_jama.kadam(p, model, f, runs[f], ruka[f], Bol(p, model)) for f in sorted(runs, key=lambda f: (f not in first, parts.index(f))))
        kadam += [k for k in asks if k][:2]
    twins = _judwa(model, runs)
    hidden = [f for f in runs if ways[f]["kahani"] and not twins[f]]
    asked = {k.get("band") for k in kadam}
    for f in sorted(hidden, key=lambda f: (f in asked, parts.index(f)))[:kitne]:
        ask = {g: farq_ka_sawaal(p, model, f, g, runs) for g in runs if g != f}
        kadam.append({"kism": "pakdo", "band": f, "farq": {g: q for g, q in ask.items() if q}})
    hands = {}
    for band in [k["band"] for k in kadam if k["kism"] == "kaise"]:      # one of them, after the string of why has been seen
        got = haath(p, model, band, runs, ruka[band], sab, "lo" if sum(map(ord, str(p.get("naam") or ""))) % 2 else "do")
        if got:
            kadam.insert(next(i for i, k in enumerate(kadam) if k.get("band") == band and k["kism"] == "kaise") + 1, got[0])
            hands = got[1]
            break
    way = raaste(p, model, runs)
    if way:
        kadam[0]["safar"] = way[0]
        if way[1]:
            kadam.insert(1, way[1])
    if len([k for k in kadam if k["kism"] not in ("haath", "raaste")]) + aur < 3:
        raise NahiKhel("fewer than two fair asks: " + ("; ".join(loose[:2]) or "with any part shut all the others fare alike, or no two shut worlds can be told apart"))
    for k in [k for k in kadam[1:] if k["kism"] != "raaste"]:
        k.update({x: ways[k["band"]][x] for x in (("haal", "ruka", "se", "wajah", "kahani") if k["kism"] != "haath" else ("ruka", "se"))})
    if any(k["kism"] == "pakdo" for k in kadam):                      # for him who was wrong: the same thought in another situation, to be answered anew
        kadam[0]["badli"] = {f: {**ways[f], "farq": {g: q for g, q in ((g, farq_ka_sawaal(p, model, f, g, runs)) for g in runs if g != f) if q}, "chhupa": f in hidden} for f in runs if ways[f]["kahani"]}
    ant = pehle(p, model, runs, ruka, se, sab, [k["band"] for k in kadam if k["kism"] == "kaise"])
    if ant:
        kadam.append(ant[0])
        hands = {**hands, **ant[1]}
    return kadam, runs, hands


def abhi(p: dict, model: dict, band: str, run, ruka: dict, sab: list, pasand: str = "khaali") -> dict | None:
    """One part that has something left when another is shut: {"f", "kaho": what it still has, "jagah", "kitne"}. It is asked of twice: how does it fare now, and how a while later? So
    "it goes on" is right at times, and what is still there and what time it lasts have to be thought of (review of 29 December 2026: that answer was not right once in fourteen).
    Only one that in the diary does work on with just what it had. None when every one stops at once."""
    b, got = Bol(p, model), []
    for f in ruka:
        if f not in sab:
            continue
        link = ghatna.kyun(model, band, f, run, ruka)[0]
        if link["wajah"] not in ("khaali", "bhara"):
            continue
        key, side = link["key"], link["wajah"]
        n = run.ginti(key, run.band_se)
        if side == "bhara":
            seat = model["jagah"][ghatna._todo(key)[1]]["seat"].get(ghatna._todo(key)[0])
            n = seat - n if seat else 0
        need = next(h for h in model["hisse"] if h["id"] == f)["leta" if side == "khaali" else "deta"][key]
        took = [e for e in run.kaam if e.get("f") == f and e["t0"] > run.band_se + ghatna.DT and (e["k"] in (("laad",) if side == "khaali" else ("utaar", "do")) and e["key"] == key or side == "khaali" and e["k"] == "kaam" and any(k == key for _, k, _ in e["liya"]))]
        if n >= need and took and took[0]["t0"] < ruka[f] + ghatna.DT and model["jagah"][ghatna._todo(key)[1]]["dikhe"]:
            what = b.bahut(key) if n > 1 else b.cheez(key)
            left = f"{b.mein(key)} abhi {b.cheez(key)} kam hai" if side == "bhara" and b.paar(f) else f"{b.mein(key)} {n} {what} {'hain' if n > 1 else 'hai'}" if side == "khaali" else f"{b.mein(key)} {n} jagah khaali {'hain' if n > 1 else 'hai'}"
            got.append(((side == pasand, n >= 2, n), {"f": f, "kaho": left, "jagah": "@" + ghatna._todo(key)[1], "kitne": n, "key": key, "haal": side, "seat": (model["jagah"][ghatna._todo(key)[1]]["seat"].get(ghatna._todo(key)[0]) or 0), "likha": {"ek": f"{b.cheez(key)} kam hai", "kai": f"{b.cheez(key)} kam hai", "nahi": "barabar"} if side == "bhara" and b.paar(f) else {"ek": "1 jagah khaali", "kai": "{n} jagah khaali", "nahi": "jagah nahi"} if side == "bhara" else {"ek": f"1 {b.cheez(key)}", "kai": f"{{n}} {b.bahut(key)}", "nahi": "khaali"}, "kahani": _abhi_kyun(b, model, band, run, f, key, side, n, took[0])}))
    return max(got, key=lambda r: r[0])[1] if got else None


def _abhi_kyun(b: Bol, model: dict, band: str, run, f: str, key: str, side: str, n: int, e: dict) -> list:
    """For him who said that it stops at once: the very moment, with what it still has, and the first thing it does with it (Navin, 30 December 2026: he had only "now" wrong, and was told why it stopped later).
    Beats as ``kahani`` gives them."""
    w, me, s, thing, place = b.ling(key), b.hling(f), "@" + ghatna._todo(key)[1], b.cheez(key), b.mein(key)
    g, gg, B, start, de = b.hissa[f], b.se(f), b.hissa[band], run.band_se, side == "bhara" and b.chhota(key)      # one that holds it itself (PQ) is given it
    marks, nag = [[band, "band"], [s, "baaki"]], [e["nag"]] if "nag" in e else [r[0] for r in e["liya"] if r[1] == key]
    def beat(bol, se, tak, der, dekho, nag=(), **more):
        return {"bol": bol, "se": round(se, 2), "tak": round(tak, 2), "der": der, "dekho": dekho, "teer": None, "nishan": [list(m) for m in marks], "nag": list(nag), "khaas": True, **more}
    got = "jagah khaali" if side == "bhara" else thing if n == 1 else b.bahut(key)
    ask = f"Kya {'yeh ' + thing + ' paar jaa sakt' + w['a'] if b.paar(f) else g + ' yeh ' + thing + (f' {b.me(key)} ko de' if de else ' utaar' if side == 'bhara' and f in b.gaadi else ' rakh' if side == 'bhara' else ' le') + ' sakt' + me['a']} hai?"
    did = f"Haan! Yeh {thing} paar chal{w['a']} {w['gaya']}. " if b.paar(f) else f"Haan! {gg} ne {thing} {b.me(key) + ' ko de ' + w['di'] if de else 'utaar ' + w['di'] if side == 'bhara' and f in b.gaadi else 'rakh ' + w['di'] if side == 'bhara' else 'le ' + w['liya']}. "
    left = n - 1
    on = f"Ab {left} jagah aur khaali hai{'n' if left > 1 else ''}." if side == "bhara" and left else f"Ab {left} aur {'hain' if left > 1 else 'hai'}." if left else ""
    say = f"Abhi {b.kaam_ka(f)} ruk{'i' if me['a'] == 'i' and f in b.gaadi else 'a'} nahi hai." if f not in b.gaadi else f"{g} abhi ruk{me['a']} nahi hai."
    if b.paar(f) and side == "bhara":                                # through a wall a thing goes as long as there is less of it on the other side
        thir, on = f"{B} band hai. Par {place} abhi {thing} kam hai.", ""
        end = f"Jab tak wahan {thing} kam hai, paar jaat{w['a']} raheg{w['a']}. Dono taraf barabar hua, tab rukeg{w['a']}."
    else:
        thir = f"{B} band hai. Par {place} abhi {n} {got} {'hain' if n > 1 else 'hai'}."
        end = "Jab tak jagah hai, kaam chalega. Jagah bhar gayi, tab rukega." if side == "bhara" else f"Jab tak {thing} hai, kaam chalega. Khatam hu{w['a']}, tab rukega."
    return [beat(thir, start + 0.1, start + 0.1, 3.4, [s, f]),
            beat(ask, start + 0.1, max(start + 0.1, e["t0"]), 3.2, [f, s], nag, sawaal=True),
            beat(did + say, e["t0"], e["t1"], 3.8, [f, s], nag),
            beat((on + " " if on else "") + end, e["t1"], e["t1"], 3.8, [s, f])]


GHAT = 4.0                                      # s that lie at least between the two of whom the last question asks: the eye is to see which one stops first


def pehle(p: dict, model: dict, runs: dict, ruka: dict, se: dict, sab: list, bands: list) -> tuple | None:
    """The last ask, with nothing lit up (review of 30 December 2026: "agli baar khaali jagah aur pehle se rakhe crates ki ginti badlo, taaki yaad hua kram kaafi na ho"): of two that stop when one is shut,
    which stops first, is it for one kind of reason or two, and at which place is it seen? A hand has put things there or taken some away before it is shut, just so many that the OTHER one stops first than when
    the child saw it. So what he remembers is wrong and what he works out is right. (the step, {run's id: diary}); None when no such pair is there."""
    b, shown = Bol(p, model), lambda k: model["jagah"][ghatna._todo(k)[1]]["dikhe"]
    order = lambda s, x, y: (x if s[x]["t"] < s[y]["t"] else y) if x in s and y in s and abs(s[x]["t"] - s[y]["t"]) >= GHAT else None
    for band in bands:
        run, first = runs[band], {f: ghatna.kyun(model, band, f, runs[band], ruka[band])[0] for f in ruka[band] if f in sab}
        pairs = [(x, y) for i, x in enumerate(first) for y in list(first)[i + 1:] if first[x]["wajah"] in ("khaali", "bhara") and first[y]["wajah"] in ("khaali", "bhara") and first[x]["key"] != first[y]["key"] and shown(first[x]["key"]) and shown(first[y]["key"]) and order(se[band], x, y)]
        pairs.sort(key=lambda q: first[q[0]]["wajah"] == first[q[1]]["wajah"])
        if not pairs:
            continue
        at, moves = run.band_se - 1.0, []
        for key in dict.fromkeys(first[f]["key"] for q in pairs for f in q):
            n, seat = run.ginti(key, at), model["jagah"][ghatna._todo(key)[1]]["seat"].get(ghatna._todo(key)[0])
            moves += [{"t": at - 0.6 * (k - 1), "kya": "do", "key": key, "kitne": k} for k in range(1, (seat - n if seat else 3) + 1)] + [{"t": at - 0.6 * (k - 1), "kya": "lo", "key": key, "kitne": k} for k in range(1, n + 1)]
        for did in [[m] for m in sorted(moves, key=lambda m: m["kitne"])] + sorted(([a, c] for i, a in enumerate(moves) for c in moves[i + 1:] if a["key"] != c["key"]), key=lambda q: q[0]["kitne"] + q[1]["kitne"]):
            new = ghatna.ruki_duniya(model, band, haath=did)
            if [e["kya"] for e in new.haath] and sum(e["k"] == "haath" for e in new.kaam) != sum(m["kitne"] for m in did) or ghatna.sach(new):
                continue                                             # there was no room for it, or nothing to take
            stop = ghatna.rukte(model, new)
            if set(stop) != set(ruka[band]):
                continue
            when = ghatna.farq_se(model, new, stop, ghatna.chalao(model, haath=did, T=new.T + 60))
            pair = next(((x, y) for x, y in pairs if order(when, x, y) not in (None, order(se[band], x, y)) and all(ghatna.kyun(model, band, f, new, stop)[0]["key"] == first[f]["key"] and not first[f].get("aur") for f in (x, y))), None)
            if not pair:
                continue
            late = max([v["t"] for v in when.values()] or [0]) + 2.5
            if late > new.T:
                new = ghatna.chalao(model, band=band, haath=did, T=late)
            x, y = sorted(pair, key=lambda f: when[f]["t"])
            links, B, both = {f: ghatna.kyun(model, band, f, new, stop)[0] for f in (x, y)}, b.hissa[band], sorted(pair, key=sab.index)
            one = links[x]["wajah"] == links[y]["wajah"]
            why = lambda f: (f"{b.mein(links[f]['key'])} jagah nahi bachi" if links[f]["wajah"] == "bhara" else f"{b.mein(links[f]['key'])} {b.cheez(links[f]['key'])} nahi bach{b.ling(links[f]['key'])['a']}") if p.get("duniya") == "jeeti" else (f"{b.mein(links[f]['key'])} jagah nahi bachi" if links[f]["wajah"] == "bhara" else f"{b.me(links[f]['key'])} tak {b.ling(links[f]['key'])['naya']} {b.cheez(links[f]['key'])} nahi pahuncha")
            stands = lambda f: f"{b.hissa[f]} isliye ruk{b.hling(f)['a'] if f in b.gaadi else 'a'}" if f in b.gaadi else f"{b.kaam_ka(f)} isliye ruka"
            diye = lambda m: b.ling(m["key"])["di"] if m["kitne"] == 1 or b.ling(m["key"])["e"] == "i" else "diye"
            what = lambda m: f"ek {b.cheez(m['key'])}" if m["kitne"] == 1 else f"{m['kitne']} {b.bahut(m['key'])}"
            told = " Aur ".join(f"{b.me(m['key'])} se {what(m)} hata {diye(m)}." if m["kya"] == "lo" else f"{b.mein(m['key'])} {what(m)} aur rakh {diye(m)}." for m in did)
            stories = {f: kahani(p, model, band, f, new, stop, when) for f in (x, y)}
            name = "pehle:" + band
            return ({"kism": "pehle", "band": band, "run": name, "badla_se": round(min(m["t"] for m in did), 2), "badla": told, "badle": sorted({"@" + ghatna._todo(m["key"])[1] for m in did}), "kaun": both, "sahi": x, "ek": one,
                     "jagahen": ["@" + n for n, r in model["jagah"].items() if r["dikhe"]], "kahan": {f: "@" + ghatna._todo(links[f]["key"])[1] for f in (x, y)},
                     "poochho": f"{B} band hog{b.hling(band)['a']}. {b.se(both[0])} aur {b.se(both[1])} mein se kaun pehle rukega?", "jawab": f"{stands(x)}, kyunki {why(x)}. {stands(y)}, kyunki {why(y)}. " + ("Rukaawat ek, aur dono ki wajah bhi ek jaisi." if one else "Rukaawat ek, wajah do."),
                     "ruka": {f: round(stop[f], 2) for f in (x, y)}, "se": {f: when[f] for f in (x, y) if f in when}, "wajah": {f: wajah(p, model, new, stop, band, f, when) for f in (x, y)}, "kahani": stories}, {name: new, "khula:" + name: khuli(model, band, new)})
    return None


def raaste(p: dict, model: dict, runs: dict) -> tuple | None:
    """Two ways by which one thing comes to one place, and which of them stops first when a part is shut: for a lesson that asks how a thing gathers somewhere ("Lumen mein H⁺ kaise jama hote hain"), so that the eye goes with
    that thing and not with another (Navin, 30 December 2026: "guided safar ka mukhya dhyaan electron par chala jaata hai"). The slip says of each way its part, its name and its words
    (``raaste``: [{"hissa", "kya": "H⁺@lumen", "naam", "bol": [...]}]); the diary says that the thing does come that way. (the tour's beats, the step or None)."""
    rows = p.get("raaste") or []
    if not rows:
        return None
    b, run, beats, ids = Bol(p, model), ghatna.chalao(model, T=SAFAR), [], {h["naam"]: h["id"] for h in model["hisse"]}
    now = 12.0
    for i, r in enumerate(rows, 1):
        f, key = ids.get(r.get("hissa")), r.get("kya")
        if f is None or key not in next(h for h in model["hisse"] if h["id"] == f)["deta"]:
            raise KhelError(f"raasta {i}: {r.get('hissa')!r} does not give {key}")
        e = next((e for e in run.kaam if e["k"] == "kaam" and e["f"] == f and e["t0"] >= now and any(k == key for _, k, _ in e["bana"])), None)
        nag = [q[0] for q in e["bana"] if q[1] == key] if e else []
        out = [d for d in run.kaam if d["k"] == "do" and d["nag"] in nag]
        if not out:
            raise KhelError(f"raasta {i}: {key} never comes by {r['hissa']}")
        took = [q[0] for q in e["liya"] if q[0] in nag] or [q[0] for q in e["liya"]]
        said, w = list(r.get("bol") or []), b.ling(key)
        said += [f"{b.se(f)} ne {' aur '.join(dict.fromkeys(b.me(k) + ' se ' + b.cheez(k) for _, k, _ in e['liya']))} liya.", f"{b.cheez(key)} {b.mein(key)} pahunch {w['gaya'] if len(nag) == 1 else w['gaye']}."][len(said):]
        put = {"teer": None, "nishan": [], "raasta": f"Raasta {i}: {r['naam']}"}
        beats += [{"bol": said[0], "se": e["t0"], "tak": round(e["t0"] + 1.1, 2), "der": 4.2, "dekho": [*[f"#{n}" for n in took[:2]], f], "nag": took, **put},
                  {"bol": said[1], "se": round(e["t0"] + 1.1, 2), "tak": round(max(d["t1"] for d in out), 2), "der": 4.2, "dekho": [f, *[f"#{n}" for n in nag[:3]]], "nag": nag, **put}]
        now = max(d["t1"] for d in out)
    best = None
    for band, r in runs.items():
        last = [max([e["t1"] for e in r.kaam if e["k"] == "do" and e["f"] == ids[q["hissa"]] and e["key"] == q["kya"]] or [0.0]) for q in rows]
        if len(rows) == 2 and abs(last[0] - last[1]) >= 2.5 and max(last) < r.T - 3 and min(last) <= r.band_se + 1.0:
            first = last.index(min(last))
            score = (ids[rows[first]["hissa"]] == band, abs(last[0] - last[1]))
            if best is None or score > best[0]:
                best = (score, band, first, last)
    if best is None:
        return beats, None
    _, band, first, last = best
    late, r = ids[rows[1 - first]["hissa"]], runs[band]
    link = ghatna.kyun(model, band, late, r)[0]
    left = f"{b.mein(link['key'])} abhi jagah thi, isliye woh thodi der aur chala. Jagah bharte hi woh bhi ruk gaya." if link["wajah"] == "bhara" else f"{b.mein(link['key'])} abhi {b.cheez(link['key'])} bach{b.ling(link['key'])['a']} {b.ling(link['key'])['tha']}, isliye woh thodi der aur chala. Khatam hote hi woh bhi ruk gaya."
    names = [q["naam"] for q in rows]
    return beats, {"kism": "raaste", "band": band, "naam": names, "kya": [[ids[q["hissa"]], q["kya"]] for q in rows], "sahi": first, "cheez": b.cheez(rows[0]["kya"]), "wahan": b.mein(rows[0]["kya"]), "ruke": [round(t, 2) for t in last], "jagah": "@" + ghatna._todo(link["key"])[1],
                   "poochho": f"{b.hissa[band]} ruk jaaye to kaunsa raasta PEHLE rukega?", "bol": f"{names[first]} wahin ruk gaya, kyunki {b.hissa[band]} band hai. {names[1 - first]}: {left}"}


def wajah(p: dict, model: dict, run, ruka: dict, band: str, f: str, se: dict | None = None) -> dict:
    """Why a part stopped, for the moment at which it is seen to stop: {"haal": "bhara" | "khaali" | ..., "jagah": the place at which it is seen (or None), "se": the part it is owed to, "kaho", "dekho": the same without naming who}."""
    b, link = Bol(p, model), ghatna.kyun(model, band, f, run, ruka)[0]
    me, car = b.hling(f), any(h["id"] == f and h.get("gaadi") for h in model["hisse"])
    said = f"{b.hissa[f]} ruk {me['gaya']}." if car else f"{b.kaam_ka(f)} ruk gaya." if b.paar(f) else f"{new[:-1]} gaya." if (new := _rukna(p, model, next(h for h in model["hisse"] if h["id"] == f))) and p.get("duniya") == "jeeti" else f"{b.se(f)} ka kaam ruk gaya."
    if link["wajah"] == "chalak":
        return {"haal": "chalak", "jagah": None, "se": link["se"], "kaho": said, "dekho": f"Use {b.hissa[link['se']]} chalat{b.hling(link['se'])['a']} hai."}
    key = link["key"]
    left = run.ginti(key, run.T)
    see = f"{b.mein(key)} bhi utn{b.ling(key)['a']} hi {b.cheez(key)} hai. Farq nahi bacha." if link["wajah"] == "bhara" and b.paar(f) else f"{b.mein(key)} jagah nahi bachi." if link["wajah"] == "bhara" else f"{b.me(key)} tak {b.ling(key)['naya']} {b.cheez(key)} nahi pahunch rah{b.ling(key)['a']}." if link["wajah"] == "khaali" and p.get("duniya") != "jeeti" and not left else f"{b.mein(key)} {b.cheez(key)} nahi bach{b.ling(key)['a']}." if link["wajah"] == "khaali" and not left else f"{b.mein(key)} {b.bahut(key)} kam hain."
    began = max([e["t1"] for e in run.kaam if e.get("f") == f and e["t0"] <= run.band_se] or [0.0])
    if not car and link["wajah"] == "khaali" and began <= run.band_se + 0.5 and ruka[f] <= run.band_se + 0.5 and ((se or {}).get(f) or {}).get("t", 0) > run.band_se + 1:      # it stood already, as it does before every next one: only now is it late
        see = f"Ab tak agl{b.ling(key)['a']} {b.cheez(key)} aa jaat{b.ling(key)['a']}. Nahi aay{b.ling(key)['a']}."
    return {"haal": link["wajah"] if link["wajah"] != "khaali" or not left else "kam", "jagah": "@" + ghatna._todo(key)[1], "se": link["se"], "kaho": said, "dekho": see}


HAATH = 25.0                                    # s that a world runs on after a hand has put one thing in or taken one out


def haath(p: dict, model: dict, band: str, runs: dict, ruka: dict, sab: list, pasand: str = "") -> tuple | None:
    """The ask that tells whether a cause has been understood: the shut part stays shut, and by ONE thing put in or taken out somewhere the child is to
    set another part going. (the step, {run id: diary}); every try is a run of the world, so what comes of it is nobody's opinion. None when no part gives a
    fair ask: at most a third of the tries may help, and what helps is there (``pasand``: "lo" or "do", which kind is liked best this time)."""
    b, run = Bol(p, model), runs[band]
    taken, given = ({k for h in model["hisse"] for k in h[side]} for side in ("leta", "deta"))
    seen = [k for k in run.levels if model["jagah"][ghatna._todo(k)[1]]["dikhe"]]
    ends = [(k, "do") for k in seen if k in taken - given and ghatna._todo(k)[0] in {ghatna._todo(q)[0] for q in given}] + [(k, "lo") for k in seen if k in given - taken][-1:]      # one more where it all begins, one less where it ends: they help nobody
    tries = []
    for key in [k for k in seen if k in taken & given] + [k for k, _ in ends]:
        n, seat = run.ginti(key, run.T), model["jagah"][ghatna._todo(key)[1]]["seat"].get(ghatna._todo(key)[0])
        for kya in ("lo", "do"):
            if kya == "lo" and n == 0 or kya == "do" and seat is not None and n >= seat or key not in taken & given and (key, kya) not in ends:
                continue
            after = ghatna.chalao(model, band=band, haath={"t": run.T, "kya": kya, "key": key, "kitne": 1}, T=run.T + HAATH)
            hila = {}
            for e in after.kaam:
                if e.get("f") and e["t0"] >= run.T - ghatna.DT and e["k"] in ("laad", "utaar", "jaana", "kaam", "do"):
                    hila.setdefault(e["f"], e["t0"] - run.T)
            tries.append({"key": key, "kya": kya, "after": after, "hila": hila})
    best = None
    for f in ruka:
        if f not in sab:
            continue
        first, ok = ghatna.kyun(model, band, f, run, ruka)[0], [t for t in tries if f in t["hila"]]
        if len(tries) < 3 or not ok or len(ok) * 3 > len(tries) or first["wajah"] not in ("khaali", "bhara") or not any(t["key"] == first["key"] for t in ok):
            continue
        far = len(ghatna.kyun(model, band, f, run, ruka))
        score = (({"bhara": "lo", "khaali": "do"}[first["wajah"]] == pasand), min(far, 2), -len(ok), -list(ruka).index(f))
        if best is None or score > best[0]:
            best = (score, f, first, ok)
    if best is None:
        return None
    _, f, first, ok = best
    F, B, me, bme, key = b.hissa[f], b.hissa[band], b.hling(f), b.hling(band), first["key"]
    phir = lambda g: f"{b.se(g)} ke paar {b.paar(g)} jaana" if b.paar(g) else f"{b.se(g)} ka kaam"
    chal = lambda g: f"{b.hissa[g]} chal pad{b.hling(g)['a']}" if g in b.gaadi else f"{phir(g)} phir shuru hua"      # a cart goes; a wall or a machine works
    kept, chaal = {}, []
    for n, t in enumerate(tries):
        w, name = b.ling(t["key"]), f"haath:{band}:{n}"
        seats = model["jagah"][ghatna._todo(t["key"])[1]]["seat"].get(ghatna._todo(t["key"])[0])
        did = f"{b.mein(t['key'])} ek jagah bani" if t["kya"] == "lo" and seats else f"{b.me(t['key'])} se ek {b.cheez(t['key'])} hatay{w['a']}" if t["kya"] == "lo" else f"{b.mein(t['key'])} ek {b.cheez(t['key'])} rakh{w['a']}"
        order = sorted(t["hila"], key=t["hila"].get)
        if f in t["hila"]:
            before, till = next((g for g in order[:order.index(f)] if g in sab), None), min(HAATH, t["hila"][f] + 7)
            said = f"{did}. " + (f"Pehle {_hua(b, model, run, t['after'], before, till)}. Phir {b.se(f)} ki baari aayi: " if before else "") + f"{_hua(b, model, run, t['after'], f, till)}!"
        else:
            who = next((g for g in order if g in sab), None)
            till = min(HAATH, (t["hila"][who] + 5) if who else 5)
            said = f"{did}. " + (f"{_hua(b, model, run, t['after'], who, till)}. " if who else "") + f"Par {phir(f)} shuru nahi hua."
        chaal.append({"key": t["key"], "kya": t["kya"], "run": name, "sahi": f in t["hila"], "hila": order, "tak": round(till, 2), "bol": said, "kaho": f"{b.me(t['key'])} se ek {b.cheez(t['key'])} hatao" if t["kya"] == "lo" else f"{b.mein(t['key'])} ek {b.cheez(t['key'])} rakho"})
        kept[name] = t["after"]
    w = b.ling(key)
    long = ghatna.chalao(model, band=band, haath={"t": run.T, "kya": ok[0]["kya"], "key": ok[0]["key"], "kitne": 1}, T=run.T + 80)      # does it stop once more, as is going to be said?
    again = max(e["t0"] for e in long.kaam if e.get("f") == f and e["k"] != "ruk") < run.T + 60
    lack = {"bhara": f"Aur {b.cheez(key)} tabhi paar jaayega jab doosri taraf {b.cheez(key)} kam ho.", "khaali": f"Paar jaane ke liye pehle {b.cheez(key)} chahiye."}[first["wajah"]] if b.paar(f) else {"bhara": f"{b.se(f)} ko apn{w['a']} {b.cheez(key)} rakhne ki jagah chahiye.", "khaali": f"{b.se(f)} ko ek {b.cheez(key)} chahiye."}[first["wajah"]]
    return ({"kism": "haath", "band": band, "kise": f, "chaal": chaal, "poochho": f"Bas EK cheez ko haath lagao, aur {phir(f)} phir shuru karo.", "aur": f"{B} band hi raheg{bme['a']}. Socho, " + ("paar jaana kab hota hai?" if b.paar(f) else f"{b.se(f)} ko kya chahiye?"),
             "madad": [lack, f"{lack} {bada(b.me(key))} ko dekho." if b.paar(f) else f"{lack} Woh {b.mein(key)} milegi." if first["wajah"] == "bhara" or w["a"] == "i" else f"{lack} Woh {b.mein(key)} milega."],
             "ant": f"Par yeh thodi der ka hai: {B} abhi bhi band hai. Asli ilaaj wahin hai." if again else "", "ilaaj": f"{chal(band)}. Ab dekho, baaki bhi chal pade."}, kept)


def _hua(b: Bol, model: dict, run, after, g: str, till: float) -> str:
    """What a part is seen to do after the hand's one try, till the picture stops: one that was only loaded has not gone."""
    h, me = next(x for x in model["hisse"] if x["id"] == g), b.hling(g)
    did = [e for e in after.kaam if e.get("f") == g and run.T - ghatna.DT <= e["t0"] < run.T + till - 0.3]
    kind = lambda k: [e for e in did if e["k"] == k and e["t1"] <= run.T + till + 0.2]
    if not h.get("gaadi"):
        return f"{b.kaam_ka(g)} phir shuru hua"
    gone, laad, utaar = [e for e in did if e["k"] in ("jaana", "lautna")], kind("laad"), kind("utaar")
    if h.get("paidal"):
        return f"{b.hissa[g]} ko ek {b.cheez(laad[0]['key'])} mil gay{b.ling(laad[0]['key'])['a']}" if laad else f"{b.hissa[g]} chal pad{me['a']}"
    if laad:
        e, w = laad[-1], b.ling(laad[-1]["key"])
        on = f"{b.se(g)} mein {'ek' if len(laad) == 1 else len(laad)} {b.cheez(e['key']) if len(laad) == 1 else b.bahut(e['key'])} chadh{w['a'] if len(laad) == 1 else w['e']}"
        return on + (f" aur woh chal pad{me['a']}" if any(v["g"] == e["g"] for v in gone) else f". {b.hissa[g]} abhi {me['khada']} hai: {e['seat'] + 1}/{h['gaadi']['bhaar']} bhar{me['a']}")
    if utaar:
        e, w = utaar[-1], b.ling(utaar[-1]["key"])
        return f"{b.se(g)} ne {'ek' if len(utaar) == 1 else len(utaar)} {b.cheez(e['key']) if len(utaar) == 1 else b.bahut(e['key'])} utaar {w['di'] if len(utaar) == 1 else 'diy' + w['e'] if w['e'] == 'e' else 'di'}" + (f" aur woh laut gay{me['a']}" if any(v["g"] == e["g"] for v in gone) else "")
    return f"{b.hissa[g]} chal pad{me['a']}"


def _judwa(model: dict, runs: dict) -> dict:
    """{part: the parts whose shut world looks the same as its own when it has come to rest}."""
    def look(r):
        return {k: r.ginti(k, r.T) for k in r.levels if model["jagah"][ghatna._todo(k)[1]]["dikhe"]}
    looks = {f: look(r) for f, r in runs.items()}
    return {f: [g for g in runs if g != f and max(abs(looks[f][k] - looks[g][k]) for k in looks[f]) < 2] for f in runs}


def andhe(kadam: list) -> list:
    """The asks a blind player wins, and how: the same answer for every part, or whatever stands first in every list."""
    out = []
    for n, k in enumerate(kadam, 1):
        if k["kism"] == "kaise":
            out += [f"step {n}: {state!r} for all of them is right" for state in HAAL if all(state in v for v in [*k["haal"].values(), *([["chalega"]] if k.get("abhi") else [])])]
        if k["kism"] == "haath" and 3 * sum(c["sahi"] for c in k["chaal"]) > len(k["chaal"]):
            out.append(f"step {n}: more than a third of the tries help")
    first = [k for k in kadam if k["kism"] == "pakdo"]
    if len(first) > 1 and len({k["band"] for k in first}) == 1:
        out.append("every hidden part is the same one")
    return out


def ruke_jaanch(p: dict, model: dict) -> list:
    """What the source says of a shut part, and of what grows and falls, asked of the diary."""
    by, out = {h["naam"]: h["id"] for h in model["hisse"]}, []
    for i, r in enumerate(p.get("ruke") or [], 1):
        got = ghatna.kaun_ruka(model, by[r["band"]])
        out += [f"ruke {i}: the source says {n} stops when {r['band']} is shut; in this slip's world it goes on: is something it takes missing from leta, or a carrier's seat?" for n in r.get("ruka") or [] if by[n] not in got]
        out += [f"ruke {i}: the source says {n} goes on when {r['band']} is shut; in this slip's world it stops" for n in r.get("chala") or [] if by[n] in got]
    long = 90.0 if model.get("ek_ek") or any(h.get("gaadi") for h in model["hisse"]) else 30.0
    run = ghatna.chalao(model, T=long)
    for i, s in enumerate(p.get("sach") or [], 1):
        key = "@".join(ghatna._todo(s["kya"]))
        a, b = run.ginti(key, 0), run.ginti(key, long)
        ok = {"badhta": b > a, "ghatta": b < a, "utna hi": abs(b - a) <= 1}[s["hota"]]
        if not ok:
            out.append(f"sach {i}: {key} should have {'grown' if s['hota'] == 'badhta' else 'fallen' if s['hota'] == 'ghatta' else 'stayed'} ({s['srot']}); it goes from {a} to {b}")
    whole = run if long > 60 else ghatna.chalao(model, T=60.0)
    did = {e["f"] for e in whole.kaam if e.get("f")}
    for h in model["hisse"]:                                          # the world runs, and one that belongs to it does nothing: what is told of it later would be empty
        if h["id"] not in did and not h.get("chalata"):
            why = [w[1] for w in ghatna.ant_ki_wajah(whole, h["id"]) if len(w) > 1][:1]
            eats = [g["naam"] for g in model["hisse"] if why and why[0] in g["leta"] and g is not h]
            out.append(f"{h['naam']} does not work once in this slip's world" + (f": it waits for {why[0]}" if why else "") + (f", and {', '.join(eats)} takes it away before there is enough" if eats else "")
                       + ". In a cycle, write what goes back and what leaves so that one round makes good what it has used")
    return out


# ---- what the page is given ------------------------------------------------------------------------------------
def diary(run) -> dict:
    """A run as the page reads it: numbers only as long as they must be."""
    q = lambda v: round(v, 2)
    rows = []
    for e in run.kaam:
        row = {k: (q(v) if isinstance(v, float) else v) for k, v in e.items() if k != "ruki"}
        if e.get("ruki"):
            row["ruki"] = [e["ruki"][0], q(e["ruki"][-1])]
        rows.append(row)
    return {"T": q(run.T), "nag": run.nag, "shuru": [[nag, k, n] for k, row in run.shuru.items() for n, nag in row.items()], "kaam": rows,
            "ruka": {f: [[q(a), q(b), why, who] for a, b, why, who in v if b - a > 0.3] for f, v in run.ruka.items()}, "band": run.band, "band_se": q(run.band_se), "kholo": None if run.kholo is None else q(run.kholo)}


def _rukna(p: dict, model: dict, h: dict) -> str:
    """What stops when a maker stops: no new ones are made, and those made before may still lie there ("Naye thaile banna ruka", while the counter has two)."""
    b, made = Bol(p, model), [k for k in h["deta"] if ghatna._todo(k)[0] not in {ghatna._todo(q)[0] for q in h["leta"]}]
    if h.get("gaadi") or not h["leta"] or not made:
        return ""
    w = b.ling(made[0])
    return f"Nay{w['e']} {b.bahut(made[0])} banna ruka"


def _paar_ke_shabd(p: dict, model: dict, h: dict) -> dict:
    """How a wall is asked of: it does no work and takes nothing (Navin, 30 December 2026: "deewar ne O₂ liya" is wrong), a gas goes across it by itself as long as there is less of it on the
    other side. So the child is asked whether the gas goes on going across, and "no room" is "the same on both sides"."""
    b, key = Bol(p, model), next(iter(h["leta"]))
    w, c = b.ling(key), b.cheez(key)
    return {"kaam_ka": b.kaam_ka(h["id"]), "rukna": f"{c} paar jaana ruka",
            "haal": {"chalega": f"{c} paar jaat{w['a']} raheg{w['a']}", "khaali": f"Rukega: nay{w['a']} {c} aayeg{w['a']} nahi", "bhara": f"Rukega: dono taraf {c} barabar"},
            "hua": {"chalega": f"{c} paar jaat{w['a']} rah{w['a']}", "khaali": f"ruka: nay{w['a']} {c} aay{w['a']} nahi", "bhara": f"ruka: dono taraf {c} barabar"}}


def kaam(p: dict, model: dict, f: str) -> str:
    """What a part does, in one line, from its own turn."""
    b, h = Bol(p, model), next(x for x in model["hisse"] if x["id"] == f)
    if h.get("chalata"):
        return f"{h['naam']}: {' aur '.join(b.hissa[g] for g in h['chalata'])} ko chalata hai."
    a, z = (list(h[side].items()) for side in ("leta", "deta"))
    if b.paar(f):
        w = b.ling(a[0][0])
        return f"{b.paar(f)} {b.se(f)} ke paar khud jaat{w['a']} hai: {b.me(a[0][0])} se {b.me(z[0][0])} mein, jab tak wahan {b.kam(f)[:-3]}ho."
    if h.get("mashine"):
        q = h["mashine"]
        return f"{h['naam']} {q['se'] or b.cheez(a[0][0])} ke {q['kitne']} {q['banta']} bhart{b.hling(f)['a']} hai. Unse ek {b.cheez(z[0][0])} bharta hai."
    if len(a) == len(z) == 1 and a[0][1] == z[0][1] and b.cheez(a[0][0]) == b.cheez(z[0][0]):
        me = b.hling(f)
        return f"{h['naam']} {b.tir(a[0][0])} ko {b.me(a[0][0])} se {b.me(z[0][0])} tak le jaat{me['a']} hai."
    names = lambda row: {k: b.bahut(k) if row[k] > 1 else b.cheez(k) for k in row}
    left, right, said = names(h["leta"]), names(h["deta"]), []
    many = lambda n: "" if n == 1 else f"{n} "
    for a, t in list(left.items()):
        same = next((k for k, u in right.items() if u == t and h["deta"][k] == h["leta"][a]), None)
        if same:
            said.append(f"{t}: {b.jagah(a)} → {b.jagah(same)}")
            left.pop(a)
            right.pop(same)
    if left or right:
        go, come = " + ".join(many(h["leta"][k]) + t for k, t in left.items()), " + ".join(many(h["deta"][k]) + t for k, t in right.items())
        said.append(f"{go} se {come}" if go and come else f"{go} leta hai" if go else f"{come} deta hai")
    return f"{h['naam']}: " + "; ".join(said) + "."


def boli(p: dict, model: dict, f: str) -> dict:
    """What a part says of itself, in the first person: when it has got what it works on, while it changes it, when it gives, and when it waits (for want of what, or because which place is
    full). The page lets it speak only where that does not answer what is asked (Navin, 30 December 2026: characters should "bolte aur express karte" as people do)."""
    b, h = Bol(p, model), next(x for x in model["hisse"] if x["id"] == f)
    if h.get("chalata"):
        return {}
    me, thing, row = b.hling(f), lambda k: ghatna._todo(k)[0], p["hisse"][int(f[1:]) - 1]
    if p.get("duniya") == "jeeti":                                   # it is a person who speaks, not the cart
        me = LING["f" if (row.get("kaun") or jeeti.HAANKNE.get(row.get("roop")) or ("mahila" if row.get("roop") == "paidal" else "mazdoor")) == "mahila" else "m"]
    left, right = h["leta"], h["deta"]
    big = bada
    n_ = lambda k, n: big(f"{n} {b.bahut(k)}" if n > 1 else b.cheez(k))
    got = lambda k, n: f"{n_(k, n)} mil gay{b.ling(k)['e'] if n > 1 else b.ling(k)['a']}!"
    out = {"khaali": {k: f"Mujhe {b.cheez(k)} nahi mil rah{b.ling(k)['a']}..." for k in left}, "bhara": {k: f"{big(b.mein(k))} jagah nahi. Ise kahan rakhun?" for k in right}}
    if b.paar(f):
        k, z = next(iter(left)), next(iter(right))
        return {"liya": f"{b.cheez(k)} mere paar khud nikal jaat{b.ling(k)['a']} hai.", "diya": f"Us taraf {b.kam(f)[:-4]} hai na!", "khaali": {k: f"Is taraf naya {b.cheez(k)} aa hi nahi raha..."}, "bhara": {z: f"Dono taraf {b.cheez(z)} barabar. Ab kaun jaaye?"}}
    key = max(left, key=lambda k: (thing(k) not in {thing(z) for z in right}, left[k])) if left else None
    if key:
        out["liya"] = got(key, left[key])
    naya = [k for k in right if thing(k) not in {thing(z) for z in left}]
    gaya = [k for k in left if thing(k) not in {thing(z) for z in right}]
    lete = {k for x in model["hisse"] for k in x["leta"]}            # of several new things it speaks of the one that another waits for ("RuBP bana raha hun", and not of the phosphate that is left over)
    naya = sorted(naya, key=lambda k: k in lete)
    if naya and gaya:
        out["karta"] = f"{'Inhe' if left[gaya[0]] > 1 else 'Ise'} tod rah{me['a']} hun!" if len(right) > len(left) else f"{big(b.cheez(naya[-1]))} bana rah{me['a']} hun!"
    if h.get("gaadi") and left and right:                            # one that carries: it says where it goes, that it has come, and that it goes back empty
        k, z = next(iter(left)), next(iter(right))
        out.update({"jaana": f"Chalo, {b.jagah(z)} chalte hain!", "diya": f"Lo {bend(b.jagah(z))}, {b.cheez(z)} pahunch gay{b.ling(z)['a']}!", "lautna": f"Khaali laut rah{me['a']} hun, {'nayi' if b.ling(k)['a'] == 'i' else 'naya'} {b.cheez(k)} lene.", "band": "Meri gaadi band ho gayi!" if p.get("duniya") == "jeeti" and row.get("roop") != "paidal" else "Main ab nahi chal sakt" + me["a"] + "."})
        return out
    if h.get("mashine") and "karta" in out:
        out["karta"] = f"Machine {h['mashine'].get('banta')} bana rahi hai!"
    last = next((k for k in right if b.chhota(k)), None) or (naya[-1] if naya else next(iter(right), None))
    if last:
        out["diya"] = f"Lo {bend(b.jagah(last))}, {b.cheez(last)} sambhalo!" if b.chhota(last) else f"{big(b.cheez(last))} taiyaar!" if naya else f"{big(b.cheez(last))} {b.mein(last)} chhod {b.ling(last)['di']}!"
    return out


def duniya(p: dict) -> dict:
    """The world of a slip as data for the stage, with no asks: what a film stands on. A chain too short for a game (two parts to shut) can still be told."""
    wrong = dp.dekho(p) or dp.santulan(p)
    if wrong:
        raise KhelError("; ".join(wrong[:6]))
    p = ek_ling(p)
    model = ghatna.se_parchi(p)
    return _likho(p, model, kadam=[], runs={"": diary(ghatna.chalao(model, T=SAFAR))}, poochh=[], badli={})


def banao(p: dict, *, kitne: int = KITNE, seedhi: bool = True) -> dict:
    """The whole game as data, with no picture yet. KhelError with every reason when it is not fit for a child. ``seedhi``: where it can be, the world is opened step by step by the child's own hand
    (ghatna_seedhi.py), and few asks come after it; without it all of it is shown at once, as before 30 December 2026."""
    wrong = dp.dekho(p) or dp.santulan(p) or ghatna_ginti.dekho(p)
    if wrong:
        raise KhelError("; ".join(wrong[:6]))
    p, alive = ek_ling(p), p.get("duniya") == "jeeti"
    model = ghatna.se_parchi(p)
    found = ghatna.sach(ghatna.chalao(model, T=40.0)) + ruke_jaanch(p, model)
    if found:
        raise KhelError("; ".join(found[:4]))
    shown = [h for h in p["hisse"] if h.get("kahan") or alive]
    parts = [h["id"] for h, row in zip(model["hisse"], p["hisse"]) if row in shown and not row.get("sirf_dikhao")]      # one that is only shown is never shut
    from . import ghatna_seedhi
    calm = ghatna_seedhi.kadam(p, model) if seedhi else None
    kitna = ghatna_barabar.kadam(p, model, Bol(p, model))            # a cycle that gives something away: how much may leave, so that it goes on? Asked of the world as it is, all at work, round by round
    aur = (2 if calm else 1) if kitna or p.get("ginti") else 0       # such an ask, and the world set going by his own hand before it, are a game also where "who stops?" is no fair ask (the Calvin cycle of job bi7-b: in the end all stop)
    kadam, runs, hands = sawaal(p, model, parts, kitne, aur)
    bhara = model                                                    # the world as it is, all at work: "how much may leave" is told round by round in it
    if calm:                                                         # what is asked after the ladder is asked in the same calm world, one at a time, so that who stops, and why, can be followed
        kinds, best = lambda rows: list({k["kism"]: k for k in reversed(rows) if k["kism"] in ghatna_seedhi.BAAD}.values()), None
        for quiet in calm[2] if not ruke_jaanch(p, calm[2][0]) else []:
            try:
                got = sawaal(p, quiet, parts, kitne)
            except KhelError:
                continue
            asks = kinds(got[0])
            good = len(asks), -sum(ghatna_seedhi.hilta(got[1][k["band"]], quiet["warm"], max([v["t"] for v in k["se"].values()] or [0])) for k in asks if k.get("se"))      # the most kinds of asks, and of those the moment after which the shut part is soonest felt
            if asks and (best is None or good > best[0]):
                best = good, quiet, got
        aage = lambda rows: any(k["kism"] in ("kaise", "jama", "raaste") for k in rows)      # is there one in which he says beforehand what will come of it?
        if best and (aage(best[2][0]) or not aage(kadam)):           # in some worlds (a cycle with a store that is always full when one works at a time) it is only there when all are at work: then that world is asked of, as before
            _, model, (kadam, runs, hands) = best
    if p.get("ginti"):                                               # how many does it take? right after the world has been seen whole
        try:
            step, more = ghatna_ginti.kadam(p, model, Bol(p, model))
        except ghatna_ginti.GintiError as exc:
            raise KhelError(str(exc)) from exc
        kadam.insert(1, step)
        hands = {**hands, **more}
    if kitna:
        kadam.insert(1, kitna[0])
        hands = {**hands, **kitna[1]}
    if not alive and (near := andar(p, model, ghatna.chalao(model, T=SAFAR))):
        kadam.insert(1, {"kism": "andar", "safar": near})
    if (got := calm):                                                # opened step by step, by his own hand: then the whole need not be shown first, and few asks come after it
        baad = [k for kind in ghatna_seedhi.BAAD for k in [next((k for k in kadam if k["kism"] == kind), None)] if k]
        baad += [k for k in kadam if k["kism"] in ghatna_seedhi.BAAD and k not in baad and k.get("band") not in {q.get("band") for q in baad}][:max(0, 2 - len(baad))]
        kadam = [{**got[0], "badli": kadam[0].get("badli", {})}, *baad]
        kinds_ = {k["kism"] for k in kadam}
        hands = {**{n: r for n, r in hands.items() if not (gone := {"haath", "pehle"} & set(n.split(":"))) or gone & kinds_}, **got[1]}      # the runs of asks that are not made are not carried along
    blind = andhe(kadam)
    if blind:
        raise KhelError("; ".join(blind))
    need = {k["band"] for k in kadam[1:] if k.get("band")} | {g for k in kadam if k["kism"] == "pakdo" for g in runs}
    badli = kadam[0].pop("badli", {})
    return _likho(p, model, kadam=kadam, badli=badli, poochh=[f for f in parts if f in runs],
                  runs={"": diary(ghatna.chalao(model, T=SAFAR)), **{f: diary(runs[f]) for f in sorted(need)}, **{n: diary(r) for n, r in hands.items()}, **{"khula:" + f: diary(khuli(model, f, runs[f])) for f in sorted({k["band"] for k in kadam[1:] if k.get("band")} | set(badli))}})


def _likho(p: dict, model: dict, *, kadam: list, runs: dict, poochh: list, badli: dict) -> dict:
    """A world and what is asked of it, as the page reads it."""
    alive, sajavat = p.get("duniya") == "jeeti", {}
    if any(h.get("chalta") for h in p["hisse"]):                     # some parts go themselves: they have bodies of their own (ghatna_kahani.js)
        from . import ghatna_kahani
        sajavat = {"kahani": ghatna_kahani.sajao(p, model)}
    return {**sajavat, "schema": SCHEMA, "naam": str(p.get("naam") or ""), "tab": str(p.get("tab") or ""), "point": str(p.get("point") or ""), "duniya": "jeeti" if alive else "sukshm", **({"dheere": 1} if model.get("ek_ek") else {}),
            "cheez": {t: {"naam": str(c.get("naam") or t), "nishan": str(c.get("nishan") if c.get("nishan") is not None else (t if len(t) < 7 else "")), "rang": str(c.get("rang") or "gold"), "r": float(c.get("r") or 1.0), "roop": c.get("roop")} for t, c in ((t, c or {}) for t, c in p["cheez"].items())},
            "jagah": {n: {"naam": row["naam"], "seat": row["seat"], "chhota": row["chhota"], "dikhe": row["dikhe"], **{k: p["jagah"][n].get(k) for k in ("kahan", "roop", "paas")}} for n, row in model["jagah"].items()},
            "hisse": [{"id": h["id"], "naam": h["naam"], "ling": "f" if row.get("ling") == "f" else "m", "naam_ka": tirchha(h["naam"], row), **(_paar_ke_shabd(p, model, h) if row.get("paar") else {}), **({"rukna": said} if alive and (said := _rukna(p, model, h)) else {}), "roop": row.get("roop"), "kaun": row.get("kaun"), "kaam": kaam(p, model, h["id"]), "kahan": row.get("kahan"), "boli": boli(p, model, h["id"]), **({"roshni": 1} if "roshni" in (row.get("bina") or []) else {}), **({k: row[k] for k in ("dwar", "ghoomta", "khulta") if row.get(k)}), "leta": h["leta"], "deta": h["deta"], "gaadi": h.get("gaadi") and (h["gaadi"] if alive else {**h["gaadi"], "pind": [row["gaadi"].get("roop") or "thaali", row["gaadi"].get("rang") or "red"] if isinstance(row.get("gaadi"), dict) else ["thaali", "red"]}), "chalata": h.get("chalata"), "der": h.get("der"), **({"mashine": h["mashine"]} if h.get("mashine") else {})} for h, row in zip(model["hisse"], p["hisse"])],
            "poochh": poochh, "kadam": kadam, "badli": badli, "runs": runs}


# ---- the unseen world, on a picture ----------------------------------------------------------------------------
def _jagahen(game: dict) -> dict:
    """{key: the most places of it that are ever needed at once} over every run."""
    most = {}
    for run in game["runs"].values():
        for rows in ([[n, k, s] for n, k, s in run["shuru"]], *[e.get("liya", []) for e in run["kaam"]], [[e["nag"], e["key"], e["slot"]] for e in run["kaam"] if "slot" in e]):
            for _, k, slot in rows:
                most[k] = max(most.get(k, 0), slot + 1)
    for name, row in game["jagah"].items():                          # a seat stands there though nobody comes to it in these runs
        for thing, n in row["seat"].items():
            most.setdefault(f"{thing}@{name}", n)
    return most


def _kiska(game: dict, key: str) -> dict:
    """{a spot of this thing's place: the part that takes from it or brings to it first} over the runs."""
    out = {}
    for run in game["runs"].values():
        for e in run["kaam"]:
            for _, k, slot in e.get("liya") or []:
                if k == key:
                    out.setdefault(slot, e["f"])
            if e.get("key") == key and "slot" in e and e.get("f"):
                out.setdefault(e["slot"], e["f"])
    return out


def _zameen_par(game: dict, places: dict, parts: dict, spot, key: str, need: int, size: float, here: list) -> list:
    """The spots of a thing that lies in the ground all round the bodies: each beside the part that takes it from there, so that nothing comes to an enzyme from across the
    ring. [] when they do not all find room."""
    kaun, users = _kiska(game, key), [h["id"] for h in game["hisse"] if h["id"] in parts and (key in h["leta"] or key in h["deta"])]
    if not users:
        return []
    whose = [kaun.get(i) if kaun.get(i) in users else users[i % len(users)] for i in range(need)]
    out: list = [None] * need
    for n, f in enumerate(users):
        mine, me = [i for i in range(need) if whose[i] == f], parts[f]
        edge = [q for q in dd._bharo(me.poly) if spot.door(*q) < PAAS]              # where this part's own edge lies against the ground
        got = dd._khaali(spot, places, len(mine), size, edge or [me.beech()], 11 + n, [*here, *[(x, y, size) for q in out if q for x, y in [q]]], upar=UPAR, khula=1.2) if mine else []
        if len(got) < len(mine):
            return []
        for i, q in zip(mine, got):
            out[i] = q
    return out


def _chaudai(thing: str, r: float, kit: dict = {}) -> list:
    """The room to leave round one of a thing, the most first: a big molecule is drawn wider than its ``r`` (``naap`` in ghatna_jaan.js) and has its name under it, and two that lie
    on each other are neither seen nor counted (job bi2-h: fourteen NADPH in a heap)."""
    if not kit:
        kit.update(json.loads((KHEL.parent / "molecule_kit.json").read_text(encoding="utf-8"))["molecules"])
    n = sum(q[0] == "a" for q in (kit.get(_anu(thing, kit)) or {}).get("parts") or [])
    wide = r * min(3.0, 1.6 + 0.034 * n)
    return [r] if n <= 7 else [0.86 * wide, 0.7 * wide, 0.55 * wide, r]


GINTI_NAAP = (2.2, 1.9, 1.6, 1.35, 1.15)      # how many times as large what is counted may be drawn: the most that its places and the parts that take it hold


def jaal(n: int, R: float, w: float, h: float) -> tuple:
    """(how far apart they lie, as a share of a molecule's own breadth; in how many columns) for ``n`` things of half-breadth ``R`` in the hands of a part ``w`` by ``h``: the layout that parts them most (``jaal`` in ghatna_sukshm.js is the same sum)."""
    out = (-1.0, 1)
    for c in range(1, n + 1):
        rows = -(-n // c)
        gap = min([2.1 * R, *([(0.95 * w - 2 * R) / (c - 1)] if c > 1 else []), *([(0.95 * h - 2 * R) / (rows - 1)] if rows > 1 else [])]) / (2 * R)
        if gap > out[0] + 1e-9:
            out = (gap, c)
    return out


def ginti_ka_naap(game: dict, world: dict | None) -> tuple:
    """(the game, where all of it stands) of a world laid out to be counted (``ghatna_gina``): so few lie in it that they are drawn as large as every place holds them with their full room, and as every part holds in its
    hands what it takes and gives at once. All by one measure, so none grows beside another. Till 31 December 2026 they had the size of the game's world, where forty of each lie: "RuBP ke paanch carbon mein CO₂ ka ek carbon juda" was
    told of a molecule as large as a fingernail in a picture of the whole cycle."""
    lage = {e["f"] for run in game["runs"].values() for e in run["kaam"] if e["k"] == "kaam"}      # (a part that has no turn here holds nothing)

    def haath(h: dict, side: str, parts: dict, naap: float) -> bool:
        poly, n = (parts.get(h["id"]) or {}).get("poly") or [], sum(h[side].values())
        if not poly or n < 2 or h["id"] not in lage:
            return True
        wide = [_chaudai(t, game["cheez"][t]["r"] * naap) for t in (ghatna._todo(k)[0] for k in h[side])]
        R = max(q[0] / 0.86 if len(q) > 1 else q[0] * 1.3 for q in wide)
        return jaal(n, R, max(x for x, _ in poly) - min(x for x, _ in poly), max(y for _, y in poly) - min(y for _, y in poly))[0] >= 0.55
    def khada(naap: float, tang: int) -> tuple | None:
        bada = {**game, "cheez": {t: {**c, "r": round(c["r"] * naap, 2)} for t, c in game["cheez"].items()}}
        try:
            there = manch(bada, world, tang_tak=tang)
        except KhelError:
            return None
        return (bada, there) if all(haath(h, side, there["hisse"], naap) for h in game["hisse"] for side in ("leta", "deta")) else None
    for tang in (0, 1) if world and world.get("areas") else ():      # their full room; else the next best, where they stand close and do not lie on each other
        least = khada(GINTI_NAAP[-1], tang)
        if least:                                                    # (where the least of them does not fit, no larger one does)
            return next((q for naap in GINTI_NAAP[:-1] if (q := khada(naap, tang))), least)
    return game, manch(game, world)


def manch(game: dict, world: dict | None = None, *, tang_tak: int | None = None) -> dict:
    """Where everything of a game stands on a picture (``at`` and ``areas``, as the eyes give them), or in a living world, which code lays out itself. KhelError with what the picture lacks. ``tang_tak``: how much closer than their full room things may stand (0: not at all), where a KhelError is wanted rather than a crowd."""
    if game["duniya"] == "jeeti":
        try:
            return jeeti.naksha(game)
        except jeeti.JeetiError as exc:
            raise KhelError(str(exc)) from exc
    places = dd.jagahen(world)
    names = [r["kahan"] for r in game["jagah"].values() if r["dikhe"]] + [dd._hisse(h["kahan"])[0] for h in game["hisse"] if h.get("kahan")]
    gone = [n for n in names if n not in places]
    if gone:
        raise KhelError(f"not found on the picture's map: {', '.join(gone)}")
    most, out = _jagahen(game), {"tasveer": world.get("picture"), "jagah": {}, "hisse": {}}
    parts = {h["id"]: places[dd._hisse(h["kahan"])[0]] for h in game["hisse"] if h.get("kahan")}
    flat = [f"{f}: {q.naam if hasattr(q, 'naam') else ''} has no clear edge of its own" for f, q in parts.items() if not q.poly]
    if flat:
        raise KhelError("; ".join(flat))
    r2 = lambda pts: [[round(x, 2), round(y, 2)] for x, y in pts]
    full = {}
    for h in game["hisse"]:
        if h.get("gaadi"):                                           # it goes from the one place to the other, through what drives it, and back by a way of its own
            a, z = (places[game["jagah"][ghatna._todo(next(iter(h[side])))[1]]["kahan"]] for side in ("leta", "deta"))
            by = next((parts[d["id"]].beech() for d in game["hisse"] if h["id"] in (d.get("chalata") or []) and d["id"] in parts), None)
            lane = min((max(p[1] for p in q.poly) - min(p[1] for p in q.poly)) * 0.26 if q.poly else 2.0 for q in (a, z))
            A, B = a.beech(), z.beech()
            toward = 1 if B[0] >= A[0] else -1
            A, B = (A[0] + 1.6 * toward, A[1] - lane), (B[0] - 1.6 * toward, B[1] - lane)
            mid = [(by[0], by[1])] if by else []
            out.setdefault("gaadi", {})[h["id"]] = {"raah": r2([A, *mid, B]), "wapas": r2([B, (B[0], B[1] + 2 * lane), *[(x, y + 1.2) for x, y in mid], (A[0], A[1] + 2 * lane), A]), "r": round(min(2.5, max(1.6, lane * 1.15)), 2), "bhaar": h["gaadi"]["bhaar"],
                                                            "chitra": pind.chitra(*h["gaadi"]["pind"], h["naam"])}      # a body with weight; one of which nothing is said has a red cell's
            for q, (x, y) in ((a, A), (z, B)):
                full.setdefault(q.naam, []).extend([(x, y, 2.4), (x, y + 2 * lane, 1.6)])
    for name, row in game["jagah"].items():
        if not row["dikhe"]:
            continue
        spot, keys = places[row["kahan"]], sorted((k for k in most if ghatna._todo(k)[1] == name), key=lambda k: -game["cheez"][ghatna._todo(k)[0]]["r"])
        near = [q.beech() for h, q in parts.items() if any(k in (next(x for x in game["hisse"] if x["id"] == h)[side]) for k in keys for side in ("leta", "deta"))]
        taken, chaude = full.setdefault(row["kahan"], []), {k: _chaudai(ghatna._todo(k)[0], game["cheez"][ghatna._todo(k)[0]]["r"]) for k in keys}
        for tang in range(min(max(map(len, chaude.values()), default=1), 9 if tang_tak is None else tang_tak + 1)):        # big molecules get their full room where the whole place has it for all that lies there; else less
            spots, here, kam = {}, list(taken), []
            for k in sorted(keys, key=lambda k: -chaude[k][min(tang, len(chaude[k]) - 1)]):
                thing, size = ghatna._todo(k)[0], chaude[k][min(tang, len(chaude[k]) - 1)]
                seats = row["seat"].get(thing)
                need = max(most[k], seats or 0)
                mid = [(x, y * dd.UNCHAI / 100) for x, y in ((world.get("areas") or {}).get(row["kahan"]) or {}).get("mid") or []] if seats and len(keys) == 1 else []
                if mid and need <= 2 * len(mid):                         # a row of beads: a seat on each bead, and not between them
                    got = [(x + (0 if need <= len(mid) else (-1.3 if i < len(mid) else 1.3) * size), y) for i, (x, y) in ((i, mid[i % len(mid)]) for i in range(need))]
                elif spot.aur and not seats and (got := _zameen_par(game, places, parts, spot, k, need, size, here)):
                    pass
                else:
                    for khula in (3.0,) if len(chaude[k]) == 1 else (0.9, 1.5, 3.0, 9.0):        # as near its gates as holds them all, before less room is kept round each
                        got = dd._khaali(spot, places, need, size * (1.12 if seats else 1.0), near, 7 + len(here), here, upar=UPAR, khula=khula)
                        if len(got) >= need:
                            break
                kam += [(len(got) < min(need, (seats or 6)), need, thing)] if len(got) < need else []
                here += [(x, y, size) for x, y in got]
                spots[thing] = r2(got)
            if not kam:
                break
        if keys and kam and tang_tak is not None:
            raise KhelError(f"{row['kahan']} has not the full room for what lies there")
        for never, need, thing in kam if keys else []:
            if never:
                raise KhelError(f"{row['kahan']} is too small on this picture for {need} {thing}")
        taken[:] = here if keys else taken
        out["jagah"][name] = {"spots": spots, "poly": r2(spot.poly) if spot.poly else None, "seat": row["seat"], "naam": row["naam"], "chhota": row["chhota"]}
    for f, q in parts.items():
        out["hisse"][f] = {"poly": r2(q.poly), "c": r2([q.beech()])[0]}
        me = next(h for h in game["hisse"] if h["id"] == f)
        if me.get("dwar"):                                           # what only goes through it goes by its own door (the ring of an ATP synthase); what is changed is changed at its middle
            if me["dwar"] not in places:
                raise KhelError(f"not found on the picture's map: {me['dwar']}")
            out["hisse"][f]["dwar"] = r2([places[me["dwar"]].beech()])[0]
        elif len(leaves := [places[n].beech() for n in me.get("khulta") or [] if n in places]) > 1:      # and through a valve it goes between the leaves
            out["hisse"][f]["dwar"] = r2([(sum(x for x, _ in leaves) / len(leaves), sum(y for _, y in leaves) / len(leaves))])[0]
    if any(h.get("roshni") for h in game["hisse"]):                  # the light comes from above, out of what is clear there
        busy = [(x, y) for j in out["jagah"].values() for q in j["spots"].values() for x, y in q] + [tuple(p) for h in out["hisse"].values() for p in h["poly"]]
        out["suraj"] = max(([x, 7.0] for x in range(32, 66, 2)), key=lambda q: min(8.0, min((((q[0] - x) ** 2 + (q[1] - y) ** 2) ** 0.5 for x, y in busy), default=9.0)) - abs(q[0] - 40) * 0.05)
    if docks := ghaat(game, out):
        out["ghaat"] = docks
    _naam_rakho(out, game, places)
    return out


GHAAT = 0.62                                    # a carrier that has come to a part's wall lies against it: its middle so many of its own half-breadths off it


def ghaat(game: dict, out: dict) -> dict:
    """{a carrier: [where it stands while it takes, while it gives]} for a seat that lies inside another part: the carrier comes to that part's wall from its own side of it and does not go in; what it holds goes the
    rest of the way (plastocyanin comes to PS I out of the lumen, and only its electron reaches P700). Till 30 December 2026 it was drawn on the seat itself, in the middle of the protein. None: the seat lies open."""
    docks = {}
    for f, c in (game.get("kahani", {}).get("chalte") or {}).items():
        inner = c.get("bheetar") or [None, None]
        h = next(h for h in game["hisse"] if h["id"] == f)
        light = set(game["kahani"].get("roshni_cheez") or [])
        ends = [next((q for q in h["leta"] if ghatna._todo(q)[0] not in light), None), next(iter(h["deta"]), None)]
        spots = [out["jagah"][ghatna._todo(q)[1]]["spots"][ghatna._todo(q)[0]][0] if q else None for q in ends]
        water, away = (out["jagah"].get(c.get("jagah")) or {}).get("poly"), float(c["r"]) * GHAAT
        rows = []
        for i, who in enumerate(inner):
            wall = (out["hisse"].get(who) or {}).get("poly") if who else None
            if not wall or not water or not spots[i]:
                rows.append(None)
                continue
            bodies = [q["poly"] for q in out["hisse"].values()]
            free = [(x / 2, y / 2) for x in range(3, 198) for y in range(3, int(2 * dd.UNCHAI) - 3) if abs(x / 2 - spots[i][0]) < 26 and dd._andar(water, x / 2, y / 2) and dd._kinara(wall, x / 2, y / 2) >= away and not any(dd._andar(b, x / 2, y / 2) for b in bodies)]
            sx, sy = spots[i]
            ox, oy = spots[1 - i] or spots[i]
            best = min(free, key=lambda q: math.hypot(q[0] - sx, q[1] - sy) + 0.15 * math.hypot(q[0] - ox, q[1] - oy), default=None)
            rows.append([round(v, 2) for v in best] if best else None)
        if any(rows):
            docks[f] = rows
    return docks


PHERE = 3                                       # of its own pattern a wheel goes on by so many in one turn of its work


def ghoomte(game: dict, world: dict, picture) -> dict:
    """The parts of a picture that turn while their owner works (a slip's ``ghoomta``: names on the picture's map, seen from the side), each as a strip of frames cut out of the picture itself
    (``part_spin``): {part: [{"box": where it lies, "n": frames, "phere", "chitra"}]}."""
    from PIL import Image, ImageDraw
    from . import part_spin
    out, whole = {}, None
    for h in game["hisse"]:
        for name in h.get("ghoomta") or []:
            poly = ((world.get("areas") or {}).get(name) or {}).get("poly")
            if not poly:                                             # not found on this picture: it stays still
                continue
            whole = whole or (picture if isinstance(picture, Image.Image) else Image.open(picture)).convert("RGB")
            pts = [(x * whole.width / 100, y * whole.height / 100) for x, y in poly]
            x0, y0, x1, y1 = (int(f(q[i] for q in pts)) + (f is max) for f, i in ((min, 0), (min, 1), (max, 0), (max, 1)))
            cut, edge = whole.crop((x0, y0, x1, y1)).convert("RGBA"), Image.new("L", ((x1 - x0) * 4, (y1 - y0) * 4), 0)
            ImageDraw.Draw(edge).polygon([((x - x0) * 4, (y - y0) * 4) for x, y in pts], fill=255)
            cut.putalpha(edge.resize(cut.size))
            got = part_spin.spin_layer(cut, seen="side")
            if got:
                out.setdefault(h["id"], []).append({"box": [round(v, 3) for v in (x0 * 100 / whole.width, y0 * dd.UNCHAI / whole.height, (x1 - x0) * 100 / whole.width, (y1 - y0) * dd.UNCHAI / whole.height)], "n": got["n"], "phere": PHERE, "chitra": got["frames"]})
    return out


KHULE = 58                                      # degrees by which a leaf swings when it is open
PANKHUDI = 0.16                                 # of the ring's own size: so far a petal of a ring goes out when it is open


def _tasveer(picture):
    """The picture as an image: an image, a path, or a data: address."""
    from PIL import Image
    if isinstance(picture, Image.Image):
        return picture.convert("RGB")
    if isinstance(picture, str) and picture.startswith("data:"):
        import base64
        import io
        return Image.open(io.BytesIO(base64.b64decode(picture.split(",", 1)[1]))).convert("RGB")
    return Image.open(picture).convert("RGB")


def khulte(game: dict, world: dict, there: dict, picture) -> dict:
    """The pieces of a part that open while something goes through it and close behind it (a slip's ``khulta``): the leaves of a valve, the gate of a channel, the petals of a ring seen from above (Navin, 30 December
    2026, 11:55, of the demo of 26 November: "dandi ghumi top view se pankhudi khulti hai band hoti hai"). Each is cut out of the picture itself, and what lies behind it is filled in. One or two are leaves: each swings
    about the end that is away from the opening, the way the thing goes. Three or more are a ring: each goes out from the middle, one after another. {part: [{"box", "chitra", "neeche", "kabza", "kon"} | {..., "hat", "i", "n"}]}."""
    import base64
    import io
    from PIL import Image, ImageDraw, ImageFilter
    todo = [(h, [n for n in h.get("khulta") or [] if ((world.get("areas") or {}).get(n) or {}).get("poly")]) for h in game["hisse"]]
    todo = [(h, names) for h, names in todo if names]
    if not todo:
        return {}
    import numpy as np
    from . import picture_parts
    image = _tasveer(picture)
    W, H = image.size
    def mask(name):
        m = Image.new("L", (W, H), 0)
        ImageDraw.Draw(m).polygon([(x * W / 100, y * H / 100) for x, y in world["areas"][name]["poly"]], fill=255)
        return np.asarray(m) > 0
    masks = {n: mask(n) for _, names in todo for n in names}
    behind = picture_parts.plate(image, list(masks.values()), grow=max(2, round(W * 0.003)), shade=0.8)      # what an open leaf shows is a little darker than what lies about it
    scale = lambda x, y: (x * 100 / W, y * dd.UNCHAI / H)
    def png(im):
        buf = io.BytesIO()
        im.save(buf, "PNG", optimize=True)
        return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()
    def beech(key):
        spots = (there["jagah"].get(ghatna._todo(key)[1]) or {}).get("spots", {}).get(ghatna._todo(key)[0])
        return np.mean(spots, axis=0) if spots else None
    out = {}
    for h, names in todo:
        ends = [next((q for k in h[side] if (q := beech(k)) is not None), None) for side in ("leta", "deta")]
        way = ends[1] - ends[0] if ends[0] is not None and ends[1] is not None else np.array([1.0, 0.0])
        way = way / (np.hypot(*way) or 1)
        pts = {}
        for n in names:
            y, x = np.nonzero(masks[n])
            pts[n] = np.stack([x * 100 / W, y * dd.UNCHAI / H], axis=1)
        mid = np.mean([p.mean(axis=0) for p in pts.values()], axis=0)
        ring = max(np.hypot(*(p.mean(axis=0) - mid)) for p in pts.values())
        for i, n in enumerate(names):
            p, centre = pts[n], pts[n].mean(axis=0)
            pad = max(3, round(W * 0.006))
            x0, y0, x1, y1 = max(0, int(p[:, 0].min() * W / 100) - pad), max(0, int(p[:, 1].min() * H / dd.UNCHAI) - pad), min(W, int(p[:, 0].max() * W / 100) + pad + 1), min(H, int(p[:, 1].max() * H / dd.UNCHAI) + pad + 1)
            edge = Image.fromarray((masks[n][y0:y1, x0:x1] * 255).astype("uint8"), "L")
            cut = image.crop((x0, y0, x1, y1)).convert("RGBA")
            cut.putalpha(edge)
            under = behind.crop((x0, y0, x1, y1)).convert("RGBA")                             # only where it lay itself: what stands beside it is not painted over
            under.putalpha(edge.filter(ImageFilter.MaxFilter(2 * max(1, pad // 2) + 1)).filter(ImageFilter.GaussianBlur(1)))
            row = {"box": [round(float(v), 3) for v in (*scale(x0, y0), *scale(x1 - x0, y1 - y0))], "chitra": png(cut), "neeche": png(under)}
            if len(names) >= 3:
                away = (centre - mid) / (np.hypot(*(centre - mid)) or 1)
                row.update(hat=[round(float(v), 3) for v in away * 2 * ring * PANKHUDI], i=i, n=len(names))
            else:
                axis = np.linalg.eigh(np.cov((p - centre).T))[1][:, 1]                    # its long way
                along = (p - centre) @ axis
                tips = [centre + axis * along.min(), centre + axis * along.max()]
                opening = mid if len(names) == 2 else ends[0] + way * float(np.clip((centre - ends[0]) @ way, 0, 1e9)) if ends[0] is not None else mid
                gap = [float(np.hypot(*(t - opening))) for t in tips]
                hinge, free = (tips[0], tips[1]) if gap[0] > gap[1] + 0.3 or abs(gap[0] - gap[1]) <= 0.3 and tips[0][1] <= tips[1][1] else (tips[1], tips[0])
                arm = free - hinge
                turn = 1 if arm[0] * way[1] - arm[1] * way[0] >= 0 else -1                 # the way the thing goes pushes it open
                row.update(kabza=[round(float(v), 3) for v in hinge], kon=turn * KHULE)
            out.setdefault(h["id"], []).append(row)
    return out


def hilte(game: dict, there: dict, world: dict | None, picture) -> dict:
    """What of a picture moves by itself while its owner works: what turns (``ghoom``) and what opens (``khul``)."""
    if picture is None or not world or not any(h.get("ghoomta") or h.get("khulta") for h in game["hisse"]):
        return {}
    image = _tasveer(picture)
    return {k: v for k, v in (("ghoom", ghoomte(game, world, image)), ("khul", khulte(game, world, there, image))) if v}


def _naam_rakho(out: dict, game: dict, places: dict) -> None:
    """A place for every name: on or just over its own thing, off the seats, off each other (checked for a screen where a letter is 1.3 of the picture's hundred high)."""
    boxes, high = [], 2.3
    if out.get("suraj"):
        x, y = out["suraj"]
        boxes.append((x - 4.4, y - 4.4, x + 4.4, y + 4.4))
    dots = [(x, y, max(0.8, 0.7 * _chaudai(t, game["cheez"][t]["r"])[0] if len(_chaudai(t, 1.0)) > 1 else 0), 4 if j["chhota"] or j["seat"].get(t) else 1) for j in out["jagah"].values() for t, q in j["spots"].items() for x, y in q]      # a seat is counted by an eye: a name on it hides what is asked
    seat = {f"{t}@{n}": q[0] for n, j in out["jagah"].items() for t, q in j["spots"].items() if q and (j["chhota"] or j["seat"].get(t))}
    for h in game["hisse"]:                                          # nor on the way that a thing goes in the open within its part, nor where a carrier lies against its wall
        a, b = [next((seat[k] for k in h[w] if k in seat), None) for w in ("leta", "deta")]
        if a and b and h["id"] in out["hisse"]:
            dots += [(a[0] + (b[0] - a[0]) * u / 6, a[1] + (b[1] - a[1]) * u / 6, 0.6, 1) for u in range(1, 6)]
    dots += [(x, y, float(game["kahani"]["chalte"][f]["r"]), 2) for f, ends in (out.get("ghaat") or {}).items() for x, y in filter(None, ends)]
    def put(text, tries, low=False, others=(), ghere=()):
        wide = 0.95 * len(text) + 1.6
        def cost(x, y):
            box = (x - wide / 2, y - high / 2, x + wide / 2, y + high / 2)
            off = sum(max(0, min(box[2], b[2]) - max(box[0], b[0])) * max(0, min(box[3], b[3]) - max(box[1], b[1])) for b in boxes)
            on = sum(w for a, b, r, w in dots if box[0] - r < a < box[2] + r and box[1] - r < b < box[3] + r)
            out_ = max(0, 0.5 - box[0]) + max(0, box[2] - 99.5) + max(0, 0.5 - box[1]) + max(0, box[3] - dd.UNCHAI + 0.5)
            mesh = [(box[0] + wide * u / 8, y + high * v / 2) for u in range(9) for v in (-1, 0, 1)]
            wrong = sum(max(1.0, 5 * n / len(mesh)) for poly in others if (n := sum(dd._andar(poly, *q) for q in mesh)))      # a name on another thing names that thing, also when only its middle or its edge lies there
            return 12 * off + 9 * on + 40 * out_ + 8 * wrong + 5 * any(dd._andar(poly, x, y) for poly in ghere) + (4 if y < 8 and not low else 0)
        x, y = min(tries, key=lambda t: cost(*t) + 0.02 * tries.index(t))
        boxes.append((x - wide / 2, y - high / 2, x + wide / 2, y + high / 2))
        return [round(x, 2), round(y, 2)]
    named = {h["id"]: h["naam"] for h in game["hisse"]}
    for f, h in out["hisse"].items():
        xs, ys = [p[0] for p in h["poly"]], [p[1] for p in h["poly"]]
        mid = (min(xs) + max(xs)) / 2
        def sir(x):                                                  # its own outline's top and foot at x
            cut = [a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]) for a, b in zip(h["poly"], h["poly"][1:] + h["poly"][:1]) if min(a[0], b[0]) <= x <= max(a[0], b[0]) and a[0] != b[0]]
            return (min(cut), max(cut)) if cut else (min(ys), max(ys))
        shoulders = [(mid + u * (max(xs) - min(xs)), sir(mid + u * (max(xs) - min(xs)))) for u in (-0.3, 0.3, -0.42, 0.42)]
        c = out["hisse"][f]["c"]
        away = [o["poly"] for g, o in out["hisse"].items() if g != f and not dd._andar(o["poly"], *c)]                                        # its name never lies on another part ("PS I" was read off the ferredoxin on top of it)
        away += [j["poly"] for j in out["jagah"].values() if j["chhota"] and j["poly"]]                                                       # nor on a small place that is painted as a thing of its own ("Paani todne wala hissa" was read off P680)
        ghere = [o["poly"] for g, o in out["hisse"].items() if g != f and dd._andar(o["poly"], *c)]                                           # and of a part that lies half in another, its name is out where it alone is
        h["naam_at"] = put(named[f], [(mid, min(ys) - 1.4), (mid, min(ys) + 1.6), (mid, max(ys) - 1.6), (mid, max(ys) + 1.5), (mid, (min(ys) + max(ys)) / 2), *((x, top - 1.4) for x, (top, _) in shoulders), *((x, foot + 1.5) for x, (_, foot) in shoulders)], others=away, ghere=ghere)
    for name, j in out["jagah"].items():
        pts = [p for q in j["spots"].values() for p in q]
        if j["chhota"] or not j["poly"]:
            mid, top, low = sum(p[0] for p in pts) / len(pts), min(p[1] for p in pts), max(p[1] for p in pts)
            tries = [(mid, low + 2.6), (mid, top - 2.6), (mid, low + 4.0), (mid, top - 4.2)]
        else:
            spot = places[game["jagah"][name]["kahan"]]
            xs, ys = [p[0] for p in j["poly"]], [p[1] for p in j["poly"]]
            tries = [(x, y) for y in [min(ys) + (max(ys) - min(ys)) * v / 8 for v in range(1, 8)] for x in [min(xs) + (max(xs) - min(xs)) * v / 14 for v in range(1, 14)] if dd._andar(spot.poly, x, y)] or [spot.beech()]
        own = places[game["jagah"][name]["kahan"]]
        away = [h["poly"] for h in out["hisse"].values() if not dd._andar(h["poly"], own.x, own.y)]      # a seat inside a part may have its name there
        j["naam_at"] = put(j["naam"], tries, others=away)


UPAR = 5.0                                      # of the picture's height, at its top: the title and the steps stand there
PAAS = 6.0                                      # of the picture's hundred: a part stands by the places it carries between, or a thing would leap across


def tasveer_jaanch(p: dict, world: dict | None = None) -> list:
    """Will this picture carry the slip's game? What is said here goes to the picture maker as it is."""
    try:
        try:
            game = banao(p)
        except NahiKhel:                                             # a film's world, with no fair game in it: the picture is not at fault
            game = duniya(p)
        manch(game, world)
    except KhelError as exc:
        return [str(exc)]
    if game["duniya"] == "jeeti":
        return []
    places, out = dd.jagahen(world), []
    its = {h["id"]: places[dd._hisse(h["kahan"])[0]] for h in game["hisse"] if h["kahan"] and not h.get("chalata")}
    for h, row in zip(game["hisse"], p["hisse"]):
        if h["id"] not in its or row.get("darar"):
            continue
        me = its[h["id"]]
        for key in [*h["leta"], *h["deta"]]:
            other = game["jagah"][ghatna._todo(key)[1]]["kahan"]
            if not other:
                continue
            # a seat that lies inside another part (the P700 of a photosystem) is reached at that part's own edge
            doors = [places[other], *[its[g["id"]] for g in game["hisse"] if g["id"] in its and g is not h and key in {**g["leta"], **g["deta"]} and its[g["id"]].poly and its[g["id"]].door(places[other].x, places[other].y) <= PAAS]]
            if min(me.paas(q) for q in doors) > PAAS:
                out.append(f"{me.naam!r} does not touch {other!r}, from or to which it carries")
    return list(dict.fromkeys(out))


def anu_naam() -> list:
    """The molecules BIE keeps, each by the name one writes it with (what the slip's writer is told)."""
    kit = json.loads((KHEL.parent / "molecule_kit.json").read_text(encoding="utf-8"))["molecules"]
    said = {"H+": "H⁺", "e-": "e⁻", "HCO3-": "HCO₃⁻"}
    return [said.get(n) or m.get("tag") or n[:1].upper() + n[1:] for n, m in kit.items() if len(n) > 1]


def _anu(naam: str, molecules: dict) -> str | None:
    """A thing's molecule in the kit: by its formula, or by its name however it is written."""
    k = str(naam).translate(SAADA)
    return k if k in molecules else next((n for n, m in molecules.items() if k.lower() in (n.lower(), str(m.get("tag") or "").translate(SAADA).lower())), None)


def anu(khel: list) -> dict:
    """The molecules of BIE's kit that these games have, with the elements they are made of: the page draws them as they are, and not as a disc with a name on it."""
    kit = json.loads((KHEL.parent / "molecule_kit.json").read_text(encoding="utf-8"))
    kaun = {t: n for k in khel if k["duniya"] in ("sukshm", "khep", "ganana") for t in k["cheez"] if (n := _anu(t, kit["molecules"]))}
    kaun.update({t: n for k in khel for t in k.get("saath") or [] if t not in kaun and (n := _anu(t, kit["molecules"]))})      # what a line only lists (``ghatna_film.soochi``)
    names = set(kaun.values())
    mine = {n: {"tag": kit["molecules"][n].get("tag") or "", "parts": [q for q in kit["molecules"][n]["parts"] if q[0] in "ab"]} for n in sorted(names)}
    for t, m in [x for k in khel for x in ((k.get("khep") or {}).get("anu") or {}).items()]:      # a heading's own molecule, drawn from its structure (sucrose)
        kaun[t] = m["id"]
        mine[m["id"]] = {"tag": "", "parts": [q for q in m.get("parts") or kit["molecules"].get(m["id"], {}).get("parts") or [] if q[0] in "ab"]}
    used = set(kit["elements"]) if any(k["duniya"] == "anu" for k in khel) else {q[1] for m in mine.values() for q in m["parts"] if q[0] == "a"} | ({"H"} if mine else set())      # (a molecule seen close brings its own atoms: ``anu_manch``)
    return {"naam": kaun, "molecules": mine, "elements": {e: v for e, v in kit["elements"].items() if e in used}}


def page(khel: list, tasveeren: dict, out: Path, kicker: str = "") -> dict:
    """The playable page. ``khel``: games of ``banao``, each with its ``manch``; ``tasveeren``: {picture id: its data: address}. The things of a living world are BIE's own (``jeeti.saaman``)."""
    html = (KHEL / "ghatna.html").read_text(encoding="utf-8")
    kinds = list(dict.fromkeys(k["duniya"] for k in khel))
    lean = [dict({x: v for x, v in k.items() if x != "runs"}, runs=k["runs"]) for k in khel]
    fill = {"/*__FONT__*/": aksar.css(), "/*__STAGE__*/": "\n".join((KHEL / f"{n}.js").read_text(encoding="utf-8") for n in ["ghatna_kaal", "ghatna_jaan", "ghatna_kahani", *[f"ghatna_{k}" for k in kinds]]), "/*__JS__*/": (KHEL / "ghatna_khel.js").read_text(encoding="utf-8"),
            "/*__PACK__*/null": json.dumps({"khel": lean, "tasveer": tasveeren, "saaman": jeeti.saaman(khel), "kit": anu(khel), "kicker": kicker}, ensure_ascii=False).replace("</", "<\\/")}
    for mark, said in fill.items():
        if html.count(mark) != 1:
            raise KhelError(f"the page has no place {mark}")
        html = html.replace(mark, said)
    Path(out).write_text(html, encoding="utf-8")
    return {"kadam": [k["kism"] for g in khel for k in g["kadam"]], "size": len(html)}
