"""A stage tags job may name an earlier run of the same stage in ``chhaya``: that filling is mended, not written again."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import codex_vm  # noqa: E402

RUN = "https://raw.githubusercontent.com/SEENAV01/Enterprise-bie/blindtest-results/runs/"


def job(**new):
    return dict({"job": codex_vm.JOB_SCHEMA, "id": "x-1", "section": "studio", "stage": "tags", "maker": "claude", "videos": "h2-2",
                 "from_run": RUN + "vm-script", "max_inr": 1}, **new)


class PuranaForm(unittest.TestCase):
    def test_tags_may_name_an_earlier_filling_and_the_address_reaches_the_stage(self):
        ready = codex_vm.validate(job(chhaya=RUN + "vm-form"))
        cmd = codex_vm.argv(ready, Path("/tmp/out"))
        self.assertEqual(cmd[cmd.index("--chhaya") + 1], RUN + "vm-form")
        self.assertNotIn("--chhaya", codex_vm.argv(codex_vm.validate(job()), Path("/tmp/out")))

    def test_no_other_stage_and_no_other_kind_of_address(self):
        for bad in (job(stage="script", chhaya=RUN + "vm-form", videos=""), job(chhaya="/etc/passwd"), job(chhaya="http://a.b/c")):
            with self.assertRaises(codex_vm.JobError):
                codex_vm.validate(bad)


if __name__ == "__main__":
    unittest.main()
