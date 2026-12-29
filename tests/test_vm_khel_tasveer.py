"""The studio step of the games that need a picture of their own (tools/vm_khel_tasveer.py): Codex is a plain object here, and so are the eyes."""
import json
import sys
import tempfile
import types
import unittest
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
for p in (str(ROOT), str(ROOT / "tools")):
    if p not in sys.path:
        sys.path.insert(0, p)
import codex_vm  # noqa: E402
import vm_khel_tasveer as vk  # noqa: E402

RASSI = json.loads((ROOT / "bie/brain/khel/jaal_namuna.json").read_text(encoding="utf-8"))


class Client:
    def __init__(self, places):
        self.places, self.orders, self.asked = places, [], []

    def generate_image(self, prompt, target, reference=None):
        self.orders.append(prompt)
        Image.new("RGB", (320, 180), (190, 180, 160)).save(target)

    def chat(self, *, model, messages, schema=None):
        self.asked.append(messages[0]["content"][0]["text"])
        return {"content": json.dumps({"places": self.places})}


class TheStep(unittest.TestCase):
    def go(self, client, reports):
        with tempfile.TemporaryDirectory() as tmp:
            run, out, summary = Path(tmp) / "run", Path(tmp) / "out", {}
            run.mkdir()
            out.mkdir()
            (run / "khel-jaal.json").write_text(json.dumps({"khel": [{"parchi": RASSI}]}), encoding="utf-8")
            vk.run(types.SimpleNamespace(from_run=str(run)), client, "m", out, summary, look=lambda: reports.pop(0))
            return summary, json.loads((out / "at.json").read_text(encoding="utf-8")), sorted(p.name for p in (out / "pictures").iterdir())

    def test_a_picture_is_drawn_pointed_at_and_drawn_once_more_with_the_reason(self):
        client = Client([{"name": "Haath", "seen": True, "x": 9.04, "y": 52}, {"name": "Khamba", "seen": False, "x": 0, "y": 0}, {"name": "Billi", "seen": True, "x": 5, "y": 5}])
        bad, good = ({"khel": [{"id": "jaal-1", "bana": b, "problems": [] if b else ["Khamba: not found on the picture's map"]}], "bane": int(b)} for b in (False, True))
        summary, at, files = self.go(client, [bad, good])
        self.assertEqual((summary["status"], summary["bane"], summary["pictures"]), ("ok", 1, 2))
        self.assertEqual(at, {"jaal-1": {"Haath": [9.0, 52.0]}})                    # a name nobody asked for is not taken, nor one not seen
        self.assertEqual(files, ["jaal-1.pehli.png", "jaal-1.png"])
        self.assertIn("COULD NOT BE USED: Khamba: not found", client.orders[1])
        self.assertNotIn("COULD NOT", client.orders[0])
        self.assertIn("- Khamba: a thick plain wooden post", client.asked[0])
        summary, _, _ = self.go(client, [bad, bad])
        self.assertEqual((summary["status"], summary["pictures"]), ("needs_fix", 2))

    def test_a_tables_kinds_are_ordered_four_to_a_picture_and_only_the_wrong_one_again(self):
        table = json.loads((ROOT / "bie/brain/khel/pehchaan_namuna.json").read_text(encoding="utf-8"))
        table["samooh"].append(dict(table["samooh"][0], id="paanch", naam="Paanch", roop="a fifth heap"))
        client = Client([{"name": "Cheeni", "seen": True, "x": 25, "y": 25}])
        with tempfile.TemporaryDirectory() as tmp:
            run, out, summary = Path(tmp) / "run", Path(tmp) / "out", {}
            run.mkdir()
            out.mkdir()
            (run / "khel-pehchaan.json").write_text(json.dumps({"khel": [{"parchi": table}]}), encoding="utf-8")
            reports = [{"khel": [{"id": "pehchaan-1", "bana": False, "problems": ["the top right quarter does not show salt"], "phir": ["pehchaan-1-1"]}], "bane": 0}, {"khel": [{"id": "pehchaan-1", "bana": True, "problems": []}], "bane": 1}]
            vk.run(types.SimpleNamespace(from_run=str(run)), client, "m", out, summary, look=lambda: reports.pop(0))
        self.assertEqual((summary["status"], summary["pictures"], [o["id"] for o in summary["orders"]]), ("ok", 3, ["pehchaan-1-1", "pehchaan-1-2", "pehchaan-1-1"]))
        self.assertIn("top right quarter does not show salt", client.orders[2])
        self.assertIn("- Namak: a small heap of white table salt", client.asked[0])

    def test_a_walkers_puppet_and_grounds_are_drawn_once_and_not_pointed_at(self):
        body = json.loads((ROOT / "bie/brain/khel/sharir_namuna.json").read_text(encoding="utf-8"))
        client = Client([])
        with tempfile.TemporaryDirectory() as tmp:
            run, out, summary = Path(tmp) / "run", Path(tmp) / "out", {}
            run.mkdir()
            out.mkdir()
            (run / "khel-sharir.json").write_text(json.dumps({"khel": [{"parchi": body}, {"parchi": body}]}), encoding="utf-8")
            reports = [{"khel": [{"id": "sharir-1", "bana": False, "problems": ["putla:ladka: pair: too small in its box"], "phir": ["putla-ladka"]}], "bane": 1, "slips": 2}, {"khel": [{"id": "sharir-1", "bana": True, "problems": []}], "bane": 2, "slips": 2}]
            vk.run(types.SimpleNamespace(from_run=str(run)), client, "m", out, summary, look=lambda: reports.pop(0))
        self.assertEqual([o["id"] for o in summary["orders"]], ["putla-ladka", "zameen-sookhi-sadak", "zameen-bilkul-chikni-barf", "putla-ladka"])
        self.assertEqual((client.asked, summary["status"], summary["slips"], summary["bane"]), ([], "ok", 2, 2))
        self.assertIn("too small in its box", client.orders[3])

    def test_a_run_without_such_a_slip_says_so(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaisesRegex(RuntimeError, "no slip that asks for a picture"):
                vk.run(types.SimpleNamespace(from_run=tmp), Client([]), "m", Path(tmp) / "out", {})

    def test_the_job_needs_its_run_and_carries_nothing_new(self):
        job = {"job": "bie.vm-job/1", "id": "t-tasveer", "section": "studio", "stage": "tasveer", "maker": "codex", "max_inr": 1}
        with self.assertRaisesRegex(codex_vm.JobError, "from_run"):
            codex_vm.validate(job)
        got = codex_vm.validate(dict(job, from_run="https://raw.githubusercontent.com/SEENAV01/Enterprise-bie/blindtest-results/runs/x"))
        self.assertEqual(got["stage"], "tasveer")
        with self.assertRaises(codex_vm.JobError):
            codex_vm.validate(dict(job, maker="claude", from_run="https://raw.githubusercontent.com/SEENAV01/Enterprise-bie/blindtest-results/runs/x"))


if __name__ == "__main__":
    unittest.main()
