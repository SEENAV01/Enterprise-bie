"""Graphs drawn from code (Raasta 2a, the bridge, part 2; sawaal-suchi shape "graph": "graph engine: curve khud bane,
bindu apne shabd par").

A line whose chhaya shape is "graph" (or whose dekhna asks for a graph or a curve) is drawn by the bridge's toolbox
block, and its numbers come from here, never from an AI's guess: each curve is a model with its parameters and where
they come from, and the words that call for it. The first curves are Class 11 Biology, Chapter 11 (the pigments'
absorption and the action spectrum, 11.4; the factors of 11.10: light, CO₂, temperature), each labelled as a model of
the book's figure, not measured data.
"""
from __future__ import annotations

import math
import re


def _gauss(x: float, mu: float, sd: float, h: float) -> float:
    return h * math.exp(-0.5 * ((x - mu) / sd) ** 2)


def _series(f, xs):
    return [round(f(x), 3) for x in xs]


def light_curve() -> dict:
    # a shade leaf's light response, P = Pmax·I/(K+I) − Rd (rectangular hyperbola): rises in step with light at first,
    # then levels off (NCERT 11.10: "light saturation occurs at 10 per cent of the full sunlight", for many leaves)
    xs = list(range(0, 101, 2))
    pmax, k, rd = 22.0, 3.0, 1.5
    return {"block": "function_graph",
            "data": {"x": xs, "y": _series(lambda i: pmax * i / (k + i) - rd, xs), "x_domain": [0, 100],
                     "title": "Light aur photosynthesis", "subtitle": "roshni (% poori dhoop) →  ·  rate →  (model)",
                     "draw_seconds": 3.5},
            "source": "NCERT Class 11 Biology 11.10 and Fig. 11.10; rectangular-hyperbola light response (model)"}


def co2_curve() -> dict:
    # rate against CO₂ for C3 and C4 leaves, P = Pmax·(C−Γ)/(K+C−Γ): C4 levels off by about 360 µL/L, C3 keeps rising
    # past 450 (NCERT 11.10; khaka kebo111: C3 still rises beyond 450)
    xs = list(range(0, 1001, 20))
    def p(c, g, k, pm):
        return max(-1.0, pm * (c - g) / (k + c - g)) if c > g else -0.5 * (g - c) / max(g, 1)
    return {"block": "xy_lines",
            "data": {"series": [{"label": "C4", "x": xs, "y": _series(lambda c: p(c, 5, 60, 26), xs), "start": 0.2, "seconds": 2.5},
                                {"label": "C3", "x": xs, "y": _series(lambda c: p(c, 50, 380, 34), xs), "start": 1.2, "seconds": 2.5}],
                     "x_label": "CO₂ (µL/L)", "y_label": "rate", "title": "CO₂ aur photosynthesis",
                     "subtitle": "C4 jaldi sapaat, C3 aage tak badhe (model)"},
            "source": "NCERT Class 11 Biology 11.10 (C4 saturation about 360 µL/L, C3 beyond 450 µL/L); Michaelis-type model"}


def temperature_curve() -> dict:
    xs = list(range(0, 51))
    return {"block": "xy_lines",
            "data": {"series": [{"label": "C3", "x": xs, "y": _series(lambda t: _gauss(t, 25, 8, 20), xs), "start": 0.2, "seconds": 2.5},
                                {"label": "C4", "x": xs, "y": _series(lambda t: _gauss(t, 35, 8, 24), xs), "start": 1.2, "seconds": 2.5}],
                     "x_label": "taapmaan (°C)", "y_label": "rate", "title": "Taapmaan aur photosynthesis",
                     "subtitle": "C4 ka sabse achha taapmaan zyada (model)"},
            "source": "NCERT Class 11 Biology 11.10 (C4 plants respond to higher temperatures); bell-shaped model"}


def spectra() -> dict:
    # absorption of chlorophyll a, chlorophyll b and the carotenoids across visible light, with the action spectrum:
    # peaks at the published positions (chl a about 430 and 662 nm, chl b about 453 and 642 nm, carotenoids 400-500 nm),
    # shapes modelled; the dip in the green is the point (NCERT 11.4, Fig. 11.3)
    xs = list(range(400, 701, 5))
    a = lambda w: _gauss(w, 430, 18, 1.0) + _gauss(w, 662, 11, 0.78)
    b = lambda w: _gauss(w, 453, 16, 0.95) + _gauss(w, 642, 11, 0.55)
    c = lambda w: (_gauss(w, 452, 22, 0.55) + _gauss(w, 482, 18, 0.52)) * (1 if w < 530 else 0)   # peak about 0.85
    act = lambda w: min(1.0, 0.55 * a(w) + 0.35 * b(w) + 0.3 * c(w) + 0.12)
    return {"block": "xy_lines",
            "data": {"series": [{"label": "chlorophyll a", "x": xs, "y": _series(a, xs), "start": 0.2, "seconds": 2.0, "colour": "#3fa34d"},
                                {"label": "chlorophyll b", "x": xs, "y": _series(b, xs), "start": 1.0, "seconds": 2.0, "colour": "#9bd23c"},
                                {"label": "carotenoids", "x": xs, "y": _series(c, xs), "start": 1.8, "seconds": 2.0, "colour": "#f08a2b"},
                                {"label": "action spectrum", "x": xs, "y": _series(act, xs), "start": 2.8, "seconds": 2.5, "colour": "#e8b948"}],
                     "x_label": "wavelength (nm)", "y_label": "absorption / rate", "title": "Kaun sa rang kaam aata hai",
                     "subtitle": "neela aur laal sokhte hain, hara kam (model)", "x_domain": [400, 700]},
            "source": "NCERT Class 11 Biology 11.4 and Fig. 11.3; peak wavelengths from published spectra, shapes modelled"}


# what a line says, matched to the curve it calls for (the first match wins)
CURVES = (
    (re.compile(r"(?i)(absorb|sokh|spectrum|wavelength|tarang\s*dairghya|kaun sa rang|neela aur laal)"), spectra),
    (re.compile(r"(?i)(co\s*2|co₂|carbon dioxide)"), co2_curve),
    (re.compile(r"(?i)(taapmaan|tapman|temperature|garmi)"), temperature_curve),
    (re.compile(r"(?i)(roshni|light|prakash|dhoop)"), light_curve),
)
GRAPH_WORDS = re.compile(r"(?i)\b(graph|curve|chart|saturat\w*|sapaat|spectrum)\b")


def find(*texts: str) -> dict | None:
    """The curve a line calls for, from its dekhna and its words, or None when no curve here fits (the gap is then
    reported, never guessed)."""
    said = " ".join(t for t in texts if t)
    for pattern, make in CURVES:
        if pattern.search(said):
            return make()
    return None
