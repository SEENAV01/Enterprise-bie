"""BIE's mathematics reader: an equation the book prints as a drawing, read as a formula (Navin, 15 December 2026, on a
card: "Math reader banao").

Some books draw an equation instead of setting it in text: Chemistry 2's Einstein, Balmer and Rydberg equations
(2.7-2.9) and Chemistry 6's (6.39)-(6.40) have no text layer at all, so the reader read nothing there and the writer
never saw them; tesseract, which reads words, read hν = hν₀ + ½mₑv² as "hv = hy, + 1 mv?".

This is pix2tex (LaTeX-OCR, Lukas Blecher, MIT): a ViT encoder and a transformer decoder trained on printed equations,
which writes LaTeX. Its ONNX export (RapidAI's RapidLaTeXOCR, MIT, release v0.0.0) is run here with onnxruntime (MIT) on
the CPU; an ONNX file is a graph of numbers, no code runs from it. BIE's own runner replaces the export's Python package
(which needs Python below 3.13 and fetches its files unchecked): the files come from fixed addresses, each checked
against its sha256 before use, into ``BIE_GANIT_MODELS`` (default ``~/.cache/bie/ganit``). The image is prepared as
pix2tex does (cropped to its ink, its width chosen by the resizer model, normalised), and the decoder runs greedily, so
the same picture always gives the same LaTeX. ``readable`` writes the LaTeX the way BIE's reader writes a page's
equations ("hν = hν₀ + ½ mₑv²"). Without onnxruntime or the files, ``math_reader()`` is None and pages read as before.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import urllib.request
from pathlib import Path

RELEASE = "https://github.com/RapidAI/RapidLaTeXOCR/releases/download/v0.0.0/"
FILES = {                                     # read 15 December 2026
    "image_resizer.onnx": "e0b075c39700f64d50400f39c8fc186bbb3b5d84d31864008313f376603aca9d",
    "encoder.onnx": "01bf5dc25539ca0cd5b1bd29296ea495977a6ba5f629dc4178277809d26e5e7d",
    "decoder.onnx": "bd695497bf1b22279b7626f5916c79226e1e244c84355f8da7edfd2d921d0072",
    "tokenizer.json": "1dc27b18d6a518d0d5ff3f4bb7bd98521fe80ad39e5b2a246d4109f1bb9d5019",
}
LICENCE = "pix2tex / LaTeX-OCR (Lukas Blecher) MIT; ONNX export RapidAI/RapidLaTeXOCR MIT; onnxruntime MIT"
MAX_DIMS, MIN_DIMS = (672, 192), (32, 32)
MEAN, STD = 0.7931, 0.1738
BOS, EOS, MAX_TOKENS = 1, 2, 200     # a book's equation is far shorter; a confused read stops here


def model_dir() -> Path:
    return Path(os.environ.get("BIE_GANIT_MODELS") or Path.home() / ".cache" / "bie" / "ganit")


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def fetch(folder: Path | None = None, *, download: bool = True) -> Path | None:
    """The folder holding the four files, each checked against its sha256; a missing one is downloaded when allowed
    (``BIE_GANIT_FETCH=0`` forbids it). None when a file is missing or does not match."""
    folder = Path(folder or model_dir())
    for name, sha in FILES.items():
        path = folder / name
        if not path.exists() and download and os.environ.get("BIE_GANIT_FETCH", "1") != "0":
            folder.mkdir(parents=True, exist_ok=True)
            part = path.with_suffix(path.suffix + ".part")
            try:
                with urllib.request.urlopen(RELEASE + name, timeout=120) as response, open(part, "wb") as out:
                    while chunk := response.read(1 << 20):
                        out.write(chunk)
                if _sha256(part) != sha:
                    part.unlink(missing_ok=True)
                    return None
                part.replace(path)
            except OSError:
                part.unlink(missing_ok=True)
                return None
        if not path.exists() or _sha256(path) != sha:
            return None
    return folder


class MathReader:
    """``reader(image) -> LaTeX`` for one equation's picture (a PIL image, dark ink on a light ground)."""

    def __init__(self, folder: Path, threads: int | None = None):
        import onnxruntime
        options = onnxruntime.SessionOptions()
        options.log_severity_level = 4
        if threads:
            options.intra_op_num_threads = int(threads)

        def session(name):
            return onnxruntime.InferenceSession(str(Path(folder) / name), options, providers=["CPUExecutionProvider"])
        self.resizer, self.encoder, self.decoder = (session(n) for n in ("image_resizer.onnx", "encoder.onnx",
                                                                         "decoder.onnx"))
        vocab = json.loads((Path(folder) / "tokenizer.json").read_text(encoding="utf-8"))["model"]["vocab"]
        self.words = {number: token for token, number in vocab.items()}

    @staticmethod
    def _ink(image):
        """The image cropped to its ink, dark on white, padded to a multiple of 32 (pix2tex's ``pad``)."""
        import numpy as np
        from PIL import Image
        data = np.asarray(image.convert("L"), dtype=np.float32)
        low, high = float(data.min()), float(data.max())
        data = (data - low) / max(high - low, 1e-6) * 255
        if data.mean() <= 128:                       # light ink on a dark ground: turned round
            data = 255 - data
        ys, xs = np.nonzero(data < 128)
        if not len(xs):
            return None
        rect = data[ys.min():ys.max() + 1, xs.min():xs.max() + 1].astype(np.uint8)
        h, w = rect.shape
        padded = Image.new("L", (-(-w // 32) * 32, -(-h // 32) * 32), 255)
        padded.paste(Image.fromarray(rect), (0, 0))
        return padded

    @staticmethod
    def _fit(image):
        """Shrunk into MAX_DIMS and padded up to MIN_DIMS (pix2tex's ``minmax_size``)."""
        from PIL import Image
        ratio = max(image.size[0] / MAX_DIMS[0], image.size[1] / MAX_DIMS[1])
        if ratio > 1:
            image = image.resize((max(1, int(image.size[0] // ratio)), max(1, int(image.size[1] // ratio))),
                                 Image.BILINEAR)
        size = (max(image.size[0], MIN_DIMS[0]), max(image.size[1], MIN_DIMS[1]))
        if size != image.size:
            padded = Image.new("L", size, 255)
            padded.paste(image, image.getbbox())
            image = padded
        return image

    def _tensor(self, image):
        import numpy as np
        data = (np.asarray(image.convert("L"), dtype=np.float32) - MEAN * 255) / (STD * 255)
        return data[None, None, :, :]

    def _sized(self, image):
        """The picture at the width the resizer model judges best (pix2tex's ``loop_image_resizer``)."""
        import numpy as np
        from PIL import Image
        start = self._fit(image).convert("L")
        ratio, w, h = 1.0, start.size[0], start.size[1]
        tensor = None
        for _ in range(10):
            h = int(h * ratio)
            resized = start.resize((w, max(1, h)), Image.BILINEAR if ratio > 1 else Image.LANCZOS)
            padded = self._ink(self._fit(resized)) or self._fit(resized)
            tensor = self._tensor(padded)
            scores = self.resizer.run(None, {self.resizer.get_inputs()[0].name: tensor})[0]
            w = (int(np.argmax(scores, axis=-1).ravel()[0]) + 1) * 32
            if w == padded.size[0]:
                break
            ratio = w / padded.size[0]
        return tensor

    def __call__(self, image) -> str:
        import numpy as np
        ink = self._ink(image)
        if ink is None:
            return ""
        context = self.encoder.run(None, {self.encoder.get_inputs()[0].name: self._sized(ink)})[0]
        names = [i.name for i in self.decoder.get_inputs()]
        out = np.array([[BOS]], dtype=np.int64)
        for _ in range(MAX_TOKENS):
            mask = np.ones_like(out, dtype=bool)
            logits = self.decoder.run(None, dict(zip(names, (out, mask, context))))[0][:, -1, :]
            token = int(np.argmax(logits, axis=-1)[0])
            out = np.concatenate([out, [[token]]], axis=1)
            if token == EOS:
                break
        text = "".join(self.words.get(int(t), "") for t in out[0, 1:] if int(t) not in (0, BOS, EOS))
        return _tidy(text.replace("Ġ", " "))


def _tidy(latex: str) -> str:
    """pix2tex's post-processing: the spaces between symbols that are not words removed."""
    latex = latex.strip()
    while True:
        new = re.sub(r"(?!\\ )([\W_^\d])\s+?([\W_^\d])", r"\1\2", latex)
        new = re.sub(r"(?!\\ )([\W_^\d])\s+?([a-zA-Z])", r"\1\2", new)
        new = re.sub(r"([a-zA-Z])\s+?([\W_^\d])", r"\1\2", new)
        if new == latex:
            return latex
        latex = new


_READERS = {}


def math_reader(download: bool = False):
    """The reader, loaded once, or None where onnxruntime or the checked files are missing (``BIE_GANIT=0`` turns it
    off). Files are downloaded only when ``download`` is asked for (the VM runner does it once, ``fetch``)."""
    if os.environ.get("BIE_GANIT", "1") == "0":
        return None
    key = str(model_dir())
    if key not in _READERS:
        try:
            folder = fetch(download=download)
            _READERS[key] = MathReader(folder) if folder else None
        except Exception:                     # no onnxruntime, or a file it cannot load: pages read as before
            _READERS[key] = None
    return _READERS[key]


class LazyReader:
    """The page reader's handle: the model is looked for (never downloaded) and loaded only when a page first has a
    drawn equation, so a book without one costs nothing."""

    @property
    def available(self) -> bool:
        return math_reader() is not None

    def __call__(self, image) -> str:
        reader = math_reader()
        if reader is None:
            raise RuntimeError("the mathematics reader is not on this machine")
        return reader(image)


# --- LaTeX as BIE's reader writes an equation
GREEK = {"alpha": "α", "beta": "β", "gamma": "γ", "delta": "δ", "epsilon": "ε", "varepsilon": "ε", "zeta": "ζ", "eta": "η",
         "theta": "θ", "vartheta": "θ", "kappa": "κ", "lambda": "λ", "mu": "µ", "nu": "ν", "xi": "ξ", "pi": "π", "rho": "ρ",
         "sigma": "σ", "tau": "τ", "phi": "φ", "varphi": "φ", "chi": "χ", "psi": "ψ", "omega": "ω", "Gamma": "Γ",
         "Delta": "∆", "Theta": "Θ", "Lambda": "Λ", "Sigma": "Σ", "Phi": "Φ", "Psi": "Ψ", "Omega": "Ω"}
SIGNS = {"times": "×", "cdot": "·", "div": "÷", "pm": "±", "mp": "∓", "leq": "≤", "le": "≤", "geq": "≥", "ge": "≥",
         "neq": "≠", "ne": "≠", "approx": "≈", "simeq": "≃", "sim": "∼", "propto": "∝", "infty": "∞", "rightarrow": "→",
         "to": "→", "leftarrow": "←", "Rightarrow": "⇒", "rightleftharpoons": "⇌", "leftrightarrow": "↔", "partial": "∂",
         "nabla": "∇", "sum": "∑", "int": "∫", "prod": "∏", "circ": "°", "degree": "°", "prime": "′", "ldots": "…",
         "cdots": "⋯", "dots": "…", "hbar": "ℏ", "ominus": "⦵", "circleddash": "⦵", "ell": "ℓ", "angle": "∠", "perp": "⊥", "parallel": "∥", "equiv": "≡",
         "log": "log", "ln": "ln", "sin": "sin", "cos": "cos", "tan": "tan", "exp": "exp", "lim": "lim"}
SUPER = str.maketrans("0123456789+-−=()niax", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁻⁼⁽⁾ⁿⁱᵃˣ")
LOW = str.maketrans("0123456789+-−=()nixeaor", "₀₁₂₃₄₅₆₇₈₉₊₋₋₌₍₎ₙᵢₓₑₐₒᵣ")
HALVES = {("1", "2"): "½", ("1", "3"): "⅓", ("2", "3"): "⅔", ("1", "4"): "¼", ("3", "4"): "¾"}


def _group(text: str, at: int) -> tuple:
    """(content, end) of the braced group or single token starting at ``at``."""
    while at < len(text) and text[at] == " ":
        at += 1
    if at >= len(text):
        return "", at
    if text[at] == "{":
        depth, i = 0, at
        while i < len(text):
            depth += {"{": 1, "}": -1}.get(text[i], 0)
            if depth == 0:
                return text[at + 1:i], i + 1
            i += 1
        return text[at + 1:], len(text)
    if text[at] == "\\":
        m = re.match(r"\\[A-Za-z]+", text[at:])
        if m:
            return m.group(0), at + len(m.group(0))
    return text[at], at + 1


def _small(text: str, table, mark: str) -> str:
    """A raised or lowered part in small characters where every one has a small form, else marked ("^x", "_(ab)")."""
    if text and all(c.translate(table) != c for c in text):
        return text.translate(table)
    if len(text) == 1 and not text.isalnum():    # a sign that is its own mark: the standard state's ⦵, a degree
        return text
    return f"{mark}{text}" if len(text) == 1 else f"{mark}({text})"


def readable(latex: str) -> str:
    """LaTeX written as BIE's reader writes an equation: "h\\nu=h\\nu_{0}+\\frac{1}{2}m_{e}v^{2}" → "hν = hν₀ + ½mₑv²"."""
    out, i = [], 0
    text = latex.replace("\\left", "").replace("\\right", "").replace("\\,", " ").replace("\\;", " ").replace("\\!", "")
    while i < len(text):
        c = text[i]
        if c == "\\":
            m = re.match(r"\\([A-Za-z]+)", text[i:])
            if not m:
                out.append(text[i + 1:i + 2])
                i += 2
                continue
            name = m.group(1)
            i += len(m.group(0))
            if text[i:i + 1] == " ":          # the space after a command's name only ends the name
                i += 1
            if name in ("frac", "dfrac", "tfrac"):
                up, i = _group(text, i)
                down, i = _group(text, i)
                up, down = readable(up), readable(down)
                out.append(HALVES.get((up, down)) or f"{_wrap(up)}/{_wrap(down)}")
            elif name == "sqrt":
                inner, i = _group(text, i)
                inner = readable(inner)
                out.append(f"√{inner}" if re.fullmatch(r"\w", inner) else f"√({inner})")
            elif name in ("mathrm", "mathbf", "mathit", "text", "operatorname", "boldsymbol", "mathsf", "mathcal",
                          "vec", "bar", "hat", "dot", "overline", "underline", "tilde"):
                inner, i = _group(text, i)
                out.append(readable(inner) + {"vec": "⃗", "dot": "̇", "hat": "̂"}.get(name, ""))
            elif name in GREEK:
                out.append(GREEK[name])
            elif name in SIGNS:
                out.append(SIGNS[name] + (" " if SIGNS[name].isalpha() and len(SIGNS[name]) > 1 else ""))
            elif name in ("quad", "qquad"):
                out.append("  ")
            else:
                out.append(name)
        elif c in "^_":
            inner, i = _group(text, i + 1)
            inner = readable(inner)
            out.append(_small(inner, SUPER if c == "^" else LOW, c))
        elif c in "{}":
            i += 1
        else:
            out.append(c)
            i += 1
    written = "".join(out)
    written = re.sub(r"\s*([=+<>≤≥≈→⇌×])\s*", r" \1 ", written)
    return re.sub(r"\s{2,}", " ", written).strip()


def _wrap(text: str) -> str:
    return text if re.fullmatch(r"[\w.′²³⁰-⁹₀-₉ₙᵢₓₑ]+", text) else f"({text})"


if __name__ == "__main__":                  # python -m bie.brain.ganit fetch: the files, downloaded and checked
    import sys
    if sys.argv[1:] == ["fetch"]:
        got = fetch(download=True)
        print(json.dumps({"folder": str(got) if got else None, "licence": LICENCE}))
        sys.exit(0 if got else 1)
    sys.exit("usage: python -m bie.brain.ganit fetch")
