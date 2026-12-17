"""The shipped vault page, opened in a real offline browser (Astra, 18 December 2026: PR #473 left a stale CSP hash, so
the browser blocked the page's own script and no key could be made; every byte-level test still passed).

On the exact bytes of tools/vault/restore.html, offline, with a disposable browser context and throwaway keys and
dummy records only:
- every inline script is allowed by the page's own CSP, nothing else is, and nothing reaches the network;
- a key is made, saved as a password-locked key file that holds no plain secret, and recovered after a reload;
- a version sealed to that key is restored completely and its index saved back byte for byte;
- a handover to a new machine's lock gives back the same index and manifest;
- a version with a missing or changed name, a cut-off meta.json, or a CHECK from another version fails, and nothing
  is offered for saving or handed over.

Needs pyrage and Python Playwright with Chromium, which the task044 lane installs (tools/run_task044_tests.py); the
canonical gates do not collect tests/vault/."""
import base64
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT), str(ROOT / "tools"), str(ROOT / "tools" / "vault")]

import bank_backup  # noqa: E402
import pyrage  # noqa: E402
import release  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402
from pyrage import x25519  # noqa: E402

INDEX = "".join(json.dumps({"schema": "bie.data-bank/2", "id": f"vm-r{i}-dummy"}) + "\n" for i in range(4))


def bank(folder: Path) -> dict:
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "index.jsonl").write_text(INDEX, encoding="utf-8")
    (folder / "MANIFEST.json").write_text(json.dumps({"schema": "bie.data-bank-manifest/2", "records": 4,
                                                      "sha256": hashlib.sha256(INDEX.encode()).hexdigest()}),
                                          encoding="utf-8")
    return {n: (folder / n).read_bytes() for n in ("index.jsonl", "MANIFEST.json")}


def as_upload(files: dict) -> list:
    return [{"name": n, "mimeType": "application/octet-stream", "buffer": b} for n, b in sorted(files.items())]


