"""The studio step of the games that need a picture of their own (tools/vm_khel_tasveer.py): Codex is a plain object here, and so are the eyes."""
import json
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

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

    def test_a_row_of_pieces_is_pointed_at_piece_by_piece(self):
        client = Client([{"name": "Haath", "seen": True, "x": 9, "y": 52, "more": [{"x": 14.04, "y": 52}, {"x": 140, "y": 5}, {"x": 9, "y": 52}]}, {"name": "Khamba", "seen": True, "x": 90, "y": 50, "more": []}])
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "a.png"
            Image.new("RGB", (32, 18)).save(path)
            self.assertEqual(vk.point(client, "m", path, {"Haath": "", "Khamba": ""}), {"Haath": [[9.0, 52.0], [14.0, 52.0]], "Khamba": [90.0, 50.0]})

    def test_a_box_goes_with_the_point_of_a_thing_that_has_a_body(self):
        client = Client([{"name": "Bhatti", "seen": True, "x": 20, "y": 50, "more": [], "box": [8, 30, 33.04, 76]}, {"name": "Aangan", "seen": True, "x": 50, "y": 90, "more": [], "box": []},
                         {"name": "Moti", "seen": True, "x": 40, "y": 40, "more": [{"x": 45, "y": 40}], "box": [38, 38, 47, 42]}, {"name": "Chhat", "seen": True, "x": 70, "y": 10, "more": [], "box": [10, 5, 60, 20]}])
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "a.png"
            Image.new("RGB", (32, 18)).save(path)
            got = vk.point(client, "m", path, {"Bhatti": "", "Aangan": "", "Moti": "", "Chhat": ""})
        self.assertEqual(got["#dibbe"], {"Bhatti": [8.0, 30.0, 33.0, 76.0]})      # not of a ground, not of a row, not one its own point lies outside of

    def test_a_picture_drawn_before_is_only_looked_at_again(self):
        client = Client([{"name": "Haath", "seen": True, "x": 9, "y": 52}])
        with tempfile.TemporaryDirectory() as tmp:
            run, out, summary = Path(tmp) / "run", Path(tmp) / "out", {}
            (run / "slips").mkdir(parents=True)
            (run / "pictures").mkdir()
            out.mkdir()
            (run / "slips" / "khel-jaal.json").write_text(json.dumps({"khel": [{"parchi": RASSI}]}), encoding="utf-8")
            Image.new("RGB", (320, 180), (1, 2, 3)).save(run / "pictures" / "jaal-1.png")
            vk.run(types.SimpleNamespace(from_run=str(run)), client, "m", out, summary, look=lambda: {"khel": [{"id": "jaal-1", "bana": True, "problems": []}], "bane": 1})
            self.assertEqual((out / "pictures" / "jaal-1.png").read_bytes(), (run / "pictures" / "jaal-1.png").read_bytes())
        self.assertEqual((client.orders, summary["pictures"], summary["orders"][0]["kept"], len(client.asked)), ([], 0, True, 2))      # (the post was not seen: it is looked for once more, and nothing is drawn)

    def test_the_better_of_two_drawings_stays(self):
        """Job bi7-f: the first picture lacked one place, the second had its round open in two; the second was kept because it came last."""
        client = Client([{"name": "Haath", "seen": True, "x": 9, "y": 52}])
        with tempfile.TemporaryDirectory() as tmp:
            run, out, summary, said = Path(tmp) / "run", Path(tmp) / "out", {}, []
            (run / "slips").mkdir(parents=True)
            (run / "pictures").mkdir()
            out.mkdir()
            (run / "slips" / "khel-jaal.json").write_text(json.dumps({"khel": [{"parchi": RASSI}]}), encoding="utf-8")
            Image.new("RGB", (320, 180), (1, 2, 3)).save(run / "pictures" / "jaal-1.png")
            was = (run / "pictures" / "jaal-1.png").read_bytes()

            def look():
                said.append((out / "pictures" / "jaal-1.png").read_bytes() == was)
                return {"khel": [{"id": "jaal-1", "bana": False, "problems": ["one is missing"] if said[-1] else ["one is missing", "two do not touch"]}], "bane": 0}
            vk.run(types.SimpleNamespace(from_run=str(run)), client, "m", out, summary, look=look)
            self.assertEqual((out / "pictures" / "jaal-1.png").read_bytes(), was)
            self.assertTrue((out / "pictures" / "jaal-1.doosri.png").exists())
        self.assertEqual((said, summary["problems"], len(client.orders)), ([True, False, True, False, True], ["jaal-1: one is missing"], 2))      # (a picture kept from an earlier run is no drawing: two may follow it)
        self.assertIn("wapas", summary["orders"][-1])

    def test_what_one_look_missed_is_looked_for_before_a_picture_is_drawn_anew(self):
        """Job bi7-e: ten of eleven places were right, the way out at the edge had been overlooked, and the picture would have been thrown away."""
        order = "OPEN PLACES:\n- Bahar: an opening to the outside (room for 3)\nPARTS:\n- Darwaza: a small door; it stands between and touches Tokri and Bahar\n- Haath: a hand; it stands between and touches Tokri"
        looks = [[{"name": "Tokri", "seen": True, "x": 30, "y": 40}, {"name": "Darwaza", "seen": True, "x": 80, "y": 50, "box": [75, 40, 85, 60]}, {"name": "Bahar", "seen": False, "x": 0, "y": 0}], [{"name": "Bahar", "seen": True, "x": 96, "y": 55}]]
        client = Client(None)
        client.chat = lambda *, model, messages, schema=None: client.asked.append(messages[0]["content"][0]["text"]) or {"content": json.dumps({"places": looks[len(client.asked) - 1]})}
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "p.png"
            Image.new("RGB", (32, 18)).save(path)
            names = {"Tokri": "a basket", "Darwaza": "a small door", "Bahar": "an opening to the outside"}
            first = vk.point(client, "m", path, names)
            at = vk.phir_dekho(client, "m", path, names, order, first)
            self.assertEqual((at["Bahar"], at["Tokri"], at["#dibbe"]), ([96.0, 55.0], [30.0, 40.0], {"Darwaza": [75.0, 40.0, 85.0, 60.0]}))
            self.assertIn("here beside: Darwaza", client.asked[1])
            self.assertNotIn("- Tokri", client.asked[1])
            self.assertEqual(vk.phir_dekho(client, "m", path, names, order, at), at)              # all there: nobody is asked
            self.assertEqual(vk.phir_dekho(client, "m", path, {**names, "a": "", "b": "", "c": ""}, order, at), at)      # and when much is missing it is the picture
        self.assertEqual(len(client.asked), 2)

    def test_the_eyes_are_told_where_the_cutters_model_lies(self):
        """Job bi2-d: they were not, and every outline was grown from one colour (job k15 had the same fault in the film's eyes)."""
        seen = {}
        def run(cmd, **kw):
            seen.update(kw)
            (Path(cmd[4]) / "khel-tasveer.json").write_text("{}", encoding="utf-8")
            return types.SimpleNamespace(returncode=0, stderr="", stdout="")
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(vk.subprocess, "run", run):
            vk.eyes("python", Path(tmp), Path(tmp), Path(tmp), Path(tmp) / "at.json")
        self.assertTrue(seen["env"]["HF_HOME"].endswith("parts-models"))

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



