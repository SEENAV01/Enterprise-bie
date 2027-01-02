"""What people wrongly think stands in a cloud, and the cloud breaks on the word that denies it (bie/brain/soch_badal.py; NIYAM TG-201; 1 January 2027). The sentences here are our own."""
import unittest
from pathlib import Path

from bie.brain import chhaya_film, manch, soch_badal, studio_film, vastu
from tests import test_vastu
from tests.test_kata_aur_gol import AXES, MUDI
from tests.test_saamaan import film, pal

ROOT = Path(__file__).resolve().parents[1]
BOARD = {"naam": "Hisaab", "card": "naap.board", "maan": {"p1": "", "p2": ""}}
SAB = "Aksar log sochte hain ki dabbe roz barabar bikte hain"


def row(n, *pals):
    return {"n": n, "pal": list(pals)}


class WhatTheThoughtIs(unittest.TestCase):
    def test_the_forms_own_words_come_first_then_the_lines(self):
        form = row(1, pal("sochte", "Hisaab", seen="soch ka badal: roz 5 dabbe"), pal("barabar", "Hisaab", seen="badal: 4 din = 20 dabbe"))
        self.assertEqual(soch_badal.khayal(form, SAB), "roz 5 dabbe 4 din = 20 dabbe")
        self.assertEqual(soch_badal.khayal(row(1), SAB), "dabbe roz barabar bikte hain")
        self.assertEqual(soch_badal.khayal(row(1), "Log is line ko dukaan ka raasta samajh lete hain."), "is line ko dukaan ka raasta")
        self.assertEqual(soch_badal.khayal(row(1), "Hum sochte hain: dukaan band hai, par dekho"), "dukaan band hai")

    def test_a_thought_that_cannot_be_read_at_a_glance_is_not_cut_short(self):
        self.assertEqual(soch_badal.khayal(row(1), SAB + " kyunki dukaan ke saamne se guzarne wale log roz utne hi hote hain"), "")

    def test_each_link_of_a_chain_comes_on_its_own_word_or_all_stand_there_at_once(self):
        line = "Aksar log sochte hain ki baarish ki kami kachche raaste ko sukha kar gaadi tez kar deti hai."
        self.assertEqual(soch_badal.kadiyan("baarish kam→kachcha raasta sookha→gaadi tez", line, "Aksar"),
                         [["baarish kam ", "baarish"], ["→ kachcha raasta sookha ", "kachche"], ["→ gaadi tez", "gaadi"]])
        self.assertEqual(soch_badal.kadiyan("gaadi tez→baarish kam", line, "Aksar"), [])      # said the other way round
        self.assertEqual(soch_badal.kadiyan("baarish kam", line), [])

    def test_a_question_is_no_wrong_thought_and_the_forms_cloud_is_one(self):
        self.assertTrue(soch_badal.galat_soch(row(1), SAB))
        self.assertFalse(soch_badal.galat_soch(row(1), "Log aisa kyun sochte hain?"))
        self.assertFalse(soch_badal.galat_soch(row(1), "Dabbe roz barabar bikte hain"))
        self.assertTrue(soch_badal.galat_soch(row(1, pal("Dabbe", "Hisaab", seen="badal: roz 5 dabbe")), "Dabbe roz barabar bikte hain"))


class WhatIsOnlySupposed(unittest.TestCase):
    def test_what_is_not_so_is_told_from_what_can_come_true(self):
        self.assertEqual(soch_badal.agar("Agar chhat na hoti, toh paani andar aata."), ("Agar chhat na hoti", "Agar"))
        self.assertEqual(soch_badal.agar("Dekho, agar dukaan band rehti aur koi khareedta hi nahi, toh dabbe wahin pade rehte.")[0], "Agar dukaan band rehti")
        for real in ("Agar paani girta hai, toh zameen geeli hoti hai.", "Agar light na ho, toh paudha murjha jaata hai.", "Chhat na hoti."):
            self.assertEqual(soch_badal.agar(real), ("", ""), real)

    def test_it_stands_in_a_cloud_for_its_line_and_nothing_breaks_it(self):
        rows = [("Dabbe ginne ki line dekho", pal("line", "Bikri ki line", seen="line bane")), ("Agar dukaan band rehti, toh line seedhi chalti", pal("line", "Bikri ki line", "bas dikhana", "line chamke")), ("Ab teesre din ko dekho", pal("teesre", "Bikri ki line", "bas dikhana", "line chamke"))]
        got, _, _ = film(rows, [AXES, MUDI, BOARD])
        self.assertEqual([e for e in got["2"] if "soch" in e], [{"soch": "Agar dukaan band rehti", "shabd": "Agar"}])
        self.assertFalse([e for es in got.values() for e in es if "soch_toot" in e])


