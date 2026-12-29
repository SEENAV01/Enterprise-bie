"""Sharir: a body of jointed parts that pushes itself along (29 December 2026).

Nobody goes forward by himself. He pushes something back, and it pushes him forward: the road, the water, the trunk his hands are on. A
teacher says who the body is and what it does ("chalna, 4 kadam"); how far the body gets is written nowhere. It comes out, and it comes
out as nothing at all when the ground cannot be pushed. As data (SI units; +x ahead, +y up):

- ``sharir``: ``oonchai`` and ``vazan``: a person of that height and mass, his parts by the shares of ``INSAAN``;
- ``zameen``: ``pakad`` (the friction that holds) and ``ghisav`` (the friction of a slip; left out, the same), ``dhal`` (a slope, degrees);
- ``kaam``: what he does, one after another: ``khada`` (stands), ``chalna`` (``kadam`` steps of ``lambai`` metres, ``samay`` seconds each),
  ``rukna`` (comes with ``chaal`` and stops on a foot put ``aage`` metres ahead), ``baithna`` / ``uthna`` (bends his knees by ``neeche`` and
  straightens), ``kood`` (jumps off bent knees), ``dhakelna`` (hands on a thing, he walks it along: ``kadam``, ``lambai``, ``samay``), and in the
  air ``sikudna`` / ``khulna`` (pulls himself in, opens out);
- ``cheez``: what his hands push: ``mass`` and the ``pakad`` / ``ghisav`` under it;
- ``shuru``: only for one who is in the air when it begins: ``upar`` (how high), ``chaal``, ``ghoom`` (turns a second).

What he does is turned by code into the angles of his joints over time, as he himself would bend them if the ground held: a hip that goes
over a planted foot, a foot that is lifted ahead, and between them two bones of known length. Only the angles go into the run. The body is
free: its middle and its lean are worked out from what pushes it from outside, and only three things may: the Earth, what it touches, and
nothing else (no hand holds it up; a foot put wrong and it falls).

The way: the shape is known at every tick, so there are three unknowns, the step of the middle and of the lean. The momentum changes by the
outside pushes, and the turning by their arms, exactly (a body in the air that pulls itself in turns faster, by itself). While his soles are
flat on the ground and his weight comes down between them, only a slip is left free, and the ground's push is read from the way he goes. From
the moment he tips, or leaves the ground, he is a free body on soles that give a little: the ground only pushes, a grip is no more than its
friction, a hand does not pull. Each joint's own effort is read back from the parts beyond it and held against what a person has.

What it cannot do yet, and says so: walking up or down a slope (he may stand on one), running (both feet off the ground between steps),
swimming, holding on to something with a hand, and catching himself once he tips: he means nothing new, he falls.

``chalao`` runs it, ``nikalo`` answers what a film, a graph, a game and notes ask, ``jaanch`` says every way it cannot be, ``sach`` holds a run
against the laws from outside the engine. Nothing here knows a book. No AI is asked.

The question and the first engine of this kind came from the sixteenth task of another AI (GPT-6.3 Astra), read, run and checked by Claude;
its writer gave each joint's angle at each moment, and its body took one step. This is BIE's own: what he does is said in a word, the
angles are code's, several points touch at once, and there is a thing to push."""
from __future__ import annotations

from math import acos, atan2, cos, degrees, exp, hypot, isfinite, pi, radians, sin, sqrt

SCHEMA = "bie.sharir/1"
G = 9.8
# A person's parts as shares of his height and mass: Winter, Biomechanics and Motor Control of Human Movement (4th ed.), fig. 4.1 and
# table 4.1 (after Dempster). lambai of height, vazan of mass, beech = where its own middle is from the nearer joint, phail = radius of
# gyration of its length. The trunk's own phail is not in that table: 0.32 is chosen, that of a rod a little filled out.
INSAAN = {"dhad": ("", 0.288, 0.497, 0.50, 0.32), "sir": ("dhad", 0.182, 0.081, 0.55, 0.30),
          "jaangh": ("dhad", 0.245, 0.100, 0.433, 0.323), "pindli": ("jaangh", 0.246, 0.0465, 0.433, 0.302), "pair": ("pindli", 0.152, 0.0145, 0.50, 0.30),
          "baazu": ("dhad", 0.186, 0.028, 0.436, 0.322), "kalai": ("baazu", 0.146, 0.016, 0.430, 0.303), "haath": ("kalai", 0.108, 0.006, 0.506, 0.297)}
TAKHNA = (0.039, 0.27)                          # the ankle: how high (of his height), how far from the heel (of the foot)
TARAF = ("paas", "door")                        # the limbs nearer to us and those behind
JOD = {"pair": 2.8, "pindli": 3.6, "jaangh": 4.2, "sir": 1.0, "baazu": 1.4, "kalai": 1.1, "haath": 0.4}      # N m for each kg of him, one side: what a grown person's joint has
KAAM = {"khada": {"der"}, "chalna": {"kadam", "lambai", "samay"}, "rukna": {"chaal", "aage"}, "baithna": {"neeche", "samay"}, "uthna": {"samay"},
        "kood": {"neeche", "samay"}, "dhakelna": {"kadam", "lambai", "samay"}, "sikudna": {"samay"}, "khulna": {"samay"}}
KHAANE = {"schema", "id", "heading", "sharir", "zameen", "kaam", "cheez", "shuru", "kahan_se", "chuna", "note", "aur"}
H = 0.005                                       # s: one step of the run
SOLE, PAKDA, HATHELI = 1.5e5, 1.0e5, 4.0e4      # N/m: how a sole gives at its heel or its ball, down and along (a heel and its shoe: 1 to 2 x 10^5), and a palm
KHADA = 0.975                                   # of his leg's length: his hip over his ankle when he stands at ease
CHHUA, THAMA = 1.5e-3, 1e-6                       # m: a sole so near the ground is on it; m/s: a slip so slow is none
KINARA, PAL_BHAR = 0.012, 0.03                  # m, s: his weight may come down this little outside his soles, this briefly, before he tips
GIRA = 25.0                                     # degrees of lean more than he meant: he has fallen
NARMI = 1.5                                     # s/m: how much more a falling body's touch gives while it is pressed in, and less as it comes out
BAANH_DER = 0.35                                # s: how long his arms take to go out as he falls
DER_ZOR = 0.04                                  # s: an effort is judged over this long, not over the instant a foot lands


class Galat(ValueError):
    """This cannot be, and why."""


def _number(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool) and isfinite(v)


def dheere(s: float) -> float:
    """From rest to rest: 0 to 1, starting and ending without a jerk."""
    s = min(1.0, max(0.0, s))
    return s * s * s * (10 + s * (6 * s - 15))


# ---- the body --------------------------------------------------------------------------------------------------
def ang(model: dict) -> list:
    """His parts, each {"id", "kis", "kism", "lambai", "mass", "beech", "jadta"}; the first is the trunk, the root."""
    who = model.get("sharir") or {}
    tall, mass = float(who.get("oonchai") or 1.7), float(who.get("vazan") or 60)
    out = []
    for kism, (kis, l, m, beech, phail) in INSAAN.items():
        for side in ((None,) if kism in ("dhad", "sir") else TARAF):
            name = f"{kism}.{side}" if side else kism
            up = f"{kis}.{side}" if side and kis != "dhad" else kis
            out.append({"id": name, "kis": up, "kism": kism, "lambai": l * tall, "mass": m * mass, "beech": beech, "jadta": m * mass * (phail * l * tall) ** 2})
    order = {"dhad": 0}
    return sorted(out, key=lambda a: order.get(a["kism"], 1))      # stable: every part after the one it hangs on


