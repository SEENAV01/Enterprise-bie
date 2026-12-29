"""The writer's short slip for one who walks, stops, pushes or jumps (bie/brain/sharir_parchi.py), and the grounds it names (saancha/padarth.py)."""
import json
import sys
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import vm_claude_parchi as stage  # noqa: E402

from bie.brain import sharir_khel as sk  # noqa: E402
from bie.brain import sharir_parchi as sp  # noqa: E402
from bie.brain.saancha import padarth  # noqa: E402

SANDOOK = json.loads((ROOT / "bie/brain/khel/sharir_namuna.json").read_text(encoding="utf-8"))
LINES = {"namuna": ["Dev sandook dhakelta hai.", "Barf par pair phisalte hain.", "Bhaari sandook ko zyada zor chahiye."]}


def slip(karta, *asks, zameen="sookhi sadak", **more):
    return {"schema": sp.SCHEMA, "point": "p", "naam": "Naam", "kaun": "ladki", "karta": karta, "zameen": zameen, "pehle": "Dekho.", "sawaal": list(asks), **more}


def ask(badlo, dekho, hoga, **picks):
    picks = picks or {"kam": "Kam", "wahi": "Utna hi", hoga: "Yahi baat"}
    return {"badlo": badlo, "kya": "Ek cheez badli", "poochho": "Kya hoga?", "dekho": dekho, "hoga": hoga, "srot": "kitab: yahan", "vikalp": picks, "wajah": "Zameen ke kaaran.", "galat": {k: "Aisa nahi." for k in picks}}


class TheGrounds(unittest.TestCase):
    def test_every_ground_has_its_numbers_its_source_and_its_look(self):
        for name, row in padarth.FARSH.items():
            self.assertTrue(0 <= row["ghisav"] <= row["pakad"] <= 1.0, name)
            self.assertTrue(row["srot"] and len(row["roop"]) == 3 and all(len(x) > 10 for x in row["srot"]), name)
            said = sp.hukm_zameen(name)
            self.assertTrue(all(x in said for x in row["roop"]), said)
            self.assertIn("three quarters", said)
        self.assertIsNone(padarth.farsh("chaand"))
        with self.assertRaises(sp.ParchiError):
            sp.hukm_zameen("chaand")


class TheSlip(unittest.TestCase):
    def test_the_writers_example_stands_and_names_the_pictures_it_needs(self):
        got, why = sp.bina_tasveer(SANDOOK, LINES)
        self.assertEqual(why, [])
        self.assertEqual([k.get("sahi") for k in got["kadam"]], [None, "nahi", "wahi"])
        self.assertEqual(list(got["hukm"]), ["putla:ladka", "zameen:sookhi sadak", "zameen:bilkul chikni barf"])

    def test_every_doing_on_real_ice_comes_out_of_the_run(self):
        real = sp.bina_tasveer(slip("rukta", ask({"zameen": "barf"}, "aage", "zyada"), ask({"pair": "neeche"}, "gira", "gira", wahi="Rukegi", gira="Giregi")))
        self.assertEqual(real[1], [])
        up = sp.bina_tasveer(slip("koodta", ask({"zameen": "bilkul chikni barf"}, "upar", "wahi")))
        self.assertEqual(up[1], [])

    def test_when_the_run_and_the_writer_do_not_agree_he_is_told_both(self):
        got, why = sp.bina_tasveer(slip("chalta", ask({"zameen": "barf"}, "aage", "nahi")))          # a common wrong idea: on real ice he does get on
        self.assertIsNone(got)
        self.assertIn("you believe 'nahi'", why[0])
        self.assertIn("before", why[0])

    def test_what_is_wrong_is_said_before_anything_runs(self):
        for spoil, word in ((lambda p: p.update(karta="udta"), "karta"), (lambda p: p.update(kaun="sher"), "kaun"), (lambda p: p.update(zameen="chaand"), "checked friction"), (lambda p: p.pop("cheez"), "what is pushed"),
                            (lambda p: p["cheez"].update(vazan="18"), "unit"), (lambda p: p["cheez"].update(vazan="400 kg"), "60 kg"), (lambda p: p["cheez"].update(kisse="hawa"), "kisse"), (lambda p: p["cheez"].pop("chuna"), "srot"),
                            (lambda p: p["sawaal"][0]["badlo"].update(vazan="30 kg"), "only one"), (lambda p: p["sawaal"][0].update(badlo={"pair": "neeche"}), "badlo"), (lambda p: p["sawaal"][0].update(badlo={"zameen": "sookhi sadak"}), "no change"),
                            (lambda p: p["sawaal"][0].update(dekho="upar"), "dekho"), (lambda p: p["sawaal"][0].update(hoga="shayad"), "hoga"), (lambda p: p["sawaal"][0].pop("wajah"), "wajah"), (lambda p: p.update(pehle=""), "pehle"),
                            (lambda p: p.update(karta="chalta"), "under his hands"), (lambda p: p.update(sawaal=[]), "at least one")):
            bad = deepcopy(SANDOOK)
            spoil(bad)
            self.assertTrue(any(word in x for x in sp.dekho(bad)), (word, sp.dekho(bad)))
            self.assertIsNone(sp.bina_tasveer(bad)[0])

    def test_a_line_that_is_not_there_is_said(self):
        bad = deepcopy(SANDOOK)
        bad["sawaal"][1]["srot"] = "namuna line 9"
        self.assertTrue(any("no such line" in x for x in sp.bina_tasveer(bad, LINES)[1]))


