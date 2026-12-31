"""The writer's list of a measuring world is taken as it was plainly meant, and a number line can stand up. Each test is something heading
2.4's form (29 December 2026, the first written on the plain sheet) said and code could not draw; the sentences here are our own."""
import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from bie.brain import patra, saamaan, soch_karo, vastu  # noqa: E402
from bie.brain.saancha import gati  # noqa: E402

MODEL = gati.for_heading("2.4", "Class 11 Physics (NCERT), Chapter 2")      # ball: y = 25 + 20t - 5t² for 5 s; girti: falls from rest
W = "Naap ki duniya"


def pal(word, thing, act="dikhna", seen="", tak="", se=""):
    return dict({"shabd": word, "cheez": thing, "kriya": act, "dikhe": seen}, **{k: v for k, v in (("tak", tak), ("se", se)) if v})


def film(rows, things, aur=None, **kiska):
    """({line: entries}, {line: why}, the world as each line leaves it)."""
    form = {"kiska": kiska, "saamaan": {W: copy.deepcopy(things)}, "lines": [{"n": i, "pal": list(r[1:]), "maan": []} for i, r in enumerate(rows, 1)], **({"gati_aur": aur} if aur else {})}
    tags = {"duniya": [{"naam": W, "scale": "abstract"}], "lines": [{"n": i, "duniya": W} for i in range(1, len(rows) + 1)]}
    got = soch_karo.likho(form, tags, [r[0] for r in rows], MODEL, ["k1"] * len(rows))
    world, stands = vastu.things(got["karo"]["duniya"][W]), {}
    for n, entries in got["karo"]["lines"].items():
        for e in entries:
            if e.get("badlo"):
                vastu.change(world, e["badlo"], e["maan"])
        stands[int(n)] = copy.deepcopy(world)
    return got["karo"]["lines"], got["baaki"], stands


def there(world, naam):
    return bool(world[naam]["maan"].get("dikhe"))


FIELD = {"naam": "Ghar ka maidan", "card": "naap.maidan", "maan": {"x_se": -10, "x_tak": 10, "y_se": 0, "y_tak": 50}}
LINE = {"naam": "y ki lambi line", "card": "naap.rekha", "maan": {"se": 0, "tak": 50, "kadam": 5, "naam": "y (m)"}}
BALL = {"naam": "Gend", "card": "naap.gola", "maan": {"y": 25, "r": 0.6, "roop": "gend"}}
MARK = {"naam": "A (chhat)", "card": "naap.nishan", "par": "y ki lambi line", "maan": {"maan": 25, "naam": "A"}}


class TheList(unittest.TestCase):
    def test_a_board_with_more_lines_than_it_has_room_for(self):
        lines = [f"x = {i} + 1" for i in range(1, 13)]
        board = {"naam": "Board", "card": "naap.board", "maan": {"panktiyan": 8, **{f"p{i}": t for i, t in enumerate(lines, 1)}}}
        got, left, stands = film([(f"Yeh hai {t}", pal("yeh", "Board", tak=t)) for t in lines], [board])
        self.assertEqual(left, {})
        last = [stands[12]["Board"]["maan"][f"p{i}"] for i in range(1, 9)]
        self.assertIn(lines[-1], last)
        self.assertNotIn(lines[0], last)                                    # the oldest went

    def test_a_colour_in_hindi_and_an_arrow_told_whose_it_is(self):
        things, _ = saamaan.seedha([dict(FIELD), dict(LINE), dict(BALL), {"naam": "Teer", "card": "naap.teer", "maan": {"naam": "v", "ikai": "m/s", "sire_par": "Gend", "rang": "hara"}}], {"Gend": "ball", "Teer": "ball"}, MODEL, soch_karo.RANG)
        arrow = next(x for x in things if x["naam"] == "Teer")
        self.assertEqual((arrow["maan"]["rang"], arrow["par"]), ("green", "y ki lambi line"))
        self.assertNotIn("sire_par", arrow["maan"])

    def test_the_sheet_with_tak_in_the_place_of_what_is_seen(self):
        tags, soch, bad = patra.padho("1 | HISAAB | EK | D\n* v = 2t | Board | dikhna | tak v = 2t ✓\n", "f")
        self.assertEqual(bad, [])
        self.assertEqual((soch["lines"][0]["pal"][0]["tak"], soch["lines"][0]["pal"][0]["dikhe"]), ("v = 2t", "v = 2t ✓"))


