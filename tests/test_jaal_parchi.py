"""The short slip of a push or of heat going through one thing (bie/brain/jaal_parchi.py), what things are made of (saancha/padarth.py), and
two bars in one fire. The slips are the tests' own; the washing line is the writer's example."""
import json
import re
import sys
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import vm_claude_parchi as stage  # noqa: E402

from bie.brain import jaal_khel as jk  # noqa: E402
from bie.brain import jaal_parchi as jp  # noqa: E402
from bie.brain import vastu  # noqa: E402
from bie.brain.saancha import jaal, padarth  # noqa: E402

RASSI = json.loads((ROOT / "bie/brain/khel/jaal_namuna.json").read_text(encoding="utf-8"))
LINES = ["Rassi hil rahi hai.", "Kasi rassi mein lehar tez jaati hai.", "Bhaari rassi mein lehar dheemi.", "Zor se hilao to oonchi, tez nahi.", "Khule sire se lehar seedhi lautti hai."]


def ask(badlo, dekho, hoga, kya="Ek cheez badli"):
    pick = {"kam": "Kam", "wahi": "Utna hi", "zyada": "Us se upar"}
    return {"badlo": badlo, "kya": kya, "poochho": "Kya hoga?", "dekho": dekho, "hoga": hoga, "srot": "kitab: yahan", "vikalp": pick, "wajah": "Padosi ke kaaran.", "galat": {k: "Aisa nahi." for k in pick}}


def kadhai():
    return {"schema": jp.SCHEMA, "point": "p", "naam": "Garam sira", "kya": "garmi", "drishya": "a clay stove and a shelf", "pehle": "Dekho.",
            "cheez": {"naam": "Chhad", "kisse": "steel", "lambai": "20 cm", "chuna": ["lambai"]}, "dekho": {"Doosra sira": "aakhir"},
            "sire": [{"kya": "garam", "kitna": "200 °C", "naam": "Chulha", "roop": "a clay stove"}, {"kya": "khula", "naam": "Taak", "roop": "a wall shelf"}],
            "sawaal": [ask({"kisse": "copper"}, "garmi", "zyada"), ask({"kisse": "wood"}, "garmi", "kam"), ask({"garam": "350 °C"}, "garmi", "zyada")]}


def nali():
    return {"schema": jp.SCHEMA, "point": "p", "naam": "Awaaz", "kya": "awaaz", "drishya": "a tube", "pehle": "Dekho.",
            "cheez": {"naam": "Hawa", "kisse": "hawa", "lambai": "2 m", "chuna": ["lambai"]}, "gawaah": {"chaal": "331 m/s", "srot": "kitab: yahan"},
            "sire": [{"kya": "dhakka", "naam": "Bhonpu", "roop": "a horn"}, {"kya": "sokhta", "naam": "Kaan", "roop": "an ear"}],
            "sawaal": [ask({"kisse": "co2"}, "raftaar", "kam"), ask({"dhakka": "zyada"}, "raftaar", "wahi")]}


class WhatThingsAreOf(unittest.TestCase):
    def test_every_stuff_sounds_as_fast_as_somebody_measured(self):
        for name, row in padarth.DHWANI.items():
            m = {"schema": jaal.SCHEMA, "kahan_se": "x", "T": 1.3 / row["chaal"], "hisse": [dict({"id": "a", "tak": 1.0}, **padarth.naap(row))],
                 "sire": [{"kya": "dhakka", "kitna": 1e-5, "der": 0.3 / row["chaal"]}, {"kya": "sokhta"}]}
            got = jaal.nikalo(jaal.chalao(m), {"kya": "raftaar", "se": 0.1, "tak": 0.6})["value"]
            self.assertLess(abs(got / row["chaal"] - 1), 0.03, (name, got))

    def test_a_name_in_another_word_is_the_same_stuff_and_an_unknown_one_is_none(self):
        self.assertEqual(padarth.kaun("Tamba", "garmi")["id"], "copper")
        self.assertIsNone(padarth.kaun("gulab jamun", "garmi"))
        for rows in (padarth.GARMI, padarth.DHWANI):
            self.assertTrue(all(r["srot"] and all(isinstance(s, str) and len(s) > 10 for s in r["srot"]) for r in rows.values()))