class ShippedPage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pw = sync_playwright().start()
        cls.browser = cls.pw.chromium.launch()

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.pw.stop()

    def setUp(self):
        self.context = self.browser.new_context(offline=True, accept_downloads=True, service_workers="block",
                                                viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
        self.page = self.context.new_page()
        self.page.set_default_timeout(20000)
        self.outside, self.errors = [], []
        self.page.on("request", lambda r: None if r.url.startswith(("file:", "blob:", "data:")) else self.outside.append(r.url))
        self.page.on("pageerror", lambda e: self.errors.append(str(e)))
        self.saved = 0
        self.page.on("download", lambda d: setattr(self, "saved", self.saved + 1))
        self.page.goto(release.PAGE.resolve().as_uri())

    def tearDown(self):
        self.context.close()
        self.assertEqual(self.outside, [], "the page reached the network")
        self.assertEqual(self.errors, [], "the page raised")

    def make_key(self) -> tuple:
        """(public lock, password, encrypted key file bytes) made by the page itself."""
        p = self.page
        p.locator("#gen").click()
        p.wait_for_function("() => (document.querySelector('#recipient')?.textContent || '').trim().startsWith('age1')",
                            timeout=5000)
        public = p.locator("#recipient").text_content().strip()
        p.locator("#suggest").click()
        password = p.locator("#pw1").input_value()
        with p.expect_download() as d:
            p.locator("#lock").click()
        return public, password, Path(d.value.path()).read_bytes()

    def key_box(self, box: str, key_file: bytes, password: str):
        self.page.locator(f"#{box} .k-file").set_input_files({"name": "key.age", "mimeType": "application/octet-stream",
                                                              "buffer": key_file})
        self.page.locator(f"#{box} .k-pw").fill(password)

    def test_the_browser_runs_every_script_the_page_carries_and_nothing_else(self):
        info = self.page.evaluate("""() => ({
          policy: document.querySelector('meta[http-equiv="Content-Security-Policy" i]').content,
          scripts: [...document.scripts].filter(s => !s.src).map(s => s.textContent),
          external: [...document.scripts].filter(s => s.src).length})""")
        allowed = dict((p.split()[0], p.split()[1:]) for p in info["policy"].split(";") if p.strip())
        digests = {"'sha256-" + base64.b64encode(hashlib.sha256(s.encode()).digest()).decode() + "'"
                   for s in info["scripts"]}
        self.assertEqual(set(allowed["script-src"]), digests)          # the browser's own view of the scripts
        self.assertEqual(info["external"], 0)
        self.assertEqual(allowed["connect-src"], ["'none'"])
        self.assertEqual(release.problems(release.PAGE.read_text(encoding="utf-8")), [])

    def test_a_key_is_made_locked_in_a_file_and_recovered_after_a_reload(self):
        public, password, key_file = self.make_key()
        self.assertTrue(key_file.startswith(b"-----BEGIN AGE ENCRYPTED FILE-----"))
        self.assertNotIn(b"AGE-SECRET-KEY-", key_file)
        self.page.locator("#clear").click()
        self.page.reload()
        self.page.locator("#kf").set_input_files({"name": "key.age", "mimeType": "application/octet-stream",
                                                  "buffer": key_file})
        self.page.locator("#kfPw").fill(password)
        self.page.locator("#kfLock").fill(public)
        self.page.locator("#fileCheck").click()
        self.page.wait_for_selector("#fileOut .safe")
        self.page.reload()                                              # a wrong password never opens it
        self.page.locator("#kf").set_input_files({"name": "key.age", "mimeType": "application/octet-stream",
                                                  "buffer": key_file})
        self.page.locator("#kfPw").fill(password + "x")
        self.page.locator("#kfLock").fill(public)
        self.page.locator("#fileCheck").click()
        self.page.wait_for_selector("#fileOut .never")

    def test_a_backup_is_restored_and_handed_over_byte_for_byte_and_broken_ones_are_refused(self):
        public, password, key_file = self.make_key()
        self.saved = 0                                                  # the key file itself is not counted
        with tempfile.TemporaryDirectory() as d:
            original = bank(Path(d) / "bank")
            version, files = bank_backup.seal(Path(d) / "bank", [public], made_at=1797480000.0)
            _, other = bank_backup.seal(Path(d) / "bank", [public], made_at=1797483600.0)
        p = self.page
        # a complete restore, and the index saved back
        p.locator("#t-check").click()
        p.locator("#files").set_input_files(as_upload(files))
        self.key_box("keyIn1", key_file, password)
        p.locator("#run").click()
        p.wait_for_selector("#checkOut .safe")
        with p.expect_download() as dl:
            p.get_by_role("button", name="Khula index save karo (sirf zaroorat ho to)").click()
        self.assertEqual(Path(dl.value.path()).read_bytes(), original["index.jsonl"])
        # a handover to a new machine's lock gives back the same bytes
        new_machine = x25519.Identity.generate()
        p.locator("#t-hand").click()
        p.locator("#hfiles").set_input_files(as_upload(files))
        self.key_box("keyIn2", key_file, password)
        p.locator("#newRec").fill(str(new_machine.to_public()))
        with p.expect_download() as dl:
            p.locator("#handGo").click()
        bundle = json.loads(Path(dl.value.path()).read_bytes())
        self.assertEqual(bundle["version"], version)
        unarmor = lambda text: base64.b64decode("".join(l for l in text.strip().splitlines()[1:-1]))   # noqa: E731
        self.assertEqual(pyrage.decrypt(unarmor(bundle["index"]), [new_machine]), original["index.jsonl"])
        self.assertEqual(pyrage.decrypt(unarmor(bundle["manifest"]), [new_machine]), original["MANIFEST.json"])
        # broken or mixed versions fail, and nothing is offered or handed over
        meta = json.loads(files["meta.json"])
        stamp, digest = meta["version"].split("-")
        broken = {
            "no version": dict(files, **{"meta.json": json.dumps({k: v for k, v in meta.items() if k != "version"}).encode()}),
            "another name": dict(files, **{"meta.json": json.dumps(dict(meta, version=stamp + "-" + "f" * 12)).encode()}),
            "cut off": dict(files, **{"meta.json": files["meta.json"][:50]}),
            "mixed versions": dict(files, **{"CHECK.json.age": other["CHECK.json.age"]}),
        }
        for name, bad in broken.items():
            with self.subTest(case=name):
                p.reload()
                p.locator("#t-check").click()
                p.locator("#files").set_input_files(as_upload(bad))
                self.key_box("keyIn1", key_file, password)
                p.locator("#run").click()
                p.wait_for_selector("#checkOut .never")
                self.assertEqual(p.locator("#checkOut button").count(), 0)
                p.locator("#t-hand").click()
                p.locator("#hfiles").set_input_files(as_upload(bad))
                self.key_box("keyIn2", key_file, password)
                p.locator("#newRec").fill(str(new_machine.to_public()))
                p.locator("#handGo").click()
                p.wait_for_selector("#handOut .never")
        self.assertEqual(self.saved, 2, "only the good version's index and handover were saved")


if __name__ == "__main__":
    unittest.main()