class ALineThatStandsUp(unittest.TestCase):
    def test_a_field_with_an_upright_scale_is_one_line_with_the_ball_on_it(self):
        got, left, stands = film([("Gend chhat se upar jaati hai", pal("gend", "Gend", "aana-jaana", "gend upar jaaye", tak="t = 2 s wali jagah", se="A ki oonchai"))],
                                 [FIELD, LINE, MARK, BALL], Gend="ball")
        self.assertEqual(left, {})
        world = stands[1]
        self.assertNotIn("Ghar ka maidan", world)
        self.assertEqual(world["y ki lambi line"]["maan"]["khadi"], 1)
        self.assertAlmostEqual(world["Gend"]["maan"]["maan"], 45)
        ball, forty_five, five = (vastu.spot(world, k) for k in ("Gend", "y ki lambi line: 45", "y ki lambi line: 5"))
        self.assertEqual(ball, forty_five)
        self.assertLess(ball[1], five[1])                                   # higher on the picture
        self.assertEqual(ball[0], five[0])

    def test_a_displacement_goes_from_place_to_place_and_keeps_to_its_scale(self):
        arrow = {"naam": "Uthaan", "card": "naap.teer", "maan": {"maan": 1, "disha": 90, "naam": "y − y₀", "ikai": "m"}}
        top = {"naam": "B (upar)", "card": "naap.nishan", "par": "y ki lambi line", "maan": {"maan": 45, "naam": "B"}}
        _, left, stands = film([("Chhat se upar tak ki oonchai", pal("oonchai", "Uthaan", seen="A se B tak khada teer", tak="B (upar)", se="A (chhat)"))], [FIELD, LINE, MARK, top, BALL, arrow], Gend="ball", Uthaan="ball")
        world = stands[1]
        self.assertEqual((left, world["Uthaan"]["maan"]["maan"], world["Uthaan"]["maan"]["se_par"]), ({}, 20, 25))
        for window in ({}, {"se": 20, "tak": 50}):                          # when the scale comes nearer, the arrow does too
            vastu.change(world, "y ki lambi line", window or {"se": 0, "tak": 50})
            self.assertAlmostEqual(vastu.spot(world, "Uthaan: sira")[1], vastu.spot(world, "y ki lambi line: 45")[1], delta=0.05)
            self.assertAlmostEqual(vastu.spot(world, "Uthaan: shuru")[1], vastu.spot(world, "y ki lambi line: 25")[1], delta=0.05)

    def test_a_height_passed_twice_is_two_points_of_the_way(self):
        way = {"naam": "Raasta", "card": "naap.raasta", "maan": {"se": 0, "tak": 5}}
        up, down = ({"naam": k, "card": "naap.nishan", "par": "y ki lambi line", "maan": {"maan": 25, "naam": k}} for k in ("jaate hue", "aate hue"))
        _, left, stands = film([("Chhat ki oonchai par gend do baar hoti hai", pal("chhat", "Raasta", "chamakna", "raasta chamke"), pal("do baar", "jaate hue", seen="jaate hue ka point"), pal("do baar", "aate hue", seen="aate hue ka point")),
                                ("Phir gend zameen par", pal("gend", "Gend", "aana-jaana", "gend gire", tak="t = 5 s wali jagah", se="A ki oonchai"))],
                               [FIELD, LINE, MARK, BALL, way, up, down], Gend="ball", Raasta="ball")
        self.assertEqual(left, {})
        a, b = vastu.spot(stands[2], "jaate hue"), vastu.spot(stands[2], "aate hue")
        self.assertAlmostEqual(a[1], b[1])
        self.assertLess(a[0], b[0])
        self.assertAlmostEqual(vastu.spot(stands[2], "Gend")[1], vastu.spot(stands[2], "y ki lambi line: 0")[1])      # it went on; they stayed

    def test_the_gaps_of_a_strobe_are_measured_bars(self):
        field = {"naam": "Maidan", "card": "naap.maidan", "maan": {"x_se": -10, "x_tak": 10, "y_se": -80, "y_tak": 5, "ikai": "m"}}
        ball = {"naam": "Gend", "card": "naap.gola", "par": "Maidan", "maan": {"x": 0, "y": 0, "r": 1}}
        way = {"naam": "Chhaap", "card": "naap.raasta", "par": "Maidan", "maan": {"se": 0, "tak": 3, "chhaap": 1}}
        _, left, stands = film([("Har second ki doori naapo", pal("doori", "Chhaap", "naapna", "teeno gaps par naap, label: 1, 3, 5", tak="t = 3 s wali jagah"))], [field, ball, way], Gend="girti", Chhaap="girti")
        self.assertEqual(left, {})
        bars = [stands[1][f"Chhaap gap {i}"]["maan"] for i in (1, 2, 3)]
        self.assertEqual([b["naam"] for b in bars], ["1", "3", "5"])
        self.assertEqual([round(b["lambai"] / bars[0]["lambai"], 6) for b in bars], [1, 3, 5])      # the law comes out of the motion, not out of the label


