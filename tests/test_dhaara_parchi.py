"""The slip of a process, its model and its game (bie/brain/dhaara_parchi.py; the game itself: test_ghatna_khel.py). The example is our own mill, on a picture of
plain shapes; no lesson of BIE's and no answer of another AI's bank stands here."""
import json
import sys
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import vm_claude_parchi as stage  # noqa: E402

from bie.brain import dhaara_drishya as dd
from bie.brain import dhaara_parchi as dp
from bie.brain import ghatna_khel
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


class HowMany(unittest.TestCase):
    def test_a_count_rests_on_a_line_that_speaks_of_it_and_goes_with_the_chain(self):
        slip = dict(PARCHI, ginti={"do": ["gehu@godaam"], "bane": "aata@gali", "kitne": 1, "jawab": 1, "srot": "9.9-k1 line 1"})
        self.assertTrue(any(x.startswith("ginti") and "says nothing of it" in x for x in dp.srot_jaanch(slip, {"9.9-k1": ["The river is long."]})))
        self.assertFalse(any(x.startswith("ginti") for x in dp.srot_jaanch(slip, {"9.9-k1": ["One gehu makes one aata."]})))
        one, = dp.ek_jaise([dict(PARCHI, point="a"), dict(slip, point="b")])
        self.assertEqual((one["points"], one["ginti"]["jawab"]), (["a", "b"], 1))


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

    def test_one_that_opens_only_when_another_is_few(self):
        slip = deepcopy(PARCHI)
        slip["hisse"][1]["kab"] = {"kya": "aata@dukaan", "se": "<", "itna": 2}
        model, dikhao = dp.banao(slip, WORLD)
        self.assertTrue(all(z["q3"] < 2.6 for z, _, _ in dhaara.chalao(model).pal))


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

    def test_a_part_does_not_wear_a_places_name(self):
        """Job bi2-e: "Cytochrome kadi ne Kadi se electron liya": who took it, and from whom?"""
        self.says(lambda p: p["hisse"][2].update(naam="Lakdi ki dukaan") or p["ruke"][0].update(ruka=["Phaatak", "Lakdi ki dukaan"]), "hissa Lakdi ki dukaan: a place is called 'Dukaan'")
        slip = deepcopy(PARCHI)                                      # a word that only begins alike is another word
        slip["hisse"][2].update(naam="Dukaandaar")
        slip["ruke"][0]["ruka"] = ["Phaatak", "Dukaandaar"]
        self.assertFalse([x for x in dp.dekho(slip) if "a place is called" in x])

    def test_a_word_nobody_reads_is_not_left_out_in_silence(self):
        """Kaam 22's caravan (30 December 2026): "most", how much one can carry, was dropped without a word, and 128 of the 132 wins of the world that then ran were none."""
        self.says(lambda p: p["hisse"][0].update(most=4), r"hissa Chakki: code does not know 'most' and would leave it out in silence")
        self.says(lambda p: p["jagah"]["aangan"].update(jagah_kam=True), "jagah aangan: code does not know 'jagah_kam'")
        self.says(lambda p: p.update(nuksaan={"aata": 1}), "the slip: code does not know 'nuksaan'")
        self.says(lambda p: p["hisse"][1].update(kab={"kya": "aata@dukaan", "se": "<", "itna": 2, "phir": 3}), "hissa Phaatak: kab: code does not know 'phir'")
        self.assertEqual(dp.anjaan(PARCHI), [])

    def test_atoms_and_charge_are_weighed(self):
        slip = {"hisse": [{"naam": "x", "leta": {"H₂O@a": 1}, "deta": {"H⁺@a": 4, "e⁻@b": 4}}]}
        self.assertRegex(dp.santulan(slip)[0], "O: 1 on the left, 0 on the right")
        slip["hisse"][0].update(leta={"H₂O@a": 2}, deta={"H⁺@a": 4, "e⁻@b": 4, "O₂@c": 1})
        self.assertEqual(dp.santulan(slip), [])


