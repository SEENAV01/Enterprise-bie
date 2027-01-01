"""The clouds of hydrogen's orbitals and the strip of visible light, worked out and not painted (1 January 2027, work 7 of the mission: Chemistry, Structure of Atom).

An image model draws lobes of any size and puts a dumb-bell where a shell should be. Here every cloud is the chance of meeting the electron, |ψ|², of the real orbitals of the hydrogen atom, added up along the line of
sight and seen from a little above: dense where the electron is met often, dark at the nodes, never with an edge. The sign of ψ is its colour (warm +, cool −), for bonding asks for it. One cloud a picture, on a clear ground, each
as wide as R Bohr radii to either side of the nucleus (``R``; a card says so when it wants them to one scale).

    python3 tools/orbital_banao.py            writes bie/brain/vastu_card/tasveer/orbital-<name>.webp and their record
"""
from __future__ import annotations

import hashlib
import io
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "bie" / "brain" / "vastu_card" / "tasveer"
# name: (n, l, the real angular part of x/r, y/r, z/r, how many Bohr radii are seen to each side)
ORBITAL = {"1s": (1, 0, "1", 5.5), "2s": (2, 0, "1", 14), "3s": (3, 0, "1", 27),
           "2px": (2, 1, "x", 12), "2py": (2, 1, "y", 12), "2pz": (2, 1, "z", 12),
           "3px": (3, 1, "x", 25), "3dxy": (3, 2, "xy", 22), "3dyz": (3, 2, "yz", 22), "3dxz": (3, 2, "xz", 22), "3dx2y2": (3, 2, "x2y2", 22), "3dz2": (3, 2, "z2", 22)}
NORM = {"1": 1 / (4 * math.pi), "x": 3 / (4 * math.pi), "y": 3 / (4 * math.pi), "z": 3 / (4 * math.pi), "xy": 15 / (4 * math.pi), "yz": 15 / (4 * math.pi), "xz": 15 / (4 * math.pi), "x2y2": 15 / (16 * math.pi), "z2": 5 / (16 * math.pi)}
PLUS, MINUS = (255, 158, 84), (92, 170, 255)
GHUMAAV, OONCHAI = 30, 27                      # degrees: from where it is looked at, round the z-axis from x, and above the ground


def radial(n: int, l: int, r):
    """R(r) of hydrogen, r in Bohr radii, with its own norm (∫R²r²dr = 1)."""
    import numpy as np
    rho = 2 * r / n
    lag = {(1, 0): 1.0, (2, 0): 2 - rho, (2, 1): 1.0, (3, 0): 3 - 3 * rho + rho ** 2 / 2, (3, 1): 4 - rho, (3, 2): 1.0}[(n, l)]
    norm = math.sqrt((2 / n) ** 3 * math.factorial(n - l - 1) / (2 * n * math.factorial(n + l)))
    return norm * np.exp(-rho / 2) * rho ** l * lag


def psi(name: str, x, y, z):
    import numpy as np
    n, l, how, _ = ORBITAL[name]
    r = np.sqrt(x * x + y * y + z * z) + 1e-9
    a, b, c = x / r, y / r, z / r
    ang = {"1": 1.0, "x": a, "y": b, "z": c, "xy": a * b, "yz": b * c, "xz": a * c, "x2y2": a * a - b * b, "z2": 3 * c * c - 1}[how]
    return radial(n, l, r) * math.sqrt(NORM[how]) * ang


def basis():
    """(right, down, into the picture) as steps along x, y, z: seen from a little above the ground, x towards us to the left, y to the right, z up."""
    import numpy as np
    a, e = math.radians(GHUMAAV), math.radians(OONCHAI)
    right = np.array([-math.sin(a), math.cos(a), 0.0])
    down = np.array([math.sin(e) * math.cos(a), math.sin(e) * math.sin(a), -math.cos(e)])
    return right, down, np.array([-math.cos(e) * math.cos(a), -math.cos(e) * math.sin(a), -math.sin(e)])


def akshe() -> dict:
    """{"x": (across, down), ...}: how far one step along each axis goes in the picture; the card draws its axes by these."""
    right, down, _ = basis()
    return {k: (round(float(right[i]), 4), round(float(down[i]), 4)) for i, k in enumerate("xyz")}


