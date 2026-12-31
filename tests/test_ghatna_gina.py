"""A chain's world laid out with just what the lines count (bie/brain/ghatna_gina.py). Thirteen lines that count one round of the Calvin cycle stood on a plain ground with molecules lying on one another (11.7.2, 31 December 2026). The garden and the yeast are our own."""
import copy
import sys
import unittest
import unittest.mock
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for p in (str(ROOT), str(ROOT / "tests")):
    if p not in sys.path:
        sys.path.insert(0, p)

from bie.brain import dhaara_shot as ds  # noqa: E402
from bie.brain.anu_ginti import pal as gg_pal  # noqa: E402
from bie.brain import ghatna_film as gf  # noqa: E402
from bie.brain import ghatna_gina as gg  # noqa: E402
from bie.brain.saancha import ghatna  # noqa: E402
from test_anu_ginti import KHAMEER  # noqa: E402
from test_ghatna_jama import BAGH  # noqa: E402
from test_ghatna_kahani import line  # noqa: E402

BAAGH = {**copy.deepcopy(BAGH), "point": "p1"}
GINTI = [line(1, "Hisaab aasaan rahe, isliye teen beej aur teen gamle lekar chalte hain.", ("teen beej", "Beej", "dikhna", None, None, "teen beej tokri mein")),
         line(2, "Maali teeno beej uthata hai, aur teeno gamle bhi, ek ke baad ek.", ("beej uthata", "Beej", "aana-jaana", "Beej ki tokri", "Maali", "teen beej maali ke paas aayein")),
         line(3, "Inse chhe paudhe bante hain, yaani har beej se do.", ("chhe paudhe", "Beej", "roop badalna", None, "6 paudha", "teen beej chhe paudha banein")),
         line(4, "Dhoop mein yahi chhe paudhe chhe phal ban jaate hain, dekho.", ("chhe phal", "Paudha", "roop badalna", None, "6 phal", "chhe paudha chhe phal banein")),
         line(5, "Ab in chhe mein se kitne wapas jaayenge aur kitne bahar, zara socho?", ("kitne wapas", "Phal", "bas dikhana", None, None, "chhe phal")),
         line(6, "Wapas paanch phal jaate hain, agle beej ke liye, aur bahar sirf ek.", ("wapas paanch", "Phal", "aana-jaana", "Chatai", "wapas wala dabba", "paanch phal wapas"), ("bahar sirf ek", "Phal", "aana-jaana", "Chatai", "bahar wala dabba", "ek phal bahar")),
         line(7, "Un paanch phal se phir teen beej nikalte hain, jitne shuru mein the utne hi.", ("teen beej", "Phal", "roop badalna", None, "3 beej", "paanch phal se teen beej banein"))]