class ThePictureIsAskedForFromTheSlip(unittest.TestCase):
    def test_the_order_says_what_the_run_needs_and_what_code_draws(self):
        slip = deepcopy(PARCHI)
        slip["jagah"]["aangan"]["chhota"] = True
        slip["drishya"], slip["hisse"][0]["roop"] = "a village mill seen from the side", "a stone mill"
        said = dp.hukm(slip)
        self.assertIn("a village mill seen from the side", said)
        self.assertIn("- Chakki: a stone mill; it stands between and touches Godaam and Aangan", said)
        self.assertRegex(said, r"- Godaam \(room for about \d+ small balls")
        self.assertIn("beside Chakki and Phaatak", said)                      # the yard is a small carrier here
        self.assertIn("DO NOT paint: gehu, aata", said)

    def test_a_part_with_something_inside_it_is_cut_open(self):
        from tests.test_ghatna_kahani import PARCHI as DIYA
        slip = deepcopy(DIYA)
        self.assertEqual(dp.bheetar(slip), {})
        slip["jagah"]["patti"]["roop"], slip["jagah"]["jaal"]["roop"] = "a bent metal plate inside the Photocell, on the left", "a thin rod in the Photocell"
        slip["jagah"]["taar"]["roop"] = "a wire's end in the open, beside the Ammeter"
        self.assertEqual(dp.bheetar(slip), {"Photocell": ["patti", "jaal"]})
        order = dp.hukm(slip)
        self.assertIn("Photocell IS CUT OPEN on the side towards us", order)
        self.assertIn("Plate (a bent metal plate inside the Photocell, on the left; room for 1 small ball as", order)
        self.assertIn("- Photocell; Plate and Collector are inside it (see below)", order)
        self.assertIn("- Taar: a wire's end in the open, beside the Ammeter; beside Ammeter", order)
        self.assertNotIn("- Plate", order)
        self.assertNotIn("CUT OPEN", dp.hukm(DIYA))
        slip["drishya"] = "a glass bulb on a bench, a plate and a rod in it, red 700 nm light falling on the plate"      # the light is code's: painted too, there are two of them (11.6's first film)
        self.assertIn("for a lesson: a glass bulb on a bench, a plate and a rod in it.", dp.hukm(slip))

    def test_a_picture_that_would_not_carry_the_run_is_sent_back_with_the_reason(self):
        self.assertEqual(dp.tasveer_jaanch(PARCHI, WORLD), [])
        gone = deepcopy(WORLD)
        del gone["at"]["Phaatak"]
        self.assertEqual(dp.tasveer_jaanch(PARCHI, gone), ["Phaatak was not found in the picture"])
        bare = deepcopy(WORLD)
        del bare["areas"]["Khidki"]
        self.assertEqual(dp.tasveer_jaanch(PARCHI, bare), ["Khidki has no clear edge of its own"])
        far = deepcopy(WORLD)
        far["areas"]["Chakki"], far["at"]["Chakki"] = _box(60, 2, 66, 14), [63, 8]
        self.assertTrue(any("does not touch 'Godaam'" in x for x in dp.tasveer_jaanch(PARCHI, far)))


class BeforeAnyPicture(unittest.TestCase):
    LINES = {"mill": ["Kisaan ka gehu Chakki mein pista hai.", "Phaatak se aata dukaan jaata hai.", "Khidki par log aata lete hain.", "Mausam achha hai."]}

    def slip(self, **srot):
        slip = deepcopy(PARCHI)
        for i, h in enumerate(slip["hisse"], 1):
            h["srot"] = srot.get(h["naam"], f"mill line {i}")
        slip["sach"][0]["srot"], slip["sach"][1]["srot"], slip["ruke"][0]["srot"] = "mill line 3", "mill line 1", "kitab: page 4"
        return slip

    def test_the_order_and_the_asks_are_made_and_the_lines_are_witnesses(self):
        got, found = dp.bina_tasveer(self.slip(), self.LINES)
        self.assertEqual(found, [])
        self.assertIn("OPEN PLACES", got["hukm"])
        self.assertEqual([k["kism"] for k in got["kadam"]], ["seedhi", "kaise", "pakdo"])      # set going part by part by the child, then asked

    def test_a_line_that_says_nothing_of_it_is_no_witness(self):
        self.assertRegex(dp.bina_tasveer(self.slip(Khidki="mill line 4"), self.LINES)[1][0], "hissa Khidki: 'mill line 4' says nothing of it")
        self.assertRegex(dp.bina_tasveer(self.slip(Khidki="mill line 9"), self.LINES)[1][0], "no such line")
        self.assertRegex(dp.bina_tasveer(self.slip(Khidki="everyone knows"), self.LINES)[1][0], "srot is")


