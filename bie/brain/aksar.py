"""The letters a game's page is written in, carried in the page itself: a game plays where there is no internet, and asks no other site for anything (Navin, 30 December
2026: "Local font ya system font use karo"; rule TG-45). Nunito and Baloo 2, SIL Open Font License 1.1, cut to the letters used and to the weights 600 to 800; the
licences lie beside them (bie/brain/khel/font). A sign they do not have (₂, ⁺, Devanagari) comes from the device."""
from __future__ import annotations

import base64
from pathlib import Path

GHAR = Path(__file__).resolve().parent / "khel" / "font"
MUKH = (("Nunito", "nunito"), ("Baloo 2", "baloo2"))
NISHAN = "/*__FONT__*/"


def css() -> str:
    """The two faces as the page's own style."""
    return "".join(f'@font-face{{font-family:"{name}";font-weight:600 800;font-display:swap;src:url(data:font/woff2;base64,{base64.b64encode((GHAR / f"{file}.woff2").read_bytes()).decode()}) format("woff2")}}' for name, file in MUKH)


def bharo(html: str) -> str:
    """A page's template with its letters in it."""
    if html.count(NISHAN) != 1:
        raise ValueError(f"the page has no place {NISHAN}")
    return html.replace(NISHAN, css())
