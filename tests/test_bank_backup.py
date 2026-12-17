"""Encrypted, versioned backups of the data bank (tools/bank_backup.py; Navin, 17 December 2026): sealed to a public
lock only, never a master key on the machine, versions never replaced or deleted, every place verified, any kind of
place behind one small interface.

The tests here need no age library, so every gate runs them; the sealing tests need pyrage and run in the task044
lane from tests/vault/test_bank_backup_seal.py (checked below)."""
import hashlib
import json
import os
import shutil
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


GOOD = {
    "check": {"schema": "bie.vault-check/1", "index_sha256": "a" * 64, "index_bytes": 10, "records": 5,
              "manifest_sha256": "b" * 64, "made_at": 1797480000.0},
    "meta": {"schema": "bie.vault-version/1", "version": "20261217T040000Z-0123456789ab", "made_at": 1797480000.0,
             "recipients": [LOCK], "files": {n: {"sha256": "c" * 64, "bytes": 9}
                                             for n in ("CHECK.json.age", "MANIFEST.json.age", "index.jsonl.age")}},
    "manifest": {"schema": "bie.data-bank-manifest/2", "sha256": "d" * 64, "records": 5},
    "trust": {"schema": "bie.vault-trust/1", "versions": [
        {"version": "20261217T040000Z-0123456789ab", "made_at": 1797480000.0, "records": 5, "index_sha256": "e" * 64,
         "files": {n: "f" * 64 for n in ("CHECK.json.age", "MANIFEST.json.age", "index.jsonl.age")}}]},
    "offline": {"schema": "bie.vault-offline/1", "version": "20261217T040000Z-0123456789ab",
                "files": {n: "YWdl" for n in ("CHECK.json.age", "MANIFEST.json.age", "index.jsonl.age", "meta.json")}},
}


def broken(kind: str) -> list:
    """Every way a mandatory structure can fail: missing, null, the wrong kind of value, each field gone or mistyped."""
    good = GOOD[kind]
    cases = [None, [], "x", 5, True, {}]
    for k, v in good.items():
        cases.append({x: y for x, y in good.items() if x != k})                        # a field missing
        wrongs = [None, 5 if isinstance(v, str) else "5"] + ([] if isinstance(v, list) else [[]]) + \
            ([] if isinstance(v, dict) else [{}])
        for wrong in wrongs:
            cases.append(dict(good, **{k: wrong}))                                         # a field mistyped
    return cases


