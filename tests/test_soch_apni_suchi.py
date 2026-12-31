"""What the writer's own lists of things showed (28 December 2026, 2.2's 173 measuring lines looked at one by one beside the
script): the picture set for what stands together, and lines that code had called done and were not."""
import copy
import json
import tempfile
import unittest
from pathlib import Path

from bie.brain import soch_film, soch_karo, vastu
from tests.test_soch_karo import G, MODEL, THINGS, film, on, pal

TABLE = {"naam": "Table", "card": "naap.talika", "maan": {"khaane": 5, "panktiyan": 2, "naam": "Δt | t₁ | t₂ | Δx | Δx/Δt", "p1": "2.0 | 3.0 | 5.0 | 7.84 | 3.92", "p2": "1.0 | 3.5 | 4.5 | 3.86 | 3.86"}}
BOARD = {"naam": "Card", "card": "naap.board", "maan": {"naam": "sutra", "panktiyan": 3}}
RAIL = {"naam": "x-axis", "card": "naap.rekha", "maan": {"se": -30, "tak": 30, "naam": "v (m s⁻¹)"}}
TEER = [{"naam": "Teer", "card": "naap.teer", "par": "x-axis", "kahan": 0, "maan": {"maan": 24, "disha": 1, "naam": "v", "ikai": "m s⁻¹"}},
        {"naam": "Ulta teer", "card": "naap.teer", "par": "x-axis", "kahan": 0, "maan": {"maan": -24, "disha": -1, "naam": "v", "ikai": "m s⁻¹"}}]


class Mandal(unittest.TestCase):
    """The picture is set for the things that are in it together, not for all a world has."""

    def test_a_thing_that_is_alone_has_the_picture(self):
        rows = [("Pehle graph dekho", pal("graph", G, "dikhna", "graph")), ("Curve chadhta hai", pal("Curve", "Curve", "chamakna", "curve")),
                ("Ab table dekho", pal("table", "Table", "dikhna", "khaali table")), ("Pehli row mein Δt = 2.0 s hai", pal("Δt = 2.0 s", "Table", "dikhna", "pehli row")),
                ("Doosri row mein Δt = 1.0 s hai", pal("Δt = 1.0 s", "Table", "dikhna", "doosri row")), ("Aur Δx = 3.86 hai", pal("Δx = 3.86", "Table", "dikhna", "3.86")),
                ("Average 3.86 hai", pal("3.86", "Table", "dikhna", "Δx/Δt khaane mein 3.86"))]
        things = [x for x in copy.deepcopy(THINGS) if x["naam"] in (G, "Curve")] + [copy.deepcopy(TABLE)]
        _, _, at = film(rows, things)
        self.assertEqual((at[2][G]["chaudai"], at[6]["Table"]["chaudai"], at[6][G]["dikhe"]), (64, 84, 0))      # 28 and 57 when they shared it for good
        self.assertAlmostEqual(at[6]["Table"]["hat_x"], 0, delta=0.5)

    def test_stretches_are_cut_where_it_costs_least(self):
        a, ab, b = frozenset("a"), frozenset("ab"), frozenset("b")
        self.assertEqual([(i, j) for i, j, _ in soch_film.mandal([a] * 4 + [ab] * 4)], [(0, 4), (4, 8)])
        self.assertEqual([(i, j) for i, j, _ in soch_film.mandal([ab, a, ab])], [(0, 3)])                        # nothing is moved for one line
        self.assertEqual([c[2] for c in soch_film.mandal([a, a, b, b])], [a, b])                                # two that never meet each have it whole

    def test_a_things_place_moves_and_what_stands_on_it_goes_along(self):
        world = vastu.things(soch_film.duniya([dict(x, gati="gaadi") for x in copy.deepcopy(THINGS)], MODEL))
        x, y, _, _ = vastu._chain(world, world["P"])
        vastu.change(world, G, {"hat_x": 10, "hat_y": -3})
        moved = vastu._chain(world, world["P"])
        self.assertEqual((round(moved[0] - x, 6), round(moved[1] - y, 6)), (10, -3))

    def test_two_things_never_lie_on_each_other(self):
        rows = [("Graph aur table aur card", pal("Graph", G), pal("table", "Table", "dikhna", "khaali table"), pal("card", "Card", "dikhna", "card: x = 0.08 t³")),
                ("Gaadi sadak par hai", pal("Gaadi", "Gaadi", "dikhna", "gaadi"))]
        _, left, _ = film(rows, copy.deepcopy(THINGS) + [copy.deepcopy(TABLE), copy.deepcopy(BOARD)])
        self.assertFalse([w for why in left.values() for w in why if " lies on " in w])
        world = vastu.things({"cheezein": [dict(copy.deepcopy(BOARD), x=50, y=50), dict(copy.deepcopy(BOARD), naam="Doosra", x=50, y=55)]})
        self.assertEqual(soch_karo.ek_par_ek(world), ["Card lies on Doosra"])

    def test_a_long_line_is_not_put_in_the_narrow_column(self):
        long = dict(copy.deepcopy(BOARD), maan={"naam": "sutra", "panktiyan": 2, "p1": "constant ka derivative = 0 hota hai"})
        seat = soch_film.khaane_do([{"naam": G, "card": "naap.graph"}, long])
        self.assertEqual((seat["Card"][2], seat["Card"][1] > seat[G][1]), (54, True))
        self.assertEqual(soch_film.khaane_do([{"naam": G, "card": "naap.graph"}, BOARD])["Card"][2], 28)


