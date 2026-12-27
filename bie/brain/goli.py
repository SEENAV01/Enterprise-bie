"""An atom drawn as a real ball: one picture (Codex, for BIE, job vastu-goli-a) of a plain grey ball, given each element's
colour by code, so every atom of every molecule is the same solid thing in its own colour.

Navin, 26 December 2026, 20:32: "Photo jaisa look chahiye jisme cheezein code se chalein". Until now an atom was a round
filled with a gradient. The grey ball's light and shade are kept; only its colour is the element's own (``molecule_kit.json``:
light, middle, dark). The player clips it to a round, so its edge is always clean, and moves, joins and parts it as before.
"""
from __future__ import annotations

import base64
import functools
import io

BALL = "goli-saada"
WIDE = 160                         # an atom is at most about 150 pixels across on a large tablet


@functools.lru_cache(maxsize=None)
def _shade() -> tuple | None:
    """The grey ball's own light at each point, 0 (its darkest) to 1 (its brightest), and where its middle grey stands;
    None where the picture or the tools to read it are not there (the player then keeps its gradient)."""
    from . import vastu
    path = vastu.picture(BALL)
    if not path:
        return None
    try:
        import numpy as np
        from PIL import Image
    except ImportError:
        return None
    grey = np.asarray(Image.open(path).convert("L").resize((WIDE, WIDE), Image.LANCZOS)).astype(float)
    y, x = np.mgrid[0:WIDE, 0:WIDE]
    inside = (x - WIDE / 2 + .5) ** 2 + (y - WIDE / 2 + .5) ** 2 < (WIDE / 2 - 1) ** 2
    low, high = np.percentile(grey[inside], 1), np.percentile(grey[inside], 99.7)
    light = np.clip((grey - low) / (high - low), 0, 1)
    return light, float(np.median(light[inside]))


@functools.lru_cache(maxsize=None)
def rang(light: str, middle: str, dark: str) -> str | None:
    """The ball in one element's colours, as a data address."""
    shade = _shade()
    if not shade:
        return None
    import numpy as np
    from PIL import Image
    at, mid = shade
    colour = lambda h: np.array([int(h.lstrip("#")[k:k + 2], 16) for k in (0, 2, 4)], dtype=float)
    lo, md, hi = colour(dark), colour(middle), colour(light)
    down = (at / mid)[..., None].clip(0, 1) ** 1.1
    up = ((at - mid) / (1 - mid))[..., None].clip(0, 1) ** 1.6      # the bright spot is small; most of the ball is its own colour
    out = io.BytesIO()
    Image.fromarray((lo * (1 - down) + md * down + (hi - md) * up).clip(0, 255).round().astype("uint8")).save(out, "WEBP", quality=84, method=6)
    return "data:image/webp;base64," + base64.b64encode(out.getvalue()).decode()


def balls(elements: dict, molecules: list) -> dict:
    """{element: its ball} for the elements these molecules are drawn with."""
    used = {part[1] for spec in molecules for part in (spec or {}).get("parts") or [] if part and part[0] == "a"}
    made = {name: rang(*elements[name]) for name in sorted(used) if len(elements.get(name) or []) == 3}
    return {name: ball for name, ball in made.items() if ball}