class TheBoard(unittest.TestCase):
    BOARD = {"naam": "Board", "card": "naap.board", "maan": {"p1": "v = v₀ + at", "p2": "x = v₀t + ½at²", "p3": "v² = v₀² + 2ax"}}

    def lines(self, *last):
        rows = [("Pehli", pal("pehli", "Board", tak="v = v₀ + at")), ("Doosri", pal("doosri", "Board", tak="x = v₀t + ½at²")), ("Teesri", pal("teesri", "Board", tak="v² = v₀² + 2ax")), *last]
        got, left, stands = film(rows, [self.BOARD])
        return left, [stands[len(rows)]["Board"]["maan"][f"p{i}"] for i in (1, 2, 3)], stands[len(rows)]["Board"]["maan"]

    def test_one_sign_is_lit_in_every_line_it_stands_in(self):
        left, now, _ = self.lines(("Ismein t dekho", pal("t", "Board", "chamakna", "dono equations ka t chamke")))
        self.assertEqual((left, now), ({}, ["v = v₀ + a⟦t⟧", "x = v₀⟦t⟧ + ½a⟦t⟧²", "v² = v₀² + 2ax"]))
        self.assertEqual(vastu.bina_chinh(now[1]), "x = v₀t + ½at²")
        for line, sign in (("a = dv/dt", "t"), ("max t", "x"), ("v = v₀ + at", "v₀")):
            self.assertEqual(vastu.bina_chinh(soch_karo.chinh_lagao(line, sign, "roshan")), line)
        self.assertEqual(soch_karo.chinh_lagao("a = dv/dt", "t", "roshan"), "a = dv/dt")      # dt is one sign

    def test_what_was_lit_goes_out_and_several_lines_are_lit_together(self):
        left, now, maan = self.lines(("Ismein t dekho", pal("t", "Board", "chamakna", "dono equations ka t chamke")), ("Teeno yaad rakho", pal("teeno", "Board", "chamakna", "teeno equations chamkein")))
        self.assertEqual((left, now[0], maan["roshan_kai"]), ({}, "v = v₀ + at", 7))

    def test_a_piece_is_lit_where_it_stands(self):
        left, now, maan = self.lines(("Ab ½at² dekho", pal("½at²", "Board", "chamakna", "½at² chamke")))
        self.assertEqual((left, now[1], maan["roshan_p"]), ({}, "x = v₀t + ⟦½at²⟧", 2))


class TheGraph(unittest.TestCase):
    def test_its_numbers_are_whole_steps(self):
        graph = {"naam": "G", "card": "naap.graph", "maan": {"x_se": 0, "x_tak": 2, "x_kadam": 1, "y_se": -12, "y_tak": 3, "y_kadam": 5, "x_naam": "t (s)", "y_naam": "a (m/s²)"}}
        x = vastu.things({"cheezein": [dict(graph, maan=dict(graph["maan"], dikhe=1))]})["G"]
        texts = {g["text"] for g in vastu.draw(x["card"], x["maan"]) if g["kind"] == "text"}
        self.assertTrue({"−10", "−5", "0"} <= texts, texts)
        self.assertNotIn("−12", texts)

    def test_a_figure_of_signs_has_a_true_rectangle_and_writes_no_number(self):
        axes = {"naam": "Axes", "card": "naap.graph", "maan": {"x_se": 0, "x_tak": 5, "y_se": 0, "y_tak": 25, "x_naam": "t (s)", "y_naam": "v"}}
        line = {"naam": "Line AB", "card": "naap.tukde", "par": "Axes", "maan": {"x1": 0, "y1": 5, "x2": 4, "y2": 15, "kone": 2}}
        box = {"naam": "Dabba", "card": "naap.kshetra", "par": "Axes", "maan": {"y0": 5, "m": 0, "se": 0, "tak": 4, "naam": "neeche ka hissa"}}
        _, left, stands = film([("Line ke neeche ek dabba hai", pal("line", "Line AB"), pal("dabba", "Dabba", "bharna-khaali", "neeche ka rectangle bhare", tak="poora"))], [axes, line, box])
        self.assertEqual((left, stands[1]["Dabba"]["maan"]["m"], stands[1]["Dabba"]["maan"]["ank"]), ({}, 0, 0))


class ATableByItsNames(unittest.TestCase):
    TABLE = {"naam": "Table", "card": "naap.talika", "maan": {"naam": "t | y | har τ ki distance", "khaane": 3, "panktiyan": 3, "p1": "τ | y₀ | y₀", "p2": "2τ | 4y₀ | 3y₀", "p3": "3τ | 9y₀ | 5y₀"}}

    def test_a_box_and_a_column_are_found_by_what_stands_on_the_table(self):
        _, left, stands = film([("Pehla column time ka hai", pal("time", "Table", seen="t ka column bhare: τ, 2τ, 3τ", tak="t ka column, 3τ wali row")),
                                ("Doosre τ mein teen guna", pal("teen guna", "Table", seen="3y₀", tak="distance column, 2τ wali row"))], [self.TABLE])
        self.assertEqual(left, {})
        self.assertEqual([stands[1]["Table"]["maan"][f"p{i}"].split("|")[0].strip() for i in (1, 2, 3)], ["τ", "2τ", "3τ"])
        maan = stands[2]["Table"]["maan"]
        self.assertEqual((maan["p2"].replace(" ", ""), maan["roshan_p"], maan["roshan_k"]), ("2τ||3y₀", 2, 3))


    def test_a_row_named_by_its_order_opens(self):
        _, left, stands = film([("Yeh table dekho", pal("table", "Table", seen="table ki pehli do rows")), ("Teesri row bhi", pal("teesri row", "Table", seen="teesri row bane", tak="teesri row"))], [self.TABLE])
        self.assertEqual(left, {})
        self.assertEqual([bool(stands[1]["Table"]["maan"][f"p{i}"].strip(" |")) for i in (1, 2, 3)], [True, True, False])
        self.assertEqual(stands[2]["Table"]["maan"]["p3"].replace(" ", ""), "3τ|9y₀|5y₀")