class TheSlip(unittest.TestCase):
    def test_a_few_lines_become_a_model_and_every_answer_is_the_runs(self):
        for slip, want in ((RASSI, ["zyada", "ulta"]), (kadhai(), ["zyada", "kam", "zyada"]), (nali(), ["kam", "wahi"])):
            got, found = jp.bina_tasveer(slip, {"namuna": LINES})
            self.assertEqual(found, [], slip["naam"])
            self.assertEqual([k["sahi"] for k in got["kadam"][1:]], want)
            model, _ = jp.banao(slip)
            self.assertEqual(jaal.jaanch(model), [])
            self.assertLess(len(json.dumps(slip, ensure_ascii=False)), 3000)

    def test_what_the_writer_believes_is_held_against_the_run(self):
        for i, wrong in ((0, "kam"), (1, "zyada"), (2, "wahi")):
            bad = kadhai()
            bad["sawaal"][i]["hoga"] = wrong
            got, found = jp.bina_tasveer(bad)
            self.assertIsNone(got)
            self.assertIn(f"sawaal {i + 1}: you believe {wrong!r}", found[0])
        bad = nali()
        bad["gawaah"]["chaal"] = "300 m/s"
        self.assertIn("300", jp.bina_tasveer(bad)[1][0])

    def test_what_is_not_whole_is_told_in_the_slips_own_words(self):
        for make, spoil, word in ((kadhai, lambda p: p["cheez"].update(kisse="gulab jamun"), "no checked numbers"), (kadhai, lambda p: p["cheez"].update(lambai="20"), "with its unit"),
                                  (kadhai, lambda p: p["sire"][0].update(kitna="200"), "a temperature"), (kadhai, lambda p: p["sawaal"][0].update(badlo={"kisse": "copper", "garam": "300 °C"}), "only one"),
                                  (kadhai, lambda p: p["sawaal"][0].update(badlo={"tanaav": "3 N"}), "badlo: one of"), (kadhai, lambda p: p["sire"][1].update(kya="sokhta"), "sire right"), (kadhai, lambda p: p.pop("pehle"), "pehle"),
                                  (kadhai, lambda p: p["sire"][0].update(kitna="5 °C"), "hot one"), (kadhai, lambda p: p["cheez"].pop("chuna"), "srot: where"), (nali, lambda p: p["sawaal"][0].update(dekho="lautna"), "dekho"),
                                  (nali, lambda p: p["sawaal"][0].pop("srot"), "srot"), (nali, lambda p: p["sawaal"][0]["galat"].pop("zyada"), "no reason"), (nali, lambda p: p["sire"][0].pop("roop"), "roop"),
                                  (nali, lambda p: p.update(kya="lehar"), "kya: one of"), (nali, lambda p: p.pop("schema"), "schema"), (nali, lambda p: p["sawaal"][0].update(srot="namuna line 99"), "no such line"),
                                  (nali, lambda p: p["sawaal"][0].update(srot="sab jaante hain"), "srot is")):
            bad = make()
            spoil(bad)
            got, found = jp.bina_tasveer(bad, {"namuna": LINES})
            self.assertIsNone(got, word)
            self.assertTrue(any(word in x for x in found), (word, found))

    def test_each_pair_runs_for_its_own_time_and_one_much_quicker_is_still_seen(self):
        slip = kadhai()
        slip["cheez"]["kisse"], slip["sawaal"] = "lakdi", [ask({"kisse": "copper"}, "garmi", "zyada"), ask({"kisse": "kaanch"}, "garmi", "zyada")]
        self.assertEqual(jp.bina_tasveer(slip)[1], [])
        model, asks = jp.banao(slip)
        self.assertGreater(model["T"], 50 * asks[0]["T"])                      # wood alone takes days, beside copper a few minutes
        slip = nali()
        slip["sawaal"] = [ask({"kisse": "steel"}, "raftaar", "zyada")]
        self.assertEqual(jp.bina_tasveer(slip)[1], [])
        light = next(x for x in jk.banao(jp.form(slip))["runs"]["q1"] if x["naam"] == "Hawa")["maan"]["gadha"]
        self.assertGreater(light, 8)                                            # crowded fifteen times less than air, lit as much more

    def test_a_string_of_any_size_is_pushed_no_harder_than_the_law_allows(self):
        for lamb, pull, mass in (("5 cm", "0.5 N", "2 kg"), ("1 km", "5000 N", "50 g"), ("30 cm", "60 N", "0.5 g")):
            slip = dict(deepcopy(RASSI), cheez=dict(RASSI["cheez"], lambai=lamb, tanaav=pull, bhaar=mass))
            n, m = float(pull.split()[0]), mass.split()
            slip["sawaal"] = [ask({"tanaav": f"{n * 0.3} N"}, "raftaar", "kam"), ask({"bhaar": f"{float(m[0]) * 9} {m[1]}"}, "raftaar", "kam"), ask({"dhakka": "zyada"}, "raftaar", "wahi")]
            self.assertEqual(jp.bina_tasveer(slip)[1], [], lamb)

    def test_a_number_bie_chose_is_never_to_be_written(self):
        model, _ = jp.banao(RASSI)
        self.assertFalse(jaal.likh_sakte(model, {"kya": "raftaar", "se": 0.6, "tak": 3.0}))

    def test_two_bars_stand_in_one_fire_on_one_scale_of_light(self):
        game = jk.banao(jp.form(kadhai()))
        now, old = (next(x for x in game["runs"]["q1"] if x["naam"] == n) for n in ("Chhad", "Pehle"))
        self.assertEqual((now["maan"]["naam"], old["maan"]["naam"]), ("Copper", "Steel"))
        self.assertEqual((now["maan"]["kam"], now["maan"]["zyada"]), (old["maan"]["kam"], old["maan"]["zyada"]))
        self.assertGreater(now["maan"]["y1"] - now["maan"]["h1"] / 2, old["maan"]["y1"] + old["maan"]["h1"] / 2)
        warm = lambda x: vastu.taar(x["taar"]["kh"])(1.0, game["U"])
        self.assertGreater(warm(now) - warm(old), 0.15 * (now["maan"]["zyada"] - now["maan"]["kam"]))
        hot = game["runs"]["q3"]
        self.assertEqual({x["maan"]["zyada"] for x in hot if x["card"] == "jaal.taap"}, {350.0})
        self.assertEqual([x["maan"]["naam"] for x in hot if x["card"] == "jaal.taap"], ["200 °C", "350 °C"])


