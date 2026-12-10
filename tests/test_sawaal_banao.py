"""The imtihaan's questions made by code from a chhaya (bie/brain/sawaal_banao.py, 9 December 2026): for every heading,
with no questions written by hand."""
import gzip
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from bie.brain import chhaya_film, imtihaan, sawaal_banao  # noqa: E402

GOLD = ROOT / "bie" / "brain" / "namuna_film" / "11.6.3a"


def k7():
    with gzip.open(ROOT / "tests" / "fixtures" / "imtihaan" / "k7.json.gz", "rt", encoding="utf-8") as f:
        return json.load(f)


def one(sentence: dict) -> dict:
    base = {"roman": "", "pins": [], "moves": [], "reacts": [], "acts": [], "words": [], "sketch": [], "unsketch": [],
            "effects": []}
    return {"shots": [{"id": "S1", "place": "p", "sentences": [dict(base, **sentence)]}]}


class TheChhayaAsksItsOwnQuestions(unittest.TestCase):

    def test_11_6_3b_gets_its_exam_from_its_chhaya_and_todays_code_passes_it(self):
        d = k7()
        asked = sawaal_banao.questions(d["chhaya"], d["maps"])
        self.assertGreaterEqual(len(asked), 35)
        kinds = {q["checks"][0]["kind"] for q in asked}
        self.assertLessEqual({"waits", "has", "shows", "ends_in", "lit", "arrow_into", "table", "crowd_in", "falls_on",
                              "shrinks"}, kinds)
        film, _ = chhaya_film.write(d["chhaya"], d["maps"], d["lines"], flips=d["flips"], states=d["states"])
        exam = sawaal_banao.judge(film, d["maps"], d["chhaya"])
        self.assertGreaterEqual(exam["passed"], exam["asked"] - 2, exam["failed"])

    def test_the_golden_film_passes_the_questions_of_its_own_chhaya(self):
        # no noise: the film Navin passed meets every question its chhaya makes (its words said its own way)
        film = json.loads((GOLD / "film.json").read_text(encoding="utf-8"))
        maps = json.loads((GOLD / "maps.json").read_text(encoding="utf-8"))
        chhaya = json.loads((ROOT / "bie" / "brain" / "namuna_tags" / "11.6.3a.json").read_text(encoding="utf-8"))
        exam = sawaal_banao.judge(film, maps, chhaya)
        self.assertGreaterEqual(exam["asked"], 40)
        self.assertEqual(exam["failed"], [])

    def test_a_question_reads_its_place_from_the_right_words(self):
        maps = {"worlds": {"M": {"at": {"Intermembrane space": [84, 73], "Andar wali membrane": [36, 30]},
                                 "areas": {"Intermembrane space": {"poly": [[10, 70], [90, 70], [90, 78], [10, 78]], "share": 3},
                                           "Andar wali membrane": {"poly": [[10, 20], [90, 20], [90, 60], [10, 60]], "share": 14}}}}}
        chhaya = {"lines": [{"n": 1, "duniya": "M", "kaam": ["naya shabd"], "kriya": "dikhna", "cheezein": [],
                             "dekhna": "dono membrane ke beech ki patli jagah chamke; bade shabd 'INTERMEMBRANE SPACE' usme"},
                            {"n": 2, "duniya": "M", "kaam": ["sawaal"], "kriya": "chamakna", "cheezein": [],
                             "dekhna": "stroma se lumen ki taraf ek teer bane aur 'nahi' par ✕ se mite"}]}
        asked = sawaal_banao.questions(chhaya, maps)
        self.assertIn({"kind": "lit", "area": "Intermembrane space"}, [q["checks"][0] for q in asked])   # the space, not a membrane
        self.assertNotIn("nahi", [q["checks"][0].get("word") for q in asked])                            # a cue word, not a screen word
        self.assertIn({"kind": "waits"}, [q["checks"][0] for q in asked])
        self.assertEqual(sawaal_banao.unchecked(chhaya, asked), ["L2: stroma se lumen ki taraf ek teer bane aur 'nahi' par ✕ se mite"])


