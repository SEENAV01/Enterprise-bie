"""The slip of a process, its model and its game (bie/brain/dhaara_parchi.py, dhaara_khel.py). The example is our own mill, on a picture of
plain shapes; no lesson of BIE's and no answer of another AI's bank stands here."""
import json
import re
import shutil
import subprocess
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path

from bie.brain import dhaara_drishya as dd
from bie.brain import dhaara_khel as dk
from bie.brain import dhaara_parchi as dp
from bie.brain.saancha import dhaara


def _box(x0, y0, x1, y1):
    return {"poly": [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]}


WORLD = {"picture": "chakki", "at": {"Godaam": [12, 50], "Chakki": [26, 50], "Aangan": [40, 50], "Phaatak": [54, 50], "Dukaan": [68, 50], "Khidki": [82, 50], "Gali": [92, 50]},
         "areas": {"Godaam": _box(2, 20, 22, 90), "Chakki": _box(22, 40, 30, 60), "Aangan": _box(30, 20, 50, 90), "Phaatak": _box(50, 40, 58, 60), "Dukaan": _box(58, 20, 78, 90), "Khidki": _box(78, 40, 85, 60), "Gali": _box(85, 20, 98, 90)}}
PARCHI = {"schema": dp.SCHEMA, "point": "mill", "naam": "Aata kaise pahunchta hai", "cheez": {"gehu": {"nishan": "g", "rang": "gold"}, "aata": {"nishan": "a", "rang": "white"}},
          "jagah": {"godaam": {"naam": "Godaam", "kahan": "Godaam", "hai": {"gehu": 14}}, "aangan": {"naam": "Aangan", "kahan": "Aangan", "seat": {"aata": 3}},
                    "dukaan": {"naam": "Dukaan", "kahan": "Dukaan", "seat": {"aata": 3}}, "gali": {"naam": "Gali", "kahan": "Gali", "hai": {"aata": 0}}},
          "hisse": [{"naam": "Chakki", "kahan": "Chakki", "leta": {"gehu@godaam": 1}, "deta": {"aata@aangan": 1}, "srot": "ours"},
                    {"naam": "Phaatak", "kahan": "Phaatak", "leta": {"aata@aangan": 1}, "deta": {"aata@dukaan": 1}, "srot": "ours"},
                    {"naam": "Khidki", "kahan": "Khidki", "leta": {"aata@dukaan": 1}, "deta": {"aata@gali": 1}, "srot": "ours"}],
          "sach": [{"kya": "aata@gali", "hota": "badhta", "srot": "ours"}, {"kya": "gehu@godaam", "hota": "ghatta", "srot": "ours"}],
          "ruke": [{"band": "Chakki", "ruka": ["Phaatak", "Khidki"], "srot": "ours"}]}