class SochaHua(unittest.TestCase):
    def test_a_graph_nobody_speaks_of_leaves_and_comes_back_with_its_curve(self):
        other = [{"naam": "Doosre axes", "card": "naap.graph", "maan": {"x_se": 0, "x_tak": 4, "y_se": 0, "y_tak": 40, "x_naam": "t (s)", "y_naam": "x (m)"}},
                 {"naam": "Seedhi line", "card": "naap.tukde", "par": "Doosre axes", "maan": {"kone": 2, "x1": 0, "y1": 0, "x2": 4, "y2": 40}}]
        rows = [("Curve dekho", pal("Curve", "Curve", "chamakna", "curve"))] + \
               [(f"Seedhi line dekho {k}", pal("Seedhi line", "Seedhi line", "chamakna", "line chamke")) for k in "abcde"] + [("Ab point P", pal("P", "P", "chamakna", "P chamke"))]
        _, _, at = film(rows, [x for x in copy.deepcopy(THINGS) if x["naam"] in (G, "Curve", "P")] + other)
        self.assertEqual([at[n][G]["dikhe"] for n in (1, 2, 5, 7)], [1, 0, 0, 1])
        self.assertEqual((at[2]["Curve"]["dikhe"], at[7]["Curve"]["dikhe"], at[7]["Doosre axes"]["dikhe"]), (0, 1, 0))

    def test_a_fraction_is_its_chords_own(self):
        # 2.2c line 5: a chord 1 s wide over "7.84 m ÷ 2 s"
        things = copy.deepcopy(THINGS) + [{"naam": "Ausat", "card": "naap.bhaag", "saath": "Chord AB", "maan": {"upar_naam": "Δx", "neeche_naam": "Δt"}}]
        _, left, at = film([("Interval chhota karo, average dekho", pal("chhota karo", "Chord AB", "roop badalna", "line chhoti", "Δt = 1 s"), pal("average", "Ausat", "dikhna", "Δx/Δt"))], things)
        self.assertEqual((left, at[1]["Ausat"]["neeche"], round(at[1]["Ausat"]["upar"], 4)), ({}, 1.0, 3.86))

    def test_a_point_stays_on_the_curve_while_it_moves(self):
        # 2.2e line 16: the point went to 5 s and stayed 5.12 m high
        things = [x for x in copy.deepcopy(THINGS) if x["naam"] in (G, "Curve")] + [on("Q", "naap.bindu", maan={"maan": 4, "naam": "Q"})]
        _, left, at = film([("Point Q 5 s par jaata hai", pal("5 s", "Q", "aana-jaana", "point khiske", "t = 5 s", "t = 4 s"))], things)
        self.assertEqual((left, at[1]["Q"]["maan"], round(at[1]["Q"]["uncha"], 4)), ({}, 5.0, 10.0))
        with self.assertRaises(vastu.VastuError):
            vastu.linked("Q", vastu.cards()["naap.bindu"], {"maan": "{Q.maan} + 1"}, {"Q": {"card": vastu.cards()["naap.bindu"]}})

    def test_points_put_on_a_graph_bring_no_curve_before_it_is_drawn(self):
        things = [dict(x, maan=dict(x.get("maan") or {}, dikhe=0)) for x in copy.deepcopy(THINGS) if x["naam"] in (G, "Curve", "P")]
        rows = [("Graph par point P lagao", pal("point P", "P", "dikhna", "neela point")), ("Points ko jodo toh curve", pal("curve", "Curve", "dikhna", "curve bane"))]
        _, left, at = film(rows, things)
        self.assertEqual((left, at[1]["Curve"]["dikhe"], at[2]["Curve"]["dikhe"]), ({}, 0, 1))
        _, left, _ = film([("Har pal ek point lagao", pal("ek point", "P", "dikhna", "har pal graph par ek point"))], things)
        self.assertIn("many of P are asked for", left[1][0])

    def test_a_tangent_has_a_moment_and_no_width(self):
        # 2.2f line 27: "t = 3 s se t = 4 s" made the tangent a chord 4 s wide
        _, left, at = film([("Kisi pal kam, kisi pal zyada", pal("kam", "Tangent", "aana-jaana", "tangent khiske", "t = 5 s", "t = 3 s"))])
        self.assertEqual((at[1]["Tangent"]["gap"], at[1]["Tangent"]["beech"]), (0, 5.0))

    def test_a_curve_cannot_be_bent_to_what_is_asked(self):
        _, left, _ = film([("Line neeche gire", pal("neeche gire", "Curve", "dikhna", "neeche girti line"))])
        self.assertIn("a line that goes down is asked for and the one drawn goes up", left[1][0])

    def test_a_point_named_by_its_moment_or_height_is_lit_there(self):
        _, left, at = film([("Jaise 5 s par", pal("5 s", "Curve", "chamakna", "graph par 5 s ka point chamke"))])
        self.assertEqual((left, at[1]["Curve ka 5"]["dikhe"], round(at[1]["Curve ka 5"]["uncha"], 4)), ({}, 1, 10.0))
        things = [copy.deepcopy(THINGS[0]), on("Line", "naap.tukde", maan={"kone": 2, "x1": 2, "y1": 10, "x2": 4, "y2": 20})]
        _, left, at = film([("Beech mein 15", pal("15", "Line", "chamakna", "beech mein 15 ka nishaan chamke"))], things)
        self.assertEqual((left, at[1]["Line ka 15"]["maan"], at[1]["Line ka 15"]["uncha"]), ({}, 3.0, 15.0))

    def test_an_arrow_is_the_one_that_is_meant(self):
        things = [copy.deepcopy(RAIL), *copy.deepcopy(TEER)]
        _, left, at = film([("Yeh velocity hai", pal("velocity", "Teer", "dikhna", "teer daayein")), ("Ab minus", pal("minus", "Teer", "chamakna", "teer palat kar baayein")),
                            ("Sign hata do", pal("Sign hata do", "Teer", "mitna", "dono ke sign mit jaayein")), ("Ab zero", pal("zero", "Teer", "mitna", "teer gayab"))], things, "Teer ki duniya")
        self.assertEqual((left, at[1]["Teer"]["dikhe"], at[1]["Ulta teer"]["dikhe"], at[1]["Teer"]["disha"]), ({}, 1, 0, 0))
        self.assertEqual((at[2]["Ulta teer"]["dikhe"], at[2]["Ulta teer"]["maan"]), (1, -24))
        self.assertEqual([(at[3][k]["dikhe"], at[3][k]["bina_sign"], at[3][k]["naam"]) for k in ("Teer", "Ulta teer")], [(1, 1, "|v|")] * 2)      # the sign goes, the arrows stay
        self.assertEqual([(at[4][k]["dikhe"], at[4][k]["maan"]) for k in ("Teer", "Ulta teer")], [(1, 0), (0, -24)])      # an arrow of no length, and "v = 0" where it was
        world = vastu.things({"cheezein": [{"naam": "T", "card": "naap.teer", "maan": {"maan": -24, "naam": "|v|", "bina_sign": 1}}]})
        self.assertIn("|v| = 24 m/s", [g.get("text") for g in vastu.draw(world["T"]["card"], world["T"]["maan"])])

    def test_an_arrow_or_a_dial_at_zero_is_not_an_answer(self):
        # 2.2g line 11: "speed velocity ke barabar" over an arrow with no length and a dial at 0
        things = [copy.deepcopy(RAIL), dict(copy.deepcopy(TEER[0]), maan={"maan": 0, "naam": "v", "ikai": "m s⁻¹"}), {"naam": "Meter", "card": "naap.meter", "maan": {"maan": 0, "tak": 40, "kadam": 10}}]
        _, left, _ = film([("Speed aur velocity barabar hain", pal("Speed", "Meter", "dikhna", "meter"), pal("velocity", "Teer", "dikhna", "teer"))], things, "Teer ki duniya")
        self.assertEqual(["zero" in w for w in left[1]], [True, True])
        _, left, at = film([("Velocity 10 m s⁻¹ hai", pal("10 m s⁻¹", "Teer", "dikhna", "daayein teer"))], things, "Teer ki duniya")
        self.assertEqual((left, at[1]["Teer"]["maan"]), ({}, 10.0))

    def test_a_question_does_not_write_its_own_answer(self):
        # 2.2f line 6: "velocity kya hai?" over "v = 0 m s⁻¹", the value the arrow was listed with
        things = [copy.deepcopy(RAIL), dict(copy.deepcopy(TEER[0]), maan={"maan": 0, "naam": "v", "ikai": "m s⁻¹"})]
        _, left, at = film([("Uski velocity kya hai?", pal("velocity kya", "Teer", "dikhna", "teer ki khaali jagah")), ("Velocity 10 m s⁻¹ hai", pal("10 m s⁻¹", "Teer", "chamakna", "10 m s⁻¹ ka teer"))], things, "Teer ki duniya")
        self.assertEqual((left, [(at[n]["Teer"]["naam"], at[n]["Teer"]["ank"]) for n in (1, 2)], at[2]["Teer"]["maan"]), ({}, [("v = ?", 0), ("v", 1)], 10.0))

    def test_what_stands_on_the_screen_is_of_one_moment(self):
        """2.2f lines 3 and 12: a stopwatch at 0 s over a ball where it is at 4 s; the velocity of 2 s carried along to 4 s."""
        road = [{"naam": "Sadak", "card": "naap.rekha", "maan": {"se": 0, "tak": 20, "kadam": 5, "naam": "x (m)"}}, {"naam": "Gola", "card": "naap.bindu", "par": "Sadak", "gati": "gaadi", "maan": {"maan": 0.64, "naam": "gola"}},
                {"naam": "Velocity teer", "card": "naap.teer", "par": "Sadak", "gati": "gaadi", "maan": {"maan": 3.84, "disha": 1, "naam": "v", "ikai": "m s⁻¹"}}, {"naam": "Ghadi", "card": "naap.ghadi", "maan": {"pal": 2, "naam": "t"}}]
        rows = [("Gola aage chalta hai", pal("chalta", "Gola", "aana-jaana", "gola aage", se="0.64 m", tak="t = 6 s wali jagah")), ("Ghadi 2 s par hai", pal("Ghadi", "Ghadi", "dikhna", "ghadi")),
                ("4 s par velocity 3.84 m/s hai", pal("4 s", "Gola", "aana-jaana", "gola wahan", tak="t = 4 s wali jagah"), pal("velocity", "Velocity teer", "dikhna", "teer")),
                ("Ab gola 5 s par hai", pal("5 s", "Gola", "aana-jaana", "gola aage", tak="t = 5 s wali jagah"))]
        _, _, at = film(rows, road)
        self.assertEqual([round(at[n]["Gola"]["maan"], 4) for n in (1, 2, 3, 4)], [17.28, 0.64, 5.12, 10.0])
        self.assertEqual([at[n]["Velocity teer"]["dikhe"] for n in (3, 4)], [1, 0])

    def test_a_move_too_small_to_see_is_no_move(self):
        road = [{"naam": "Sadak", "card": "naap.rekha", "maan": {"se": 0, "tak": 20, "kadam": 5, "naam": "x (m)"}}, {"naam": "Gaadi", "card": "naap.gaadi", "par": "Sadak", "gati": "gaadi", "maan": {"maan": 0}}]
        for far, told in (("0.64 m", True), ("6 m", False)):
            _, left, _ = film([("Gaadi chal rahi hai", pal("chal", "Gaadi", "aana-jaana", "gaadi chale", se="0 m", tak=far))], road)
            self.assertEqual("not seen to move" in " ".join(left.get(1) or []), told)

    def test_an_interval_said_to_be_about_a_moment_keeps_its_middle(self):
        line = [{"naam": "Samay", "card": "naap.rekha", "maan": {"se": 2.5, "tak": 5.5, "kadam": 0.5, "naam": "t (s)"}}, {"naam": "Patti", "card": "naap.patti", "par": "Samay", "maan": {"shuru": 3.0, "lambai": 2.0, "naam": "Δt", "ikai": "s"}}]
        _, _, at = film([("4 s ke dono taraf barabar interval lo", pal("interval", "Patti", "dikhna", "patti")), ("4 s ke dono taraf ab Δt = 0.5 s hai", pal("Δt = 0.5 s", "Patti", "roop badalna", "patti sikude", tak="Δt = 0.5 s"))], line)
        self.assertEqual((at[2]["Patti"]["shuru"], at[2]["Patti"]["lambai"]), (3.75, 0.5))

    def test_the_row_a_question_asks_about_is_not_there_yet(self):
        table = {"naam": "Table", "card": "naap.talika", "maan": {"khaane": 2, "panktiyan": 3, "naam": "Δt | Δx/Δt", "p1": "2.0 | 3.92", "p2": "1.0 | 3.86", "p3": "0.001 | 3.84000002"}}
        rows = [("Aakhri column dekho", pal("column", "Table", "chamakna", "aakhri column chamke")), ("Δt = 0.001 s ki agli row mein kya aayega?", pal("Δt = 0.001 s", "Table", "dikhna", "nayi row, pehle khaane mein 0.001"))]
        _, _, at = film(rows, [table])
        self.assertEqual((at[1]["Table"]["p2"], at[1]["Table"]["p3"], at[2]["Table"]["p3"].split("|")[1].strip()), ("1.0 | 3.86", "", ""))

    def test_a_box_says_the_number_in_full_and_then_rounded(self):
        table = {"naam": "Table", "card": "naap.talika", "maan": {"khaane": 2, "panktiyan": 2, "naam": "Δt | Δx/Δt", "p1": "2.0 | 3.92", "p2": "0.01 | 3.8400"}}
        rows = [("Table dekho", pal("Table", "Table", "chamakna", "aakhri column chamke")), ("Poore ankon tak yeh 3.840002 aata hai", pal("3.840002", "Table", "dikhna", "doosri row ka doosra khaana, label: 3.840002")), ("Isko round karke likha", pal("round", "Table", "roop badalna", "3.8400", tak="3.8400"))]
        _, left, at = film(rows, [table])
        self.assertEqual([at[n]["Table"]["p2"] for n in (2, 3)], ["0.01 | 3.840002", "0.01 | 3.8400"])
        _, left, _ = film([rows[0], ("Poore ankon tak yeh 3.840002 aata hai", pal("yeh", "Table", "chamakna", "aakhri column chamke"))], [table])
        self.assertIn("3.840002 and it is written nowhere", " ".join(left[2]))      # not told by a box that reads 3.8400

    def test_a_difference_that_cannot_be_seen_is_not_done(self):
        line = [{"naam": "Rekha", "card": "naap.rekha", "maan": {"se": 3.8, "tak": 4.0, "kadam": 0.05, "naam": "Δx/Δt (m/s)"}}, {"naam": "Limit", "card": "naap.nishan", "par": "Rekha", "maan": {"maan": 3.84, "naam": "limit"}}, {"naam": "Average", "card": "naap.bindu", "par": "Rekha", "maan": {"maan": 3.84000002}}]
        both = (pal("limit", "Limit", "dikhna", "3.84 ka nishaan"), pal("average", "Average", "dikhna", "bindu"))
        _, left, _ = film([("limit aur average yahan hain", *both), ("average thoda sa upar hi rehta hai, limit se", pal("average", "Average", "chamakna", "bindu chamke"))], line)
        self.assertNotIn(1, left)
        self.assertIn("cannot be seen", " ".join(left[2]))

    def test_a_velocity_of_zero_is_said_where_its_arrow_was(self):
        _, _, at = film([("Velocity 24 hai", pal("Velocity", "Teer", "dikhna", "teer")), ("Us pal velocity bhi zero hai", pal("zero", "Teer", "mitna", "teer gayab"))], [copy.deepcopy(RAIL), copy.deepcopy(TEER[0])])
        self.assertEqual((at[2]["Teer"]["maan"], at[2]["Teer"]["dikhe"]), (0, 1))

    def test_a_piece_of_a_formula_that_stands_is_not_written_under_it(self):
        _, _, at = film([("Hum likhte hain v = lim Δt→0 Δx/Δt", pal("likhte", "Card", "dikhna", "card: v = lim(Δt→0) Δx/Δt")), ("Dekho, v = lim likha", pal("v = lim", "Card", "dikhna", "'v = lim' likha jaaye"))], [copy.deepcopy(BOARD)])
        self.assertEqual((at[2]["Card"]["p1"], at[2]["Card"]["p2"], at[2]["Card"]["roshan_p"]), ("v = lim(Δt→0) Δx/Δt", "", 1))

    def test_an_arrow_starts_at_the_thing_whose_velocity_it_is(self):
        things = [{"naam": "Sadak", "card": "naap.rekha", "maan": {"se": 0, "tak": 20, "naam": "x (m)"}}, {"naam": "Gola", "card": "naap.bindu", "par": "Sadak", "maan": {"maan": 5, "naam": ""}},
                  {"naam": "Teer", "card": "naap.teer", "par": "Sadak", "maan": {"maan": 10, "naam": "v", "ikai": "m s⁻¹"}}]
        world = vastu.things(soch_film.duniya([dict(x, gati="cheez") for x in things], MODEL))
        for at in (5, 15):
            vastu.change(world, "Gola", {"maan": at})
            self.assertAlmostEqual(vastu.spot(world, "Teer: shuru")[0], vastu.spot(world, "Gola")[0], places=2)


    def test_an_arrow_downwards_from_what_lies_on_the_ground_ends_there(self):
        # 2.4 g lines 13 to 15: the ball lay on the ground and "a = −10 m/s²" went on below it, under the subtitles
        things = [{"naam": "Oonchai", "card": "naap.rekha", "maan": {"se": 0, "tak": 50, "khadi": 1, "naam": "y (m)"}}, {"naam": "Gola", "card": "naap.bindu", "par": "Oonchai", "maan": {"maan": 45, "naam": ""}},
                  {"naam": "Teer", "card": "naap.teer", "par": "Oonchai", "maan": {"maan": -10, "naam": "a", "ikai": "m/s²"}}]
        world = vastu.things(soch_film.duniya([dict(x, gati="cheez") for x in things], MODEL, [], soch_film.JAGAH))
        y = lambda what: vastu.spot(world, what)[1]
        ground = y("Oonchai: 0")
        self.assertAlmostEqual(y("Teer: shuru"), y("Gola"), places=2)                    # up in the air it starts at the ball
        self.assertGreater(y("Teer: sira"), y("Teer: shuru"))
        vastu.change(world, "Gola", {"maan": 0})
        self.assertLessEqual(y("Teer: sira"), ground)
        self.assertGreater(y("Teer: sira"), y("Teer: shuru"))                            # and it still points down
        vastu.change(world, "Teer", {"maan": 10})
        self.assertAlmostEqual(y("Teer: shuru"), ground, places=2)                       # one that goes up starts at the ball there too
        two = vastu.things(soch_film.duniya([dict(x, gati="cheez") for x in [*things, dict(things[2], naam="Doosra")]], MODEL, [], soch_film.JAGAH))
        vastu.change(two, "Gola", {"maan": 0})
        self.assertAlmostEqual(vastu.spot(two, "Teer: shuru")[1], ground, places=2)      # two of one quantity in one lane stay one over and one under it

    def test_a_word_on_two_points_at_one_height_stands_by_them(self):
        # 2.4 g line 11: "usi height" stood on the ground, where the way ends
        things = [{"naam": "Oonchai", "card": "naap.rekha", "maan": {"se": 0, "tak": 50, "khadi": 1, "naam": "y (m)"}}, {"naam": "Raasta", "card": "naap.raasta", "par": "Oonchai", "gati": "gaadi", "maan": {}},
                  {"naam": "Jaate hue", "card": "naap.bindu", "par": "Oonchai", "maan": {"maan": 25, "naam": "jaate"}}, {"naam": "Aate hue", "card": "naap.bindu", "par": "Oonchai", "maan": {"maan": 25, "naam": "aate"}}]
        both = (pal("jaate", "Jaate hue", "dikhna", "point"), pal("aate", "Aate hue", "dikhna", "point"))
        for seen, at in (("dono point ek hi leti lakeer par, label: usi height", "Aate hue"), ("raasta chamke, label: usi height", "Raasta")):
            entries, _, _ = film([("Ball jaate aur aate usi height se guzarti hai", *both, pal("usi height", "Raasta", "bas dikhana", seen))], things)
            self.assertEqual([e["par"].split(":")[0] for e in entries["1"] if e.get("likho") == "usi height"], [at], seen)