class WhatTheWritersFirstChainsTaught(unittest.TestCase):
    """11.6-k5 and 11.6-k10, 29 December 2026: the first two chain slips by BIE's writer."""

    def test_an_electron_is_never_loose_in_an_open_place(self):
        slip = deepcopy(PARCHI)
        slip["cheez"]["e⁻"] = {"nishan": "e⁻", "rang": "yellow"}
        slip["jagah"]["godaam"]["hai"]["e⁻"] = 4
        self.assertRegex(dp.bina_tasveer(slip)[1][0], "jagah godaam: e⁻ is never loose")
        for held in ({"seat": {"e⁻": 4}}, {"khula": "yeh dhaatu ka taar hai"}):
            ok = deepcopy(slip)
            ok["jagah"]["godaam"].update(held)
            self.assertEqual(dp.bina_tasveer(ok)[1], [], held)

    def test_a_short_name_is_a_name(self):
        slip = deepcopy(PARCHI)
        slip["hisse"][0].update(naam="PS II", srot="p line 1")
        slip["ruke"][0]["band"] = "PS II"
        for r in [*slip["hisse"][1:], *slip["sach"], *slip["ruke"]]:
            r["srot"] = "kitab: yahan"
        self.assertEqual(dp.srot_jaanch(slip, {"p": ["Ab PS II ka kaam dekho."]}), [])
        self.assertRegex(dp.srot_jaanch(slip, {"p": ["Ab PS III ka kaam dekho."]})[0], "says nothing of it")

    def test_the_part_the_source_speaks_of_is_asked_first(self):
        slip = deepcopy(PARCHI)
        slip["cheez"]["roti"] = {"nishan": "r", "rang": "orange"}
        slip["jagah"]["gali"] = {"naam": "Gali", "kahan": "Dukaan", "seat": {"aata": 3}}
        slip["jagah"]["ghar"] = {"hai": {"roti": 0}}
        slip["hisse"].append({"naam": "Tava", "kahan": "Gali", "leta": {"aata@gali": 1}, "deta": {"roti@ghar": 1}, "srot": "ours"})      # a fourth part, so that a shut one leaves the others mixed
        slip["sach"] = [slip["sach"][1]]
        asks = {}
        for band, ruka in (("Khidki", "Tava"), ("Phaatak", "Khidki")):
            slip["ruke"] = [{"band": band, "ruka": [ruka], "srot": "ours"}]
            asks[band] = [k["band"] for k in ghatna_khel.banao(slip)["kadam"] if k["kism"] == "kaise"][0]
        self.assertEqual(asks, {"Khidki": "f3", "Phaatak": "f2"})

    def test_one_chain_for_two_points_is_one_game(self):
        a, b, c = deepcopy(PARCHI), dict(deepcopy(PARCHI), point="mill-2", naam="Aur naam", ruke=[{"band": "Khidki", "ruka": ["Phaatak"], "srot": "ours"}]), deepcopy(PARCHI)
        c["point"], c["jagah"]["godaam"]["hai"]["gehu"] = "mill-3", 9
        got = dp.ek_jaise([a, b, c])
        self.assertEqual([p.get("points") for p in got], [["mill", "mill-2"], None])
        self.assertEqual([r["band"] for r in got[0]["ruke"]], ["Chakki", "Khidki"])