class WhatIsSaidIsWhatLiesThere(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.naam = gf.Naam(BAAGH, ghatna.se_parchi(BAAGH))
        cls.got = gg.daur(BAAGH, GINTI)
        cls.film = gf.banao(cls.got["parchi"], GINTI)

    def test_the_numbers_of_a_line_and_whose_they_are(self):
        self.assertEqual(gg.kahe(self.naam, {"shabd": "judkar", "cheez": "Beej", "dikhe": "teen beej teen gamla se chhe paudha banein"}), [("beej", 3), ("gamla", 3), ("paudha", 6)])
        self.assertEqual(gg.kahe(self.naam, GINTI[5]["pal"][0]), [("phal", 5)])                       # "wapas paanch", of a fruit
        self.assertEqual(gg.kahe(self.naam, {"shabd": "teen log", "cheez": "Log", "dikhe": "bheed"}), [])

    def test_the_stores_hold_one_round_and_nothing_else(self):
        q = self.got["parchi"]
        self.assertEqual({k: v["hai"] for k, v in q["jagah"].items()}, {"godaam": {"gamla": 3}, "tokri": {"beej": 3}, "kyari": {"paudha": 0}, "chatai": {"phal": 0}, "haat": {"phal": 0}})
        self.assertEqual([(h["naam"], h.get("saath")) for h in q["hisse"]], [("Maali", None), ("Dhoop", 6), ("Bechne wala", None), ("Beej nikalne wala", None)])
        self.assertEqual((q["bolte"], self.got["kahe"], self.got["kul"]), ({"wapas wala dabba": "Beej nikalne wala", "bahar wala dabba": "haat"}, self.got["kul"], self.got["kul"]))
        self.assertFalse(any(j["bhare"] for j in ghatna.se_parchi(q)["jagah"].values()))              # no more comes by itself
        self.assertEqual(BAAGH["jagah"]["tokri"]["hai"], {"beej": 6})                                 # the slip itself is as it was

    def test_each_part_has_one_turn_taken_on_one_line_and_given_on_another(self):
        self.assertTrue(self.film.get("kahani"))
        self.assertEqual((self.film["baaki"], gf.jaanch(self.film, ghatna.se_parchi(self.got["parchi"]))), ([], []))
        told = [(a["n"] + 1, a["haal"], a.get("liya") or a.get("badal")) for a in self.film["asks"] if a["kya"] == "haal"]
        self.assertEqual(told, [(2, "liya", "f1"), (3, "badal", "f1"), (4, "badal", "f2"), (6, "liya", "f4"), (7, "badal", "f4")])
        k, run = self.film["kahani"], self.film["runs"]["r0"]
        at = lambda key, n: run.ginti(key, k.shuru + k.when[n - 1][1] - 0.05)
        self.assertEqual([at("beej@tokri", 1), at("paudha@kyari", 3), at("phal@chatai", 5), at("phal@chatai", 6), at("phal@haat", 6), at("beej@tokri", 7)], [3, 6, 6, 0, 1, 3])

    def test_the_number_stands_written_only_while_so_many_are_there(self):
        k, run, stops = self.film["kahani"], self.film["runs"]["r0"], gf.padaav(self.film["runs"]["r0"])
        got = [(a["n"] + 1, m["gine"][0][1], m["itne_ka"], m["gine_se"]) for i, a in enumerate(self.film["asks"]) if (m := k.mila.get(i) or {}).get("itne_ka")]
        self.assertEqual([g[:3] for g in got], [(1, 3, "beej"), (2, 3, "beej"), (3, 6, "paudhe"), (4, 6, "phal"), (5, 6, "phal"), (6, 5, "phal"), (6, 1, "phal"), (7, 3, "beej")])
        for (_, n, name, t), thing in zip(got, ("beej", "beej", "paudha", "phal", "phal", "phal", "phal", "beej")):
            self.assertTrue(gg_pal({thing: 1}, run, stops, n, k.shuru + t), name)
        rows = [r for r in self.film["nazar"] if r.get("gine")]
        self.assertTrue(all(r["gine_se"] >= r["a"] - 0.5 and r["nag"] for r in rows))

    def test_the_eye_goes_where_the_thing_is_now(self):
        lines = [*GINTI, line(8, "Har baar ek phal bahar, bas itni si kamaai hai.", ("ek phal", "Phal", "ginna", None, "Chatai", "ek phal")), line(9, "Aur dekho, yeh phal unhi paudhon ka hai.", ("unhi paudhon", "Paudha", "chamakna", None, None, "phal chamke"))]
        film = gf.banao(gg.daur(BAAGH, lines)["parchi"], lines)
        last = [a["dekho"] for a in film["asks"] if a["n"] >= 7]
        self.assertEqual(last, [["=phal", "@haat"], ["=phal"]])                        # the mat is bare: the fruit lies at the market; and no plant is left, but what it became

    def test_a_number_that_the_chain_does_not_bear_out_lays_out_nothing(self):
        wrong = [line(1, "Saat beej lo.", ("saat beej", "Beej", "dikhna", None, None, "saat beej")), line(2, "Inse nau paudhe.", ("nau paudhe", "Beej", "roop badalna", None, "9 paudha", "x")), line(3, "Phir do phal.", ("do phal", "Paudha", "roop badalna", None, "2 phal", "x"))]
        self.assertIsNone(gg.daur(BAAGH, wrong))
        self.assertIsNone(gg.daur(BAAGH, [line(1, "Baag bada hai.", ("Baag", "Baag", "dikhna", None, None, "x"))]))
        half = [line(1, "Teen beej lo.", ("teen beej", "Beej", "dikhna", None, None, "teen beej")), line(2, "Aur paanch phal se beej nikle.", ("paanch phal", "Phal", "dikhna", None, None, "paanch phal")), line(3, "Beej lagne ke baad nahi bachta.", ("beej nahi bachta", "Beej", "mitna", None, None, "beej ki khaali jagah"))]
        with unittest.mock.patch.object(ghatna, "_baant", return_value={}):                            # less than a round: only the part they speak of has what it needs
            self.assertEqual({k: v["hai"] for k, v in gg.daur(BAAGH, half)["parchi"]["jagah"].items()}, {"godaam": {"gamla": 3}, "tokri": {"beej": 3}, "kyari": {"paudha": 0}, "chatai": {"phal": 0}, "haat": {"phal": 0}})
        paas = [GINTI[0], *(line(n, "Beej ko paas se dekho.", ("Beej", "Beej", "chamakna", None, None, "ek beej chamke")) for n in (2, 3)), GINTI[2]]
        self.assertIsNotNone(gg.daur(BAAGH, paas))
        self.assertIsNone(gg.daur(BAAGH, [*paas, line(5, "Iska chhilka dekho.", ("chhilka", "Beej", "chamakna", None, None, "ek beej chamke"))]))      # most of its lines look at one thing close: that is no count
        twice = [line(1, "Chhe beej lo.", ("chhe beej", "Beej", "dikhna", None, None, "chhe beej")), line(2, "Inse baarah paudhe.", ("baarah paudhe", "Beej", "roop badalna", None, "12 paudha", "x"))]
        self.assertEqual(gg.daur(BAAGH, twice)["parchi"]["jagah"]["tokri"]["hai"], {"beej": 6})       # two rounds at once

    def test_atoms_are_added_up_in_the_hands_and_where_they_then_lie(self):
        lines = [line(1, "Ek glucose todne wale ke haath mein hai, chhe carbon ke saath.", ("ek glucose", "Glucose", "aana-jaana", "Ras", "Todne wala", "ek glucose"), ("chhe carbon", "Carbon moti", "ginna", None, "6 moti", "6")),
                 line(2, "Usse do pyruvate bane, har ek mein teen carbon: ab bhi kul chhe carbon.", ("do pyruvate", "Glucose", "roop badalna", None, "2 pyruvate", "glucose do pyruvate bane"), ("kul chhe", "Carbon moti", "ginna", None, "6 moti", "3 + 3"))]
        got = gg.daur({**KHAMEER, "point": "p1"}, lines)
        film = gf.banao(got["parchi"], lines)
        self.assertEqual([(film["mila"][i]["gine"], film["mila"][i]["kahan"]) for i, a in enumerate(film["asks"]) if a.get("kul")], [([[1, 6]], "f1"), ([[2, 3]], "@beech")])


NAKSHA = {"picture": "dhaara-1", "at": {k: [8 + 12 * i, 20 if i % 2 else 70] for i, k in enumerate("abcdefgh")},
          "areas": {k: {"box": [2 + 12 * i, 10 if i % 2 else 55, 13 + 12 * i, 40 if i % 2 else 90], "poly": [[2 + 12 * i, 10 if i % 2 else 55], [13 + 12 * i, 10 if i % 2 else 55], [13 + 12 * i, 40 if i % 2 else 90], [2 + 12 * i, 40 if i % 2 else 90]]} for i, k in enumerate("abcdefgh")}}


class ItsLinesAreToldOnIt(unittest.TestCase):
    def stage(self, bina, ginti=GINTI, duniya="Goliyon ki ginti"):
        self.md = "== b1: x\n" + "\n".join(f"{x['n']}. [p9] {x['bol']}" for x in ginti) + "\n"
        soch = {"films": {"b1": {"lines": [{"n": x["n"], "pal": x["pal"]} for x in ginti]}}}
        plan = {"khel": [{"id": "dhaara-1", "parchi": BAAGH, "world": NAKSHA, "ghar": "Bagh"}], "nahi": [], "soch": soch, "lines_md": self.md, "bina": bina}
        out = ds.on_stage({"duniya": [{"naam": duniya, "scale": "roz"}], "lines": [{"n": x["n"], "duniya": duniya} for x in ginti]}, plan, [{"roman": x["bol"]} for x in ginti])
        return [r["duniya"] for r in out["lines"]], plan

    def test_a_world_that_only_counts_is_told_on_the_counted_round(self):
        home, plan = self.stage(["Goliyon ki ginti"])
        self.assertEqual(set(home), {"Dhaara: Beej ka chakkar, gin kar"})
        self.assertEqual([k["id"] for k in plan["khel"]], ["dhaara-1", "dhaara-1-gina-1"])
        self.assertEqual((plan["khel"][1]["world"], plan["khel"][1]["parchi"]["jagah"]["tokri"]["hai"]), (NAKSHA, {"beej": 3}))
        self.assertEqual(plan["shots"]["Dhaara: Beej ka chakkar, gin kar"]["id"], "dhaara-1-gina-1")
        film = ds.apply({"shots": [{"id": "S1", "place": "Dhaara: Beej ka chakkar, gin kar", "sentences": [{"roman": x["bol"]} for x in GINTI]}]}, plan)
        shot = film["shots"][0]
        self.assertEqual((shot["ghatna"]["parchi"]["gina"], ds.shot_pictures(film, plan)), (True, {"S1": "dhaara-1-gina-1"}))
        played = gf.for_player(shot["ghatna"], [{"text": x["bol"], "dur": 6.0, "after": 0.4} for x in GINTI], {})
        self.assertEqual((played["film"]["baaki"], [j for j in played["jaanch"] if "stands for" not in j]), ([], []))

    def test_a_painted_place_is_left_as_it_is(self):
        home, plan = self.stage([])
        self.assertEqual((set(home), len(plan["khel"])), ({"Goliyon ki ginti"}, 1))

    def test_where_a_sum_is_nowhere_to_be_found_nothing_is_told(self):
        wrong = [*GINTI[:3], line(4, "Aur kul saat carbon ho gaye, dekho zara.", ("kul saat", "Carbon moti", "ginna", None, "7 moti", "x"))]
        khel = {"id": "d", "parchi": {**BAAGH, "cheez": {**BAAGH["cheez"], "gamla": {"naam": "Glucose", "bahut": "gamle"}}}}      # (six carbon in each pot, so that there is something to add up)
        self.assertIsNone(ds.gina_hua(khel, wrong, 1))
        self.assertIsNotNone(ds.gina_hua(khel, wrong[:3], 1))


class WhoseTurnALineTells(unittest.TestCase):
    """What the counted lines of 11.7.2 taught the reading of a line, on every chain."""
    def ask(self, *pal, bol="Yeh dekho."):
        model = ghatna.se_parchi(BAAGH)
        got = gf.maang(BAAGH, model, gf.Naam(BAAGH, model), line(1, bol, pal))
        return [(a["kya"], a.get("haal"), a.get("badal")) for a in got]

    def test_two_that_one_part_takes_are_joined_by_it(self):
        self.assertEqual(self.ask("juda", "Gamla", "judna", None, None, "gamla mein beej lage"), [("haal", "badal", "f1")])
        self.assertEqual(self.ask("juda", "Gamla", "judna", None, None, "gamla phal se jude")[0][0], "dekho")      # no part takes these two

    def test_what_is_only_in_a_parts_hands_breaks_where_that_part_gives(self):
        self.assertEqual(self.ask("do paudha", "Bada gola", "tootna", None, None, "gola toot kar do bane"), [("haal", "badal", "f1")])
        self.assertEqual(self.ask("do tukde", "Bada gola", "tootna", None, None, "gola toote"), [("nahi", None, None)])

    def test_what_is_no_more_has_been_taken(self):
        self.assertEqual(self.ask("beej nahi rehta", "Beej", "mitna", None, None, "beej ki khaali jagah"), [("haal", "badal", "f1")])


if __name__ == "__main__":
    unittest.main()