class ThePicture(unittest.TestCase):
    WORLD = {"picture": "namuna", "areas": {"Chulha": {"poly": [[2, 30], [22, 30], [22, 70], [2, 70]]}, "Taak": {"poly": [[84, 40], [98, 40], [98, 62], [84, 62]]}}}

    def test_the_order_leaves_out_all_that_code_draws(self):
        said = jp.hukm(kadhai())
        self.assertIn("a clay stove", said)
        self.assertRegex(said, r"DO NOT paint: two straight bars")
        self.assertNotRegex(said, r"(?i)copper|steel")

    def test_the_way_is_found_between_the_two_and_a_picture_that_cannot_hold_it_is_refused(self):
        self.assertEqual(jp.jagah(kadhai(), self.WORLD), {"se": [21.4, 50.0], "tak": [84.6, 50.0]})
        self.assertEqual(jp.khel(kadhai(), self.WORLD)["tasveer"], "namuna")
        for spoil, word in ((lambda w: w["areas"].pop("Taak"), "not found"), (lambda w: w["areas"]["Taak"].update(poly=[[40, 40], [98, 40], [98, 62], [40, 62]]), "needs 45"),
                            (lambda w: w["areas"]["Taak"].update(poly=[[84, 2], [98, 2], [98, 20], [84, 20]]), "misses it")):
            bad = deepcopy(self.WORLD)
            spoil(bad)
            with self.assertRaisesRegex(jp.ParchiError, word):
                jp.jagah(kadhai(), bad)


    def test_a_push_inside_something_painted_stays_in_it_and_a_light_gas_is_seen_too(self):
        slip = nali()
        slip["cheez"]["kahan"], slip["sawaal"][0] = "Kaanch ki nali", ask({"kisse": "helium"}, "raftaar", "zyada")
        world = {"picture": "n", "areas": {n: {"poly": [[a, b], [c, b], [c, d], [a, d]]} for n, a, b, c, d in (("Bhonpu", 0, 30, 12, 80), ("Kaan", 90, 40, 100, 70), ("Kaanch ki nali", 12, 46, 90, 62))}}
        self.assertEqual(jp.jagah(slip, world), {"se": [13, 54.0], "tak": [89, 54.0], "mota": 7.02})
        self.assertIn("Kaanch ki nali", jp.hukm(slip))
        game = jp.khel(slip, world)
        now, old = (next(x["maan"] for x in game["runs"]["q1"] if x["naam"] == n) for n in ("Hawa", "Pehle"))
        self.assertEqual((now["h"], now["k"]), (7.02, old["k"]))
        self.assertGreater(now["gadha"], 1.5 * old["gadha"])                  # crowded less, lit more: its push is still seen
        world["areas"].pop("Kaanch ki nali")
        with self.assertRaisesRegex(jp.ParchiError, "Kaanch ki nali: not found"):
            jp.jagah(slip, world)

    def test_the_hand_is_cut_from_its_own_picture_and_goes_with_the_string(self):
        import numpy as np
        from PIL import Image
        seen = np.full((180, 320, 3), 200, np.uint8)
        mask = np.zeros((180, 320), bool)
        mask[80:104, 0:60] = True
        seen[mask] = (120, 60, 30)
        how, part, plate = jp.dhakka(RASSI, Image.fromarray(seen), mask)
        self.assertEqual(how["hissa"], "Haath")
        self.assertAlmostEqual(how["box"][2], 100 * 60 / 320, delta=1.5)
        self.assertEqual(part.mode, "RGBA")
        self.assertGreater(int(np.asarray(plate)[92, 30].min()), 170)              # the wall behind it, not a ghost of it
        game = jk.banao(jp.form(RASSI, dhakka=how))
        self.assertTrue(all(any(x["card"] == "jaal.dhakka" for x in run) for run in game["runs"].values()))


