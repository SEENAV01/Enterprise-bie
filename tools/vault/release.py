"""The vault page's release, made in one step so no fingerprint can go stale (Astra, 18 December 2026: PR #473 changed
the page's second inline script and left its Content-Security-Policy hash behind; the browser blocked the script and
the key could not be made).

What a release holds together, all derived from the exact bytes that ship:
- the page's CSP lists exactly the SHA-256 of each inline script it carries, and nothing else, in `script-src`; every
  other directive is kept as written (default-src 'none', connect-src 'none', no external script, …);
- `tools/vault/SHA256SUMS` is the page's own SHA-256;
- the setup script pins the page and the backup code (PAGE_SHA256, CODE_SHA256) to their own SHA-256.

    python tools/vault/release.py --check   # exit 1 and say what is stale (CI runs this through tests)
    python tools/vault/release.py --write   # recompute and write all of them together, then check again

The CSP is never loosened: --write only replaces the list of script hashes, and --check fails on any external script,
on 'unsafe-inline' or 'unsafe-eval' for scripts, on a connect-src other than 'none', or on a missing restriction.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAGE = ROOT / "tools" / "vault" / "restore.html"
SUMS = ROOT / "tools" / "vault" / "SHA256SUMS"
CODE = ROOT / "tools" / "bank_backup.py"
SETUP = ROOT / "deployment" / "codex-vm" / "bie-vault-setup"

META = re.compile(r'(<meta http-equiv="Content-Security-Policy" content=")([^"]*)(")', re.I)
SCRIPT = re.compile(r"<script(?P<attrs>[^>]*)>(?P<body>.*?)</script>", re.S | re.I)
REQUIRED = {"default-src": ["'none'"], "connect-src": ["'none'"], "object-src": ["'none'"], "base-uri": ["'none'"],
            "form-action": ["'none'"], "frame-src": ["'none'"], "worker-src": ["'none'"]}


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def inline_scripts(html: str) -> list:
    """The text of every inline script, exactly as the browser hashes it; a script with src is refused elsewhere."""
    return [m.group("body") for m in SCRIPT.finditer(html) if "src=" not in m.group("attrs").lower()]


def script_hash(body: str) -> str:
    return "'sha256-" + base64.b64encode(hashlib.sha256(body.encode("utf-8")).digest()).decode() + "'"


def policy(html: str) -> dict:
    m = META.search(html)
    if not m:
        return {}
    out = {}
    for part in m.group(2).split(";"):
        words = part.split()
        if words:
            out[words[0].lower()] = words[1:]
    return out


def problems(html: str) -> list:
    """Why this page would not run, or would run with a weaker policy: empty when it is a sound release."""
    out = []
    rules = policy(html)
    if not rules:
        return ["the page has no Content-Security-Policy"]
    if any("src=" in m.group("attrs").lower() for m in SCRIPT.finditer(html)):
        out.append("an external script")
    want = [script_hash(b) for b in inline_scripts(html)]
    have = rules.get("script-src", [])
    if not want:
        out.append("no inline script")
    for i, h in enumerate(want, 1):
        if h not in have:
            out.append(f"inline script {i}: its hash {h} is not in script-src (the browser would block it)")
    extra = [x for x in have if x not in want]
    if extra:
        out.append(f"script-src allows what the page does not carry: {' '.join(extra)}")
    for word in ("'unsafe-inline'", "'unsafe-eval'", "'strict-dynamic'", "*", "data:", "blob:", "'self'"):
        if word in have:
            out.append(f"script-src allows {word}")
    for k, v in REQUIRED.items():
        if rules.get(k) != v:
            out.append(f"{k} must be {' '.join(v)}, is {' '.join(rules.get(k, [])) or 'missing'}")
    return out


def with_hashes(html: str) -> str:
    """The same page with script-src listing exactly its inline scripts' hashes; nothing else in the policy changes."""
    m = META.search(html)
    if not m:
        raise SystemExit("the page has no Content-Security-Policy to fill in")
    parts = [p.strip() for p in m.group(2).split(";") if p.strip()]
    hashes = [script_hash(b) for b in inline_scripts(html)]

    def renew(part: str) -> str:                     # only the hash tokens are replaced; any other source stays, so a
        words = part.split()                         # weaker policy is still there for problems() to refuse
        if words[0].lower() != "script-src":
            return part
        return " ".join([words[0]] + [w for w in words[1:] if not w.startswith("'sha256-")] + hashes)
    parts = [renew(p) for p in parts]
    return html[:m.start(2)] + "; ".join(parts) + html[m.end(2):]


def stale(root: Path = ROOT) -> list:
    """Every part of the release that does not match the files it names."""
    page, code, setup = (root / p for p in (PAGE.relative_to(ROOT), CODE.relative_to(ROOT), SETUP.relative_to(ROOT)))
    out = [f"restore.html: {p}" for p in problems(page.read_text(encoding="utf-8"))]
    page_sha, code_sha = sha(page.read_bytes()), sha(code.read_bytes())
    sums = (root / SUMS.relative_to(ROOT)).read_text(encoding="utf-8").split()
    if sums[:2] != [page_sha, "restore.html"]:
        out.append(f"SHA256SUMS says {sums[:1]}, the page is {page_sha}")
    text = setup.read_text(encoding="utf-8")
    for name, value in (("PAGE_SHA256", page_sha), ("CODE_SHA256", code_sha)):
        if f'{name}="{value}"' not in text:
            out.append(f"the setup script's {name} is not {value}")
    return out


def write(root: Path = ROOT) -> dict:
    """Recompute the CSP, then the page's fingerprint, then the setup pins, in that order, and check the result."""
    page = root / PAGE.relative_to(ROOT)
    html = page.read_text(encoding="utf-8")
    bad = [p for p in problems(with_hashes(html)) if "hash" not in p]
    if bad:                                          # never paper over a weaker policy by re-hashing
        raise SystemExit("not released: " + "; ".join(bad))
    page.write_text(with_hashes(html), encoding="utf-8")
    page_sha = sha(page.read_bytes())
    code_sha = sha((root / CODE.relative_to(ROOT)).read_bytes())
    (root / SUMS.relative_to(ROOT)).write_text(f"{page_sha}  restore.html\n", encoding="utf-8")
    setup = root / SETUP.relative_to(ROOT)
    text = setup.read_text(encoding="utf-8")
    text = re.sub(r'^PAGE_SHA256="[0-9a-f]*"', f'PAGE_SHA256="{page_sha}"', text, flags=re.M)
    text = re.sub(r'^CODE_SHA256="[0-9a-f]*"', f'CODE_SHA256="{code_sha}"', text, flags=re.M)
    setup.write_text(text, encoding="utf-8")
    left = stale(root)
    if left:
        raise SystemExit("release still stale: " + "; ".join(left))
    return {"page_sha256": page_sha, "code_sha256": code_sha, "setup_sha256": sha(setup.read_bytes()),
            "scripts": [script_hash(b) for b in inline_scripts(page.read_text(encoding="utf-8"))]}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--check", action="store_true")
    g.add_argument("--write", action="store_true")
    a = ap.parse_args(argv)
    if a.write:
        for k, v in write().items():
            print(k, v)
        return 0
    left = stale()
    for x in left:
        print("STALE:", x)
    print("release ok" if not left else f"{len(left)} stale")
    return 1 if left else 0


if __name__ == "__main__":
    sys.exit(main())
