"""Sizes on one line, from an atom to a man (bie/brain/seedhi.py, cards naap.seedhi and naap.qad; NIYAM TG-222; 1 January 2027). The things and sentences here are our own."""
import itertools
import math
import unittest

from bie.brain import seedhi, soch_karo, vastu
from tests.test_saamaan import film, pal, there

LINE = {"naam": "Seedhi", "card": "naap.seedhi"}


def qad(naam, size, **maan):
    return {"naam": naam, "card": "naap.qad", "maan": {"maan": size, "naam": naam, **maan}}


THINGS = [LINE, qad("Chawal", "6 mm"), qad("Dhool", "2–10 µm"), qad("Dhaga", "0.2 mm"), qad("Parda", "3 m", guna_se="Dhaga"), qad("Keeda", "4 mm")]


class WhatASizeSays(unittest.TestCase):
    def test_it_is_read_with_its_unit(self):
        self.assertEqual([round(v, 12) for v in seedhi.metre("0.3 nm aur 7 µm, phir 15 cm")], [3e-10, 7e-6, 0.15])
        self.assertAlmostEqual(seedhi.metre("10–40 µm")[0], 2e-5)            # on a line of tens the middle of 10 and 40 is 20
        self.assertEqual(seedhi.metre("5 kg, 20 guna, 3 mitti"), [])

    def test_a_thing_is_as_large_as_its_number_or_its_words(self):
        self.assertEqual(seedhi.qad({"naam": "x", "maan": {"maan": 2e-6}}), 2e-6)
        self.assertAlmostEqual(seedhi.qad({"naam": "x", "maan": {"maan": "2 µm"}}), 2e-6)
        self.assertEqual(seedhi.qad({"naam": "Cheenti", "maan": {}}), 0.0)


class TheLineAndWhatStandsOnIt(unittest.TestCase):
    def setUp(self):
        self.list = seedhi.taiyaar(THINGS)
        self.world = vastu.things({"cheezein": self.list})

    def test_ten_times_as_large_is_one_step_everywhere(self):
        per = [vastu.spot(self.world, f"{n}: neeche")[0] for n in ("Keeda", "Dhaga", "Parda")]
        a, b = math.log10(4e-3 / 2e-4), math.log10(3 / 4e-3)
        self.assertAlmostEqual((per[0] - per[1]) / a, (per[2] - per[0]) / b, delta=0.02)
        self.assertFalse(vastu.outside(self.world))

    def test_a_size_between_two_is_written_as_the_book_says_it(self):
        words = [q["text"] for q in vastu.draw(self.world["Dhool"]["card"], self.world["Dhool"]["maan"], vastu._chain(self.world, self.world["Dhool"])[3]) if q["kind"] == "text"]
        self.assertEqual(words, ["Dhool", "2–10 µm"])

    def test_a_world_without_such_a_line_is_left_alone(self):
        other = [{"naam": "Dabba", "card": "naap.dabba", "maan": {"naam": "x"}}]
        self.assertIs(seedhi.taiyaar(other), other)

    def test_no_name_lies_on_another_or_across_a_higher_pole(self):
        sizes = ("100 nm", "300 nm", "1–2 µm", "10 µm", "10–20 µm", "80 µm", "15 cm", "2 m")
        names = ("Virus", "Mycoplasma", "Bacterium", "Nucleus", "Animal cell", "Hair", "Ostrich egg", "DNA of one cell")
        for some in itertools.combinations(range(8), 6):
            laid = seedhi.taiyaar([LINE, *(qad(names[i], sizes[i]) for i in some)])
            line, its = laid[0]["maan"], laid[1:]
            at = lambda x: (math.log10(x["maan"]["maan"]) - line["se"]) * 86 / (line["tak"] - line["se"])
            for x, y in itertools.permutations(its, 2):
                mid, half = at(x) + x["maan"].get("hat_naam", 0), vastu.lambai(x["maan"]["naam"]) * 2.3 / 2
                if y["maan"]["lamba"] > x["maan"]["lamba"]:
                    self.assertGreater(abs(at(y) - mid), half, (some, x["naam"], y["naam"]))
                elif y["maan"]["lamba"] == x["maan"]["lamba"]:
                    self.assertGreater(abs(at(y) + y["maan"].get("hat_naam", 0) - mid), half, (some, x["naam"], y["naam"]))


class AFilmOfSizes(unittest.TestCase):
    ROWS = [("Chawal ka daana 6 millimetre ka hai", pal("Chawal", "Chawal")), ("Dhool usse bahut chhoti", pal("Dhool", "Dhool")), ("Dhaga patla hai aur parda lamba", pal("Dhaga", "Dhaga"), pal("parda", "Parda")),
            ("Parda dhaage ki motai se 15,000 guna lamba", pal("15,000 guna", "Parda", "badhna", "dhaage se parde tak arc, 15,000 guna")), ("Keeda 4 millimetre se sikud kar 2 millimetre ka hua", pal("4 millimetre", "Keeda"), pal("2 millimetre", "Keeda", "ghatna", "keeda chhota ho", tak="2 mm"))]

    def test_each_comes_on_its_word_and_the_arc_on_how_many_times(self):
        lines, left, stands = film(self.ROWS, THINGS)
        self.assertEqual(left, {})
        self.assertEqual([there(stands[n], "Dhool") for n in (1, 2)], [False, True])
        self.assertEqual([stands[n]["Parda"]["maan"]["bana"] for n in (3, 4)], [0, 1])
        self.assertAlmostEqual(seedhi.kitna_guna(stands[4]["Parda"]["maan"])[0], 15000)
        words = [q["text"] for q in vastu.draw(stands[4]["Parda"]["card"], stands[4]["Parda"]["maan"], vastu._chain(stands[4], stands[4]["Parda"])[3]) if q["kind"] == "text"]
        self.assertIn("15,000 times", words)
        self.assertAlmostEqual(stands[5]["Keeda"]["maan"]["maan"], 0.002)
        self.assertEqual(vastu.crowded(stands[5], 0.5), [])

    def test_an_arc_nobody_speaks_of_is_there_from_the_first(self):
        _, left, stands = film(self.ROWS[:3], THINGS)
        self.assertEqual((left, stands[3]["Parda"]["maan"]["bana"]), ({}, 1))

    def test_the_writer_is_told_of_it_and_his_list_is_taken(self):
        said = next(x for x in soch_karo.card_suchi().split("\n") if x.startswith("  naap.qad"))
        self.assertIn("as the book says it", said)
        for word in ("hat_naam", "lamba (", "bana ("):
            self.assertNotIn(word, said)
        form = {"saamaan": {"W": THINGS}, "lines": [{"n": 1, "pal": [pal("Chawal", "Chawal")], "maan": []}]}
        self.assertEqual(soch_karo.saamaan_problems(form, {"duniya": [{"naam": "W", "scale": "abstract"}], "lines": [{"n": 1, "duniya": "W"}]}, None), [])


if __name__ == "__main__":
    unittest.main()
