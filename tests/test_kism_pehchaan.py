"""Kinds told apart by their features (bie/brain/saancha/pehchaan.py), and the game made of them (bie/brain/pehchaan_khel.py). The tables are the
tests' own: four white powders of a kitchen (the writer's example too) and a small made-up one."""
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import vm_claude_parchi as stage  # noqa: E402

from bie.brain import pehchaan_khel as pk  # noqa: E402
from bie.brain.saancha import pehchaan as ph  # noqa: E402

RASOI = json.loads((ROOT / "bie/brain/khel/pehchaan_namuna.json").read_text(encoding="utf-8"))
LINES = {"namuna": ["Cheeni paani mein ghul jaati hai, swaad meetha hai, nimbu se jhaag nahi banta.", "Namak bhi ghulta hai, par namkeen hai; nimbu se jhaag nahi.",
                    "Meetha soda ghulta hai aur halka namkeen hai; nimbu daalte hi sirf isi mein jhaag uthta hai.", "Maida pheeka hai aur akela hai jo ghulta nahi; jhaag bhi nahi banta."]}


class TheTable(unittest.TestCase):
    def test_who_is_left_and_why_the_others_are_out(self):
        self.assertEqual(ph.jaanch(RASOI), [])
        self.assertEqual(ph.bache(RASOI, {"swaad": "namkeen"}), ["namak", "soda"])
        self.assertEqual(ph.kyun_nahi(RASOI, "maida", {"swaad": "namkeen", "sirka": "shaant"}), ["swaad"])
        self.assertEqual(ph.farq(RASOI, "namak", "soda"), ["sirka"])
        self.assertEqual(ph.ulajh(RASOI)[0][:2], ("cheeni", "namak"))
        self.assertEqual(ph.badlo(RASOI, "soda", "sirka", "shaant"), ["namak"])

    def test_the_best_question_first_and_the_shortest_road(self):
        self.assertEqual(ph.sabse_achha(RASOI, list(ph.samooh(RASOI))), "swaad")
        self.assertEqual(ph.raasta(RASOI, {"ghulta": "haan", "swaad": "namkeen", "sirka": "jhaag"}), ["swaad", "sirka"])
        key = ph.kunji(RASOI)
        self.assertEqual((key["lakshan"], key["raaste"]["meetha"], key["raaste"]["namkeen"]["lakshan"]), ("swaad", {"samooh": ["cheeni"]}, "sirka"))

    def test_a_kind_that_has_both_and_one_the_source_is_silent_on_stay_possible(self):
        t = deepcopy(RASOI)
        t["samooh"][0]["hai"]["ghulta"] = ["haan", "nahi"]
        del t["samooh"][1]["hai"]["ghulta"]
        self.assertEqual(ph.bache(t, {"ghulta": "nahi"}), ["cheeni", "namak", "maida"])
        self.assertEqual(ph.farq(t, "cheeni", "maida"), ["swaad"])

    def test_what_the_source_says_across_the_kinds_holds_the_table(self):
        for spoil, word in ((lambda t: t["samooh"][2]["hai"].update(sirka="shaant"), "namuna line 3"), (lambda t: t["samooh"][0]["hai"].update(sirka="jhaag"), "is not so of Cheeni"), (lambda t: t["samooh"][3]["hai"].update(ghulta="haan"), "namuna line 4"),
                            (lambda t: t["samooh"][1]["hai"].update(ghulta="nahi"), "is so of Namak too"), (lambda t: t["samooh"][2]["hai"].update(sirka="shaant"), "nothing here parts Namak from Meetha soda"),
                            (lambda t: [g["hai"].update(ghulta="haan") for g in t["samooh"]], "parts nobody"), (lambda t: t["samooh"][0]["hai"].update(swaad="teekha"), "none of"), (lambda t: t["samooh"][0]["hai"].update(rang="x"), "no lakshan"),
                            (lambda t: t["samooh"][0].pop("srot"), "srot"), (lambda t: t["gawaah"][0].update(maan="x"), "gawaah 1"), (lambda t: t["gawaah"][0].update(sirf=["kaun"]), "no samooh"), (lambda t: t["lakshan"][0].pop("poochho"), "poochho"), (lambda t: t.pop("schema"), "schema")):
            t = deepcopy(RASOI)
            spoil(t)
            found = ph.jaanch(t)
            self.assertTrue(any(word in x for x in found), (word, found))
        all_, none = dict(RASOI, gawaah=[{"sab": True, "lakshan": "ghulta", "maan": "haan", "srot": "x"}]), dict(RASOI, gawaah=[{"koi_nahi": True, "lakshan": "sirka", "maan": "jhaag", "srot": "x"}])
        self.assertIn("Maida", ph.jaanch(all_)[0])
        self.assertIn("Meetha soda", ph.jaanch(none)[0])

    def test_the_cells_nobody_would_miss_are_named(self):
        self.assertEqual({k for k, _ in ph.chup(RASOI)}, {"cheeni", "namak", "soda", "maida"})
        self.assertTrue(all(f == "swaad" for _, f in ph.chup(RASOI)))                 # a taste is held by no sentence; what dissolves and what foams is
        self.assertEqual({f for _, f in ph.chup(dict(RASOI, gawaah=[]))}, {"ghulta", "swaad", "sirka"})

    def test_a_cell_its_own_lines_do_not_speak_of_is_asked_about(self):
        self.assertEqual(pk.bina_tasveer(RASOI, LINES)[1], [])
        quiet = {"namuna": [LINES["namuna"][0].replace("jhaag nahi banta", "kuchh nahi")] + LINES["namuna"][1:]}
        self.assertIn("its lines say nothing of 'Nimbu daalo to'", pk.bina_tasveer(RASOI, quiet)[1][0])
        own = deepcopy(RASOI)
        own["samooh"][0]["apna"] = ["sirka"]
        self.assertEqual(pk.bina_tasveer(own, quiet)[1], [])
        own["samooh"][0]["srot"] = ["namuna line 9"]
        self.assertIn("no such place", pk.bina_tasveer(own, LINES)[1][0])


