"""Tesseract on the VM without root (tools/vm_tesseract.py; Navin, 11 December 2026: "BIE khud laaye"): Ubuntu's own
packages fetched with apt-get download, unpacked with dpkg-deb -x into BIE_HOME/tools/tesseract, run through a wrapper.
The fake commands stand in for apt and dpkg; nothing here touches the network or the system."""
from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import vm_tesseract  # noqa: E402


class FakeApt:
    """apt-cache, dpkg-query, apt-get download and dpkg-deb as a VM would answer, on a temporary folder."""

    def __init__(self):
        self.calls = []

    def __call__(self, cmd, cwd=None, **kw):
        self.calls.append(cmd)
        name = Path(cmd[0]).name
        if name == "apt-cache":
            return subprocess.CompletedProcess(cmd, 0, "tesseract-ocr\n  Depends: libtesseract5\nlibtesseract5\nlibc6\n"
                                                        "tesseract-ocr-eng\n<debconf-2.0>\n", "")
        if name == "dpkg-query":
            installed = cmd[-1] == "libc6"
            return subprocess.CompletedProcess(cmd, 0 if installed else 1, "ii " if installed else "", "")
        if name == "apt-get":
            for pkg in cmd[2:]:
                (Path(cwd) / f"{pkg}_1_amd64.deb").write_bytes(b"deb")
            return subprocess.CompletedProcess(cmd, 0, "", "")
        if name == "dpkg-deb":
            root = Path(cmd[3])
            if "tesseract-ocr_" in cmd[2]:
                (root / "usr" / "bin").mkdir(parents=True, exist_ok=True)
                (root / "usr" / "bin" / "tesseract").write_text("#!/bin/sh\necho 'tesseract 5.3.4'\n")
                (root / "usr" / "bin" / "tesseract").chmod(0o755)
            if "eng" in cmd[2]:
                (root / "usr" / "share" / "tesseract-ocr" / "5" / "tessdata").mkdir(parents=True, exist_ok=True)
            (root / "usr" / "lib" / "x86_64-linux-gnu").mkdir(parents=True, exist_ok=True)
            return subprocess.CompletedProcess(cmd, 0, "", "")
        return subprocess.run(cmd, cwd=cwd, **kw)      # the wrapper itself, for --version


class Ensure(unittest.TestCase):
    def test_the_systems_own_tesseract_is_used_first(self):
        with tempfile.TemporaryDirectory() as d:
            fake = mock.Mock(return_value=subprocess.CompletedProcess([], 0, "tesseract 5.3.4\n", ""))
            got = vm_tesseract.ensure(Path(d), run=fake, which=lambda n: "/usr/bin/tesseract")
        self.assertEqual((got["tesseract"], got["how"]), ("/usr/bin/tesseract", "system"))

    def test_unpacked_once_without_root(self):
        with tempfile.TemporaryDirectory() as d:
            apt = FakeApt()
            got = vm_tesseract.ensure(Path(d), run=apt, which=lambda n: None)
            self.assertEqual(got["how"], "unpacked now", got)
            self.assertEqual(got["packages"], 3)                                  # libc6 is installed already
            download = next(c for c in apt.calls if Path(c[0]).name == "apt-get")
            self.assertEqual(download[:2], ["apt-get", "download"])
            self.assertNotIn("sudo", [c[0] for c in apt.calls])
            wrapper = Path(got["tesseract"]).read_text()
            self.assertIn("TESSDATA_PREFIX", wrapper)
            self.assertIn("LD_LIBRARY_PATH", wrapper)
            again = vm_tesseract.ensure(Path(d), run=apt, which=lambda n: None)
            self.assertEqual(again["how"], "unpacked earlier")

    def test_nothing_is_unpacked_outside_the_vm(self):
        with tempfile.TemporaryDirectory() as d:
            apt = FakeApt()
            got = vm_tesseract.ensure(Path(d), run=apt, which=lambda n: None, unpack=False)
        self.assertEqual(got, {"tesseract": "", "how": "none"})
        self.assertEqual(apt.calls, [])

    def test_a_failed_download_is_reported(self):
        with tempfile.TemporaryDirectory() as d:
            def run(cmd, cwd=None, **kw):
                if Path(cmd[0]).name == "apt-get":
                    return subprocess.CompletedProcess(cmd, 100, "", "E: Unable to locate package")
                return FakeApt()(cmd, cwd=cwd, **kw)
            got = vm_tesseract.ensure(Path(d), run=run, which=lambda n: None)
        self.assertEqual(got["how"], "failed")
        self.assertIn("apt-get download", got["error"])


if __name__ == "__main__":
    unittest.main()
