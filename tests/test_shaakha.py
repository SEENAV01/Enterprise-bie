"""Boxes that lead to one another (bie/brain/shaakha.py, card naap.kadi; NIYAM TG-218; 1 January 2027). The sentences here are our own."""
import unittest

from bie.brain import naap_aankh, shaakha, vastu
from tests.test_saamaan import film, pal

box = lambda naam, neeche="": {"naam": f"{naam} dabba", "card": "naap.dabba", "maan": {"naam": naam, "neeche": neeche}}
BOXES = [box("Tez baarish"), box("Sadak band", "pul dooba"), box("Khet doobe", "fasal gayi"), box("Sabzi mehngi")]
ROWS = [("Baarish ne sabzi ko sadak ke raaste mehnga kiya", pal("sadak ke raaste", "Sadak band dabba", seen="tez baarish se pehli shaakh: sadak band"), pal("mehnga", "Sabzi mehngi dabba", seen="shaakh ka teer sabzi mehngi tak")),
        ("Par ek doosra raasta bhi hai", pal("doosra raasta", "Khet doobe dabba", seen="doosri shaakh ka khaali dabba, '?'")),
        ("Toh baarish do raaston se sabzi mehngi karti hai", pal("do raaston", "Tez baarish dabba", seen="tez baarish se do shaakhein niklein")),
        ("Band sadak se aur doobe khet se, dono se sabzi kam", pal("Band sadak", "Sadak band dabba", "chamakna", "pehli shaakh chamke"), pal("doobe khet", "Khet doobe dabba", "chamakna", "doosri shaakh chamke"), pal("kam", "Sabzi mehngi dabba", "chamakna", "dono shaakhon ke teer sabzi mehngi par"))]
B, S, K, M = (x["naam"] for x in BOXES)


def form(rows):
    return [{"n": n, "pal": list(pals)} for n, (_, *pals) in enumerate(rows, 1)]


class WhichLeadsToWhich(unittest.TestCase):
    def test_it_is_read_from_the_words_of_the_form(self):
        got = shaakha.kadiyan(form(ROWS), BOXES)
        self.assertEqual(got[1], [(B, S, "sadak ke raaste"), (S, M, "mehnga")])
        self.assertEqual(got[2], [(B, K, "doosra raasta")])
        self.assertEqual(sorted(q[:2] for q in got[3]), sorted([(B, S), (B, K)]))
        self.assertLessEqual({(S, M), (K, M)}, {q[:2] for q in got[4]})

    def test_the_forms_own_arrows_come_first(self):
        arrow = {"naam": "pehla teer", "card": "naap.kadi", "maan": {"se": "Tez baarish", "tak": "Khet doobe dabba"}}
        rows = [{"n": 1, "pal": [pal("toh", "pehla teer", "dikhna", "teer bane")]}, *form(ROWS)[1:]]
        self.assertEqual(shaakha.kadiyan(rows, [*BOXES, arrow]), {1: [(B, K, "toh")]})

    def test_boxes_that_lead_nowhere_are_left_as_they_are(self):
        rows = form([("Chaar baatein hain", pal("Chaar", B, seen="chaaron dabbe ek line mein"), pal("baatein", S, "chamakna", "dabba chamke"))])
        spec = {"cheezein": [dict(x, x=50, y=20) for x in BOXES]}
        lines = {"1": [{"badlo": B, "maan": {"dikhe": 1, "hat_x": 4}, "shabd": "Chaar"}]}
        self.assertEqual(shaakha.lagao(spec, lines, rows), set())
        self.assertEqual((spec["cheezein"][0]["y"], lines["1"][0]["maan"]["hat_x"]), (20, 4))