class WhereItIsDenied(unittest.TestCase):
    def test_on_the_line_itself_after_the_thought_or_on_one_of_the_two_after_it(self):
        ask = lambda *texts, **pals: soch_badal.inkaar(1, {int(k[1:]): row(int(k[1:]), *v) for k, v in pals.items()}, list(texts))
        self.assertEqual(ask(SAB + ", par yeh sahi nahi"), (1, "yeh sahi nahi"))
        self.assertEqual(ask(SAB, "Par aisa nahi hai"), (2, "Par"))                    # the line begins with it: the cloud is gone before what is true comes
        self.assertEqual(ask(SAB, "Ab ginte hain", "Teesre din ki ginti kehti hai ki woh baat galat thi"), (3, "galat"))
        self.assertIsNone(ask(SAB, "Ab ginte hain", "Teen din ho gaye", "Yeh galat hai"))
        self.assertIsNone(ask("Galat ginti se bacho, log sochte hain ki dabbe kam hain"))      # the "galat" before it denies something else

    def test_the_forms_own_break_says_the_word(self):
        got = soch_badal.inkaar(1, {2: row(2, pal("ginti", "Hisaab", "tootna", "badal ✕ se toote"))}, [SAB, "Asal ginti dekho"])
        self.assertEqual(got, (2, "ginti"))


class OnTheLinesOfAWorld(unittest.TestCase):
    ROWS = [("Dabbe ginne ki line dekho", pal("line", "Bikri ki line", seen="line bane")),
            (SAB, pal("sochte", "Hisaab", "likhna", "badal: roz 5 dabbe", "4 × 5 = 20")),
            ("Par aisa nahi hai, line seedhi nahi rehti", pal("aisa nahi", "Hisaab", "tootna", "badal ✕ se toote"), pal("line", "Bikri ki line", "bas dikhana", "line chamke"))]

    def test_the_thought_comes_stays_and_breaks_and_what_it_wrote_is_struck_out(self):
        got, _, _ = film(self.ROWS, [AXES, MUDI, BOARD])
        self.assertEqual([e for e in got["2"] if "soch" in e], [{"soch": "roz 5 dabbe", "shabd": "sochte", "rahe": 1}])
        self.assertFalse([e for e in got["2"] if "badal" in str(e.get("likho", ""))])      # no second writing of it as a label
        self.assertEqual([e["shabd"] for e in got["3"] if "soch_toot" in e], ["aisa nahi"])
        written = [k for e in got["2"] if e.get("badlo") == "Hisaab" for k, v in e["maan"].items() if k in ("p1", "p2") and v]
        struck = [e["maan"]["kata"] for e in got["3"] if e.get("badlo") == "Hisaab" and e["maan"].get("kata")]
        self.assertEqual(struck[:1], [int(written[0][1:])])
        self.assertFalse([e for e in got["1"] if "soch" in e])

    def test_a_thought_that_nobody_denies_has_no_cloud(self):
        got, _, _ = film(self.ROWS[:2] + [("Teesre din ginti hui", pal("ginti", "Bikri ki line", "bas dikhana", "line chamke"))], [AXES, MUDI, BOARD])
        self.assertFalse([e for es in got.values() for e in es if "soch" in e or "soch_toot" in e])

    def test_both_are_known_to_the_check_of_a_films_lines(self):
        for verb in ("soch", "soch_toot"):
            self.assertIn(verb, chhaya_film.KARO_VERBS)