class WhatIsCountedIsTrue(unittest.TestCase):
    """Lines that code had counted as drawn and that showed something false, found by looking at all twelve films (29 December 2026)."""
    ROAD = {"naam": "Sadak", "card": "naap.rekha", "maan": {"se": 90, "tak": 150, "kadam": 10, "naam": "x (m)"}}
    AXES = {"naam": "Axes", "card": "naap.graph", "maan": {"x_se": 0, "x_tak": 5, "y_se": 0, "y_tak": 25, "x_naam": "t (s)", "y_naam": "v (m/s)"}}

    def test_a_speedometer_goes_with_its_clock(self):
        dial = {"naam": "Speedometer", "card": "naap.meter", "maan": {"maan": 0, "se": 0, "tak": 30, "ikai": "m/s", "naam": "v"}}
        clock = {"naam": "Ghadi", "card": "naap.ghadi", "maan": {"pal": 0, "naam": "t"}}
        _, left, stands = film([("Zero par ruki gend aur ghadi", pal("ghadi", "Ghadi"), pal("gend", "Speedometer", tak="0 m/s")), ("Do second baad sui dekho", pal("do second", "Ghadi", "aana-jaana", "ghadi 2 s tak chale", tak="2 s"), pal("sui", "Speedometer", "chamakna", "sui chamke"))],
                               [dial, clock], Speedometer="girti", Ghadi="girti")
        self.assertEqual(left, {})
        self.assertAlmostEqual(stands[2]["Speedometer"]["maan"]["maan"], 19.6)

    def test_both_said_of_something_else_moves_one_dot(self):
        dots = [{"naam": f"Point {k}", "card": "naap.bindu", "par": "Axes", "maan": {"maan": t, "uncha": 5 + 2.5 * t, "naam": k}} for k, t in (("A", 0), ("B", 4), ("C", 2))]
        got, _, stands = film([("Yeh teen point hain", *(pal("point", d["naam"]) for d in dots)), ("Height aur base dono badhte hain", pal("dono", "Point B", "chamakna", "B chamke; height aur base dono saath"))], [self.AXES, *dots])
        self.assertEqual({e.get("chamke") or e.get("badlo") for e in got["2"]}, {"Point B"})
        got, _, _ = film([("Yeh teen point hain", *(pal("point", d["naam"]) for d in dots)), ("Teeno ek line mein hain", pal("teeno", "Point B", "chamakna", "teeno points chamkein"))], [self.AXES, *dots])
        self.assertEqual({e.get("chamke") or e.get("badlo") for e in got["2"]}, {"Point A", "Point B", "Point C"})

    def test_a_bar_told_its_length_and_a_bar_told_its_end(self):
        bar = {"naam": "Doori", "card": "naap.patti", "par": "Sadak", "maan": {"shuru": 100, "lambai": 10, "ikai": "m"}}
        for tak, long in (("20 m", 20), ("120 m", 20)):
            _, left, stands = film([("Itni doori hui", pal("doori", "Doori", "bharna-khaali", "patti lambi ho", tak=tak, se="100 m"))], [self.ROAD, bar])
            self.assertEqual((left, stands[1]["Doori"]["maan"]["shuru"], stands[1]["Doori"]["maan"]["lambai"]), ({}, 100, long))

    def test_a_curve_that_is_measured_is_not_cut(self):
        line = {"naam": "Line", "card": "naap.vakra", "par": "Axes", "maan": {}}
        _, _, stands = film([("Yeh line hai", pal("line", "Line", tak="5 s")), ("Teen second tak dekho", pal("teen second", "Line", "chamakna", "3 s tak chamke", tak="3 s"))], [self.AXES, line], Line="girti")
        self.assertEqual([stands[2]["Line"]["maan"][k] for k in ("tak", "r_se", "r_tak")], [5, 0, 3])

    def test_the_arrow_of_a_velocity_is_as_long_as_the_velocity_then(self):
        arrow = {"naam": "Teer", "card": "naap.teer", "maan": {"maan": 20, "naam": "v", "ikai": "m/s"}}
        _, left, stands = film([("Ek second baad velocity", pal("velocity", "Teer", "roop badalna", "teer chhota ho", tak="t = 1 s wali jagah"))], [FIELD, LINE, BALL, arrow], Gend="ball", Teer="ball")
        self.assertEqual((left, stands[1]["Teer"]["maan"]["maan"]), ({}, 10))

    def test_an_arrow_with_no_unit_writes_no_number_and_stands_at_the_box(self):
        field = {"naam": "Maidan", "card": "naap.maidan", "maan": {"x_se": 0, "x_tak": 10, "y_se": 0, "y_tak": 5, "zameen": 0}}
        box = {"naam": "Dabba", "card": "naap.gola", "par": "Maidan", "maan": {"x": 2, "y": 1}}
        push = {"naam": "Dhakka", "card": "naap.teer", "par": "Maidan", "maan": {"maan": 1, "naam": "F ?"}}
        _, left, stands = film([("Dhakka kisne diya?", pal("dhakka", "Dhakka", seen="dabbe par laal teer"))], [field, box, push])
        world = stands[1]
        self.assertEqual((left, world["Dabba"]["maan"]["roop"], there(world, "Dabba"), world["Dhakka"]["maan"]["ank"]), ({}, 2, True, 0))
        for i in (0, 1):
            self.assertAlmostEqual(vastu.spot(world, "Dhakka: shuru")[i], vastu.spot(world, "Dabba")[i], delta=0.05)

    def test_bars_spoken_of_together_come_each_on_its_own_number(self):
        line = {"naam": "Rekha", "card": "naap.rekha", "maan": {"se": 0, "tak": 60, "kadam": 10, "naam": "d (m)"}}
        bars = [{"naam": f"Patti {i}", "card": "naap.patti", "par": "Rekha", "maan": {"shuru": 0, "lambai": d, "naam": f"{v} m/s", "ikai": "m"}} for i, (v, d) in enumerate(((10, 8), (20, 32), (25, 50)), 1)]
        got, left, stands = film([("Yeh 8 m, 32 m aur 50 m nikle", pal("8 m, 32 m aur 50 m", "Patti 1", "bharna-khaali", "teen pattiyan ek-ek karke: 8 m, 32 m, 50 m", tak="50 m")),
                                  ("Pehli aur aakhri ko dekho", pal("pehli aur aakhri", "Patti 1", "chamakna", "pehli aur aakhri patti chamkein"))], [line, *bars])
        self.assertEqual(left, {})
        self.assertEqual({e["badlo"]: e["shabd"] for e in got["1"] if e.get("badlo", "").startswith("Patti") and e["maan"].get("dikhe")}, {"Patti 1": "8 m", "Patti 2": "32 m", "Patti 3": "50 m"})
        self.assertEqual([stands[1][b["naam"]]["maan"]["lambai"] for b in bars], [8, 32, 50])
        self.assertEqual([bool(stands[2][b["naam"]]["maan"].get("roshan")) for b in bars], [True, False, True])

    def test_an_equation_that_is_not_on_the_board_yet_is_written_when_it_is_named(self):
        board = {"naam": "Board", "card": "naap.board", "maan": {"p1": "v = v₀ + at", "p2": "v² = v₀² + 2ax"}}
        _, left, stands = film([("Pehli equation", pal("pehli", "Board", tak="v = v₀ + at")), ("Aur doosri", pal("doosri", "Board", "chamakna", "", tak="v² = v₀² + 2ax"))], [board])
        self.assertEqual((left, stands[2]["Board"]["maan"]["p2"], stands[2]["Board"]["maan"]["roshan_p"]), ({}, "v² = v₀² + 2ax", 2))


    def test_pillars_keep_their_whole_names_and_write_no_number_while_empty(self):
        three = {"naam": "Khambe", "card": "naap.khambe", "maan": {"naam1": "graph ka area", "naam2": "seedha hisaab", "ikai": "m"}}
        _, left, stands = film([("Do raaste hain", pal("do raaste", "Khambe", seen="do khaali khambe")), ("Dono se 30 metre", pal("30 metre", "Khambe", "bharna-khaali", "dono khambe badhein", tak="30 m"))], [three])
        first, then = stands[1]["Khambe"]["maan"], stands[2]["Khambe"]["maan"]
        self.assertEqual((left, f"{first['naam1']} {first['naam1b']}", first["ank"]), ({}, "graph ka area", 0))
        self.assertEqual((then["a"], then["b"], then["ank"]), (30, 30, 1))

    def test_a_sign_that_could_be_goes_with_its_line(self):
        car = {"naam": "Gaadi", "card": "naap.gaadi", "par": "Sadak", "maan": {"maan": 100}}
        arrow = {"naam": "Badlaav", "card": "naap.teer", "par": "Sadak", "maan": {"maan": 20, "ikai": "m", "naam": "Δx"}}
        rows = [("Gaadi itna aage gayi", pal("gaadi", "Gaadi", "aana-jaana", "gaadi chale", tak="120 m", se="100 m"), pal("aage", "Badlaav", seen="teer 100 m se 120 m tak")),
                ("Yeh minus bhi ho sakta tha", pal("minus", "Badlaav", "roop badalna", "teer palte", tak="−20 m")), ("Ab gaadi ko dekho", pal("gaadi", "Gaadi", "chamakna", "gaadi chamke"))]
        _, _, stands = film(rows, [self.ROAD, car, arrow], Gaadi="gaadi", Badlaav="gaadi")
        self.assertEqual([stands[i]["Badlaav"]["maan"]["maan"] for i in (1, 2, 3)], [20, -20, 20])

    def test_a_dot_is_not_moved_past_the_end_of_its_line(self):
        line = {"naam": "Line AB", "card": "naap.tukde", "par": "Axes", "maan": {"x1": 0, "y1": 5, "x2": 4, "y2": 15, "kone": 2}}
        dot = {"naam": "Point B", "card": "naap.bindu", "par": "Axes", "maan": {"maan": 4, "uncha": 15, "naam": "B"}}
        for to, bad in (("2 s", False), ("5 s", True)):
            _, left, stands = film([("B yahan hai", pal("B", "Line AB"), pal("B", "Point B")), ("Ab B khiska", pal("B", "Point B", "aana-jaana", "B line par khiske", tak=to))], [self.AXES, line, dot])
            self.assertEqual(bool(left.get(2)), bad)
            if not bad:
                a, b, now = vastu.spot(stands[1], "Line AB: shuru"), vastu.spot(stands[1], "Point B"), vastu.spot(stands[2], "Point B")
                self.assertAlmostEqual(now[1], (a[1] + b[1]) / 2, delta=0.3)      # half way along, on the line