class Likhai(unittest.TestCase):
    def test_a_table_opens_every_number_the_voice_says_at_its_word(self):
        # 2.2d line 41: two boxes stayed empty, because the car's moment said their numbers and the table's did not
        rows = [("Doosri row mein Δt = 1.0 s hai", pal("Δt = 1.0 s", "Table", "dikhna", "doosri row, khaali khaana")),
                ("3.5 s se 4.5 s tak Δx = 3.86 m hai", pal("Δx = 3.86 m", "Table", "dikhna", "Δx khaane mein 3.86"))]
        entries, left, at = film(rows, [copy.deepcopy(TABLE)], "Table ki duniya")
        self.assertEqual((left, at[2]["Table"]["p2"].split(" | ")[:4]), ({}, ["1.0", "3.5", "4.5", "3.86"]))
        first = next(e["maan"]["p2"] for e in entries["2"] if "p2" in (e.get("maan") or {}))
        self.assertNotIn("3.86", first)                 # and not before its word

    def test_a_column_read_down_in_one_line_opens_its_rows_whole(self):
        big = dict(copy.deepcopy(TABLE), maan={"khaane": 2, "panktiyan": 3, "naam": "Δt | Δx/Δt", "p1": "2.0 | 3.92", "p2": "1.0 | 3.86", "p3": "0.5 | 3.845"})
        _, left, at = film([("Number 3.92, 3.86, 3.845 kahan jaate hain", pal("3.92, 3.86, 3.845", "Table", "dikhna", "aakhri column"))], [big], "Table ki duniya")
        self.assertEqual((left, at[1]["Table"]["p2"]), ({}, "1.0 | 3.86"))

    def test_a_boards_line_grows_where_it_stands(self):
        rows = [("Hum likhte hain v = lim, phir v = lim Δt→0 Δx/Δt", pal("v = lim", "Card", "dikhna", "'v = lim'"), pal("v = lim Δt→0 Δx/Δt", "Card", "dikhna", "", "v = lim Δt→0 Δx/Δt")),
                ("Yahi dx/dt hai", pal("dx/dt", "Card", "dikhna", "equation ke aage '= dx/dt' jude")), ("dx/dt naya nahi", pal("dx/dt", "Card", "roop badalna", "sikud kar dx/dt", "dx/dt"))]
        _, left, at = film(rows, [copy.deepcopy(BOARD)], "Card ki duniya")
        self.assertEqual((left, [at[3]["Card"][p] for p in ("p1", "p2")]), ({}, ["v = lim Δt→0 Δx/Δt = dx/dt", ""]))

    def test_the_end_of_an_equation_is_written_with_what_it_is_equal_to(self):
        _, left, at = film([("Toh v = d/dt(a + bt²) = 2bt", pal("2bt", "Card", "dikhna", "khul kar 2bt", "2bt"))], [copy.deepcopy(BOARD)], "Card ki duniya")
        self.assertEqual((left, at[1]["Card"]["p1"]), ({}, "v = d/dt(a + bt²) = 2bt"))
        self.assertEqual(soch_karo._awaaz_sutra("Dekho, (t + Δt)² − t² = 2tΔt + (Δt)² hota hai."), "(t + Δt)² − t² = 2tΔt + (Δt)²")

    def test_the_answer_is_not_written_before_it_is_said(self):
        board = dict(copy.deepcopy(BOARD), maan={"naam": "hisaab", "panktiyan": 3, "p1": "t = 4 s: x = 0.08 × 64 = 5.12 m"})
        _, _, at = film([("Pehle t = 4 s lo", pal("t = 4 s", "Card", "dikhna", "card par t = 4 s"))], [board], "Card ki duniya")
        self.assertEqual(at[1]["Card"]["p1"], "t = 4 s")

    def test_a_number_said_whole_is_written_whole(self):
        things = [{"naam": "Dal", "card": "naap.rekha", "maan": {"se": 3.8, "tak": 4, "naam": "ratio (m/s)"}}, {"naam": "Bindu", "card": "naap.bindu", "par": "Dal", "maan": {"maan": 3.92, "ank": 1, "naam": ""}}]
        _, left, at = film([("Number 3.84000002 par hai", pal("3.84000002", "Bindu", "aana-jaana", "khiske", "3.84000002")), ("Aur 3.86 par", pal("3.86", "Bindu", "aana-jaana", "khiske", "3.86"))], things, "Dal ki duniya")
        self.assertEqual((left, at[1]["Bindu"]["naam"], at[1]["Bindu"]["ank"], at[2]["Bindu"]["naam"], at[2]["Bindu"]["ank"]), ({}, "3.84000002", 0, "", 1))

    def test_what_a_board_had_lit_is_out_when_the_voice_is_elsewhere(self):
        two = [copy.deepcopy(BOARD), dict(copy.deepcopy(BOARD), naam="Doosra")]
        _, left, at = film([("Pehla: a = b", pal("a = b", "Card", "dikhna", "card: a = b")), ("Doosra: c = d", pal("c = d", "Doosra", "dikhna", "card: c = d"))], two, "Card ki duniya")
        self.assertEqual((left, at[1]["Card"]["roshan_p"], at[2]["Card"]["roshan_p"], at[2]["Doosra"]["roshan_p"]), ({}, 1, 0, 1))