class OnTheFilm(unittest.TestCase):
    LINES = [({"karo": [{"badlo": "graph", "maan": {"dikhe": 1}, "shabd": "line"}]}, "Dabbe ginne ki line dekho."),
             ({"karo": [{"soch": "roz 5 dabbe", "shabd": "sochte", "rahe": 1}]}, "Aksar log sochte hain ki roz 5 dabbe bikte hain."),
             ({"karo": [{"chamke": "graph", "shabd": "Ginti"}]}, "Ginti ki baat alag hai."),
             ({"karo": [{"soch_toot": 1, "shabd": "galat"}]}, "Woh soch galat thi.")]
    THINGS = [{"naam": "graph", "card": "naap.graph", "maan": {"x_se": 0, "x_tak": 6, "x_kadam": 1, "y_se": 0, "y_tak": 20, "y_kadam": 5}}]

    def said(self, lines):
        return [s for sh in test_vastu.InTheFixedForm().world_of(self.THINGS, lines) for s in sh["sentences"]]

    def test_the_cloud_and_its_words_stand_until_the_word_that_denies_them(self):
        said = self.said(self.LINES)
        cloud, words = [x for x in said[1]["sketch"] if x.get("style") == "soch"]
        self.assertEqual((cloud["kind"], words["kind"], words["text"]), ("cloud", "text", "roz 5 dabbe"))
        mine = {cloud["id"], words["id"]}
        self.assertFalse([u for u in said[2].get("unsketch") or [] if u["id"] in mine])
        self.assertEqual({(u["id"], u["how"], u["on"]) for u in said[3]["unsketch"] if u["id"] in mine}, {(i, "shatter", "galat") for i in mine})

    def test_one_that_is_denied_on_its_own_line_breaks_there(self):
        said = self.said([({"karo": [{"soch": "roz 5 dabbe", "shabd": "sochte"}, {"soch_toot": 1, "shabd": "galat"}]}, "Log sochte hain ki roz 5 dabbe bikte hain, par yeh galat hai.")])
        ids = {x["id"] for x in said[0]["sketch"] if x.get("style") == "soch"}
        self.assertEqual({u["id"] for u in said[0]["unsketch"] if u["how"] == "shatter"}, ids)
        self.assertEqual(len(ids), 2)

    def test_a_scene_of_photographs_leaves_these_lines_to_their_own_world(self):
        rows = [{"n": n, "duniya": "Dukaan ka hisaab"} for n in (1, 2, 3, 4)]
        karo = {"duniya": {"Dukaan ka hisaab": {"cheezein": [{"naam": "Board", "card": "naap.board"}]}}, "lines": {"1": [{"likho": "5", "par": "Board"}], "2": [{"soch": "roz 5 dabbe"}], "3": [{"soch_toot": 1}], "4": [{"likho": "3", "par": "Board"}]}}
        got = manch.apni_jagah({"scenes": [{"naam": "Dukaan", "lines": [0, 1, 2, 3], "model": "m", "cheez": []}]}, {"lines": rows}, karo)
        self.assertEqual(got["scenes"][0]["lines"], [0, 3])

    def test_the_player_draws_it_and_the_check_of_a_film_knows_it(self):
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn("it.kind==='cloud'&&st==='soch'", page)
        self.assertIn(".skfill.soch{", page)
        self.assertIn("soch", studio_film.SKETCH_STYLES)


class WhereTheCloudStands(unittest.TestCase):
    def test_it_lies_in_the_frame_round_its_words_and_its_tail_goes_over_nothing(self):
        for words in ("20 dabbe", "dabbe roz barabar bikte hain", "x" * soch_badal.LAMBAI):
            box, at = soch_badal.jagah(words, lambda w, h, places: places[0])
            (x0, y0), (x1, y1) = box[:2]
            self.assertTrue(0 < x0 < at[0] < x1 < 100 and 0 < y0 < at[1] < y1 < 40, (words, box))
            self.assertGreater(x1 - x0, vastu.lambai(words) * 2.1)                  # as wide as its words
            self.assertEqual(len(box), 3)
        full = soch_badal.jagah("20 dabbe", lambda w, h, places: places[0], [(0, 0, 100, 60)])[0]
        self.assertEqual(len(full), 2)                                               # no room under it: no tail

    def test_it_takes_the_place_that_is_free(self):
        asked = []
        box, at = soch_badal.jagah("20 dabbe", lambda w, h, places: asked.append((w, h)) or places[-1])
        self.assertLess(at[0], 40)
        self.assertTrue(asked[0][0] > 10 and asked[0][1] > 4)


if __name__ == "__main__":
    unittest.main()