# ---- what he does, as the bend of his joints -------------------------------------------------------------------
class Yojana:
    """What he does, as he means it: where his feet go, how high his hip is, how he leans, and, worked out from these, how his hip must go
    so that he does not fall (the point his weight comes down on stays in the foot that bears him).

    That last is one linear equation in his middle's way, c - (z/g) c'' = p, solved once over the whole time and then mended against his
    whole body, arms and swinging leg and all (the walking machines' way: Vukobratovic's point, Kajita's filter)."""

    def __init__(self, model: dict):
        self.model = model
        self.tall = tall = float((model.get("sharir") or {}).get("oonchai") or 1.7)
        self.leg = (INSAAN["jaangh"][1] + INSAAN["pindli"][1]) * tall
        self.takhna = TAKHNA[0] * tall
        self.foot = INSAAN["pair"][1] * tall
        self.mass = float((model.get("sharir") or {}).get("vazan") or 60)
        self.bojh = float((model.get("cheez") or {}).get("mass") or 0)
        self.beech = (0.5 - TAKHNA[1]) * self.foot                  # the middle of the sole, ahead of the ankle
        self.parts, self.t = [], 0.0
        self.now = {"h": self.takhna + KHADA * self.leg, "jhuk": 0.0, "pair": [[0.0, 0.0, 0.0], [0.0, 0.0, 0.0]], "haath": None, "baazu": [-3.0, -3.0], "kohni": 12.0,
                    "tek": self.beech, "zor": 0.0, "udta": None}
        self.aata = None                                            # how fast he comes in
        self.hawa = bool(model.get("shuru"))
        self.upar = any(k["kya"] == "kood" for k in model.get("kaam") or [])
        self.le_gaya = None                                         # what his hands take along: (from, till, how far)
        self.bina_santulan = False                                  # his foot is put where it cannot bear him: his way is not mended
        self.agla = 1                                               # whose foot goes next: the one behind, so that the nearer leg is seen to push
        self.girna = None                                           # (tick, 1 ahead or -1 back): from when he falls, and which way
        self.jhuka = 20.0
        self.baanh = (INSAAN["baazu"][1] + INSAAN["kalai"][1]) * tall
        self.haath_door = 0.62 * self.baanh                          # how far ahead of his shoulder his hands are as he begins to push
        shuru = self.now
        def banao():
            self.parts, self.t, self.now, self.agla = [], 0.0, shuru, 1
            for k in model.get("kaam") or []:
                getattr(self, "_" + k["kya"])(k)
            self.T = self.t
            self._kamar()
        banao()
        for _ in range(4 if self.now["haath"] else 0):               # his hands so near that his elbows never go straight
            over = self._haath_khinche() - 0.93 * self.baanh
            if over <= 0:
                break
            self.haath_door -= over + 0.01
            banao()
        if self.upar:                                                # he leans in his crouch just so much that he does not turn in the air
            a, la = 20.0, self._ghoom()
            self.jhuka = b = 32.0
            banao()
            for _ in range(5):
                lb = self._ghoom()
                if abs(lb) < 0.05 or lb == la:
                    break
                a, la, b = b, lb, min(60.0, max(0.0, b - lb * (b - a) / (lb - la)))
                self.jhuka = b
                banao()

    def _haath_khinche(self) -> float:
        """The farthest his hands come to be from his shoulder, m."""
        trunk, far = INSAAN["dhad"][1] * self.tall, 0.0
        for r, x in zip(self.plan, self.kamar):
            a = radians(r["jhuk"])
            far = max(far, hypot(r["haath"][0] - x - trunk * sin(a), r["haath"][1] - r["h"] - trunk * cos(a)))
        return far

    def _ghoom(self) -> float:
        """How much turning he takes with him into the air (kg m2/s), by what he means to do."""
        parts = ang(self.model)
        ms = [p["mass"] for p in parts]
        mid = lambda s: [sum(m * e[k] for m, e in zip(ms, s["mid"])) / self.mass for k in (0, 1)]
        for i in range(max(2, round(0.8 / H)), self.n - 1):
            p, q, r = (_shakal(self, parts, k, seedha=False) for k in (i - 1, i, i + 1))
            a, b, c = mid(p), mid(q), mid(r)
            if (a[1] - 2 * b[1] + c[1]) / H / H + G <= 0:
                return sum(m * ((f[0] - b[0]) * (h[1] - e[1] - c[1] + a[1]) - (f[1] - b[1]) * (h[0] - e[0] - c[0] + a[0])) + x["jadta"] * _mod(w - v)
                           for m, x, e, f, h, v, w in zip(ms, parts, p["mid"], q["mid"], r["mid"], p["way"], r["way"])) / 2 / H
        return 0.0

    # -- the pieces of his plan --
    def _jod(self, der: float, f):
        self.parts.append((self.t, self.t + der, f))
        self.t += der
        self.now = f(1.0)

    def _badlo(self, der: float, **to):
        """Everything goes gently from what it is to what is said."""
        a = self.now
        def f(s, a=a, to=to):
            u, out = dheere(s), dict(a)
            out["udta"] = None
            for k, v in to.items():
                if a[k] is None:
                    out[k] = v
                elif isinstance(v, list) and v and isinstance(v[0], list):
                    out[k] = [[p + (q - p) * u for p, q in zip(x, y)] for x, y in zip(a[k], v)]
                elif isinstance(v, list):
                    out[k] = [p + (q - p) * u for p, q in zip(a[k], v)]
                else:
                    out[k] = a[k] + (v - a[k]) * u
            return out
        self._jod(der, f)

    def _khada(self, k):
        self._badlo(float(k.get("der") or 0.5))

    def _chalna(self, k):
        n, D, T = int(k.get("kadam") or 1), float(k.get("lambai") or 0.4), float(k.get("samay") or 1.0)
        pushes = self.now["haath"] is not None
        one, two = 0.62 * T, 0.38 * T                               # on one foot, and on both while the weight goes over
        tall, toe = self.takhna + KHADA * self.leg, (1 - TAKHNA[1]) * self.foot
        low = self.takhna + min(0.95 * self.leg, 0.985 * sqrt(max(0.01, self.leg ** 2 - (0.5 * D) ** 2)))
        low = min(low, self.now["h"])
        self._badlo(0.45, h=low)
        for i in range(n):
            go = self.agla
            stay, last, a = 1 - go, i == n - 1 and not pushes, self.now
            here, begin = a["pair"][stay][0], a["pair"][go][0]
            end = here if last else here + D
            lift, swing = 0.035 + 0.10 * D, 9.0 * D / 0.3
            def f(s, a=a, go=go, here=here, begin=begin, end=end, lift=lift, swing=swing, last=last):
                u, out = dheere(s), dict(a, pair=[list(p) for p in a["pair"]])
                out["h"] = a["h"] + ((tall if last else low) - a["h"]) * u
                out["tek"] = a["tek"] + ((here + (self.beech if last else 0.8 * toe)) - a["tek"]) * dheere((s - 0.25) / 0.75)      # his weight rolls to his toes
                out["pair"][go], out["udta"] = [begin + (end - begin) * u, lift * sin(pi * u) ** 2, 0.0], (go, s)
                arm = 0.0 if last else swing
                out["baazu"] = [a["baazu"][j] + (-3.0 + (arm if j != go else -arm) - a["baazu"][j]) * u for j in (0, 1)]
                return out
            self._jod(one, f)
            self._badlo(two, tek=end + self.beech)
            self.agla = stay
        self._badlo(0.5)

    def _rukna(self, k):
        """He comes in at ``chaal``. With no ``aage`` his foot goes where he can stop over it; with one, there."""
        v, z = float(k.get("chaal") or 1.2), 0.56 * self.tall
        khud = v / sqrt(G / z)                                       # so far ahead of his middle a foot must be for him to come to rest over it
        d = khud if k.get("aage") is None else float(k["aage"])
        if self.parts:
            raise Galat("rukna: it is the first thing he does (he comes in as the run begins)")
        self.aata, self.rukna_aage = v, khud
        self.bina_santulan = k.get("aage") is not None and abs(d - khud) > 0.4 * self.foot
        self.aage = d
        low = self.takhna + min(0.95 * self.leg, 0.985 * sqrt(max(0.01, self.leg ** 2 - min(d, 0.8 * self.leg) ** 2)))
        behind = -d - 0.32
        a = self.now = dict(self.now, h=low, pair=[[0.0, 0.0, 0.0], [behind, 0.03, 0.0]], baazu=[14.0, -20.0])
        tall = self.takhna + KHADA * self.leg
        def f(s, a=a):
            u, w = dheere(s), dheere(min(1.0, s / 0.75))
            out = dict(a, pair=[list(p) for p in a["pair"]])
            out["h"] = a["h"] + (tall - a["h"]) * u
            out["pair"][1], out["udta"] = [behind * (1 - w), 0.03 * (1 - w) + 0.06 * sin(pi * w) ** 2, 0.0], (1, min(1.0, s / 0.75))
            out["baazu"] = [p + (-3.0 - p) * u for p in a["baazu"]]
            return out
        self._jod(1.1, f)
        self._badlo(0.5)

    def _baithna(self, k):
        neeche = float(k.get("neeche") or 0.3)
        self._badlo(float(k.get("samay") or 0.9), h=self.now["h"] - neeche, jhuk=min(45.0, 105.0 * neeche), baazu=[55.0 * neeche / 0.3] * 2)

    def _uthna(self, k):
        self._badlo(float(k.get("samay") or 0.9), h=self.takhna + KHADA * self.leg, jhuk=0.0, baazu=[-3.0, -3.0])

    def _kood(self, k):
        neeche, T = float(k.get("neeche") or 0.25), float(k.get("samay") or 0.3)
        self._badlo(0.8, h=self.now["h"] - neeche, jhuk=self.jhuka, baazu=[20.0, 20.0])
        a, top = self.now, self.takhna + 0.995 * self.leg
        def f(s, a=a):
            u = s * s * (1.9 - 0.9 * s)                              # ever faster till the legs are all but straight, and then off
            out = dict(a)
            out["h"], out["jhuk"] = a["h"] + (top - a["h"]) * u, a["jhuk"] * (1 - u)
            return out
        self._jod(T, f)
        self._badlo(0.15, h=top - 0.01)
        self._badlo(1.0)                                             # the run is over when he comes down

    def _dhakelna(self, k):
        """His hands on the thing, he leans for what it will take, and walks it along."""
        thing = self.model.get("cheez") or {}
        if self.parts:
            raise Galat("dhakelna: it is the first thing he does (he stands leaning on the thing as the run begins)")
        n, D, T = int(k.get("kadam") or 2), float(k.get("lambai") or 0.3), float(k.get("samay") or 1.0)
        reach, trunk = self.baanh, INSAAN["dhad"][1] * self.tall
        weight = float((self.model.get("sharir") or {}).get("vazan") or 60) * G
        slides = float(thing.get("mass", 0)) * G * float(thing.get("ghisav", thing.get("pakad", 0)))
        lean, h = 10.0 + min(22.0, 60.0 * slides / weight), self.now["h"] - 0.08
        hands = h + trunk * cos(radians(lean)) - 0.24 * reach
        ahead = slides * hands / weight                              # his middle must be this far ahead of the foot that bears him
        front = -(ahead + self.beech - 0.5 * trunk * sin(radians(lean)))
        hand = trunk * sin(radians(lean)) + self.haath_door
        self.now = dict(self.now, h=h, jhuk=lean, pair=[[front, 0.0, 0.0], [front - 0.8 * D, 0.0, 0.0]], haath=[hand, hands], tek=front + self.beech, zor=slides)
        self.hip0 = 0.0
        begin = self.t + 0.45 + 0.4 * T
        self._chalna({"kadam": n, "lambai": D, "samay": T})
        self.le_gaya = (begin, self.t - 0.3, self.now["tek"] - front - self.beech)

    def _sikudna(self, k):
        self._hawa(float(k.get("samay") or 0.4), 0.45, 40.0, 70.0, 80.0)

    def _khulna(self, k):
        self._hawa(float(k.get("samay") or 0.4), KHADA, 0.0, -3.0, 12.0)

    def _hawa(self, der, share, lean, arm, elbow):
        self._badlo(der, h=self.takhna + share * self.leg, jhuk=lean, baazu=[arm, arm], kohni=elbow)

    # -- his hip's own way --
    def roop(self, i: int) -> dict:
        """What he means at a tick."""
        t = i * H
        for a, b, f in self.parts:
            if t <= b + 1e-12 or b == self.parts[-1][1]:
                out = f(min(1.0, max(0.0, (t - a) / (b - a))))
                if self.le_gaya:                                     # the thing under his hands goes at one pace, from rest to rest
                    x, y, far = self.le_gaya
                    s, soft = min(1.0, max(0.0, (t - x) / (y - x))), 0.35
                    ramp = lambda u: soft * u ** 4 * (u * u - 3 * u + 2.5)
                    way = ramp(s / soft) if s < soft else (1 - soft - ramp((1 - s) / soft) if s > 1 - soft else s - soft / 2)
                    out = dict(out, haath=[out["haath"][0] + far * way / (1 - soft), out["haath"][1]])
                return out
        return self.now

    def _kamar(self):
        n = max(2, round(self.T / H)) + 2
        self.n, self.plan = n, [dict(self.roop(i)) for i in range(n)]
        z = 0.56 * self.tall
        aim = [r["tek"] for r in self.plan]
        hip = [getattr(self, "hip0", 0.0) if self.now["haath"] else p - self.beech for p in aim]
        if self.hawa:
            self.kamar, self.mod = [0.0] * n, [[0.0] * n] * 2
            return
        if self.bina_santulan:                                       # he means to come to rest over the foot he has put down, and cannot
            v, d = self.aata, max(self.aage, 0.02)
            stop = min(2 * d / v, 0.8)
            hip = [-d + (v * min(i * H, stop) - (v - 2 * (d / stop - v / 2)) * min(i * H, stop) ** 2 / (2 * stop)) for i in range(n)]
            self._rakho(hip)
            return
        if self.upar:                                                # to go straight up he keeps his middle over his feet
            parts = ang(self.model)
            for _ in range(8):
                self._rakho(hip)
                shapes = [_shakal(self, parts, i, seedha=False)["mid"] for i in range(n)]
                hip = [h + a - sum(p["mass"] * m[0] for p, m in zip(parts, s)) / self.mass for h, a, s in zip(hip, aim, shapes)]
            self._rakho(hip)
            return
        if self.aata:
            w = sqrt(G / z)
            hip = [-self.aata / w * exp(-w * i * H) for i in range(n)]
        parts = ang(self.model)
        q, m = z / G / (H * H), min(n // 2, round(0.5 / H))
        soft = [sin(pi * min(i, m) / m) ** 2 for i in range(n)]      # to set off from rest he first presses his heels a little, and at the end his toes
        for _ in range(14):
            self._rakho(hip)
            got, soles = self._tek(parts)
            miss = [a - g for a, g in zip(_andar(aim, soles), got)]
            add = _seedha(miss, q, self.aata is not None)
            hip = [h + e for h, e in zip(hip, add)]
            if max(abs(m) for m in miss) < 5e-4:
                break
            for side in ((soft,) if self.aata is None else ()) + (soft[::-1],):
                gives = _seedha(side, q, self.aata is not None)
                i, j = (0, 1) if side is soft else (-1, -2)
                k = -(hip[j] - hip[i]) / (gives[j] - gives[i])
                hip, aim = [h + k * g for h, g in zip(hip, gives)], [a + k * f for a, f in zip(aim, side)]
        self._rakho(hip)

    def _rakho(self, hip: list):
        """His hip's way, and how each foot turns with it; a foot that leaves the ground turns back as gently as it rose."""
        self.kamar, self.mod = hip, []
        for j in (0, 1):
            k = [self._edi(*r["pair"][j], x, r["h"]) for r, x in zip(self.plan, hip)]
            self.mod.append(_narm(k, 7, 5))

    def _tek(self, parts) -> tuple:
        """Where his weight comes down, at every tick, his whole body counted; and from where to where his soles are on the ground."""
        shapes = [_shakal(self, parts, i, seedha=False) for i in range(self.n)]
        ms, js, M = [a["mass"] for a in parts], [a["jadta"] for a in parts], sum(a["mass"] for a in parts)
        gx, gy, out = *_zameen(self.model)[2:], []
        for i in range(self.n):
            a, b, c = (shapes[min(self.n - 1, max(0, k))] for k in (i - 1, i, i + 1))
            if i == 0 and self.aata is not None:
                a, b, c = shapes[0], shapes[1], shapes[2]
            elif i in (0, self.n - 1):
                a = c = b                                            # he stands still at his ends
            down = moment = 0.0
            for m, j, p, q, r, u, v, w in zip(ms, js, a["mid"], b["mid"], c["mid"], a["way"], b["way"], c["way"]):
                ax, ay = (p[0] - 2 * q[0] + r[0]) / H / H, (p[1] - 2 * q[1] + r[1]) / H / H
                down += m * (ay - gy)
                moment += m * q[0] * (ay - gy) - m * q[1] * (ax - gx) + j * (_mod(w - v) - _mod(v - u)) / H / H
            r = self.plan[i]
            hand = 0.0
            if r["haath"]:
                before, after = (self.plan[min(self.n - 1, max(0, k))]["haath"][0] for k in (i - 1, i + 1))
                hand = (r["zor"] + self.bojh * (before - 2 * r["haath"][0] + after) / H / H) * r["haath"][1]
            out.append((moment - hand) / down if down > 0.35 * M * G else r["tek"])      # leaving the ground, there is no such point
        on = [[xy[0] for _, xy in s["touch"] if xy[1] < CHHUA] for s in shapes]
        return out, [(min(x), max(x)) if x else None for x in on]

    # -- from what he does to his joints --
    def kon(self, i: int) -> dict:
        """The direction of every part at a tick, in degrees anticlockwise from ahead, as he means it."""
        if self.girna and i > self.girna[0]:                        # falling: he stays as he was, and only his free arms go out to meet the ground
            at, way = self.girna
            out, u = self.kon(at), dheere((i - at) * H / BAANH_DER)
            if not self.plan[min(at, self.n - 1)]["haath"]:
                for side in TARAF:
                    for name, to in (("baazu", 10.0 if way > 0 else -150.0), ("kalai", 20.0 if way > 0 else -140.0), ("haath", 20.0 if way > 0 else -140.0)):
                        out[f"{name}.{side}"] += (to - out[f"{name}.{side}"]) * u
            return out
        r, tall, hip = self.plan[min(i, self.n - 1)], self.tall, self.kamar[min(i, self.n - 1)]
        out = {"dhad": 90.0 - r["jhuk"], "sir": 90.0 - 0.5 * r["jhuk"]}
        a, b = INSAAN["jaangh"][1] * tall, INSAAN["pindli"][1] * tall
        for side, turn, (px, pz, pk) in zip(TARAF, self.mod, r["pair"]):
            if not self.hawa:
                pk = turn[min(i, self.n - 1)]
            ankle = self._takhna(px, pz, pk)
            up, low = _do_haddi(ankle[0] - hip, ankle[1] - r["h"], a, b, 1)      # the knee goes ahead
            out[f"jaangh.{side}"], out[f"pindli.{side}"], out[f"pair.{side}"] = up, low, pk
        u, v = INSAAN["baazu"][1] * tall, INSAAN["kalai"][1] * tall
        sh = (hip + INSAAN["dhad"][1] * tall * cos(radians(out["dhad"])), r["h"] + INSAAN["dhad"][1] * tall * sin(radians(out["dhad"])))
        for side, w in zip(TARAF, r["baazu"]):
            if r["haath"]:
                up, low = _do_haddi(r["haath"][0] - sh[0], r["haath"][1] - sh[1], u, v, -1)      # the elbow hangs down
                hand = 62.0
            else:
                up = -90.0 + w - 0.4 * r["jhuk"]
                low = hand = up + r["kohni"]
            out[f"baazu.{side}"], out[f"kalai.{side}"], out[f"haath.{side}"] = up, low, hand
        return out

    def _edi(self, x, z, k, hip, high):
        """A leg too short for its foot to lie flat lifts the heel of a foot behind him, or comes down on the heel of one ahead: how far
        that foot is turned, in degrees."""
        dist = lambda q: hypot(*(p - o for p, o in zip(self._takhna(x, z, q), (hip, high))))
        flat = dist(k)
        over = flat - 0.985 * self.leg
        soft = 0.009                                                 # it begins a little before it must, so that nothing jerks
        less = 0.0 if over <= -soft else over if over >= soft else (over + soft) ** 2 / 4 / soft
        if less < 1e-5:
            return k
        turn = []
        for end in (-65.0, 32.0):
            near = k
            for _ in range(26 if flat - dist(end) > less else 0):
                q = (near + end) / 2
                if flat - dist(q) < less:
                    near = q
                else:
                    end = q
            turn.append(end)
        u = dheere((x - hip) / 0.16 + 0.5)                           # a foot that swings past under him goes from the one to the other
        return turn[0] * (1 - u) + turn[1] * u

    def _takhna(self, x, z, k):
        """The ankle over a foot whose sole is turned by k: about its toe when the heel is up (k below zero), about its heel when the toe is."""
        turn = (1 - TAKHNA[1]) * self.foot if k < 0 else -TAKHNA[1] * self.foot
        c, s = cos(radians(k)), sin(radians(k))
        return x + turn - turn * c - self.takhna * s, z - turn * s + self.takhna * c


def _narm(row: list, *widths) -> list:
    """The same row with its corners taken off: the mean of its neighbours, over each width in turn."""
    for w in widths:
        ahead = [0.0]
        for v in row:
            ahead.append(ahead[-1] + v)
        n = len(row)
        row = [(ahead[min(n, i + w + 1)] - ahead[max(0, i - w)]) / (min(n, i + w + 1) - max(0, i - w)) for i in range(n)]
    return row


def _andar(aim: list, soles: list, w: int = 8) -> list:
    """The point his weight is to come down on, brought inside the soles he has on the ground at that tick, and moved from one to the next
    without a jump: each limit is held for the ticks around it, so that the mean of the neighbours still keeps it."""
    n, span = len(aim), lambda i: range(max(0, i - w), min(n, i + w + 1))
    near = []
    for i, a in enumerate(aim):
        on = [soles[j] for j in span(i) if soles[j]]
        lo, hi = (max(b[0] for b in on), min(b[1] for b in on)) if on else (a, a)
        edge = min(0.012, (hi - lo) / 2)
        near.append(min(max(a, lo + edge), hi - edge) if hi > lo else (lo + hi) / 2)
    return [sum(near[j] for j in span(i)) / len(span(i)) for i in range(n)]


def _seedha(p: list, q: float, aata: bool) -> list:
    """c - q (c[-] - 2 c + c[+]) = p over the whole time, at rest at its ends (or, coming in, with its first pace as it is)."""
    n = len(p)
    up, d = [0.0] * n, [0.0] * n
    if aata:
        up[0], d[0] = 1.0, 0.0                                       # c[0] = c[1]: the pace he comes in with stays
    else:
        d[0] = p[0]
    for i in range(1, n - 1):
        m = 1 + 2 * q - q * up[i - 1]
        up[i], d[i] = q / m, (p[i] + q * d[i - 1]) / m
    out = [0.0] * n
    out[-1] = p[-1]
    for i in range(n - 2, -1, -1):
        out[i] = d[i] + up[i] * out[i + 1]
    return out


def _do_haddi(dx, dy, a, b, mod):
    """Two bones from here to there: the direction of each, the joint between them bent to the side ``mod``."""
    r = min(hypot(dx, dy), a + b - 1e-6)
    if r < abs(a - b) + 1e-6:
        r = abs(a - b) + 1e-6
    base = atan2(dy, dx)
    first = acos(max(-1.0, min(1.0, (a * a + r * r - b * b) / (2 * a * r))))
    second = acos(max(-1.0, min(1.0, (b * b + r * r - a * a) / (2 * b * r))))
    return degrees(base + mod * first), degrees(base - mod * second)


# ---- the run ---------------------------------------------------------------------------------------------------
class Chaal:
    """One run: ``pal`` holds every tick {"t", "x", "y", "jhuk", "vx", "vy", "kon", "jod", "dhakke", "cheez", "zor", "urja"}."""

    def __init__(self, model, parts, T):
        self.model, self.parts, self.T, self.pal, self.gira, self.zyada = model, parts, T, [], None, None
        self.mass = sum(a["mass"] for a in parts)

    def par(self, t: float) -> dict:
        """The tick nearest to a time."""
        return self.pal[max(0, min(len(self.pal) - 1, round(t / H)))]


def _shakal(yoj: Yojana, parts: list, i: int, seedha: bool = True) -> dict:
    """His shape at a tick, his trunk stood upright, about his own middle: where each part's middle and joint is, and what can touch.
    Or (not ``seedha``) as he means to stand in the world, his hip where he means it to be."""
    kon, tall = yoj.kon(i), yoj.tall
    turn = 90.0 - kon["dhad"] if seedha else 0.0
    foot, up = INSAAN["pair"][1] * tall, TAKHNA[0] * tall
    joint, way, end, mid = {}, {}, {}, {}
    k = min(i, yoj.n - 1)
    hip = (0.0, 0.0) if seedha else (yoj.kamar[k], yoj.plan[k]["h"])
    for a in parts:
        w = radians(kon[a["id"]] + turn)
        c, s = cos(w), sin(w)
        j = hip if not a["kis"] or a["kism"] == "jaangh" else end[a["kis"]]
        joint[a["id"]], way[a["id"]] = j, w
        if a["kism"] == "pair":
            on = lambda along, down: (j[0] + along * c + down * s, j[1] + along * s - down * c)
            end[a["id"]] = on((1 - TAKHNA[1]) * foot, up)
            mid[a["id"]] = on((0.5 - TAKHNA[1]) * foot, up / 2)
            joint[a["id"] + ".edi"], joint[a["id"] + ".panja"] = on(-TAKHNA[1] * foot, up), end[a["id"]]
        else:
            end[a["id"]] = (j[0] + a["lambai"] * c, j[1] + a["lambai"] * s)
            mid[a["id"]] = (j[0] + a["beech"] * a["lambai"] * c, j[1] + a["beech"] * a["lambai"] * s)
    if not seedha:
        return {"mid": [mid[a["id"]] for a in parts], "way": [way[a["id"]] for a in parts], "jod": [joint[a["id"]] for a in parts], "sira": [end[a["id"]] for a in parts],
                "touch": [(f"pair.{side}.{w}", joint[f"pair.{side}.{w}"]) for side in TARAF for w in ("edi", "panja")], "haath": end["kalai.paas"], "lean": radians(kon["dhad"] - 90.0)}
    mass = sum(a["mass"] for a in parts)
    cx = sum(a["mass"] * mid[a["id"]][0] for a in parts) / mass
    cy = sum(a["mass"] * mid[a["id"]][1] for a in parts) / mass
    off = lambda p: (p[0] - cx, p[1] - cy)
    touch = [(f"pair.{side}.{w}", off(joint[f"pair.{side}.{w}"])) for side in TARAF for w in ("edi", "panja")]
    return {"mid": [off(mid[a["id"]]) for a in parts], "jod": [off(joint[a["id"]]) for a in parts], "sira": [off(end[a["id"]]) for a in parts], "way": [way[a["id"]] for a in parts],
            "touch": touch, "haath": off(end["kalai.paas"]), "lean": -radians(turn), "kamar": off((0.0, 0.0))}


def _ghuma(p, c, s):
    return (c * p[0] - s * p[1], s * p[0] + c * p[1])


def chalao(model: dict, *, jaancho: bool = True) -> Chaal:
    """The run. Galat, with every reason, when it cannot be.

    While a foot bears him and he does not tip, the ground holds him at the lean he means to have, and the only thing free is a slip: his
    feet stay, or they slide, and with them all of him (``_tika``, exact, no drift). The moment his weight comes down outside his feet, or
    they leave the ground, he is a free body and goes as one (``_khula``)."""
    if jaancho:
        bad = dhancha(model)
        if bad:
            raise Galat("; ".join(bad[:4]))
    parts, yoj = ang(model), Yojana(model)
    out = Chaal(model, parts, yoj.T)
    if yoj.hawa:
        _khula(out, yoj, 0, None)
    else:
        at = _tika(out, yoj)
        if at is not None:
            _khula(out, yoj, at["i"], at)
    out.zyada = _thaka(out)
    return out


def _zameen(model: dict) -> tuple:
    land = model.get("zameen") or {}
    slope = radians(float(land.get("dhal") or 0.0))
    return float(land.get("pakad", 0.0)), float(land.get("ghisav", land.get("pakad", 0.0))), -G * sin(slope), -G * cos(slope)


def _tika(out: Chaal, yoj: Yojana):
    """His feet on the ground, flat as he means them. None when that lasts to the end, or else the state he goes free in."""
    model, parts, n = out.model, out.parts, max(2, round(yoj.T / H))
    hold, slide, gx, gy = _zameen(model)
    M, index = out.mass, {a["id"]: i for i, a in enumerate(parts)}
    ms, js = [a["mass"] for a in parts], [a["jadta"] for a in parts]
    plan = [_shakal(yoj, parts, i, seedha=False) for i in range(n + 3)]
    C = [tuple(sum(m * p[k] for m, p in zip(ms, s["mid"])) / M for k in (0, 1)) for s in plan]
    x0, h0, hand0 = C[0][0], C[0][1], plan[0]["haath"][0]
    slip = _Phisal(model, M, hold, slide, gx, gy)
    muscle = heat = heat_b = lost = 0.0
    k0 = None
    for i in range(n + 1):
        if i:
            p, q, r = plan[i - 1], plan[i], plan[i + 1]
        elif yoj.aata:                                               # he comes in at the pace of his first tick
            p, q, r = plan[0], plan[1], plan[2]
        else:
            p, q, r = plan[0], plan[0], plan[1]
        second = lambda u, v, w: (u - 2 * v + w) / H / H
        acc = [(second(a[0], e[0], f[0]), second(a[1], e[1], f[1])) for a, e, f in zip(p["mid"], q["mid"], r["mid"])]
        spin = [(_mod(f - e) - _mod(e - a)) / H / H for a, e, f in zip(p["way"], q["way"], r["way"])]
        ax, ay = (sum(m * a[k] for m, a in zip(ms, acc)) / M for k in (0, 1))
        first = (lambda u, v, w: (4 * v - 3 * u - w) / 2 / H) if not i and yoj.aata else (lambda u, v, w: (w - u) / 2 / H)
        rate = [(first(a[0], e[0], f[0]) + slip.v, first(a[1], e[1], f[1]), first(0.0, _mod(ew - aw), _mod(fw - aw))) for a, e, f, aw, ew, fw in zip(p["mid"], q["mid"], r["mid"], p["way"], q["way"], r["way"])]
        q = plan[i]
        N = M * (ay - gy)
        base = [(name, xy) for name, xy in q["touch"] if xy[1] < CHHUA]
        high = q["haath"][1]
        F, push, drag, sa = slip.pal(max(N, 1e-6) if base else 0.0, ax, second(p["haath"][0], plan[max(i, 1) if yoj.aata else i]["haath"][0], r["haath"][0]), (r["haath"][0] - p["haath"][0]) / 2 / H, yoj.plan[i]["zor"])
        rate = [(u[0] + sa * H / 2, u[1], u[2]) for u in rate]       # his slip's own speed at this tick, between the step before and the step after
        turn = sum(m * e[0] * (a[1] - gy) - m * e[1] * (a[0] + sa - gx) + j * w for m, j, e, a, w in zip(ms, js, q["mid"], acc, spin)) - push * high
        cop = turn / N if N > 0 else 0.0
        lo, hi = (min(xy[0] for _, xy in base), max(xy[0] for _, xy in base)) if base else (0.0, 0.0)
        lost = lost + H if N <= 0 or max(lo - cop, cop - hi) > KINARA else 0.0
        if not base or lost > PAL_BHAR:
            if i:                                                    # as fast as he came to this tick: his momentum goes over as it is
                rate = [((e[0] - a[0]) / H + slip.v, (e[1] - a[1]) / H, _mod(ew - aw) / H) for a, e, aw, ew in zip(plan[i - 1]["mid"], q["mid"], plan[i - 1]["way"], q["way"])]
            return {"i": i, "X": C[i][0] + slip.s - x0, "Y": C[i][1], "phi": q["lean"], "was": rate, "b": slip.b, "bv": slip.bv, "urja": (muscle, heat, heat_b), "y0": h0, "k0": k0 or 0.0}
        cop, N = min(hi, max(lo, cop)), max(N, 0.0)
        give = _baanto(base, cop, N, F)
        need = [[m * (a[0] + sa - gx), m * (a[1] - gy), j * w] for m, j, a, w in zip(ms, js, acc, spin)]
        effort = _zor(parts, index, need, q["mid"], q["jod"], [(name, xy, give[name]) for name, xy in q["touch"] if name in give], push, high)
        kin = sum(0.5 * m * (u[0] ** 2 + u[1] ** 2) + 0.5 * j * u[2] ** 2 for m, j, u in zip(ms, js, rate))
        k0 = kin if k0 is None else k0
        off = slip.s - x0
        shift = lambda e: (e[0] + off, e[1])
        out.pal.append({"t": i * H, "tika": True, "x": C[i][0] + off, "y": C[i][1], "vx": sum(m * u[0] for m, u in zip(ms, rate)) / M, "vy": sum(m * u[1] for m, u in zip(ms, rate)) / M,
                        "jhuk": -degrees(q["lean"]), "zyada": 0.0, "phisla": slip.s, "tek": cop + off, "had": (lo + off, hi + off),
                        "jod": [shift(e) for e in q["jod"]], "sira": [shift(e) for e in q["sira"]], "kon": [degrees(w) for w in q["way"]],
                        "chhua": {name: {"F": list(give.get(name, (0.0, 0.0))), "kahan": shift(xy)} for name, xy in q["touch"]},
                        "cheez": {"x": slip.b, "v": slip.bv, "F": push, "zameen": drag, "kahan": [hand0 + slip.b - x0, high]} if slip.mb else None, "zor": effort,
                        "urja": {"muscle": muscle, "chaal": kin - k0, "unchai": -M * (gx * (C[i][0] + off) + gy * (C[i][1] - h0)), "garmi": heat, "cheez": 0.5 * slip.mb * slip.bv ** 2, "cheez_garmi": heat_b}})
        muscle += H * sum(effort[a["id"]] * (rate[k][2] - rate[index[a["kis"]]][2]) for k, a in enumerate(parts) if a["kis"])
        was_s, was_b = slip.s, slip.b
        slip.aage(sa, plan[i + 1]["haath"][0] - hand0)
        heat += abs(F * (slip.s - was_s))
        heat_b += abs(drag * (slip.b - was_b))
    return None


class _Phisal:
    """The one thing free while his feet are on the ground: do they stay, or slide; and with a thing under his hands, does it go."""

    def __init__(self, model, M, hold, slide, gx, gy):
        thing = model.get("cheez") or {}
        self.M, self.hold, self.slide, self.gx = M, hold, slide, gx
        self.mb = float(thing.get("mass") or 0.0)
        self.hb = float(thing.get("pakad") or 0.0) * self.mb * -gy   # what holds it, and what holds it back once it goes
        self.sb = float(thing.get("ghisav", thing.get("pakad") or 0.0) or 0.0) * self.mb * -gy
        self.s = self.v = self.b = self.bv = 0.0                     # how far and how fast his feet have slipped, and the thing has gone
        self.saath = True                                            # his hands are on it
        self.ruka = False                                            # it stands and his feet slip back from it

    def pal(self, N, ax, ha, hv, means):
        """This tick: what the ground gives his feet (N ahead), what his hands give the thing, what the ground gives it, and how his slip changes."""
        M, gx, v = self.M, self.gx, self.v
        self.ruka = False
        if N <= 0:
            return 0.0, 0.0, 0.0, gx - ax
        must = lambda h: M * (ax - gx) + h                           # what his feet need, for them to stay
        if not self.mb or not self.saath:
            return self._pair(N, must(0.0), ax) if not self.mb else (*self._pair(N, must(0.0), ax)[:1], 0.0, -self.sb if self.bv > THAMA else 0.0, self._pair(N, must(0.0), ax)[3])
        goes = self.bv > THAMA or hv > THAMA or ha > THAMA
        if abs(v) < THAMA:                                           # his feet stay, if they can
            h = self.mb * (ha - gx) + self.sb if goes else min(self.hb, max(0.0, means))
            if goes and self.bv <= THAMA:
                h = max(h, self.hb)                                  # to shift it takes more than to keep it going
            if h >= 0 and abs(must(h)) <= self.hold * N:
                return must(h), h, -(self.sb if goes else h), 0.0
        F = self.slide * N if v <= THAMA else -self.slide * N        # they slide; the ground gives all it has
        h = F - M * (ax - ha - gx)                                   # the thing stands: he goes back as his arms go ahead
        if 0 <= h <= self.hb and self.bv <= THAMA:
            self.ruka = True
            return F, h, -h, -ha
        sa = (F - self.sb - M * ax - self.mb * ha + (M + self.mb) * gx) / (M + self.mb)
        h = self.mb * (ha + sa - gx) + self.sb
        if h >= 0:
            return F, h, -self.sb, sa
        self.saath = False
        return F, 0.0, -self.sb if self.bv > THAMA else 0.0, F / M + gx - ax

    def _pair(self, N, need, ax):
        v = self.v
        if abs(v) < THAMA and abs(need) <= self.hold * N:
            return need, 0.0, 0.0, 0.0
        F = -self.slide * N if v > THAMA else self.slide * N if v < -THAMA else (self.slide if need > 0 else -self.slide) * N
        return F, 0.0, 0.0, F / self.M + self.gx - ax

    def aage(self, sa, hands):
        """On to the next tick; ``hands``: how far his hands will have gone, his feet staying."""
        was = self.v
        self.v += sa * H
        if was * self.v < 0:
            self.v = 0.0                                             # it stops before it turns
        if self.ruka:
            new = self.b - hands
            self.v = (new - self.s) / H
            self.s = new
            return
        self.s += self.v * H
        if self.mb:
            new = max(self.b, hands + self.s) if self.saath else self.b + max(0.0, self.bv - self.sb / self.mb * H) * H
            self.bv, self.b = (new - self.b) / H, new


def _baanto(base: list, cop: float, N: float, F: float) -> dict:
    """What each point of his soles gets, so that together they bear N at ``cop`` and give F: the nearest two that have it between them; feet
    side by side share alike."""
    places = {}
    for name, xy in base:
        places.setdefault(round(xy[0] / 0.01), []).append((xy[0], name))
    pts = sorted((sum(x for x, _ in row) / len(row), [name for _, name in row]) for row in places.values())
    left = max((p for p in pts if p[0] <= cop + 1e-9), default=pts[0], key=lambda p: p[0])
    right = min((p for p in pts if p[0] >= cop - 1e-9), default=pts[-1], key=lambda p: p[0])
    u = (cop - left[0]) / (right[0] - left[0]) if right[0] - left[0] > 1e-6 else 0.0
    out = {}
    for (_, names), w in ((left, 1 - u), (right, u)):
        for name in names:
            old = out.get(name, (0.0, 0.0))
            out[name] = (old[0] + F * w / len(names), old[1] + N * w / len(names))
    return out


def _zor(parts, index, need, mids, joints, touch, push, high) -> dict:
    """The turning effort at each joint, N m, anticlockwise on the far part, read back from the parts beyond it. ``need``: what each part's
    motion asks (weight taken off), force and turning; ``touch``: (point, where, what the ground gives)."""
    for name, xy, P in touch:
        i = index[name.rsplit(".", 1)[0]]
        need[i][0] -= P[0]
        need[i][1] -= P[1]
        need[i][2] -= (xy[0] - mids[i][0]) * P[1] - (xy[1] - mids[i][1]) * P[0]
    if push:
        for side in TARAF:
            i = index[f"kalai.{side}"]
            need[i][0] += push / 2
            need[i][2] -= (high - mids[i][1]) * push / 2
    for row, m in zip(need, mids):
        row[2] += m[0] * row[1] - m[1] * row[0]
    out = {}
    for i in range(len(parts) - 1, 0, -1):
        up, (jx, jy) = index[parts[i]["kis"]], joints[i]
        out[parts[i]["id"]] = need[i][2] - (jx * need[i][1] - jy * need[i][0])
        for k in range(3):
            need[up][k] += need[i][k]
    return out


def _khula(out: Chaal, yoj: Yojana, begin: int, at) -> None:
    """The free body: three unknowns at every tick, the step of its middle and of its lean, by its momentum, its turning, and the touches."""
    model, parts = out.model, out.parts
    hold, slide, gx, gy = _zameen(model)
    M, spin_self, n = out.mass, sum(a["jadta"] for a in parts), max(2, round(yoj.T / H))
    index = {a["id"]: i for i, a in enumerate(parts)}
    now = _shakal(yoj, parts, begin)
    if at:
        X, Y, phi, was = at["X"], at["Y"], at["phi"], at["was"]
        muscle, heat, heat_b = at["urja"]
        y0, k0 = at["y0"], at["k0"]
    else:
        start = model["shuru"]
        phi, (vx, vy), w0 = now["lean"], start.get("chaal") or (0.0, 0.0), radians(-360.0 * float(start.get("ghoom") or 0.0))
        c, s = cos(phi), sin(phi)
        X, Y = 0.0, float(start.get("upar") or 0.0) - min(_ghuma(p, c, s)[1] for _, p in now["touch"])
        was = [(vx - w0 * _ghuma(p, c, s)[1], vy + w0 * _ghuma(p, c, s)[0], w0) for p in now["mid"]]
        muscle = heat = heat_b = 0.0
        y0, k0 = Y, None
    c, s = cos(phi), sin(phi)
    vx, vy = (sum(a["mass"] * v[k] for a, v in zip(parts, was)) / M for k in (0, 1))
    L = sum(a["mass"] * (_ghuma(p, c, s)[0] * (v[1] - vy) - _ghuma(p, c, s)[1] * (v[0] - vx)) + a["jadta"] * v[2] for a, p, v in zip(parts, now["mid"], was))
    omega = was[0][2]
    thing = model.get("cheez")
    if thing:
        mb, weight = float(thing["mass"]), float(thing["mass"]) * -gy
        hb, sb = float(thing["pakad"]) * weight, float(thing.get("ghisav", thing["pakad"])) * weight
        b, u = X + _ghuma(now["haath"], c, s)[0], at["bv"]
        b0 = b - at["b"]
    push = {name: [0.0, 0.0] for name, _ in now["touch"]}            # what each point of his soles gets (N), and where it took hold
    held = {name: None for name in push}
    hand = drag = 0.0
    thing_held = b if thing else None
    for step in range(begin, n + 1):
        nxt = _shakal(yoj, parts, step + 1)
        if out.gira is not None:
            nxt["touch"] = _giraa_hua(nxt, parts)
        A = sum(a["mass"] * (p[0] * q[1] - p[1] * q[0]) for a, p, q in zip(parts, now["mid"], nxt["mid"]))
        B = sum(a["mass"] * (p[0] * q[0] + p[1] * q[1]) for a, p, q in zip(parts, now["mid"], nxt["mid"]))
        D = sum(a["jadta"] * _mod(q - p) for a, p, q in zip(parts, now["way"], nxt["way"]))
        c, s = cos(phi), sin(phi)
        at_ = lambda p, c=c, s=s, X=X, Y=Y: (X + c * p[0] - s * p[1], Y + s * p[0] + c * p[1])
        here = {name: at_(p) for name, p in now["touch"]}
        u4, stage = [H * vx, H * vy, H * omega, H * u if thing else 0.0], None
        for _ in range(60):                                          # Newton's way on three unknowns, or four with a thing under his hands
            dX, dY, turn, db = u4
            cn, sn = cos(phi + turn), sin(phi + turn)
            R = [M * (dX - H * vx) / H / H - M * gx, M * (dY - H * vy) / H / H - M * gy, (A * cos(turn) + B * sin(turn) + D + spin_self * turn) / H / H - L / H, 0.0]
            J = [[M / H / H, 0.0, 0.0, 0.0], [0.0, M / H / H, 0.0, 0.0], [0.0, 0.0, (B * cos(turn) - A * sin(turn) + spin_self) / H / H, 0.0], [0.0, 0.0, 0.0, 1.0]]
            state = []
            for name, p in nxt["touch"]:
                ax, ay = _ghuma(p, cn, sn)
                x, y = X + dX + ax, Y + dY + ay
                if y >= 0:
                    push[name] = [0.0, 0.0]
                    state.append(0)
                    continue
                if out.gira is None:
                    N, k = -SOLE * y, SOLE
                else:                                                # flesh and arms take a fall in, they do not throw him up again (Hunt and Crossley's touch)
                    soft = max(0.0, 1.0 + NARMI * (here[name][1] - y) / H)
                    N, k = -SOLE * y * soft, SOLE * (soft - (NARMI * y / H if soft else 0.0))
                dN = (0.0, -k, -k * ax)
                F = -PAKDA * (x - (x if held[name] is None else held[name]))
                if abs(F) <= hold * N:
                    dF, kind = ((-PAKDA, 0.0, PAKDA * ay) if held[name] is not None else (0.0, 0.0, 0.0)), 1
                else:
                    F = (slide if F > 0 else -slide) * N
                    dF, kind = tuple((slide if F > 0 else -slide) * v for v in dN), 2 if F > 0 else 3
                push[name] = [F, N]
                state.append(kind)
                R[0] -= F
                R[1] -= N
                R[2] -= ax * N - ay * F
                for j in range(3):
                    J[0][j] -= dF[j]
                    J[1][j] -= dN[j]
                    J[2][j] -= ax * dN[j] - ay * dF[j]
                J[2][2] -= -ay * N - ax * F
            if thing:
                hx, hy = _ghuma(nxt["haath"], cn, sn)
                deep = X + dX + hx - (b + db)
                hand = max(0.0, HATHELI * deep)
                R[0] += hand
                R[2] -= hy * hand
                R[3] = mb * (db - H * u) / H / H - hand - mb * gx
                J[3][3] = mb / H / H
                if hand:
                    for j, v in ((0, HATHELI), (2, -HATHELI * hy), (3, -HATHELI)):
                        J[0][j] += v
                        J[2][j] -= hy * v
                        J[3][j] -= v
                    J[2][2] -= hx * hand
                drag = -10 * PAKDA * (b + db - thing_held)
                if abs(drag) <= hb:
                    J[3][3] += 10 * PAKDA
                    state.append(1)
                else:
                    drag = sb if drag > 0 else -sb
                    state.append(2)
                R[3] -= drag
            move = _hal(J, R)
            most = max(abs(move[0]), abs(move[1]), abs(move[2]), abs(move[3]))
            ease = min(1.0, 0.02 / most) if most else 1.0
            u4 = [v - ease * m for v, m in zip(u4, move)]
            if most < 1e-11 and state == stage:
                break
            stage = state
        dX, dY, turn, db = u4
        cn, sn = cos(phi + turn), sin(phi + turn)
        arm = [(name, _ghuma(p, cn, sn)) for name, p in nxt["touch"]]
        L = (A * cos(turn) + B * sin(turn) + D + spin_self * turn) / H
        mids = [_ghuma(p, c, s) for p in now["mid"]]
        moved = []
        for k, p in enumerate(mids):
            q = _ghuma(nxt["mid"][k], cn, sn)
            moved.append(((dX + q[0] - p[0]) / H, (dY + q[1] - p[1]) / H, (_mod(nxt["way"][k] - now["way"][k]) + turn) / H))
        need = [[a["mass"] * ((v[0] - w[0]) / H - gx), a["mass"] * ((v[1] - w[1]) / H - gy), a["jadta"] * (v[2] - w[2]) / H] for a, v, w in zip(parts, moved, was)]
        effort = _zor(parts, index, need, mids, [_ghuma(p, c, s) for p in now["jod"]], [(name, a, push[name]) for name, a in arm if push[name][1] and name.startswith("pair.")], hand if thing else 0.0, hy if thing else 0.0)
        kin = sum(0.5 * a["mass"] * (v[0] ** 2 + v[1] ** 2) + 0.5 * a["jadta"] * v[2] ** 2 for a, v in zip(parts, was))
        k0 = kin if k0 is None else k0
        turned = degrees(phi - now["lean"])
        out.pal.append({"t": step * H, "tika": False, "x": X, "y": Y, "vx": vx, "vy": vy, "jhuk": -degrees(phi), "zyada": -turned, "phisla": None, "tek": None, "had": None,
                        "jod": [at_(p) for p in now["jod"]], "sira": [at_(p) for p in now["sira"]], "kon": [degrees(w + phi) for w in now["way"]],
                        "chhua": {name: {"F": list(push[name]), "kahan": here[name]} for name in push},
                        "cheez": {"x": b - b0, "v": u, "F": hand, "zameen": drag, "kahan": [b, Y + hy]} if thing else None, "zor": effort, "h": L,
                        "urja": {"muscle": muscle, "chaal": kin - k0, "unchai": -M * (gx * X + gy * (Y - y0)), "garmi": heat, "cheez": 0.5 * mb * u * u if thing else 0.0, "cheez_garmi": heat_b}})
        muscle += H * sum(effort[a["id"]] * ((moved[k][2] + was[k][2]) - (moved[index[a["kis"]]][2] + was[index[a["kis"]]][2])) / 2 for k, a in enumerate(parts) if a["kis"])
        for name, a in arm:
            F, N = push[name]
            x = X + dX + a[0]
            if N <= 0:
                held[name] = None
            elif held[name] is None:
                held[name] = x
            else:                                                    # a slip takes the hold along
                new = x + F / PAKDA
                heat += abs(F * (new - held[name]))
                held[name] = new
        if thing:
            new = b + db + drag / PAKDA / 10
            heat_b += abs(drag * (new - thing_held))
            thing_held, b, u = new, b + db, db / H
        if yoj.upar and at and out.pal[-1]["y"] > at["Y"] - 0.02 and vy < 0 and any(p[1] for p in push.values()):
            break
        X, Y, vx, vy, phi, omega, was, now = X + dX, Y + dY, dX / H, dY / H, phi + turn, turn / H, moved, nxt
        if abs(turned) > GIRA and at and out.gira is None:           # he is falling: nothing he meant to do goes on, and now the rest of him may meet the ground
            out.gira = step * H
            yoj.girna = (step + 1, 1 if turned < 0 else -1)
            now["touch"] = _giraa_hua(now, parts)
            for name, _ in now["touch"]:
                push.setdefault(name, [0.0, 0.0])
                held.setdefault(name, None)


def _giraa_hua(shape: dict, parts: list) -> list:
    """What of him can meet the ground once he falls: his soles, and his knees, his hip, his elbows, his hands, his shoulder and his head."""
    where = {a["id"]: i for i, a in enumerate(parts)}
    more = [("sir.sira", shape["sira"][where["sir"]]), ("dhad.kandha", shape["jod"][where["baazu.paas"]]), ("dhad.kamar", shape["jod"][where["jaangh.paas"]])]
    for side in TARAF:
        more += [(f"ghutna.{side}", shape["jod"][where[f"pindli.{side}"]]), (f"kohni.{side}", shape["jod"][where[f"kalai.{side}"]]), (f"hatheli.{side}", shape["sira"][where[f"haath.{side}"]])]
    return [t for t in shape["touch"] if t[0].startswith("pair.")] + more


def _hal(J, R) -> list:
    """The step that would put R at rest: J step = R, four rows."""
    m = [list(row) + [v] for row, v in zip(J, R)]
    for i in range(4):
        k = max(range(i, 4), key=lambda r: abs(m[r][i]))
        m[i], m[k] = m[k], m[i]
        for r in range(i + 1, 4):
            f = m[r][i] / m[i][i]
            for c in range(i, 5):
                m[r][c] -= f * m[i][c]
    out = [0.0] * 4
    for i in range(3, -1, -1):
        out[i] = (m[i][4] - sum(m[i][c] * out[c] for c in range(i + 1, 4))) / m[i][i]
    return out


def _mod(a: float) -> float:
    return (a + pi) % (2 * pi) - pi


def _thaka(run: Chaal) -> list:
    """The joints that would have to give more than a person has: [{"jod", "chahiye", "hai", "t"}], the worst first."""
    k, out = max(1, round(DER_ZOR / H)), []
    kg = run.mass
    for a in run.parts[1:]:
        has = JOD[a["kism"]] * kg
        row = [p["zor"].get(a["id"], 0.0) for p in run.pal]
        best, when = 0.0, 0.0
        for i in range(0, max(1, len(row) - k)):
            m = abs(sum(row[i:i + k]) / len(row[i:i + k]))
            if m > best:
                best, when = m, run.pal[i]["t"]
        if best > has:
            out.append({"jod": a["id"], "chahiye": best, "hai": has, "t": when})
    return sorted(out, key=lambda r: -r["chahiye"] / r["hai"])


# ---- what is asked of a run ------------------------------------------------------------------------------------
PUCHHO = {"aage": "how far his middle has gone ahead, m", "chaal": "how fast his middle goes, m/s", "upar": "how much higher his middle is than when he began, m", "uthaan": "how much higher than at the beginning his middle came at its highest, m", "phisla": "how far his feet have slid back (below zero) or ahead, m",
          "dhakka": "what the ground gives his feet along it, N ahead", "bojh": "what the ground bears, N", "haath": "what his hands give the thing, N", "cheez": "how far the thing has gone, m",
          "jhuk": "his lean, degrees ahead", "pakad": "the least friction with which he can do all this without a slip", "mehnat": "what his muscles gave, J", "gira": "when he fell, s, or None"}


def nikalo(run: Chaal, puch: dict) -> dict:
    """What a film, a graph, a game or notes ask: ``kya`` one of ``PUCHHO``, ``t`` when (left out, the end). {"value", "unit", "kahan_se"}."""
    kya = puch.get("kya")
    if kya not in PUCHHO:
        raise Galat(f"kya: {kya!r} is not one of {', '.join(PUCHHO)}")
    t = puch.get("t")
    if t is not None and not (_number(t) and 0 <= t <= run.T + H):
        raise Galat(f"t: the run is from 0 to {run.T:g} s")
    p = run.pal[-1] if t is None else run.par(float(t))
    if kya in ("haath", "cheez") and not p["cheez"]:
        raise Galat(f"{kya}: there is nothing under his hands in this run")
    ground = lambda q, k: sum(v["F"][k] for v in q["chhua"].values())
    if kya == "pakad":
        if any(not q["tika"] for q in run.pal):
            raise Galat("pakad: he slipped or left the ground in this run; ask one in which he does not")
        return {"value": max(abs(ground(q, 0)) / max(1.0, ground(q, 1)) for q in run.pal), "unit": "", "kahan_se": "push along the ground over what it bears, the greatest"}
    value = {"aage": lambda: p["x"] - run.pal[0]["x"], "chaal": lambda: p["vx"], "upar": lambda: p["y"] - run.pal[0]["y"], "uthaan": lambda: max(q["y"] for q in run.pal) - run.pal[0]["y"], "phisla": lambda: p["phisla"], "dhakka": lambda: ground(p, 0),
             "bojh": lambda: ground(p, 1), "haath": lambda: p["cheez"]["F"], "cheez": lambda: p["cheez"]["x"], "jhuk": lambda: p["jhuk"], "mehnat": lambda: p["urja"]["muscle"], "gira": lambda: run.gira}[kya]()
    if value is None and kya != "gira":
        raise Galat(f"{kya}: not while he is a free body")
    unit = {"aage": "m", "upar": "m", "uthaan": "m", "phisla": "m", "cheez": "m", "chaal": "m/s", "jhuk": "degree", "mehnat": "J", "gira": "s"}.get(kya, "N")
    return {"value": value, "unit": unit, "kahan_se": model_se(run.model) if kya in ("aage", "upar", "phisla", "cheez") else "the ground"}


def model_se(model: dict) -> str:
    return str(model.get("kahan_se") or "where his middle was when he began")


# ---- what is wrong, each in a sentence -------------------------------------------------------------------------
HAD = {"oonchai": (0.8, 2.2), "vazan": (12, 150), "pakad": (0, 1.5), "ghisav": (0, 1.5), "dhal": (-25, 25), "der": (0.05, 6), "kadam": (1, 12), "lambai": (0.1, 0.8), "samay": (0.2, 4), "chaal": (0.3, 3.0),
       "aage": (0, 1.2), "neeche": (0.05, 0.45), "mass": (1, 400), "upar": (0.3, 30), "ghoom": (-3, 3)}


def dhancha(model: dict) -> list:
    """Everything that is missing or cannot be in the data itself: which field, of which thing, and what is wanted."""
    if not isinstance(model, dict) or model.get("schema") != SCHEMA:
        return [f"schema: {SCHEMA!r} is wanted"]
    out = [f"{k}: no such field" for k in model if k not in KHAANE]
    def number(where, box, k, need=True):
        if k not in box:
            if need:
                out.append(f"{where}: {k} missing")
            return
        lo, hi = HAD[k]
        if not _number(box[k]) or not lo <= box[k] <= hi:
            out.append(f"{where}: {k}: a number from {lo:g} to {hi:g}, not {box[k]!r}")
    who = model.get("sharir")
    if not isinstance(who, dict):
        out.append("sharir: whose body it is: oonchai (m) and vazan (kg)")
    else:
        out += [f"sharir: {k}: no such field" for k in who if k not in ("oonchai", "vazan", "naam", "srot")]
        for k in ("oonchai", "vazan"):
            number("sharir", who, k)
    land = model.get("zameen")
    if not isinstance(land, dict):
        out.append("zameen: what he stands on: pakad (its friction)")
    else:
        out += [f"zameen: {k}: no such field" for k in land if k not in ("pakad", "ghisav", "dhal", "naam", "srot")]
        number("zameen", land, "pakad")
        for k in ("ghisav", "dhal"):
            number("zameen", land, k, need=False)
        if _number(land.get("ghisav")) and _number(land.get("pakad")) and land["ghisav"] > land["pakad"]:
            out.append("zameen: ghisav: a thing that slips is not held better than one that stands")
    rows = model.get("kaam")
    if not isinstance(rows, list) or not rows:
        return out + [f"kaam: what he does, at least one of {', '.join(KAAM)}"]
    air = bool(model.get("shuru"))
    for i, k in enumerate(rows, 1):
        kya = k.get("kya") if isinstance(k, dict) else None
        if kya not in KAAM:
            out.append(f"kaam {i}: kya: one of {', '.join(KAAM)}, not {kya!r}")
            continue
        out += [f"kaam {i} ({kya}): {x}: no such field" for x in k if x != "kya" and x not in KAAM[kya]]
        for x in KAAM[kya]:
            number(f"kaam {i} ({kya})", k, x, need=x in ("kadam",) or (kya == "rukna" and x == "chaal"))
        if kya in ("rukna", "dhakelna") and i > 1:
            out.append(f"kaam {i} ({kya}): it is the first thing he does")
        if kya in ("sikudna", "khulna") and not air:
            out.append(f"kaam {i} ({kya}): only for one in the air (shuru)")
        if air and kya not in ("sikudna", "khulna", "khada"):
            out.append(f"kaam {i} ({kya}): his feet are not on the ground (shuru)")
        if kya != "khada" and not air and isinstance(land, dict) and land.get("dhal"):
            out.append(f"kaam {i} ({kya}): on a slope he can only stand (khada) as yet")
        if kya == "dhakelna" and not model.get("cheez"):
            out.append("cheez: what his hands push: mass, and the pakad under it")
    if any(isinstance(k, dict) and k.get("kya") == "kood" for k in rows[:-1]):
        out.append("kaam: kood: the last thing he does (the run ends as he comes down)")
    if any(isinstance(k, dict) and k.get("kya") == "kood" for k in rows) and any(isinstance(k, dict) and k.get("kya") in ("chalna", "dhakelna", "rukna") for k in rows):
        out.append("kaam: kood: off standing or bent knees only (khada, baithna); a jump out of a walk is not made yet")
    thing = model.get("cheez")
    if thing is not None:
        if not isinstance(thing, dict):
            out.append("cheez: mass, and the pakad under it")
        else:
            out += [f"cheez: {k}: no such field" for k in thing if k not in ("mass", "pakad", "ghisav", "naam", "srot")]
            for k in ("mass", "pakad"):
                number("cheez", thing, k)
            number("cheez", thing, "ghisav", need=False)
            if not any(isinstance(k, dict) and k.get("kya") == "dhakelna" for k in rows):
                out.append("cheez: nobody pushes it (kaam: dhakelna)")
    if air:
        start = model["shuru"]
        if not isinstance(start, dict):
            out.append("shuru: upar (m), chaal ([ahead, up] m/s), ghoom (turns a second)")
        else:
            out += [f"shuru: {k}: no such field" for k in start if k not in ("upar", "chaal", "ghoom")]
            number("shuru", start, "upar")
            number("shuru", start, "ghoom", need=False)
            v = start.get("chaal", [0, 0])
            if not (isinstance(v, (list, tuple)) and len(v) == 2 and all(_number(x) and abs(x) <= 12 for x in v)):
                out.append("shuru: chaal: two numbers, ahead and up, each within 12 m/s")
    return out


def jaanch(model: dict) -> list:
    """Every way this cannot be: the data first, then a run of it, held from outside, and what his joints would have to give."""
    out = dhancha(model)
    if out:
        return out
    try:
        run = chalao(model, jaancho=False)
    except Galat as exc:
        return [str(exc)]
    out = sach(run)
    out += [f"kaam: his {r['jod'].split('.')[0]} would have to give {r['chahiye']:.0f} N m at {r['t']:.1f} s; a person of {run.mass:g} kg has about {r['hai']:.0f}: slower, or a shorter step" for r in run.zyada[:2] if not run.gira]
    return out


def sach(run: Chaal) -> list:
    """The run held against the laws from outside the engine: what it wrote down of every tick, put into Newton's words again."""
    out, M = [], run.mass
    hold, slide, gx, gy = _zameen(run.model)
    rows = run.pal
    for p in rows:
        for name, v in p["chhua"].items():
            F, N = v["F"]
            if N < -1e-6:
                return [f"sach: at {p['t']:.2f} s the ground pulls {name} down"]
            if abs(F) > max(hold, slide) * N + 1e-3 * M:
                return [f"sach: at {p['t']:.2f} s {name} is given {abs(F):.0f} N along the ground, more than its friction on {N:.0f} N"]
        if p["cheez"] and p["cheez"]["F"] < -1e-6:
            return [f"sach: at {p['t']:.2f} s his hands pull the thing"]
    # the middle goes as the outside pushes say, over every tenth of a second
    k = max(2, round(0.1 / H))
    for a in range(0, len(rows) - k - 1, k):
        b = a + k
        if rows[a]["tika"] != rows[b]["tika"]:
            continue
        for j, g, name in ((0, gx, "ahead"), (1, gy, "up")):
            each = [sum(v["F"][j] for v in p["chhua"].values()) - (p["cheez"]["F"] if p["cheez"] and j == 0 else 0.0) + M * g for p in rows[a:b + 1]]
            got = (sum(each) - ((each[0] + each[-1]) / 2 if rows[a]["tika"] else each[-1])) * H      # a free body's push is that of the step after its tick
            is_ = M * (rows[b]["vx" if j == 0 else "vy"] - rows[a]["vx" if j == 0 else "vy"])
            if abs(got - is_) > 0.02 * M * G * k * H + 0.6:
                out.append(f"sach: from {rows[a]['t']:.2f} to {rows[b]['t']:.2f} s the pushes give his middle {got:.1f} N s {name}, and it gets {is_:.1f}")
                return out
    e = rows[-1]["urja"]
    gone = e["muscle"] - e["chaal"] - e["unchai"] - e["garmi"] - e["cheez"] - e["cheez_garmi"]
    size = max(5.0, max(abs(p["urja"][x]) for p in rows for x in p["urja"]))
    if gone < -0.05 * size - 2.5:                                    # what his soles still hold, pressed, is no more than that
        out.append(f"sach: {-gone:.1f} J came from nowhere")
    return out