class WhereTheyStand(unittest.TestCase):
    def test_a_cause_is_left_of_what_comes_of_it_and_those_of_one_rank_stand_under_each_other(self):
        at, wide, high = shaakha.jagah([B, S, K, M], [(B, S), (B, K), (S, M), (K, M)])
        self.assertLess(at[B][0] + wide, at[S][0] + wide / 2)
        self.assertEqual(at[S][0], at[K][0])
        self.assertLess(at[S][0] + wide / 2, at[M][0] - wide / 2)
        self.assertEqual(at[B][1], at[M][1])
        self.assertGreater((at[K][1] - at[S][1]) * vastu.HIGH / 100, high)

    NOTES = "Upar tez baarish; baayein shaakh: khet doobe; daayein shaakh: sadak band; dono neeche sabzi mehngi."

    def test_told_from_above_down_it_stands_so(self):
        """Film b of 11.10.4, 1 January 2027: the notes said "upar ... baayein ... daayein ... neeche" of a picture that stood from left to right."""
        links = [(B, S), (B, K), (S, M), (K, M)]
        kram = shaakha.khadi(BOXES, links, ["Kitaab ka jawab: sabzi mehngi.", self.NOTES])
        self.assertEqual(kram, [B, K, S, M])
        at, wide, high = shaakha.jagah([B, S, K, M], links, kram)
        self.assertEqual((at[B][0], at[M][0], at[K][1]), (50, 50, at[S][1]))
        self.assertLess(at[K][0], at[S][0])                                 # left and right as the notes have them, not as the list has
        for a, b in ((B, S), (S, M)):
            self.assertGreater((at[b][1] - at[a][1]) * vastu.HIGH / 100, high + 4)      # an arrow has room
        self.assertLess(at[M][1] / 100 * vastu.HIGH + high / 2, shaakha.NEECHE * vastu.HIGH + .1)      # the subtitles are below
        self.assertGreater(at[S][0] - at[K][0], wide)
        for other in (["Sabzi mehngi kyun? Baarish se."], ["Upar ka hissa dekho."], []):
            self.assertEqual(shaakha.khadi(BOXES, links, other), [])
        self.assertEqual(shaakha.khadi(BOXES, [(B, S), (S, K), (K, M)], [self.NOTES]), [])      # four ranks have no room one under another

    def test_a_long_chain_and_a_ring_have_room(self):
        names = [f"d{i}" for i in range(6)]
        for links in (list(zip(names, names[1:])), list(zip(names, names[1:])) + [(names[-1], names[0])]):
            at, wide, high = shaakha.jagah(names, links)
            self.assertTrue(all(wide / 2 <= x <= 100 - wide / 2 and 8 < y < 84 for x, y in at.values()), at)
            for a in names:
                for b in names:
                    self.assertTrue(a >= b or abs(at[a][0] - at[b][0]) >= wide - .01 or abs(at[a][1] - at[b][1]) * vastu.HIGH / 100 >= high, (a, b, at))
        self.assertEqual(shaakha.taraf(names, [*zip(names, names[1:]), (names[-1], names[0])]), [])


class OnTheLinesOfAFilm(unittest.TestCase):
    def test_what_has_come_stays_and_each_arrow_grows_on_its_word(self):
        got, why, after = film(ROWS, BOXES)
        self.assertEqual(why, {})
        dikhe = lambda n: {k for k, x in after[n].items() if x["maan"].get("dikhe") and x["maan"].get("bana", 1)}
        arrow = lambda a, b: f"{a} → {b}"
        self.assertEqual(dikhe(1), {B, S, M, arrow(B, S), arrow(S, M)})
        self.assertEqual(dikhe(2), dikhe(1) | {K, arrow(B, K)})
        self.assertEqual(dikhe(4), dikhe(2) | {arrow(K, M)})                        # nothing went to make room
        self.assertEqual(len({(after[n][S]["x"], after[n][S]["y"]) for n in (1, 2, 3, 4)}), 1)
        self.assertEqual([e["shabd"] for e in got["1"] if e.get("badlo") == arrow(S, M)], ["mehnga"])
        self.assertEqual(after[3][arrow(B, K)]["maan"]["roshan"], 1)                 # spoken of again: it is lit
        self.assertEqual(after[4][K]["maan"]["naam"], "Khet doobe")
        self.assertEqual((after[2][K]["maan"]["naam"], after[3][K]["maan"]["naam"]), ("?", "?"))      # the box that is not told yet asks itself, and no "?" stands beside it
        self.assertFalse([e for e in got["2"] if e.get("likho")])

    def test_an_empty_board_has_its_first_box_from_the_first_word(self):
        """11.10.4 b line 24: three seconds of an empty blue board."""
        got, _, _ = film(ROWS, BOXES)
        line = got["1"]
        self.assertEqual(next(e["shabd"] for e in line if e.get("badlo") == B), "Baarish")
        self.assertEqual(next(e["shabd"] for e in line if e.get("badlo") == S), "sadak ke raaste")      # what comes out of it comes on its own word
        self.assertNotEqual(next((e["shabd"] for e in got["2"] if e.get("badlo") == K and e["maan"].get("dikhe")), ""), "Par")      # the board is not empty any more

    def test_an_arrow_ends_at_the_boxes_edge(self):
        _, _, after = film(ROWS, BOXES)
        world = after[4]
        x, y = vastu.spot(world, f"{B} → {S}: sira")
        box_ = world[S]
        self.assertLess(x, box_["x"] - box_["maan"]["chaudai"] / 2)
        self.assertGreater(x, box_["x"] - box_["maan"]["chaudai"] / 2 - 3)

    def test_the_forms_own_arrow_is_laid_by_code(self):
        arrows = [{"naam": "teer ek", "card": "naap.kadi", "maan": {"se": "Tez baarish", "tak": "Sadak band"}}]
        rows = [("Baarish se sadak band hui", pal("Baarish", B, seen="dabba aaye"), pal("band", "teer ek", seen="teer bane"))]
        got, why, after = film(rows, [*BOXES[:2], *arrows])
        self.assertEqual(why, {})
        self.assertEqual((after[1]["teer ek"]["maan"]["bana"], after[1][S]["maan"]["dikhe"]), (1, 1))
        self.assertGreater(after[1]["teer ek"]["maan"]["lamba"], 3)


if __name__ == "__main__":
    unittest.main()