class TheGame(unittest.TestCase):
    def test_every_step_is_worked_out_from_the_table(self):
        got = pk.banao(RASOI)
        for k in got["kadam"]:
            if k["kism"] == "pehchaano":
                self.assertEqual(ph.bache(RASOI, k["namuna"]), [k["sahi"]])
                self.assertEqual(ph.bache(RASOI, {f: k["namuna"][f] for f in k["raasta"]}), [k["sahi"]])
            elif k["kism"] == "farq":
                self.assertEqual(k["sahi"], [f for f in k["vikalp"] if f in ph.farq(RASOI, *k["do"])])
                self.assertGreaterEqual(len(k["vikalp"]) - len(k["sahi"]), 1)
            else:
                self.assertEqual(ph.badlo(RASOI, k["kaun"], k["lakshan"], k["maan"]), [k["sahi"]])
                self.assertIn(k["kaun"], k["vikalp"])
        self.assertEqual({k["kism"] for k in got["kadam"]}, {"pehchaano", "farq", "badlo"})
        roads = [len(k["raasta"]) for k in got["kadam"] if k["kism"] == "pehchaano"]
        self.assertEqual(roads, sorted(roads))

    def test_a_table_no_child_could_use_is_refused(self):
        for spoil, word in ((lambda t: t["samooh"][0].update(naam="Cheeni jo bahut hi zyada baareek pisi hui hai"), "longer"), (lambda t: (t.update(samooh=[t["samooh"][0], t["samooh"][3]], lakshan=t["lakshan"][:2], gawaah=[]), [g["hai"].pop("sirka") for g in t["samooh"]]), "three to nine"), (lambda t: t["lakshan"][0]["maan"].update(haan="haan, thodi der hilane par poori tarah"), "longer")):
            t = deepcopy(RASOI)
            spoil(t)
            with self.assertRaisesRegex(pk.KhelError, word):
                pk.banao(t)

    def test_the_pictures_are_ordered_four_together_and_alike(self):
        five = dict(deepcopy(RASOI), samooh=[*deepcopy(RASOI)["samooh"], dict(RASOI["samooh"][0], id="paanch", naam="Paanch", roop="a fifth heap")])
        orders = pk.hukm(five)
        self.assertEqual([o["kaun"] for o in orders], [["cheeni", "namak", "soda", "maida"], ["paanch"]])
        self.assertIn("TOP LEFT: a fifth heap", orders[1]["hukm"])
        self.assertIn("BOTTOM RIGHT: the same plain ground, empty", orders[1]["hukm"])
        self.assertNotRegex(orders[0]["hukm"], "Cheeni|Namak")

    def test_the_page_is_whole_and_its_script_reads(self):
        with tempfile.TemporaryDirectory() as box:
            out = Path(box) / "k.html"
            got = pk.page([pk.banao(RASOI, {"cheeni": "c"})], {"c": "data:image/png;base64,"}, out)
            self.assertGreaterEqual(len(got["kadam"]), 4)
            self.assertNotIn("/*__", out.read_text(encoding="utf-8"))
        if shutil.which("node"):
            for name in ("pehchaan_khel.js", "pehchaan.css.js"):
                self.assertEqual(subprocess.run(["node", "--check", str(pk.KHEL / name)], capture_output=True).returncode, 0, name)

    def test_no_subject_is_known(self):
        for path in (ROOT / "bie/brain/pehchaan_khel.py", ROOT / "bie/brain/saancha/pehchaan.py", pk.KHEL / "pehchaan_khel.js"):
            code = re.sub(r'""".*?"""|#[^\n]*|//[^\n]*', "", path.read_text(encoding="utf-8"), flags=re.S)
            self.assertEqual(re.findall(r"(?i)\b(plant|algae|acid|forest|tissue|paudha)\b", code), [], path.name)