def badal(name: str, side: int = 420, steps: int = 220):
    """(how much of the cloud lies behind each dot with ψ above zero, the same with ψ below): |ψ|² added up along the line of sight."""
    import numpy as np
    R = ORBITAL[name][3]
    right, down, into = basis()
    u = (np.arange(side) + .5) / side * 2 - 1
    U, V = np.meshgrid(u * R, u * R)
    plus, minus = np.zeros((side, side)), np.zeros((side, side))
    for w in (np.arange(steps) + .5) / steps * 2 - 1:
        at = [U * right[i] + V * down[i] + w * R * into[i] for i in range(3)]
        f = psi(name, *at)
        plus += np.where(f > 0, f * f, 0)
        minus += np.where(f < 0, f * f, 0)
    step = 2 * R / steps
    return plus * step, minus * step


def tasveer(name: str, side: int = 420):
    import numpy as np
    from PIL import Image
    plus, minus = badal(name, side)
    total = plus + minus
    peak = np.percentile(total[total > total.max() * 1e-3], 90)
    k = 1.0 / peak
    seen = 1 - np.exp(-2.1 * (total * k) ** .95)
    share = (plus / np.maximum(total, 1e-30))[..., None]
    hot = (1 - np.exp(-.35 * total * k))[..., None] * .6
    rgb = np.array(PLUS) * share + np.array(MINUS) * (1 - share)
    rgb = rgb + (255 - rgb) * hot
    u = (np.arange(side) + .5) / side * 2 - 1
    edge = np.clip((1 - np.sqrt(u[None, :] ** 2 + u[:, None] ** 2)) / .12, 0, 1)
    return Image.fromarray(np.dstack([rgb, seen * edge * 255]).clip(0, 255).astype("uint8"), "RGBA")


def rang(nm: float) -> tuple:
    """The colour of light of one wavelength on a screen (0 to 255 each): the spectrum's own hue, dimmer at both ends as it is to the eye."""
    stops = ((380, (.45, 0, .85)), (420, (.34, 0, 1)), (440, (0, .1, 1)), (490, (0, 1, 1)), (510, (0, 1, .1)), (580, (1, 1, 0)), (600, (1, .62, 0)), (645, (1, 0, 0)), (751, (1, 0, 0)))
    (a, ca), (b, cb) = next((p, q) for p, q in zip(stops, stops[1:]) if p[0] <= nm <= q[0])
    u = (nm - a) / (b - a)
    dim = .35 + .65 * min(1, max(0, (nm - 380) / 40)) if nm < 420 else .35 + .65 * min(1, max(0, (750 - nm) / 50)) if nm > 700 else 1
    return tuple(round(255 * dim * (x + (y - x) * u)) for x, y in zip(ca, cb))


def patti():
    """The strip from 380 to 750 nm, one column a colour."""
    from PIL import Image
    im = Image.new("RGB", (740, 72))
    for x in range(740):
        im.paste(rang(380 + 370 * (x + .5) / 740), (x, 0, x + 1, 72))
    return im


def main() -> int:
    path = OUT / "kahan_se.json"
    said = json.loads(path.read_text(encoding="utf-8"))
    for name, (n, l, how, R) in ORBITAL.items():
        buf = io.BytesIO()
        tasveer(name).save(buf, "WEBP", quality=88)
        (OUT / f"orbital-{name}.webp").write_bytes(buf.getvalue())
        said[f"orbital-{name}"] = {"job": "tools/orbital_banao.py", "maker": "BIE's own code: |ψ|² of hydrogen's real orbital, no image model", "prompt": f"n = {n}, l = {l}, angular part {how}, {R} Bohr radii to each side, added up along the line of sight; warm ψ > 0, cool ψ < 0",
                                   "sha256": hashlib.sha256(buf.getvalue()).hexdigest(), "size": [420, 420]}
        print(name, len(buf.getvalue()))
    buf = io.BytesIO()
    patti().save(buf, "WEBP", quality=92)
    (OUT / "prakash-patti.webp").write_bytes(buf.getvalue())
    said["prakash-patti"] = {"job": "tools/orbital_banao.py", "maker": "BIE's own code: each column the colour of its wavelength", "prompt": "380 to 750 nm from left to right", "sha256": hashlib.sha256(buf.getvalue()).hexdigest(), "size": [740, 72]}
    path.write_text(json.dumps(said, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