class ASlipBecomesARun(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model, cls.dikhao = dp.banao(PARCHI, WORLD)

    def test_the_model_stands_and_the_store_is_mostly_used(self):
        self.assertEqual(dhaara.jaanch(self.model), [])
        run = dhaara.chalao(self.model)
        left = run.par("q1", dp.T) / 14
        self.assertTrue(dp.BACHE[0] <= left <= dp.BACHE[1] + 0.05, left)
        self.assertTrue(all(z["k2"] >= -1e-6 and abs(z["q2"] + z["k2"] - 3) < 1e-6 for z, _, _ in run.pal))      # never more than its seats

    def test_no_number_of_time_or_speed_may_be_written(self):
        self.assertFalse(dhaara.likh_sakte(self.model, {"kitna": "q1", "t": 10}))
        self.assertFalse(dhaara.likh_sakte(self.model, {"tezi": "q1", "t": 10}))

    def test_a_jam_goes_back_up_the_chain(self):
        self.assertEqual(set(dd.kaun_ruka(self.model, "f3")["ruka"]), {"f1", "f2"})
        self.assertIn("khaali Aangan chahiye", dk.kyun(self.model, self.dikhao, "f3", "f1"))
        self.assertIn("Pehle thoda chala", dk.kyun(self.model, self.dikhao, "f3", "f1"))
        self.assertIn("jo band hai", dk.kyun(self.model, self.dikhao, "f3", "f2"))

    def test_one_that_opens_only_when_another_is_few(self):
        slip = deepcopy(PARCHI)
        slip["hisse"][1]["kab"] = {"kya": "aata@dukaan", "se": "<", "itna": 2}
        model, dikhao = dp.banao(slip, WORLD)
        self.assertTrue(all(z["q3"] < 2.6 for z, _, _ in dhaara.chalao(model).pal))
        self.assertIn("tabhi chalta hai jab aata (Dukaan) kam ho", dk.kyun(model, dikhao, "f3", "f2"))


class ASlipThatIsWrong(unittest.TestCase):
    def says(self, change, words):
        slip = deepcopy(PARCHI)
        change(slip)
        with self.assertRaises(dp.ParchiError) as got:
            dp.banao(slip, WORLD)
        self.assertRegex(str(got.exception), words)

    def test_it_is_told_in_its_own_words(self):
        self.says(lambda p: p["hisse"][0]["deta"].update({"aata@gali": 1}) or p["hisse"][0].pop("srot"), "srot")
        self.says(lambda p: p["hisse"][0].update(deta={"chokar@aangan": 1}), "'chokar' is not in cheez")
        self.says(lambda p: p["hisse"][0].update(deta={"gehu@gali": 1}), "gali does not say that gehu can be there")
        self.says(lambda p: p["sach"].append({"kya": "gehu@godaam", "hota": "badhta", "srot": "line 4"}), r"gehu@godaam should have grown \(line 4\)")
        self.says(lambda p: p["ruke"].append({"band": "Khidki", "chala": ["Chakki"], "srot": "x"}), "the book says Chakki goes on when Khidki is shut")
        self.says(lambda p: p.pop("sach"), "a slip that says nothing cannot be caught")

    def test_atoms_and_charge_are_weighed(self):
        slip = deepcopy(PARCHI)
        slip["jagah"]["aangan"]["seat"]["aata"] = slip["jagah"]["dukaan"]["seat"]["aata"] = 9      # carriers that hold nearly all: the last part's jam is not felt in time, so it is not asked who stops
        self.assertEqual([k["band"] for k in dp.khel(slip, WORLD)["kadam"] if k["kism"] == "rukega"], ["f1"])
        slip = {"hisse": [{"naam": "x", "leta": {"H₂O@a": 1}, "deta": {"H⁺@a": 4, "e⁻@b": 4}}]}
        self.assertRegex(dp.santulan(slip)[0], "O: 1 on the left, 0 on the right")
        slip["hisse"][0].update(leta={"H₂O@a": 2}, deta={"H⁺@a": 4, "e⁻@b": 4, "O₂@c": 1})
        self.assertEqual(dp.santulan(slip), [])


class TheGame(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.game = dp.khel(PARCHI, WORLD)

    def test_every_answer_is_the_runs_own(self):
        model, _ = dp.banao(PARCHI, WORLD)
        kinds = [k["kism"] for k in self.game["kadam"]]
        self.assertEqual(kinds[0], "dekho")
        self.assertIn("rukega", kinds)
        self.assertGreaterEqual(kinds.count("pakdo"), 2)
        for k in self.game["kadam"]:
            if k["kism"] == "rukega":
                self.assertEqual(set(k["sahi"]), set(dd.kaun_ruka(model, k["band"])["ruka"]))
                self.assertEqual(set(k["kyun"]), {h["id"] for h in self.game["hisse"]} - {k["band"]})

    def test_a_hidden_part_is_asked_only_when_its_run_looks_its_own(self):
        model, dikhao = dp.banao(PARCHI, WORLD)
        self.assertEqual(dk.alag(model, dikhao, ["f1", "f2", "f3"]), {"f1": [], "f2": [], "f3": []})

    def test_no_number_of_the_models_is_written_and_no_subject_is_known(self):
        said = json.dumps([[list((k.get("kyun") or {}).values()), k.get("nateeja")] for k in self.game["kadam"]], ensure_ascii=False)
        self.assertEqual(re.findall(r"\d", said), [])
        for name in ("dhaara_khel.py", "dhaara_parchi.py"):
            code = (Path(dk.__file__).parent / name).read_text(encoding="utf-8")
            self.assertEqual(re.findall(r"(?i)\b(membrane|heart|enzyme|dam|thylakoid|proton)\b", re.sub(r'""".*?"""|#[^\n]*', "", code, flags=re.S)), [], name)

    def test_the_page_is_whole_and_its_script_reads(self):
        with tempfile.TemporaryDirectory() as box:
            out = Path(box) / "khel.html"
            got = dk.page([self.game], {"chakki": "data:image/png;base64,"}, out)
            self.assertEqual(got["kadam"], [k["kism"] for k in self.game["kadam"]])
            self.assertNotIn("/*__", out.read_text(encoding="utf-8"))
        if shutil.which("node"):
            js = Path(dk.__file__).parent / "khel" / "dhaara_khel.js"
            self.assertEqual(subprocess.run(["node", "--check", str(js)], capture_output=True).returncode, 0)


if __name__ == "__main__":
    unittest.main()
