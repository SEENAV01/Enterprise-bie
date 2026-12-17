"""Encrypted, versioned backups of the data bank (tools/bank_backup.py; Navin, 17 December 2026): sealed to a public
lock only, never a master key on the machine, versions never replaced or deleted, every place verified, any kind of
place behind one small interface.

The tests here need no age library, so every gate runs them; the sealing tests need pyrage and run in the task044
lane from tests/vault/test_bank_backup_seal.py (checked below)."""
import hashlib
import json
import os
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

import bank_backup  # noqa: E402

INDEX = "".join(json.dumps({"schema": "bie.data-bank/2", "id": f"vm-r{i}-brain-studio"}) + "\n" for i in range(5))

# a public lock and a master key of the right form (the code checks their form only; nothing is sealed here)
LOCK = "age1" + "q" * 58
MASTER = "AGE-SECRET-KEY-1" + "Q" * 58


def bank(folder: Path, index: str = INDEX) -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "index.jsonl").write_text(index, encoding="utf-8")
    (folder / "MANIFEST.json").write_text(json.dumps({"schema": "bie.data-bank-manifest/2", "records": 5,
                                                      "sha256": hashlib.sha256(index.encode()).hexdigest()}),
                                          encoding="utf-8")
    return folder


def home_with(tmp: Path, targets: list, lock: str) -> Path:
    home = tmp / "home"
    (home / "backup").mkdir(parents=True)
    (home / "backup" / "config.json").write_text(json.dumps({"targets": targets}), encoding="utf-8")
    (home / "backup" / "recipients.txt").write_text(lock + "\n", encoding="utf-8")
    return home


class MasterKey(unittest.TestCase):
    def test_a_master_key_is_refused_on_the_machine(self):
        with tempfile.TemporaryDirectory() as d:
            home = home_with(Path(d), [], MASTER)                            # the secret key in place of the lock
            with self.assertRaises(bank_backup.BackupError):
                bank_backup.recipients_of(home)
            (home / "backup" / "config.json").write_text(json.dumps({"targets": [], "x": MASTER}))
            with self.assertRaises(bank_backup.BackupError):
                bank_backup.config_of(home)
            out = bank_backup.setup(home, "vault", "git@github.com:o/r.git", MASTER, Path(d) / "out")
            self.assertEqual(out["status"], "failed")
            self.assertNotIn("AGE-SECRET-KEY", json.dumps(out))

    def test_the_sealing_tests_run_where_pyrage_is_installed(self):
        sys.path.insert(0, str(ROOT / "tools"))
        import run_task044_tests
        self.assertIn("tests/vault/test_bank_backup_seal.py", run_task044_tests.NEW)
        seal = (ROOT / "tests" / "vault" / "test_bank_backup_seal.py").read_text(encoding="utf-8")
        for name in ("test_only_the_index_and_manifest_are_sealed_and_only_the_master_key_opens_them",
                     "test_two_independent_places_each_get_every_version_and_nothing_is_replaced",
                     "test_a_deleted_or_replaced_version_is_found", "test_a_git_place_only_adds_and_reads_back_and_never_forces"):
            self.assertIn(f"def {name}(", seal)
        lane = (ROOT / ".github" / "workflows" / "task038-live-ai.yml").read_text(encoding="utf-8")
        self.assertGreaterEqual(lane.count("pip install 'pyrage==1.4.0'"), 2)
        self.assertIn("tests/vault/**", lane)


class Setup(unittest.TestCase):
    def test_setup_makes_the_places_own_key_pins_the_host_and_publishes_only_public_lines(self):
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d)
            host_line = "example.org " + bank_backup.make_key(tmp / "host", "test-host").rsplit(" ", 1)[0]
            lock = LOCK
            home = tmp / "home"
            out = bank_backup.setup(home, "vault", "git@example.org:navin/bie-vault.git", lock, tmp / "out",
                                    scan=lambda h: host_line)
            self.assertEqual(out["status"], "ok", out)
            self.assertTrue(out["deploy_key"].startswith("ssh-ed25519 "))
            key = home / "backup" / "keys" / "vault_ed25519"
            self.assertEqual(stat.S_IMODE(os.stat(key).st_mode), 0o600)
            self.assertNotIn("PRIVATE KEY", (tmp / "out" / "SUMMARY.json").read_text())
            cfg = json.loads((home / "backup" / "config.json").read_text())
            self.assertEqual([t["name"] for t in cfg["targets"]], ["vault"])
            self.assertEqual(bank_backup.recipients_of(home), [lock])

    def test_github_is_trusted_only_with_its_published_fingerprint(self):
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d)
            fake = "github.com " + bank_backup.make_key(tmp / "fake", "test-fake").rsplit(" ", 1)[0]
            with self.assertRaises(bank_backup.BackupError):
                bank_backup.pin_host("github.com", tmp / "hosts", scan=lambda h: fake)
            self.assertFalse((tmp / "hosts").exists())


