"""The VM's saving step adds a run to a branch without bringing the branch's old files down (27 December 2026)."""
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import codex_vm  # noqa: E402

BRANCH = "results"


def git(*args, cwd):
    env = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t", GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@t")
    return subprocess.run(["git", *args], cwd=cwd, env=env, capture_output=True, text=True, check=True).stdout


class Push(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.addCleanup(self.tmp.cleanup)
        self.bare = self.root / "remote.git"
        git("init", "-q", "--bare", str(self.bare), cwd=self.root)
        git("config", "uploadpack.allowFilter", "true", cwd=self.bare)
        git("config", "uploadpack.allowAnySHA1InWant", "true", cwd=self.bare)
        seed = self.root / "seed"
        (seed / "runs/old").mkdir(parents=True)
        (seed / "runs/old/film.bin").write_bytes(os.urandom(300_000))
        (seed / "runs/again").mkdir()
        (seed / "runs/again/stale.txt").write_text("from the run before", encoding="utf-8")
        git("init", "-q", cwd=seed)
        git("add", "-A", cwd=seed)
        git("commit", "-q", "-m", "seed", cwd=seed)
        git("push", "-q", str(self.bare), f"HEAD:refs/heads/{BRANCH}", cwd=seed)
        self.rep = codex_vm.Repo(self.bare.as_uri(), self.root / "state")
        self.out = self.root / "out"
        (self.out / "pictures").mkdir(parents=True)
        (self.out / "SUMMARY.json").write_text('{"status": "ok"}', encoding="utf-8")
        (self.out / "pictures/a b.png").write_bytes(b"\x89PNG\r\n\x00\xff")

    def names(self, branch=BRANCH):
        return git("ls-tree", "-r", "--name-only", "-z", branch, cwd=self.bare).split("\0")[:-1]

    def test_a_run_is_added_and_the_rest_stays(self):
        self.rep.commit_files(BRANCH, {"runs/new": self.out}, "VM job new")
        self.assertEqual(self.names(), ["runs/again/stale.txt", "runs/new/SUMMARY.json", "runs/new/pictures/a b.png", "runs/old/film.bin"])
        raw = subprocess.run(["git", "show", f"{BRANCH}:runs/new/pictures/a b.png"], cwd=self.bare, capture_output=True, check=True).stdout
        self.assertEqual(raw, b"\x89PNG\r\n\x00\xff")
        self.assertEqual(git("log", "--format=%s", BRANCH, cwd=self.bare).split("\n")[:2], ["VM job new", "seed"])
        git("fsck", "--full", "--strict", cwd=self.bare)

    def test_a_run_made_again_replaces_its_folder(self):
        self.rep.commit_files(BRANCH, {"runs/again": self.out}, "VM job again")
        self.assertNotIn("runs/again/stale.txt", self.names())
        self.assertIn("runs/again/SUMMARY.json", self.names())

    def test_one_text_file_and_a_branch_that_is_not_there_yet(self):
        self.rep.commit_files(BRANCH, {"jobs/x.result.json": "{}\n"}, "result")
        self.assertEqual(git("show", f"{BRANCH}:jobs/x.result.json", cwd=self.bare), "{}\n")
        self.rep.commit_files("fresh", {"runs/new": self.out}, "first")
        self.assertEqual(self.names("fresh"), ["runs/new/SUMMARY.json", "runs/new/pictures/a b.png"])

    def test_the_old_files_do_not_come_down(self):
        old, seen = git("rev-parse", f"{BRANCH}:runs/old/film.bin", cwd=self.bare).strip(), []
        real = codex_vm.Repo.git

        def spy(rep, *args, cwd=None, check=True):
            if args[0] == "push":
                seen.append(subprocess.run(["git", "cat-file", "--batch-all-objects", "--batch-check=%(objectname)"], cwd=cwd,
                                           capture_output=True, text=True, check=True).stdout.split())
            return real(rep, *args, cwd=cwd, check=check)
        with mock.patch.object(codex_vm.Repo, "git", spy):
            self.rep.commit_files(BRANCH, {"runs/new": self.out}, "VM job new")
        self.assertTrue(seen and seen[0])
        self.assertNotIn(old, seen[0])

    def test_someone_else_pushed_first(self):
        real, state = codex_vm.Repo.git, {"n": 0}

        def race(rep, *args, cwd=None, check=True):
            if args[0] == "push" and not state["n"]:
                state["n"] = 1
                codex_vm.Repo(rep.url, self.root / "other").commit_files(BRANCH, {"runs/other/a.txt": "theirs"}, "theirs")
            return real(rep, *args, cwd=cwd, check=check)
        with mock.patch.object(codex_vm.Repo, "git", race), mock.patch.object(codex_vm.time, "sleep"):
            self.rep.commit_files(BRANCH, {"runs/new": self.out}, "ours")
        self.assertIn("runs/other/a.txt", self.names())
        self.assertIn("runs/new/SUMMARY.json", self.names())


if __name__ == "__main__":
    unittest.main()