class TheWriterIsToldOfIt(unittest.TestCase):
    def test_only_where_something_goes_through_a_thing(self):
        said = lambda line: stage.task({"f": [("p", [line], {})]}, "t", Path("w"), None)
        self.assertIn("bie.jaal-parchi/1", said("Lehar ki speed dori par depend karti hai."))
        self.assertIn("copper", said("Metals heat ke achhe conductor hain."))
        self.assertNotIn("bie.jaal-parchi/1", said("A learner reads the position from the origin."))

    def test_his_slip_is_mended_counted_and_kept_for_its_picture(self):
        slip, asked = dict(kadhai(), point="p-k1"), []
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)

            def write(words, sitting):
                asked.append(words)
                now = deepcopy(slip)
                if len(asked) == 1:
                    now["sawaal"][1]["hoga"] = "zyada"
                (work / "khel-f.json").write_text(json.dumps({"khel": [now]}), encoding="utf-8")
                return "s", {}
            got = stage.likho(write, work, title="t", thought={"f": {"baatein": [{"point": "p-k1", "khel": {"chaal": "badlo"}}]}}, points={"f": ["p-k1"]}, texts={"f": ["Garmi chalti hai."]},
                              script_points={"p-k1": ["Garmi chalti hai."]}, model=None)
            kept = json.loads((work / "khel-jaal.json").read_text(encoding="utf-8"))
        self.assertIn("you believe 'zyada'", asked[1])
        self.assertEqual((got["bane"], got["jaal"], got["dhaara"], got["problems"]), (1, 1, 0, []))
        self.assertIn("a clay stove", kept["khel"][0]["hukm"])

    def test_no_subject_is_known(self):
        code = (ROOT / "bie/brain/jaal_parchi.py").read_text(encoding="utf-8")
        self.assertEqual(re.findall(r"(?i)\b(copper|steel|tsunami|guitar|sitar)\b", re.sub(r'""".*?"""|#[^\n]*', "", code, flags=re.S)), [])


if __name__ == "__main__":
    unittest.main()