class LikhneWale(unittest.TestCase):
    """What the writer is told, and what is never put on him."""

    def problems(self, things):
        form = {"kiska": {"Curve": "gaadi"}, "saamaan": {"D": things}, "lines": [{"n": 1, "pal": [pal("x", things[0]["naam"])]}]}
        return soch_karo.saamaan_problems(form, {"duniya": [{"naam": "D", "scale": "abstract"}], "lines": [{"n": 1, "duniya": "D"}]}, MODEL)

    def test_a_table_names_its_columns(self):
        # ph28 stopped on "naam": "Table 2.1", after 18 minutes of the writer's work
        bad = dict(copy.deepcopy(TABLE), maan=dict(TABLE["maan"], naam="Table 2.1"))
        self.assertIn("naam is the headings of its columns", self.problems([bad])[0])
        self.assertEqual(self.problems([copy.deepcopy(TABLE)]), [])

    def test_a_mark_stands_on_a_number_line(self):
        hand = on("Haath", "naap.nishan", maan={"maan": 4, "naam": "haath"})
        self.assertIn("a mark (naap.nishan) stands on a number line", " ".join(self.problems([copy.deepcopy(THINGS[0]), hand])))
        _, left, _ = film([("Haath se banao", pal("Haath", "Haath", "dikhna", "haath aaye"))], copy.deepcopy(THINGS) + [hand])
        self.assertIn("Haath is not among this world's things", left[1][0])

    def test_a_place_he_gives_is_not_taken_and_not_an_error(self):
        there = dict(copy.deepcopy(BOARD), x=400, y=300, maan=dict(BOARD["maan"], chaudai=300))
        self.assertEqual(self.problems([there]), [])

    def test_codes_own_fault_stops_one_world_and_nothing_else(self):
        real = soch_karo.ek_duniya
        def broken(naam, *rest):
            if naam == "A":
                raise IndexError("list index out of range")
            return real(naam, *rest)
        form = {"saamaan": {"A": [copy.deepcopy(BOARD)], "B": [copy.deepcopy(BOARD)]}, "lines": [{"n": n, "pal": [pal("a = b", "Card", "dikhna", "card: a = b")]} for n in (1, 2)]}
        tags = {"duniya": [{"naam": w, "scale": "abstract"} for w in "AB"], "lines": [{"n": 1, "duniya": "A"}, {"n": 2, "duniya": "B"}]}
        try:
            soch_karo.ek_duniya = broken
            got = soch_karo.likho(form, tags, ["Yeh a = b", "Yeh a = b"], MODEL)
        finally:
            soch_karo.ek_duniya = real
        self.assertEqual((got["bane"], got["baaki"][1][0].startswith(soch_karo.RUKA)), ([2], True))

    def test_a_run_that_stopped_before_its_bundle_can_be_mended(self):
        import sys
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
        import vm_claude_tags
        held = {"soch.json": {"films": {"h2-2x": {"lines": []}}}, "tags-h2-2x.json": {"heading": "2.2", "vastu_kosh": [], "duniya": [], "lines": [{"n": 1}]}}
        def read(base, name):
            if name not in held:
                raise OSError(f"HTTP Error 404: {name}")      # as a web address answers
            return held[name]
        with tempfile.TemporaryDirectory() as folder:
            self.assertEqual(vm_claude_tags.pichhla("run", Path(folder), ["h2-2x"], read), ["h2-2x"])
            self.assertTrue((Path(folder) / "film-h2-2x.txt").read_text(encoding="utf-8").startswith("1 |"))


if __name__ == "__main__":
    unittest.main()