class TheWriterIsToldOfIt(unittest.TestCase):
    def test_only_where_kinds_are_told_apart(self):
        said = lambda line, chaal="khud badlo": stage.task({"f": [("p", [line], {"khel": {"chaal": chaal}})]}, "t", Path("w"), None)
        self.assertIn("bie.pehchaan/1", said("Yeh do cheezein hain.", "chhaanto"))
        self.assertIn("bie.pehchaan/1", said("In dono mein antar kya hai?"))
        self.assertNotIn("bie.pehchaan/1", said("Gaadi ki speed badhti hai."))

    def test_his_table_is_mended_counted_and_kept_for_its_pictures(self):
        slip, asked = deepcopy(RASOI), []
        slip["point"] = "p-k1"
        for g in slip["samooh"]:
            g["srot"] = [g["srot"][0].replace("namuna", "p-k1")]
        for w in slip["gawaah"]:
            w["srot"] = w["srot"].replace("namuna", "p-k1")
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)

            def write(words, sitting):
                asked.append(words)
                now = deepcopy(slip)
                if len(asked) == 1:
                    now["samooh"][3]["hai"]["ghulta"] = "haan"
                (work / "khel-f.json").write_text(json.dumps({"khel": [now]}), encoding="utf-8")
                return "s", {}
            got = stage.likho(write, work, title="t", thought={"f": {"baatein": [{"point": "p-k1", "khel": {"chaal": "chhaanto"}}]}}, points={"f": ["p-k1"] * 4}, texts={"f": LINES["namuna"]},
                              script_points={"p-k1": LINES["namuna"]}, model=None)
            kept = json.loads((work / "khel-pehchaan.json").read_text(encoding="utf-8"))
        self.assertIn("Maida", asked[1])
        self.assertEqual((got["bane"], got["pehchaan"], got["problems"]), (1, 1, []))
        self.assertEqual(len(kept["khel"][0]["hukm"]), 1)


if __name__ == "__main__":
    unittest.main()