class StrictStructures(unittest.TestCase):
    """Astra (17 December 2026): a correctly sealed CHECK.json whose value was null passed complete verification and
    handover. Every mandatory structure the page or the machine trusts is now checked whole."""

    def rules(self, cases: dict) -> dict:
        node = shutil.which("node")
        self.assertIsNotNone(node, "node is needed to run the page's own rules")
        page = bank_backup.PAGE.read_text(encoding="utf-8")
        block = page.split("// <rules>", 1)[1].split("\n", 1)[1].split("// </rules>", 1)[0]
        js = block + "\nconst cases = " + json.dumps(cases) + ";\nconst out = {};\n" + \
            "for (const [k, list] of Object.entries(cases)) out[k] = list.map(c => " + \
            "k === 'record' ? (RULES.record(c) ? [] : ['bad']) : RULES[k](c));\n" + \
            "process.stdout.write(JSON.stringify(out));"
        run = subprocess.run([node, "-e", js], capture_output=True, text=True, timeout=60)
        self.assertEqual(run.returncode, 0, run.stderr)
        return json.loads(run.stdout)

    def test_the_page_refuses_every_missing_null_malformed_or_mistyped_structure(self):
        kinds = ("check", "meta", "manifest", "trust", "offline")
        bad = {k: broken(k) for k in kinds}
        bad["check"].append(dict(GOOD["check"], records=0))
        bad["check"].append(dict(GOOD["check"], records=1.5))
        bad["check"].append(dict(GOOD["check"], index_sha256="abc"))
        bad["meta"].append(dict(GOOD["meta"], files={"CHECK.json.age": GOOD["meta"]["files"]["CHECK.json.age"]}))
        bad["meta"].append(dict(GOOD["meta"], recipients=["age1short"]))
        bad["meta"].append(dict(GOOD["meta"], version="v1"))
        bad["trust"].append(dict(GOOD["trust"], versions=[None]))
        bad["offline"].append(dict(GOOD["offline"], files=dict(GOOD["offline"]["files"], **{"meta.json": 7})))
        bad["record"] = [None, [], {}, {"id": "", "schema": "bie.data-bank/2"}, {"id": "x", "schema": "other"}]
        got = self.rules(bad)
        for k, results in got.items():
            for case, problems in zip(bad[k], results):
                with self.subTest(kind=k, case=case):
                    self.assertTrue(problems, f"{k} accepted: {case!r}")
        ok = self.rules({k: [GOOD[k]] for k in kinds} | {"record": [{"id": "vm-r1", "schema": "bie.data-bank/2"}]})
        for k, results in ok.items():
            self.assertEqual(results, [[]], f"a whole {k} was refused: {results}")
        self.assertEqual(self.rules({"trust": [dict(GOOD["trust"], versions=[])]})["trust"], [[]])

    def test_the_page_and_the_machine_read_a_version_record_alike(self):
        """The page's RULES.meta and versionName and the machine's meta_problems and version_name accept and refuse the
        same records (Astra, 17 December 2026: keep browser and Python checks aligned)."""
        index_age = b"age-encryption.org/v1 sealed index stand-in"
        digest = hashlib.sha256(index_age).hexdigest()
        times = [1797480000.0, 1797480000.999, 1797483599.5, 1609459200.0, 2524607999.0]
        names = self.rules_names(times, digest)
        for t, name in zip(times, names):
            self.assertEqual(name, bank_backup.version_name(t, index_age), t)
        good = dict(GOOD["meta"], made_at=times[0], version=bank_backup.version_name(times[0], index_age))
        cases = broken("meta") + [good, dict(good, version=good["version"][:-1] + "0"),
                                  dict(good, made_at=times[0] + 1), {k: v for k, v in good.items() if k != "version"}]
        page = self.rules({"meta": cases})["meta"]
        names = self.rules_names([c.get("made_at") if isinstance(c, dict) and isinstance(c.get("made_at"), (int, float))
                                  and not isinstance(c.get("made_at"), bool) else 0 for c in cases], digest)
        for case, problems, name in zip(cases, page, names):
            page_ok = not problems and isinstance(case, dict) and name == case.get("version")
            meta, bad = bank_backup.meta_problems(json.dumps(case).encode(), {"index.jsonl.age": index_age})
            with self.subTest(case=case):
                self.assertEqual(page_ok, meta is not None, (problems, bad))

    def rules_names(self, times: list, digest: str) -> list:
        node = shutil.which("node")
        page = bank_backup.PAGE.read_text(encoding="utf-8")
        block = page.split("// <rules>", 1)[1].split("\n", 1)[1].split("// </rules>", 1)[0]
        js = block + "\nprocess.stdout.write(JSON.stringify(" + json.dumps(times) + ".map(t => RULES.versionName(t, " + \
            json.dumps(digest) + "))));"
        run = subprocess.run([node, "-e", js], capture_output=True, text=True, timeout=60)
        self.assertEqual(run.returncode, 0, run.stderr)
        return json.loads(run.stdout)

    def test_the_page_never_passes_a_structure_it_did_not_check(self):
        page = bank_backup.PAGE.read_text(encoding="utf-8")
        for use in ("RULES.meta(meta)", "RULES.check(check)", "RULES.manifest(manifest)", "RULES.record(r)",
                    "RULES.offline(o)", "RULES.trust(o)", "CHECK ya MANIFEST jaanch mein shaamil nahi ho saki",
                    "RULES.versionName(meta.made_at"):
            self.assertIn(use, page)

    def test_the_machine_refuses_a_bank_that_does_not_hold(self):
        index = INDEX.encode()
        good = {"schema": "bie.data-bank-manifest/2", "sha256": hashlib.sha256(index).hexdigest(), "records": 5}
        self.assertEqual(bank_backup.check_bank({"index.jsonl": index, "MANIFEST.json": json.dumps(good).encode()}), 5)
        for manifest in (None, [], "x", {}, dict(good, sha256="0" * 64), dict(good, records="5"), dict(good, records=4),
                         {k: v for k, v in good.items() if k != "records"}, dict(good, schema="x"),
                         dict(good, bytes=1)):
            with self.subTest(manifest=manifest), self.assertRaises(bank_backup.BackupError):
                bank_backup.check_bank({"index.jsonl": index, "MANIFEST.json": json.dumps(manifest).encode()})
        for idx in (b"", b"null\n", INDEX.encode() + b"[]\n", b'{"id": "x"}\n', b"not json\n"):
            m = dict(good, sha256=hashlib.sha256(idx).hexdigest(), records=max(1, idx.count(b"\n")))
            with self.subTest(index=idx[:20]), self.assertRaises(bank_backup.BackupError):
                bank_backup.check_bank({"index.jsonl": idx, "MANIFEST.json": json.dumps(m).encode()})

    def test_a_broken_ledger_line_stops_verification(self):
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d)
            home = home_with(tmp, [{"name": "usb", "kind": "folder", "path": str(tmp / "usb")}], LOCK)
            for line in ("null", "[]", '{"version": "v1"}', "not json"):
                (home / "backup" / "ledger.jsonl").write_text(line + "\n", encoding="utf-8")
                with self.subTest(line=line):
                    got = bank_backup.verify(home, tmp / "out")
                    self.assertEqual(got["status"], "failed")
                    self.assertIn("ledger line 1", got["error"])