class AnArrowOnTheScaleOfItsOwnQuantity(unittest.TestCase):
    """29 December 2026, the look at 2.3's mended form: "v = 4 m s⁻¹" went from −3 to 1 on a scale of v."""
    SCALE = {"naam": "Meter", "card": "naap.rekha", "maan": {"se": -5, "tak": 5, "kadam": 1, "naam": "v (m/s)"}}

    def arrow(self, naam, **maan):
        return {"naam": naam, "card": "naap.teer", "par": "Meter", "maan": {"maan": 3, "naam": "v", "ikai": "m/s", **maan}}

    def test_it_stands_from_nought_and_becomes_what_it_is_told(self):
        rows = [("Cycle ki velocity yeh hai", pal("velocity", "Pehla", seen="teen teer")),
                ("Pehli badh kar 5 hui, doosri palti toh minus 3, teesri palat kar chhoti, minus 2", pal("badhi", "Pehla", "roop badalna", "teer lamba ho", tak="+5 m/s", se="+3 m/s"),
                 pal("doosri palti", "Doosra", "roop badalna", "teer palte", tak="−3 m/s", se="+3 m/s"), pal("chhoti", "Teesra", "roop badalna", "teer palat kar chhota", tak="−2 m/s", se="+3 m/s"))]
        _, left, stands = film(rows, [self.SCALE, *[self.arrow(n) for n in ("Pehla", "Doosra", "Teesra")]])
        self.assertEqual(left, {})
        now = [stands[2][n]["maan"] for n in ("Pehla", "Doosra", "Teesra")]
        self.assertEqual([(m["se_par"], m["maan"]) for m in now], [(0, 5), (0, -3), (0, -2)])      # each its own, though another points that way too
        self.assertEqual(len({stands[2][n]["dy"] for n in ("Pehla", "Doosra", "Teesra")}), 3)      # all from nought: each on its own row

    def test_one_with_no_name_is_the_step_its_dot_has_just_made(self):
        dot = {"naam": "Nishaan", "card": "naap.bindu", "par": "Meter", "maan": {"maan": 4, "naam": "v"}}
        step = {"naam": "Khiskaav", "card": "naap.teer", "par": "Meter", "maan": {"maan": -1, "ikai": "m/s"}}
        rows = [("Nishaan yahan hai", pal("nishaan", "Nishaan")), ("Ek second mein nishaan itna khiska, is taraf", pal("khiska", "Nishaan", "aana-jaana", "nishaan khiske", tak="+2 m/s", se="+4 m/s"), pal("is taraf", "Khiskaav", seen="chhota teer"))]
        _, left, stands = film(rows, [self.SCALE, dot, step])
        self.assertEqual((left, stands[2]["Khiskaav"]["maan"]["se_par"], stands[2]["Khiskaav"]["maan"]["maan"]), ({}, 4, -2))
        self.assertEqual([b[1] for b in vastu.boxes(stands[2]) if b[0].split(":")[0] == "Khiskaav" and b[1]], ["−2 m/s"])      # its number alone, not "= −2 m/s" nor "v = −2 m/s"