class TheWriterIsToldOfIt(unittest.TestCase):
    LINES = ["Tum chitthi likhkar dibbe mein daalte ho.", "Daak gaadi dibbe ki chitthi kamre tak laati hai.", "Daakiya chitthi ghar tak pahunchata hai.", "Jis din Daak gaadi nahi aati, us din Daakiya khaali baithta hai."]

    def test_his_example_stands_and_is_of_no_chapter(self):
        slip = json.loads((ROOT / "bie/brain/khel/dhaara_namuna.json").read_text(encoding="utf-8"))
        got, found = dp.bina_tasveer(slip, {"namuna": self.LINES})
        self.assertEqual(found, [])
        self.assertGreaterEqual(len(got["kadam"]), 3)
        words = stage.task({"h9-1": [("9.1-k1", ["Khoon dil se nikalta hai."], {})]}, "9.1", Path("w"), None)
        self.assertIn("bie.dhaara-parchi/1", words)
        self.assertIn("Daakiya", words)
        self.assertIn("places khet (a field), shed (", words)      # of a living world only what BIE keeps

    def test_he_is_given_the_names_his_film_speaks_of(self):
        thought = {"h9-1": {"lines": [{"n": 1, "pal": [{"shabd": "chitthi", "cheez": "Chitthi", "kriya": "aana-jaana", "se": "Haath", "tak": "Laal dabba"}]}, {"n": 3, "pal": [{"shabd": "ghar", "cheez": "Postman", "kriya": "dikhna", "se": "Gali"}]}]}}
        films = stage.film_lines(thought, {"h9-1": ["9.1-k1", "9.1-k1", "9.1-k2"]}, {"h9-1": self.LINES[:3]})
        self.assertEqual([(x["n"], bool(x["pal"])) for x in films["9.1-k1"]], [(1, True), (2, False)])
        self.assertEqual([(x["n"], x["bol"]) for x in films["9.1-k2"]], [(1, self.LINES[2])])      # numbered within the point, as his witnesses are
        self.assertEqual((stage.film_naam(films["9.1-k1"]), stage.film_naam(films["9.1-k2"])), (["Chitthi", "Haath", "Laal dabba"], ["Postman"]))
        words = stage.task({"h9-1": [("9.1-k1", self.LINES[:2], {})]}, "9.1", Path("w"), None, films)
        self.assertIn("film speaks of: Chitthi, Haath, Laal dabba", words)
        self.assertNotIn("film speaks of: Chitthi", stage.task({"h9-1": [("9.1-k1", self.LINES[:2], {})]}, "9.1", Path("w"), None))

    def test_a_chain_is_mended_counted_and_kept_for_its_picture(self):
        slip = json.loads((ROOT / "bie/brain/khel/dhaara_namuna.json").read_text(encoding="utf-8"))
        slip["point"], asked = "9.1-k1", []
        for row in [*slip["hisse"], *slip["sach"], *slip["ruke"]]:
            row["srot"] = row["srot"].replace("namuna", "9.1-k1")
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)

            def ask(words, sitting):
                asked.append(words)
                wrong = deepcopy(slip)
                if len(asked) == 1:
                    wrong["sach"][0]["hota"] = "ghatta"
                (work / "khel-h9-1.json").write_text(json.dumps({"khel": [wrong]}), encoding="utf-8")
                return "s1", {}
            got = stage.likho(ask, work, title="9.1", thought={"h9-1": {"baatein": [{"point": "9.1-k1", "khel": {"chaal": "band karo"}}]}}, points={"h9-1": ["9.1-k1"] * 4},
                              texts={"h9-1": self.LINES}, script_points={"9.1-k1": self.LINES}, model=None)
            kept = json.loads((work / "khel-dhaara.json").read_text(encoding="utf-8"))
            self.assertFalse((work / "khel-duniya.html").exists())
        self.assertIn("chitthi@ghar should have fallen", asked[1])
        self.assertEqual((got["bane"], got["dhaara"], got["problems"]), (1, 1, []))
        self.assertIn("a red letter box", kept["khel"][0]["hukm"])

    def test_a_point_that_is_asked_in_another_points_chain_is_not_written_twice(self):
        """Job bi7-b (31 December 2026): five points of the Calvin cycle were sent back and written again, and in the end said "something else", though the cycle's own chain asks just what they ask."""
        slip = json.loads((ROOT / "bie/brain/khel/dhaara_namuna.json").read_text(encoding="utf-8"))
        slip["point"], asked = "9.1-k1", []
        for row in [*slip["hisse"], *slip["sach"], *slip["ruke"]]:
            row["srot"] = row["srot"].replace("namuna", "9.1-k1")
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)

            def ask(words, sitting):
                asked.append(words)
                (work / "khel-h9-1.json").write_text(json.dumps({"khel": [slip, {"point": "9.1-k2", "wahi": "9.1-k1" if len(asked) > 1 else "9.1-k3", "kyun": "kaun rukega"}]}), encoding="utf-8")
                return "s1", {}
            rows = [{"point": f"9.1-k{n}", "khel": {"chaal": "band karo"}} for n in (1, 2)]
            got = stage.likho(ask, work, title="9.1", thought={"h9-1": {"baatein": rows}}, points={"h9-1": ["9.1-k1"] * 4 + ["9.1-k2"]}, texts={"h9-1": [*self.LINES, "Aur agar gaadi ruk jaaye?"]}, script_points={"9.1-k1": self.LINES}, model=None)
            before = json.loads((work / "khel-parchi.json").read_text(encoding="utf-8"))
        self.assertIn("9.1-k2: wahi: 9.1-k3 has no chain that stands", asked[1])
        self.assertEqual((len(asked), got["wahi"], got["bane"], got["khele"], got["nahi"], got["problems"]), (2, ["9.1-k2"], 1, 1, {}, []))
        form = {"h9-1": {"baatein": rows}}
        self.assertEqual(sorted(stage.rakhe(before, form, {"h9-1": ["x"]}, form, {"h9-1": ["x"]})), ["9.1-k1", "9.1-k2"])      # and it stands with that chain when the run is gone on from


if __name__ == "__main__":
    unittest.main()