class TheStage(unittest.TestCase):
    ROW = {"point": "k1", "khel": {"chaal": "x"}}

    def task(self, line):
        return stage.task({"h": [("k1", [line], {"khel": {"chaal": "x"}})]}, "T", Path("/w"), None)

    def test_he_is_told_of_it_only_where_a_point_asks_for_it(self):
        for line in ("Friction ke bina koi chal nahi sakta.", "Yahan newton ka third law dikhta hai.", "घर्षण कम हो तो पैर फिसलते हैं।"):
            self.assertIn("bie.sharir-parchi/1", self.task(line), line)
        for line in ("Is light reaction mein paani toot-ta hai.", "Beej se paudha banta hai aur kaam chalta rehta hai."):
            self.assertNotIn("bie.sharir-parchi/1", self.task(line), line)

    def test_his_slip_is_made_and_kept_for_its_pictures(self):
        with tempfile.TemporaryDirectory() as d:
            work = Path(d)

            def wrote(words, session):
                (work / "khel-h.json").write_text(json.dumps({"schema": "bie.khel-parchi-heading/1", "khel": [SANDOOK]}, ensure_ascii=False), encoding="utf-8")
                return "s", {}
            got = stage.likho(wrote, work, title="T", thought={"h": {"baatein": [{"point": "namuna", "khel": {"chaal": "x"}}]}}, points={"h": ["namuna"] * 3}, texts={"h": LINES["namuna"]}, script_points=LINES, model=None)
            self.assertEqual((got["sharir"], got["bane"], got["problems"]), (1, 1, []))
            kept = json.loads((work / "khel-sharir.json").read_text(encoding="utf-8"))
            self.assertEqual(kept["khel"][0]["point"], "namuna")
            self.assertFalse((work / "khel-duniya.html").exists())


class ThePictures(unittest.TestCase):
    def test_each_picture_is_ordered_once_for_all_slips_and_a_bad_one_once_more_with_the_reason(self):
        from PIL import Image, ImageDraw
        import khel_tasveer
        from tests.test_sharir_khel import sheet
        jump = slip("koodta", ask({"zameen": "barf"}, "upar", "wahi"), kaun="ladka")
        with tempfile.TemporaryDirectory() as d:
            work, orders = Path(d), []
            (work / "khel-sharir.json").write_text(json.dumps({"khel": [{"parchi": SANDOOK}, {"parchi": jump}]}, ensure_ascii=False), encoding="utf-8")

            def draw(sid, order):
                orders.append((sid, order))
                im = sheet() if sid.startswith("putla") else Image.new("RGB", (1600, 900), (190, 205, 235))
                if sid.startswith("zameen") and sid != "zameen-barf":                     # the first picture of real ice has no ground on it
                    ImageDraw.Draw(im).rectangle([0, 670, 1600, 900], fill=(120, 120, 122))
                im.save(work / f"{sid}.png")
                return work / f"{sid}.png"
            got = khel_tasveer.banao(work, work / "out", draw, None, areas=lambda *a: {}, kicker="K")
            self.assertEqual([(r["bana"], r["baar"]) for r in got["khel"]], [(True, 1), (True, 2)], got)
            self.assertEqual([s for s, _ in orders], ["putla-ladka", "zameen-sookhi-sadak", "zameen-bilkul-chikni-barf", "zameen-barf", "zameen-barf-2"])
            self.assertIn("no ground", orders[-1][1])
            self.assertIn("window.MANCH.sharir", (work / "out" / got["pages"]["sharir"]).read_text(encoding="utf-8"))
            none = khel_tasveer.banao(work, work / "out2", lambda sid, order: None, None, areas=lambda *a: {})
            self.assertEqual((none["bane"], none["pages"]), (0, {}))
            self.assertIn("no picture came", none["khel"][0]["problems"][0])


class TheRuns(unittest.TestCase):
    def test_the_same_run_is_made_once(self):
        m = sp.form(SANDOOK)["model"]
        self.assertIs(sk.daud(m), sk.daud(deepcopy(m)))


if __name__ == "__main__":
    unittest.main()