class ACurveGoesAsItIsSaid(unittest.TestCase):
    """2.3's film e said of a curve "neeche aata hai, phir upar", and of its tangent "shuru mein slope minus": the one drawn only rose, and
    both lines were counted as done."""
    AXES = {"naam": "Axes", "card": "naap.graph", "maan": {"x_se": 0, "x_tak": 5, "y_se": 0, "y_tak": 50, "x_naam": "t (s)", "y_naam": "y (m)"}}

    def drawn(self, whose, word, slope, aur=None, **axes):
        curve = {"naam": "Rekha", "card": "naap.vakra", "par": "Axes", "maan": {}}
        touch = {"naam": "Sparsh", "card": "naap.jeeva", "par": "Axes", "saath": "Rekha", "maan": {"beech": 0.5, "gap": 0}}
        rows = [(f"Yeh rekha {word} hai", pal(word, "Rekha", seen="rekha bane", tak="2 s")), (f"Is par tangent: {slope}", pal("tangent", "Sparsh", "aana-jaana", "tangent chale", tak="t = 3 s", se="t = 0.5 s"), pal(slope, "Sparsh", "bas dikhana", slope))]
        return film(rows, [dict(self.AXES, maan=dict(self.AXES["maan"], **axes)), curve, touch], aur=aur, Rekha=whose, Sparsh=whose)[1]

    def test_the_way_of_the_line_and_the_slopes_of_its_tangent(self):
        self.assertEqual(self.drawn("ball", "upar jaati", "slope plus, phir zero, phir minus"), {})
        left = self.drawn("ball", "neeche aati", "slope plus")
        self.assertIn("goes down is asked for", " ".join(left[1]))
        self.assertNotIn(2, left)
        left = self.drawn("girti", "neeche aati", "slope minus, phir plus", y_se=-130, y_tak=10)      # what falls only falls
        self.assertEqual(set(left), {2})
        self.assertIn("slope plus is spoken of and it has none on this line", " ".join(left[2]))

    def test_a_motion_the_film_adds_is_drawn_and_asked_like_any_other(self):
        nayi = {"lauti": {"naam": "paas aakar lauti cheez", "t": [0, 5], "x0": 40, "v0": -30, "a": 12}}
        self.assertEqual(self.drawn("lauti", "neeche aati", "slope minus, phir zero, phir plus", aur=nayi), {})
        self.assertIn("goes up is asked for", " ".join(self.drawn("lauti", "upar jaati", "slope minus", aur=nayi).get(1, [])))