class TheNewChecks(unittest.TestCase):
    maps = {"worlds": {"p": {"at": {}}}}

    def test_a_word_shows_in_any_form_and_a_sentence_in_its_own_words(self):
        f = one({"voices": [{"text": "Mila hi nahi!", "who": "man"}], "moves": [{"what": "e-", "label": "TRANSPORT", "points": [[1, 1], [2, 2]]}]})
        self.assertTrue(imtihaan.check(f, self.maps, 1, {"kind": "shows", "word": "Nahi mila!"})[0])
        self.assertTrue(imtihaan.check(f, self.maps, 1, {"kind": "shows", "word": "TRANSPORT"})[0])
        self.assertFalse(imtihaan.check(f, self.maps, 1, {"kind": "shows", "word": "JAGAANA"})[0])

    def test_a_question_waits_a_picture_shrinks_and_the_camera_comes_close(self):
        quiet = one({"hush": True, "moves": [{"what": "e-", "points": [[1, 1], [9, 9]]}], "shrink": {"x": 90, "y": 70, "scale": 0.42},
                     "zoom": {"x": 50, "y": 50, "scale": 1.4}})
        busy = one({"moves": [{"what": "e-", "points": [[1, 1], [9, 9]]}], "zoom": {"x": 50, "y": 50, "scale": 1.0},
                    "effects": [{"type": "level"}]})
        self.assertTrue(imtihaan.check(quiet, self.maps, 1, {"kind": "waits"})[0])
        self.assertFalse(imtihaan.check(busy, self.maps, 1, {"kind": "waits"})[0])
        self.assertTrue(imtihaan.check(quiet, self.maps, 1, {"kind": "shrinks"})[0])
        self.assertFalse(imtihaan.check(busy, self.maps, 1, {"kind": "shrinks"})[0])
        self.assertTrue(imtihaan.check(quiet, self.maps, 1, {"kind": "close"})[0])
        self.assertFalse(imtihaan.check(busy, self.maps, 1, {"kind": "close"})[0])
        self.assertTrue(imtihaan.check(busy, self.maps, 1, {"kind": "effect", "type": "level"})[0])


class TheBOneReadings(unittest.TestCase):
    """What job b1's exam read wrong from 11.6.3d's chhaya (10 December 2026): the H⁺ the water gives counted as water, a
    word that breaks taken for a molecule that splits, and "teer lumen se stroma ki taraf" read as pointing into the
    lumen; and what a meeting makes in a place now counts as gathering there."""
    maps = {"worlds": {"t": {"at": {"lumen": [50, 60], "Stroma": [50, 10]},
                             "areas": {"lumen": {"poly": [[20, 45], [80, 45], [80, 75], [20, 75]], "share": 18},
                                       "Stroma": {"poly": [[0, 0], [100, 0], [100, 20], [0, 20]], "share": 20}}}}}

    def asked(self, row):
        base = {"n": 1, "duniya": "t", "kaam": ["samjhaana"], "shape": "kram", "kriya": "dikhna", "cheezein": [],
                "raasta": "", "badlaav": "", "dekhna": ""}
        return [q["why"] for q in sawaal_banao.questions({"lines": [dict(base, **row)]}, self.maps)]

    def test_what_the_badlaav_says_grows_is_what_gathers(self):
        why = self.asked({"kriya": "bharna-khaali", "cheezein": ["Paani", "H⁺", "Lumen"], "badlaav": "lumen mein H⁺ badhe",
                          "dekhna": "paani toot kar H⁺ lumen mein aayein"})
        self.assertIn("H+ gathers in lumen", why)
        self.assertNotIn("H2O gathers in lumen", why)

    def test_a_word_that_breaks_is_no_split_in_a_place(self):
        why = self.asked({"kriya": "tootna", "cheezein": ["H⁺", "Lumen"], "badlaav": "shabd do tukde: ELECTRO aur CHEMICAL",
                          "dekhna": "'ELECTROCHEMICAL' toot kar 'ELECTRO' lumen ke plus chinhon par aur 'CHEMICAL' H⁺ ki ginti par ude"})
        self.assertFalse([w for w in why if w.startswith("the split happens")])

    def test_an_arrow_from_one_place_to_another_points_into_the_second(self):
        why = self.asked({"shape": "teer-bal", "kriya": "aana-jaana", "raasta": "lumen → stroma",
                          "dekhna": "patti ke saath ek teer lumen se stroma ki taraf chale"})
        self.assertIn("the arrow points into Stroma", why)
        self.assertNotIn("the arrow points into lumen", why)

    def test_what_a_meeting_makes_inside_a_place_gathers_there(self):
        f = one({"reacts": [{"inputs": [{"what": "H2O", "from": [30, 50]}], "at": [40, 55],
                             "outputs": [{"what": "H+", "to": [35, 60]}, {"what": "H+", "to": [45, 60]}]}]})
        c = {"kind": "ends_in", "thing": "H+", "area": "lumen", "min": 2}
        maps = {"worlds": {"p": self.maps["worlds"]["t"]}}            # one() puts its line on picture "p"
        self.assertTrue(imtihaan.check(f, maps, 1, c)[0])
        outside = one({"reacts": [{"inputs": [], "at": [40, 55], "outputs": [{"what": "H+", "to": [35, 10]}]}]})
        self.assertFalse(imtihaan.check(outside, maps, 1, dict(c, min=1))[0])


if __name__ == "__main__":
    unittest.main()
