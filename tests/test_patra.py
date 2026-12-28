"""A film's lines as plain rows, each thing said once (bie/brain/patra.py). The lines are BIE's builders' own, no book's."""
import json
import unittest

from bie.brain import patra, soch, soch_karo
from tests.test_soch_karo_aam import MODEL

SHEET = """1 | samjhaana, misaal | ek baat | Rasta
- Cycle ruki nahi thi, pehle se chal rahi thi.
* cycle | Cycle | chamakna | cycle chamke
** ghar se bazaar | Cycle | aana-jaana | cycle chale | se ghar | tak bazaar | chuna do jagah jo sab jaante hain
= poora raasta | 3 km + 2 km | 5 km
= lauta kab | {"kab": "cycle", "x": 0} | 12 minute | chhupa
@ dono: ghar aur bazaar
+ Ghar, Bazaar

2 | hisaab | sutra | Rasta
* |v| = 4 | Speed ank | dikhna | label: |v| = 4 m/s
* pehli row | Table | dikhna | row aaye | tak 2.0 | 3.0 | 5.0
naya: do cycle ek saath
"""


class Patra(unittest.TestCase):
    def test_a_sheet_becomes_the_two_forms(self):
        tags, thought, wrong = patra.padho(SHEET, "h1a")
        self.assertEqual(wrong, [])
        first, second = tags["lines"]
        self.assertEqual((first["kaam"], first["shape"], first["duniya"]), (["samjhaana", "misaal"], "ek baat", "Rasta"))
        self.assertEqual((first["shabd"], first["kriya"], first["raasta"]), ("ghar se bazaar", "aana-jaana", "ghar → bazaar"))      # its way is where from and how far
        self.assertEqual(first["cheezein"], ["Cycle", "Ghar", "Bazaar"])
        self.assertEqual(first["dekhna"], "cycle chamke; cycle chale")
        one, two = thought["lines"]
        self.assertEqual(one["maan"], [{"kya": "poora raasta", "hisaab": "3 km + 2 km", "likho": "5 km", "screen": True},
                                       {"kya": "lauta kab", "puch": {"kab": "cycle", "x": 0}, "likho": "12 minute", "screen": False}])
        self.assertEqual((one["kise"], one["ankahi"]), ({"dono": "ghar aur bazaar"}, ["Cycle ruki nahi thi, pehle se chal rahi thi."]))
        self.assertEqual((two["pal"][0]["shabd"], two["pal"][0]["dikhe"]), ("|v| = 4", "label: |v| = 4 m/s"))      # a size's own bars part nothing
        self.assertEqual(two["pal"][1]["tak"], "2.0 | 3.0 | 5.0")                                                  # nor do a table row's
        self.assertEqual(second["naya"], "do cycle ek saath")

    def test_written_and_read_again_it_is_the_same(self):
        tags, thought, _ = patra.padho(SHEET, "h1a")
        again = patra.padho(patra.likho(tags["lines"], thought["lines"]), "h1a")
        self.assertEqual(again, (tags, thought, []))

    def test_the_lines_own_moment_is_the_one_that_moves_unless_one_is_marked(self):
        rows = "1 | samjhaana | ek baat | Rasta\n* a | Cycle | chamakna | x\n* b | Cycle | ghoomna | y\n"
        self.assertEqual(patra.padho(rows, "f")[0]["lines"][0]["shabd"], "b")
        self.assertEqual(patra.padho(rows.replace("* a", "** a"), "f")[0]["lines"][0]["shabd"], "a")
        self.assertEqual(patra.padho(rows.replace("ghoomna", "dikhna"), "f")[0]["lines"][0]["shabd"], "a")

    def test_a_row_that_cannot_be_read_is_named(self):
        for row, said in (("* cycle | Cycle | chale", "a moment is"), ("cycle chale", "a row begins with"), ("= doori | 5 km", "a number is"), ("= x | {kab: 1} | 5 km", "not JSON"),
                          ("hisaab: teen", "hisaab is not JSON")):
            wrong = patra.padho("4 | samjhaana | ek baat | Rasta\n" + row, "f")[2]
            self.assertTrue(len(wrong) == 1 and wrong[0].startswith("line 4: ") and said in wrong[0], wrong)
        self.assertIn("line 4: its first row is", patra.padho("4 | samjhaana", "f")[2][0])
        self.assertIn("a line begins with its number", patra.padho("Cycle chale", "f")[2][0])

    def test_nobodys_thing_is_said_and_empty(self):
        row = "1 | samjhaana | ek baat | Rasta\n* a | Teer | dikhna | x | kiska\n"
        got = patra.padho(row, "f")[1]["lines"][0]["pal"][0]
        self.assertEqual(got["kiska"], "")
        self.assertIn("| kiska\n", patra.likho(patra.padho(row, "f")[0]["lines"], [{"n": 1, "pal": [got]}]))

    def test_code_draws_the_same_from_a_sheet(self):
        form = {"schema": soch.SCHEMA, "film": "f", "kiska": {}, "saamaan": {"Board": [{"naam": "Card", "card": "naap.board", "maan": {"naam": "Baat", "p1": "a = b", "p2": "b = c"}}]},
                "lines": [{"n": 1, "ankahi": [], "kise": {}, "maan": [], "pal": [{"shabd": "a = b", "cheez": "Card", "kriya": "dikhna", "dikhe": "pankti", "tak": "a = b"}]},
                          {"n": 2, "ankahi": [], "kise": {}, "maan": [], "pal": [{"shabd": "b = c", "cheez": "Card", "kriya": "dikhna", "dikhe": "pankti", "tak": "b = c"}]}]}
        tags = {"duniya": [{"naam": "Board", "scale": "abstract"}], "lines": [{"n": n, "kaam": ["hisaab"], "shape": "sutra", "duniya": "Board", "cheezein": ["Card"], "kriya": "dikhna",
                                                                               "shabd": w, "raasta": "", "badlaav": "", "dekhna": "pankti"} for n, w in ((1, "a = b"), (2, "b = c"))]}
        rows, thought, wrong = patra.padho(patra.likho(tags["lines"], form["lines"]), "f")
        self.assertEqual((wrong, rows["lines"], thought["lines"]), ([], tags["lines"], form["lines"]))
        text = ["Yeh a = b", "Yeh b = c"]
        a, b = soch_karo.likho(form, tags, text, MODEL), soch_karo.likho(dict(form, lines=thought["lines"]), dict(tags, lines=rows["lines"]), text, MODEL)
        self.assertEqual(json.dumps(a, sort_keys=True), json.dumps(b, sort_keys=True))
        self.assertEqual(a["bane"], [1, 2])


if __name__ == "__main__":
    unittest.main()