class VerifyStates(unittest.TestCase):
    """Astra (17 December 2026): verify must tell unconfigured, empty, unverified, incomplete, failed and verified
    apart, comparing the ledger and every place in both directions; an unknown version is kept, never trusted."""

    V1, V2 = "20261217T000001Z-0123456789ab", "20261217T000000Z-0123456789ab"

    def place(self, tmp: Path, targets: list, ledger: list, dirs: dict) -> dict:
        home = home_with(tmp, targets, LOCK)
        (home / "backup" / "ledger.jsonl").write_text("".join(json.dumps(x) + "\n" for x in ledger), encoding="utf-8")
        for where, versions in dirs.items():
            for v, files in versions.items():
                d = tmp / where / "versions" / v
                d.mkdir(parents=True, exist_ok=True)
                for n, b in files.items():
                    (d / n).write_bytes(b)
        return bank_backup.verify(home, None)

    def files(self, tag: str = "") -> dict:
        return {n: (n + tag).encode() for n in bank_backup.SEALED + bank_backup.PLAIN}

    def line(self, v: str, files: dict, places: list) -> dict:
        return {"version": v, "made_at": 1797480000.0, "places": places, "index_sha256": "a" * 64,
                "files": {n: bank_backup.sha(b) for n, b in files.items()}}

    def test_every_state_is_told_apart(self):
        good = self.files()
        cases = {
            "unconfigured": ([], [], {}),
            "empty": ([("usb",)], [], {}),
            "unverified": ([("usb",)], [], {"usb": {self.V2: {"dummy.txt": b"x"}}}),          # a stray folder
            "unverified+": ([("usb",)], [self.line(self.V1, good, ["usb"])],
                            {"usb": {self.V1: good, self.V2: {"dummy.txt": b"x"}}}),          # known + unknown
            "failed": ([("usb",)], [self.line(self.V1, good, ["usb"])], {"usb": {self.V1: self.files("!")}}),
            "missing": ([("usb",)], [self.line(self.V1, good, ["usb"])], {}),
            "incomplete": ([("usb",), ("disk",)], [self.line(self.V1, good, ["usb"])], {"usb": {self.V1: good}}),
            "ok": ([("usb",), ("disk",)], [self.line(self.V1, good, ["usb", "disk"])],
                   {"usb": {self.V1: good}, "disk": {self.V1: good}}),
        }
        want = {"unconfigured": "unconfigured", "empty": "empty", "unverified": "unverified", "unverified+": "unverified",
                "failed": "failed", "missing": "failed", "incomplete": "incomplete", "ok": "ok"}
        for name, (targets, ledger, dirs) in cases.items():
            with self.subTest(case=name), tempfile.TemporaryDirectory() as d:
                tmp = Path(d)
                tg = [{"name": t[0], "kind": "folder", "path": str(tmp / t[0])} for t in targets]
                got = self.place(tmp, tg, ledger, dirs)
                self.assertEqual(got["status"], want[name], got)
                self.assertEqual(got["verified"], name == "ok")
                if name == "unverified+":
                    self.assertEqual(got["places"]["usb"]["verified"], [self.V1])
                    self.assertEqual(got["places"]["usb"]["unknown"], [self.V2])
                    self.assertTrue((tmp / "usb" / "versions" / self.V2).exists())     # kept, never deleted
                if name == "missing":
                    self.assertEqual(got["places"]["usb"]["missing"], [self.V1])
                if name == "failed":
                    self.assertEqual(got["places"]["usb"]["changed"], [self.V1])

    def test_only_ok_and_empty_end_well_for_the_job(self):
        source = (ROOT / "tools" / "bank_backup.py").read_text(encoding="utf-8")
        self.assertIn('return 0 if got["status"] in ("ok", "empty") else 1', source)
        self.assertIn('"verified", "verified_versions", "verification", "scope"',
                      (ROOT / "tools" / "codex_vm.py").read_text(encoding="utf-8"))

    def test_the_setup_stops_before_the_deploy_key_on_any_error(self):
        script = (ROOT / "deployment" / "codex-vm" / "bie-vault-setup").read_text(encoding="utf-8")
        stop, ask = script.index('if [ "$STATUS" != "ok" ]; then'), script.index("Deploy keys -> Add deploy key")
        self.assertLess(stop, ask)
        self.assertIn("exit 1", script[stop:ask])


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

    def test_the_release_is_whole_and_its_policy_never_weakens(self):
        """Astra (18 December 2026): a page change left the CSP hash of its second script behind; the browser blocked it.
        The release (tools/vault/release.py) derives the script hashes, the page's fingerprint and the setup pins from
        the exact shipped bytes, and refuses a weaker policy."""
        sys.path.insert(0, str(ROOT / "tools" / "vault"))
        import release
        self.assertEqual(release.stale(), [])
        page = release.PAGE.read_text(encoding="utf-8")
        self.assertEqual(release.problems(page), [])
        self.assertEqual(release.with_hashes(page), page)                  # nothing left to recompute
        changed = page.replace("function versionName(", "function versionName2(", 1)
        self.assertTrue(any("is not in script-src" in p for p in release.problems(changed)))
        self.assertEqual(release.problems(release.with_hashes(changed)), [])
        csp = release.META.search(page).group(2)
        weaker = {
            "unsafe-inline": page.replace(csp, csp.replace("script-src ", "script-src 'unsafe-inline' ")),
            "connect": page.replace(csp, csp.replace("connect-src 'none'", "connect-src *")),
            "no default": page.replace(csp, csp.replace("default-src 'none'; ", "")),
            "external": page.replace("<script>", '<script src="x.js"></script><script>', 1),
        }
        for name, html in weaker.items():
            with self.subTest(case=name):
                self.assertTrue(release.problems(release.with_hashes(html)), name)
        self.assertIn("tests/vault/test_vault_page_browser.py", __import__("run_task044_tests").NEW)
        lane = (ROOT / ".github" / "workflows" / "task038-live-ai.yml").read_text(encoding="utf-8")
        self.assertIn("python -m playwright install chromium", lane)

    def test_the_published_fingerprint_is_the_files_own(self):
        line = (ROOT / "tools" / "vault" / "SHA256SUMS").read_text().split()
        self.assertEqual(line[0], hashlib.sha256(bank_backup.PAGE.read_bytes()).hexdigest())
        self.assertEqual(line[1], "restore.html")

    def test_githubs_published_host_key_has_the_pinned_fingerprint(self):
        github = "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOMqqnkVzrm0SdG6UOoqKLsabgH5C9okWi0dh2l9GKJl"
        self.assertIn(bank_backup.fingerprint(github), bank_backup.HOST_FINGERPRINTS["github.com"])


if __name__ == "__main__":
    unittest.main()