class TheVaultUser(unittest.TestCase):
    def test_the_bank_comes_over_stdin_as_exactly_two_files(self):
        import io
        import tarfile
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d)
            b = bank(tmp / "bank")

            def tar_of(names):
                buf = io.BytesIO()
                with tarfile.open(fileobj=buf, mode="w") as t:
                    for n in names:
                        t.add(str(b / n) if (b / n).exists() else str(b / "index.jsonl"), arcname=n)
                return io.BytesIO(buf.getvalue())
            got = bank_backup.bank_from_tar(tar_of(["index.jsonl", "MANIFEST.json"]), tmp / "in")
            self.assertEqual((got / "index.jsonl").read_text(), INDEX)
            for names in (["index.jsonl"], ["index.jsonl", "MANIFEST.json", "extra.txt"], ["../index.jsonl", "MANIFEST.json"]):
                with self.subTest(names=names), self.assertRaises(bank_backup.BackupError):
                    bank_backup.bank_from_tar(tar_of(names), tmp / "in2")

    def test_the_setup_script_installs_exactly_these_files(self):
        script = (ROOT / "deployment" / "codex-vm" / "bie-vault-setup").read_text(encoding="utf-8")
        code = hashlib.sha256((ROOT / "tools" / "bank_backup.py").read_bytes()).hexdigest()
        page = hashlib.sha256((ROOT / "tools" / "vault" / "restore.html").read_bytes()).hexdigest()
        self.assertIn(f'CODE_SHA256="{code}"', script)
        self.assertIn(f'PAGE_SHA256="{page}"', script)
        self.assertIn("bie ALL=(bievault) NOPASSWD: /usr/local/sbin/bie-vault backup, /usr/local/sbin/bie-vault verify",
                      script)
        self.assertIn("--require-hashes", script)
        self.assertNotIn("bie-vault setup", script.split("RULE=")[1].split("\n")[0] if "RULE=" in script else "")


class ThePage(unittest.TestCase):
    def test_the_restore_page_needs_no_network_and_says_so_to_the_browser(self):
        page = bank_backup.PAGE.read_text(encoding="utf-8")
        self.assertIn("age-encryption 0.3.1", page)
        for word in ("fetch(", "XMLHttpRequest", "<script src=", "localStorage", "sendBeacon", "WebSocket"):
            self.assertNotIn(word, page, word)
        csp = page.split('http-equiv="Content-Security-Policy" content="')[1].split('"')[0]
        for rule in ("default-src 'none'", "connect-src 'none'", "form-action 'none'", "worker-src 'none'"):
            self.assertIn(rule, csp)
        self.assertNotIn("unsafe-inline';", csp.split("script-src")[1].split(";")[0] + ";")   # scripts only by hash
        self.assertIn("Sab mitao", page)

    def test_the_published_fingerprint_is_the_files_own(self):
        line = (ROOT / "tools" / "vault" / "SHA256SUMS").read_text().split()
        self.assertEqual(line[0], hashlib.sha256(bank_backup.PAGE.read_bytes()).hexdigest())
        self.assertEqual(line[1], "restore.html")

    def test_githubs_published_host_key_has_the_pinned_fingerprint(self):
        github = "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOMqqnkVzrm0SdG6UOoqKLsabgH5C9okWi0dh2l9GKJl"
        self.assertIn(bank_backup.fingerprint(github), bank_backup.HOST_FINGERPRINTS["github.com"])


if __name__ == "__main__":
    unittest.main()