class WordsOfASheet(unittest.TestCase):
    """Ways of saying what is seen that heading 2.4's sheet used and code sent back (29 December 2026)."""
    BOARD = {"naam": "Board", "card": "naap.board", "maan": {"p1": "t = 7 s ya t = −2 s", "p2": "a = −4 m/s²"}}
    ROWS = [("Do jawab hain", pal("jawab", "Board", tak="t = 7 s ya t = −2 s")), ("Aur acceleration", pal("acceleration", "Board", tak="a = −4 m/s²"))]

    def board(self, text, *moments):
        got, left, stands = film([*self.ROWS, (text, *moments)], [self.BOARD])
        return got["3"], left.get(3), stands[3]["Board"]["maan"]

    def test_one_answer_of_two_is_crossed_where_it_stands(self):
        got, left, now = self.board("Minus wala nahi chalega", pal("minus", "Board", "mitna", "−2 s par ✕, woh kat jaaye"))
        self.assertEqual((left, now["p1"]), (None, "t = 7 s ya t = ⟬−2 s⟭"))
        self.assertFalse([e for e in got if "kaato" in e])                  # no cross over the whole board

    def test_the_signs_are_lit_and_a_line_is_asked_about(self):
        _, left, now = self.board("Sign dekho", pal("sign", "Board", "chamakna", "+ aur − chamkein"))
        self.assertEqual((left, now["p1"], now["p2"]), (None, "t = 7 s ya t = ⟦−⟧2 s", "a = ⟦−⟧4 m/s²"))
        got, left, now = self.board("Kya yeh theek hai?", pal("theek", "Board", "bas dikhana", "7 s ke paas '?'"))
        self.assertEqual((left, now["roshan_p"], [e.get("likho") for e in got if e.get("likho")]), (None, 1, ["?"]))

    def test_an_arrow_that_turns_with_its_ball(self):
        arrow = {"naam": "Teer", "card": "naap.teer", "maan": {"maan": 20, "naam": "v", "ikai": "m/s"}}
        got, left, stands = film([("Gend upar jakar mudti hai", pal("gend", "Gend", "aana-jaana", "gend upar mude", tak="t = 3 s wali jagah", se="t = 1 s wali jagah"),
                                   pal("mudti", "Teer", "roop badalna", "upar ka teer chhota, phir neeche", tak="neeche ka teer"))], [FIELD, LINE, BALL, arrow], Gend="ball", Teer="ball")
        self.assertEqual((left, stands[1]["Teer"]["maan"]["maan"]), ({}, -10))
        ways = [(e["badlo"], e["maan"]["maan"], e["kshan"]) for e in got["1"] if "kshan" in e]
        self.assertEqual({w for w in ways if w[2] == 1}, {("Gend", 40, 1), ("Teer", 10, 1)})
        self.assertEqual({w for w in ways if w[2] == 3}, {("Gend", 40, 3), ("Teer", -10, 3)})      # the same height again, two seconds later

    def test_an_arrow_that_comes_while_its_ball_falls_grows_with_it(self):
        from bie.brain import ek_pal
        arrow = {"naam": "Teer", "card": "naap.teer", "maan": {"maan": 20, "naam": "v", "ikai": "m/s"}}
        got, left, stands = film([("Gend sabse upar gayi", pal("upar", "Gend", "aana-jaana", "gend upar jaaye", tak="t = 2 s wali jagah", se="chhodne ki jagah")),
                                  ("Phir woh khud neeche girti hai", pal("girti", "Gend", "aana-jaana", "gend gire", tak="t = 5 s wali jagah"), pal("girti", "Teer", seen="saath neeche ka teer"))], [FIELD, LINE, BALL, arrow], Gend="ball", Teer="ball")
        self.assertEqual(left, {})
        self.assertEqual([(e["maan"]["maan"], e.get("kshan"), e["maan"].get("dikhe")) for e in got["2"] if e.get("badlo") == "Teer" and "maan" in e["maan"]], [(0, 2, None), (-30, 5, 1)])
        self.assertEqual([ek_pal.se_kab(MODEL, "ball", "x", a, b) for a, b in ((25, 45), (45, 0), (25, 0))], [0, 2, 0])      # on the roof's height twice, it leaves it the first time

    def test_big_words_end_at_the_comma(self):
        from bie.brain import maang
        self.assertEqual(maang.likhe("bade shabd: AREA, line ke neeche label A"), "AREA")
        self.assertEqual(maang.likhe('halke rang mein: "minus?", phir ✕'), "minus?")

    def test_what_stands_beside_an_upright_line_stays_in_the_picture(self):
        arrows = [{"naam": k, "card": "naap.teer", "maan": {"maan": v, "naam": n, "ikai": u}} for k, v, n, u in (("V", 20, "velocity", "m/s"), ("A", -10, "acceleration", "m/s²"), ("D", 20, "displacement", "m"))]
        marks = [dict(MARK), {"naam": "B", "card": "naap.nishan", "par": "y ki lambi line", "maan": {"maan": 45, "naam": "sabse ooncha"}}]
        _, left, _ = film([("Sab kuchh dekho", *(pal("sab", x["naam"]) for x in (*marks, BALL, *arrows)), pal("dekho", "Gend", "aana-jaana", "gend gire", tak="t = 5 s wali jagah"))], [FIELD, LINE, *marks, BALL, *arrows], Gend="ball", V="ball", A="ball", D="ball")
        self.assertFalse([w for w in left.get(1, []) if "leaves the picture" in w], left)


