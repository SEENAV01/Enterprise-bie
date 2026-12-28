"""Claude's hand-written gati models of headings 2.1, 2.2 and 2.4 (PRs #572 and #585), kept as test fixtures since BIE's own
models (jobs ph15, ph14 and ph30, 26 and 28 December 2026) took their place in ``gati_namune``: the tests written against them (two
trains named apni and bagal, the 600 m train on the bridge) stay true, and BIE's models are checked on their own."""
import json
from pathlib import Path
from unittest import mock

from bie.brain.saancha import gati

HERE = Path(__file__).resolve().parent / "fixtures" / "gati"
_real = gati.lao
_patch = None


def lao(name: str) -> dict:
    """Claude's model of that name when a fixture has it, else the saved model."""
    path = HERE / f"{name}.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else _real(name)


def start() -> None:
    """For a test module (setUpModule): gati.lao gives Claude's models of 2.1, 2.2 and 2.4."""
    global _patch
    _patch = mock.patch.object(gati, "lao", lao)
    _patch.start()


def stop() -> None:
    if _patch is not None:
        _patch.stop()