class TheSidesOfTheRing(unittest.TestCase):
    """The form says where each body of a cycle stands, and the order for its picture says so too; a picture that is drawn already keeps its order (NIYAM TG-144)."""
    def test_they_are_written_into_the_slip_before_the_order(self):
        from tests.test_gol_jamaav import JAR
        line, layout = "Mez se jar uthta hai.", "Dukaan mein gol chakkar: upar mez, daayein pilane wala, neeche tokri"
        with tempfile.TemporaryDirectory() as tmp:
            out, source = Path(tmp), Path(tmp) / "slips"
            source.mkdir()
            write = lambda at, x: at.write_text(x if isinstance(x, str) else json.dumps(x, ensure_ascii=False), encoding="utf-8")
            write(out / "chhaya.json", {"films": {"f-a": {"lines": [line], "tags": {"duniya": [{"naam": "Dairy", "scale": "roz", "jagahen": ["mez"], "cheezon_ki_jagah": layout}], "lines": [{"n": 1, "duniya": "Dairy"}]}}}})
            write(source / "soch.json", {"films": {"f-a": {"lines": [{"n": 1, "pal": []}]}}})
            write(source / "lines.md", "== f-a: naam\n\n1. [p1] " + line + "\n")
            slips = {"khel": [{"parchi": {**JAR, "point": "p1"}}]}
            write(source / "khel-dhaara.json", slips)
            with mock.patch.object(vk, "drawn_before", return_value=b"drawn"):
                self.assertEqual(vk.taraf("run", source, out), {})
                self.assertEqual(json.loads((source / "khel-dhaara.json").read_text(encoding="utf-8")), slips)
            with mock.patch.object(vk, "drawn_before", return_value=None):
                self.assertEqual(vk.taraf("run", source, out), {"dhaara-1": 3})
            self.assertEqual(json.loads((source / "khel-dhaara.json").read_text(encoding="utf-8"))["khel"][0]["parchi"]["disha"], {"mez": "upar", "Pilane wala": "daayein", "tokri": "neeche"})
            (out / "chhaya.json").unlink()
            with mock.patch.object(vk, "drawn_before", return_value=None):
                self.assertEqual(vk.taraf("run", source, out), {})                 # a run with no form has no layout to go by


if __name__ == "__main__":
    unittest.main()