class WhereAWordStands(unittest.TestCase):
    """A word that the form gives to a number line stands at the place it says (2.4 g line 3: "origin" was read at 25 m, beside the roof's mark)."""
    TOP = {"naam": "Naala", "card": "naap.nishan", "par": "y ki lambi line", "maan": {"maan": 0, "naam": "N"}}

    def words(self, *pals, things=None, line="Yahan zero hai aur upar plus"):
        got, left, _ = film([(line, pal("Yahan", "A (chhat)"), *pals)], things or [FIELD, LINE, MARK, BALL], Gend="ball")
        return {e["likho"]: e["par"] for e in got["1"] if e.get("likho")}, left, got["1"]

    def test_at_its_nought_and_at_its_end(self):
        words, _, _ = self.words(pal("zero", "y ki lambi line", "dikhna", "neeche 0 ka nishaan, label: shuruaat"), pal("upar", "y ki lambi line", "chamakna", "line ki upar wali nok chamke, label: + taraf"))
        self.assertEqual(words, {"shuruaat": "y ki lambi line: 0", "+ taraf": "y ki lambi line: daayan sira"})

    def test_at_the_mark_that_stands_at_that_number(self):
        words, _, _ = self.words(pal("zero", "y ki lambi line", "chamakna", "25 ka nishaan chamke, label: chhat"))
        self.assertEqual(words, {"chhat": "A (chhat)"})
        _, _, got = self.words(pal("zero", "y ki lambi line", "dikhna", "zameen par 0 ka nishaan"), things=[FIELD, LINE, MARK, BALL, self.TOP])
        self.assertFalse([e for e in got if e.get("badlo") == "Naala" and e["maan"].get("dikhe")], "the mark N is not brought in before its name is said")

    def test_its_own_name_is_not_written_twice_and_a_cross_is_one(self):
        words, _, _ = self.words(pal("upar", "y ki lambi line", "chamakna", "poori lambi line chamke, label: y (m)"))
        self.assertEqual(words, {})
        words, _, _ = self.words(pal("upar", "y ki lambi line", "chamakna", "line par label: ✕ 30 m nahi"))
        self.assertEqual(list(words), ["✕ 30 m nahi"])


class TheTokens(unittest.TestCase):
    def test_a_sitting_in_two_parts_is_counted_whole(self):
        import vm_claude
        parts = [{"type": "result", "result": "a", "num_turns": 27, "usage": {"input_tokens": 5, "cache_read_input_tokens": 100, "output_tokens": 90000}},
                 {"type": "result", "result": "b", "num_turns": 1, "usage": {"input_tokens": 1, "cache_read_input_tokens": 200, "output_tokens": 668}}]
        got = vm_claude.read_result("\n".join(map(json.dumps, parts)))
        self.assertEqual((got["result"], got["num_turns"], vm_claude.usage_of(got)), ("b", 28, {"input_tokens": 306, "output_tokens": 90668}))


if __name__ == "__main__":
    unittest.main()
