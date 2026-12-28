"""What a moment asks for is held against the screen, and the rules that came of looking at 2.2's and 2.3's drawn lines one by one (28
December 2026). Each test is a fault that was seen by eye on a line code had counted as done; the sentences here are our own."""
import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import kachcha_film  # noqa: E402

from bie.brain import ek_pal, kiski, maang, naap_aankh, soch_film, soch_karo, vastu  # noqa: E402
from bie.brain.saancha import gati  # noqa: E402

MODEL = gati.for_heading("2.3", "Class 11 Physics (NCERT), Chapter 2")      # upar_gend: v = 3 - t; neeche_gend: v = -1 - t; ramp_a, ramp_b: v = t, 2t; car: a curve
V, W = "V ke axes", "V ka graph"
AXES = {"naam": V, "card": "naap.graph", "maan": {"x_se": 0, "x_tak": 6, "x_kadam": 1, "y_se": -4, "y_tak": 4, "y_kadam": 1, "x_naam": "t (s)", "y_naam": "v (m s⁻¹)"}}


def on(naam, card, par=V, **more):
    return dict({"naam": naam, "card": card, "par": par}, **more)


def pal(word, thing, act="dikhna", seen="", tak="", se="", kiska=""):
    return dict({"shabd": word, "cheez": thing, "kriya": act, "dikhe": seen}, **{k: v for k, v in (("tak", tak), ("se", se), ("kiska", kiska)) if v})


def film(rows, things, name=W, asks=None, **kiska):
    """({line: entries}, {line: why}, the world as each line leaves it, what code gave)."""
    lines = [r[0] for r in rows]
    form = {"kiska": kiska, "saamaan": {name: copy.deepcopy(things)}, "lines": [{"n": i, "pal": list(r[1:]), "maan": (asks or {}).get(i, [])} for i, r in enumerate(rows, 1)]}
    tags = {"duniya": [{"naam": name, "scale": "abstract"}], "lines": [{"n": i, "duniya": name} for i in range(1, len(rows) + 1)]}
    got = soch_karo.likho(form, tags, lines, MODEL, ["k1"] * len(rows))
    world, stands = vastu.things(got["karo"]["duniya"][name]), {}
    for n, entries in got["karo"]["lines"].items():
        for e in entries:
            if e.get("badlo"):
                vastu.change(world, e["badlo"], e["maan"])
        stands[int(n)] = {k: dict(x["maan"]) for k, x in world.items()}
    return got["karo"]["lines"], got["baaki"], stands, (tags, got, lines)


def notes(entries):
    return [(e["likho"], e["par"]) for e in entries if e.get("likho")]


class Maang(unittest.TestCase):
    """What ``dikhe`` asks for is read into pieces, and a piece that is not there leaves the line undone."""
    def test_the_pieces(self):
        self.assertEqual([(n, w) for n, w, _ in maang.ginti("chaar chhote graph, dono tangent")], [(4, "graph"), (2, "tangent")])
        self.assertEqual(maang.ank("patti 2.5 m ki, 4 tukde"), [(2.5, "m")])
        self.assertEqual((maang.likhe("label: v kam, phir ruk"), maang.likhe("ghadi: gend chale")), ("v kam", ""))

    def test_a_line_is_not_done_by_a_glow(self):
        things = [AXES, on("Line", "naap.vakra", maan={"se": 0, "tak": 5})]
        for seen, want in (("teen graph saath", "3 graph are asked for and 1 stands there"), ("line ke paas teer", "a teer is asked for"), ("kone mein chhoti tasveer", "a small picture beside"),
                           ("line par −2.5 m s⁻¹", "-2.5 m s⁻¹ is asked for")):
            _, left, _, _ = film([("Yeh line dekho", pal("line", "Line", "chamakna", seen))], things, Line="upar_gend")
            self.assertTrue(any(want in w for w in left.get(1, [])), (seen, left))
        _, left, _, _ = film([("Yeh line dekho", pal("line", "Line", "chamakna", "line chamke"))], things, Line="upar_gend")
        self.assertEqual(left, {})


class Kiski(unittest.TestCase):
    """Whose motion a curve shows in this world, and the line of two motions."""
    def test_the_worlds_own_word_goes_before_the_films(self):
        things = [AXES, on("Line", "naap.vakra")]
        rows = [{"n": 1, "pal": [pal("a", "Line", kiska="neeche_gend")]}, {"n": 2, "pal": [pal("b", "Line", kiska="neeche_gend")]}]
        self.assertEqual(kiski.malik(things, rows, {"kiska": {"Line": "upar_gend"}}, MODEL)[1]["gati_yahan"], "neeche_gend")
        shape = [dict(AXES, maan=dict(AXES["maan"], y_se=0, y_tak=5, y_naam="x (m)")), on("Line", "naap.vakra", maan={"a": 4.5, "b": -3, "c": 0.5, "d": 0, "se": 0, "tak": 6})]
        got = kiski.malik(shape, [{"n": 1, "pal": [pal("a", "Line")]}], {"kiska": {"Line": "upar_gend"}}, MODEL)[1]
        self.assertEqual((got["gati_yahan"], got["apni"]), ("", [4.5, -3.0, 0.5, 0.0]))             # a shape that is nobody's motion stays as it was typed

    def test_one_number_is_one_balls_on_one_line_and_anothers_on_the_next(self):
        rows = [{"pal": [pal("a", "Ank")]}, {"pal": [pal("b", "Ank", kiska="neeche_gend")]}]
        self.assertEqual(kiski.har_line(rows, {"Ank": "upar_gend"}), [{"Ank": "upar_gend"}, {"Ank": "neeche_gend"}])

    def test_a_line_that_falls_is_a_second_curve_and_not_the_first_one_again(self):
        things = [dict(AXES, maan=dict(AXES["maan"], y_se=-5, y_tak=7)), on("Seedhi line", "naap.vakra", maan={"se": 0, "tak": 5})]
        rows = [("Yeh line chadhti hai", pal("line", "Seedhi line", "dikhna", "line upar chadhe")), ("Iska slope plus hai", pal("slope", "Seedhi line", "chamakna", "line chamke")),
                ("Line neeche jaaye toh slope minus", pal("neeche jaaye", "Seedhi line", "dikhna", "line neeche jaaye", kiska="upar_gend"), pal("slope minus", "Seedhi line", "naapna", "slope", kiska="upar_gend"))]
        entries, left, at, _ = film(rows, things, **{"Seedhi line": "ramp_a"})
        self.assertEqual(left, {})
        other = "Seedhi line (upar_gend)"
        self.assertEqual([at[n]["Seedhi line"]["dikhe"] for n in (1, 2, 3)], [1, 1, 0])
        self.assertEqual((at[2][other]["dikhe"], at[3][other]["dikhe"]), (0, 1))
        self.assertEqual([[float(at[3][k][c]) for c in "abcd"] for k in ("Seedhi line", other)], [[0, 1, 0, 0], [3, -1, 0, 0]])      # each has its own constants
        tri = at[3][f"Tikona {other}"]
        self.assertEqual(tri["dikhe"], 1)
        self.assertAlmostEqual((tri["y2"] - tri["y1"]) / (tri["x2"] - tri["x1"]), -1)

    def test_a_curve_that_goes_the_other_way_than_the_words_is_said(self):
        _, left, _, _ = film([("Yeh line upar chadhti hai", pal("upar chadhti", "Line", "dikhna", "line upar chadhe"))], [AXES, on("Line", "naap.vakra", maan={"se": 0, "tak": 5})], Line="upar_gend")
        self.assertIn("a line that goes up is asked for and the one drawn goes down", " ".join(left[1]))

    def test_three_lines_of_one_graph_are_told_by_their_names(self):
        things = [AXES, on("Pehli", "naap.tukde", maan={"x1": 0, "y1": 0, "x2": 3, "y2": -3, "kone": 2, "naam": "chhodi hui"}), on("Doosri", "naap.tukde", maan={"x1": 0, "y1": 2, "x2": 2, "y2": 0, "kone": 2, "naam": "halka dhakka"}),
                  on("v–t line", "naap.vakra", maan={"se": 0, "tak": 5, "naam": "zor dhakka"})]
        _, _, at, _ = film([("Yeh teeno dekho", pal("dekho", "v–t line", "chamakna", "halke dhakke wali line")), ("Teeno ek jaisi", pal("Teeno", "v–t line", "chamakna", "teeno line saath, label: ek slope"))], things, **{"v–t line": "upar_gend"})
        self.assertEqual([at[1][k]["dikhe"] for k in ("Pehli", "Doosri", "v–t line")], [0, 1, 0])
        self.assertEqual([at[2][k]["roshan"] for k in ("Pehli", "Doosri", "v–t line")], [1, 1, 1])


class EkPal(unittest.TestCase):
    ROAD = [{"naam": "Ramp", "card": "naap.rekha", "maan": {"se": 0, "tak": 5, "kadam": 1, "naam": "x (m)"}}, {"naam": "Gend", "card": "naap.bindu", "par": "Ramp", "maan": {"maan": 0, "naam": "Gend"}},
            {"naam": "Ghadi", "card": "naap.ghadi", "maan": {"pal": 0}}, {"naam": "Speed", "card": "naap.ank", "maan": {"maan": 3, "naam": "v", "ikai": "m s⁻¹"}}]
    KIS = {"Gend": "upar_gend", "Speed": "upar_gend"}

    def test_the_moment_a_value_is_reached(self):
        self.assertAlmostEqual(ek_pal.kab(MODEL, "upar_gend", "v", 1.0), 2.0)
        self.assertIsNone(ek_pal.kab(MODEL, "upar_gend", "x", 4.0))                                  # going up and coming down: nothing chooses
        self.assertAlmostEqual(ek_pal.kab(MODEL, "upar_gend", "x", 4.0, 3.5), 4.0)

    def test_the_ball_the_clock_and_the_number_stand_at_one_moment(self):
        rows = [("Gend, ghadi aur velocity dekho", pal("Gend", "Gend"), pal("ghadi", "Ghadi", "dikhna", "", "0 s"), pal("velocity", "Speed")), ("Ab 2 second par dekho", pal("2 second par", "Ghadi", "aana-jaana", "ghadi 2 s", "2 s")), ("Gend aur uski velocity", pal("Gend", "Gend", "chamakna"), pal("velocity", "Speed", "chamakna"))]
        _, _, at, _ = film(rows, self.ROAD, **self.KIS)
        self.assertEqual((at[2]["Ghadi"]["pal"], at[2]["Gend"]["maan"], at[2]["Speed"]["maan"]), (2.0, 4.0, 1.0))

    def test_where_words_stand_is_not_where_the_ball_goes(self):
        # "gend ke paas: v = +2 m s⁻¹" took the ball to 2 metres and the clock to 5.24 s
        rows = [("1 second par velocity plus 2 metre per second hai", pal("1 second par", "Ghadi", "dikhna", "ghadi 1 s", "1 s"), pal("plus 2 metre per second", "Speed", "dikhna", "gend ke paas: v = +2 m s⁻¹"))]
        entries, left, at, _ = film(rows, self.ROAD, **self.KIS)
        self.assertEqual((left, at[1]["Gend"]["maan"], at[1]["Ghadi"]["pal"], at[1]["Speed"]["maan"]), ({}, 2.5, 1.0, 2.0))
        self.assertEqual(notes(entries["1"]), [])                                                   # the number says it already


class Aankh(unittest.TestCase):
    def world(self, things, show, **kiska):
        spec = soch_film.duniya([dict(x, gati=kiska.get(x["naam"], "")) for x in copy.deepcopy(things)], MODEL)
        world = vastu.things(spec)
        for k, maan in show.items():
            vastu.change(world, k, dict(maan, dikhe=1))
        return world

    def test_a_number_of_the_only_thing_there_needs_no_owner(self):
        world = self.world(EkPal.ROAD, {"Ramp": {}, "Gend": {"maan": 0.0}, "Speed": {"maan": 3}}, Gend="upar_gend")
        seen = naap_aankh.readings(world, MODEL, {"Gend": "upar_gend"})
        self.assertEqual(naap_aankh.dikha(MODEL, {"v": "upar_gend", "t": 0}, seen), "")
        self.assertIn("galat cheez", naap_aankh.dikha(MODEL, {"v": "neeche_gend", "t": 0}, seen))

    def test_where_a_line_begins_is_read_off_its_axes_and_its_middle_is_not(self):
        world = self.world([AXES, on("Line", "naap.vakra", maan={"se": 0, "tak": 5})], {V: {}, "Line": {}}, Line="upar_gend")
        seen = naap_aankh.readings(world, MODEL, {"Line": "upar_gend"})
        self.assertEqual(naap_aankh.dikha(MODEL, {"v": "upar_gend", "t": 0}, seen), "")
        self.assertNotEqual(naap_aankh.dikha(MODEL, {"v": "upar_gend", "t": 2}, seen), "")

    def test_what_is_written_beside_a_thing_is_read_too(self):
        rows = [("Iska acceleration minus 1 hai", pal("minus 1", "Speed", "dikhna", "label: a = −1 m s⁻²"))]
        _, left, _, _ = film(rows, EkPal.ROAD, asks={1: [{"kya": "a", "puch": {"a": "upar_gend", "t": 1}, "likho": "−1 m s⁻²", "screen": True}]}, **EkPal.KIS)
        self.assertEqual(left, {})


class Karo(unittest.TestCase):
    LINE = [AXES, on("Line", "naap.vakra", maan={"se": 0, "tak": 5, "naam": "gend"}), on("T", "naap.bindu", kahan="3", maan={"naam": "t₁"}), on("Tangent", "naap.jeeva", maan={"beech": 1, "gap": 0})]

    def test_a_part_of_a_line_glows_and_its_words_stand_by_it(self):
        rows = [("Yeh line hai aur yeh t₁", pal("line", "Line"), pal("t₁", "T")), ("Pehle plus, aur t₁ ke baad minus", pal("Pehle plus", "Line", "chamakna", "0 se t₁ ka hissa chamke, label: aage"), pal("t₁ ke baad", "Line", "chamakna", "t₁ ke baad ka hissa, label: ulta"))]
        entries, left, at, _ = film(rows, self.LINE, Line="upar_gend", T="upar_gend")
        self.assertEqual(left, {})
        self.assertEqual([(e["maan"].get("r_se"), e["maan"].get("r_tak")) for e in entries["2"] if e.get("badlo") == "Line" and "r_tak" in e["maan"]], [(None, 3.0), (3.0, 5.0)])
        self.assertEqual(notes(entries["2"]), [("aage", "Line: 1.5"), ("ulta", "Line: 4")])
        world = vastu.things({"tasveer": "neela", "cheezein": [dict(AXES, x=50, y=40), {"naam": "L", "card": "naap.vakra", "par": V, "maan": {"a": 3, "b": -1, "c": 0, "d": 0, "se": 0, "tak": 5}}]})
        x, y = vastu.spot(world, "L: 3")
        self.assertEqual((x, y), tuple(vastu.spot(world, f"{V}: 3")))                                # at 3 s this line is on the axis

    def test_words_of_a_place_a_tangent_has_left_stay_there(self):
        rows = [("Yeh line hai", pal("line", "Line")), ("Shuru mein zyada, baad mein kam", pal("Shuru mein", "Tangent", "chamakna", "label: zyada", "t = 1 s"), pal("baad mein", "Tangent", "chamakna", "label: kam", "t = 5 s"))]
        entries, _, _, _ = film(rows, [dict(AXES, maan=dict(AXES["maan"], x_tak=10, y_se=0, y_tak=30)), on("Line", "naap.vakra", maan={"se": 0, "tak": 10}), on("Tangent", "naap.jeeva", maan={"beech": 1, "gap": 0})], Line="car", Tangent="car")
        self.assertEqual(notes(entries["2"]), [("zyada", "Line: 1"), ("kam", "Tangent: sira")])

    def test_a_working_grows_in_one_line_and_goes_when_it_is_no_longer_so(self):
        things = [AXES, on("Line", "naap.vakra", maan={"se": 0, "tak": 5}), on("Area", "naap.kshetra", maan={"se": 0, "tak": 3})]
        entries, _, _, _ = film([("Area hai lambai guna chaudai, yaani 3 guna 1.5", pal("lambai guna chaudai", "Area", "dikhna", "area = lambai × chaudai"), pal("3 guna 1.5", "Area", "dikhna", "= 3 × 1.5"))], things, Line="upar_gend")
        self.assertEqual([(e["likho"], e.get("hate")) for e in entries["1"] if e.get("likho")], [("area = lambai × chaudai", "3 guna 1.5"), ("area = lambai × chaudai = 3 × 1.5", None)])

    def test_a_note_is_gone_when_its_dot_goes_on_and_the_players_know(self):
        meter = [{"naam": "Meter", "card": "naap.rekha", "maan": {"se": -3, "tak": 3, "kadam": 1, "naam": "v (m s⁻¹)"}}, {"naam": "Nishaan", "card": "naap.bindu", "par": "Meter", "maan": {"maan": 2, "naam": "v"}}]
        rows = [("Pehle yeh plus thi, phir minus hui", pal("Pehle", "Nishaan", "dikhna", "label: +", "2 m s⁻¹"), pal("phir minus", "Nishaan", "aana-jaana", "label: −", "−2 m s⁻¹"))]
        entries, _, _, (tags, got, lines) = film(rows, meter)
        self.assertEqual([(e["likho"], e.get("hate")) for e in entries["1"] if e.get("likho")], [("+", "phir minus"), ("−", None)])
        marks = kachcha_film.scenes("x", "x", lines, tags, got)["lines"][0]["nishaan"]
        first, last = (next(m for m in marks if m["words"] == w) for w in "+−")
        self.assertLess(first["tak"], 1)
        self.assertGreater(first["x"], last["x"])                                                   # each where the dot was as it was said

    def test_a_small_way_is_seen_because_the_line_comes_nearer(self):
        meter = [{"naam": "Meter", "card": "naap.rekha", "maan": {"se": -3, "tak": 3, "kadam": 1, "naam": "v (m s⁻¹)"}}, {"naam": "Nishaan", "card": "naap.bindu", "par": "Meter", "maan": {"maan": 2, "naam": "v"}}]
        rows = [("Ek pal pehle plus, ek pal baad minus", pal("Ek pal pehle", "Nishaan", "aana-jaana", "", "0 m s⁻¹", "0.1 m s⁻¹"), pal("baad minus", "Nishaan", "aana-jaana", "", "−0.1 m s⁻¹")), ("Phir minus 2 par", pal("minus 2 par", "Nishaan", "aana-jaana", "", "−2 m s⁻¹"))]
        _, left, at, _ = film(rows, meter)
        self.assertEqual(left, {})
        self.assertEqual([(at[n]["Meter"]["se"], at[n]["Meter"]["tak"]) for n in (1, 2)], [(-0.15, 0.15), (-3, 3)])
        self.assertEqual(soch_karo._paas_rekha(3.84, 3.84000002), {})                                # the line prints four decimals: nearer than that it would say 3.84 at every mark

    def test_a_sum_is_written_and_a_wrong_one_is_not(self):
        road = [{"naam": "Farsh", "card": "naap.rekha", "maan": {"se": 0, "tak": 12, "kadam": 3, "naam": "x (m)"}}, {"naam": "Gend", "card": "naap.bindu", "par": "Farsh", "maan": {"maan": 6, "naam": "Gend"}}]
        entries, left, _, _ = film([("Gend 9 aur 3 metre chali, kul 12 metre", pal("Gend", "Gend"), pal("kul 12 metre", "Farsh", "ginna", "9 m aur 3 m jude", "12 m"))], road)
        self.assertEqual((left, notes(entries["1"])), ({}, [("9 + 3 = 12 m", "Gend")]))
        _, left, _, _ = film([("Gend 9 aur 3 metre chali, kul 11 metre", pal("Gend", "Gend"), pal("kul 11 metre", "Farsh", "ginna", "9 m aur 3 m jude", "11 m"))], road)
        self.assertTrue(any("code cannot read how far" in w for w in left[1]))

    def test_both_of_a_pair_go_and_stay_together(self):
        pair = [{"naam": f"Speed {k}", "card": "naap.ank", "maan": {"maan": 0, "naam": f"{k} ki speed", "ikai": "m s⁻¹"}} for k in "AB"]
        entries, _, at, _ = film([("Dono ki speed 6 tak gayi", pal("6 tak", "Speed A", "bharna-khaali", "dono speed 0 se 6 m s⁻¹", "6 m s⁻¹", "0"))], pair)
        self.assertEqual([at[1][f"Speed {k}"]["maan"] for k in "AB"], [6.0, 6.0])

    def test_an_arrow_is_never_swapped_for_another_quantitys(self):
        arrows = [{"naam": "Rekha", "card": "naap.rekha", "maan": {"se": -4, "tak": 4, "kadam": 1, "naam": "ramp"}}, {"naam": "Velocity teer", "card": "naap.teer", "par": "Rekha", "maan": {"maan": 2, "naam": "v", "ikai": "m s⁻¹"}},
                  {"naam": "Acceleration teer", "card": "naap.teer", "par": "Rekha", "maan": {"maan": -1, "naam": "a", "ikai": "m s⁻²"}}]
        rows = [("Dono teer dekho", pal("Dono teer", "Velocity teer", "dikhna", "a aur v ke teer")), ("Dono ek taraf hon toh tez, ulte hon toh dheemi", pal("toh tez", "Velocity teer", "roop badalna", "v teer lamba", "−3 m s⁻¹", "−1 m s⁻¹", "neeche_gend"),
                pal("toh dheemi", "Velocity teer", "roop badalna", "v teer chhota", "+1 m s⁻¹", "+3 m s⁻¹", "upar_gend"))]
        entries, _, at, _ = film(rows, arrows, **{"Velocity teer": "upar_gend", "Acceleration teer": "neeche_gend"})
        self.assertEqual(at[1]["Acceleration teer"]["dikhe"], 1)
        self.assertEqual((at[2]["Acceleration teer"]["maan"], at[2]["Acceleration teer"]["dikhe"]), (-1, 1))
        self.assertEqual([e["maan"]["maan"] for e in entries["2"] if e.get("badlo") == "Velocity teer" and "maan" in e["maan"]], [-1.0, -3.0, 3.0, 1.0])      # it starts again with the clause that speaks of the other ball

    def test_the_second_box_is_the_second_box(self):
        boxes = [{"naam": "Naam ka dabba", "card": "naap.dabba", "maan": {"naam": "displacement", "neeche": "shuru se ant tak"}}, {"naam": "Doosra dabba", "card": "naap.dabba", "maan": {"naam": "distance", "neeche": "poora raasta"}}]
        _, _, at, _ = film([("Displacement alag hai, aur distance alag", pal("Displacement", "Naam ka dabba", "dikhna", "dabba: displacement = shuru se ant"), pal("distance", "Naam ka dabba", "dikhna", "doosra dabba: distance = poora raasta"))], boxes)
        self.assertEqual([(at[1][k]["naam"], at[1][k]["dikhe"]) for k in ("Naam ka dabba", "Doosra dabba")], [("displacement", 1), ("distance", 1)])

    def test_a_triangle_is_named_by_its_own_graph(self):
        world = vastu.things(soch_film.duniya([dict(AXES), on("Tangent", "naap.jeeva", gati="upar_gend", maan={"beech": 1, "gap": 0}), on("Line", "naap.vakra", gati="upar_gend"), on("Tri", "naap.tikona", saath="Tangent"), on("Lakeer", "naap.leti", maan={"maan": 2, "naam": "u"})], MODEL))
        self.assertEqual([world["Tri"]["maan"][k] for k in ("aage_naam", "upar_naam", "aage_ikai", "upar_ikai")], ["Δt", "Δv", "s", "m s⁻¹"])
        self.assertEqual(world["Lakeer"]["maan"]["ikai"], "m s⁻¹")

    def test_no_number_that_nobody_gave_stands_on_a_chord(self):
        things = [dict(AXES, maan=dict(AXES["maan"], x_tak=10, y_se=0, y_tak=30)), on("Line", "naap.vakra", maan={"se": 0, "tak": 10}), on("Chord", "naap.jeeva", maan={"beech": 4, "gap": 3, "ank": 1, "ikai": "m s⁻²"})]
        _, _, at, _ = film([("Is chord ka slope hi average acceleration hai", pal("chord", "Chord", "dikhna", "chord dikhe"))], things, Line="car", Chord="car")
        self.assertEqual((at[1]["Chord"]["dikhe"], at[1]["Chord"]["ank"]), (1, 0))

    def test_the_ratio_the_voice_names_is_written_by_the_line_it_is_the_slope_of(self):
        entries, left, _, _ = film([("Is pal dv/dt yahi hai", pal("Is pal", "Tangent", "dikhna", "tangent dikhe"))], self.LINE, Line="upar_gend", Tangent="upar_gend")
        self.assertEqual((left, notes(entries["1"])), ({}, [("slope = dv/dt", "Tangent: sira")]))

    def test_a_row_is_filled_by_the_stretch_and_by_its_own_first_box(self):
        row = lambda text, unit: {"poora": [text], "row": 1, "maan": {"p1": "", "ikai": unit}}
        self.assertEqual(soch_karo._apni_row(row("2 | 0.5 se 2 | 1", " | m | "), 1.5, 1, "m"), {"p1": "2 | 0.5 se 2 | "})
        self.assertEqual(soch_karo._apni_row(row("0.5 | 3.75 | 4.25", "s | s | s"), 0.5, 1, "s"), {"p1": "0.5 |  | "})
        self.assertEqual(soch_karo._apni_row(row("2 | 7 | 1", " | m | "), 2.0, 1, "s"), {})          # the name of the row is no number the voice says of it

    def test_four_small_graphs_leave_the_foot_to_the_word_under_them(self):
        four = [{"naam": f"Axes ({k})", "card": "naap.graph", "maan": dict(AXES["maan"], x_naam="t", y_naam="v")} for k in "abcd"] + [{"naam": "Dabba", "card": "naap.dabba", "maan": {"naam": "DHEEMA HONA"}}]
        world = vastu.things(soch_film.duniya(four, MODEL))
        for x in world.values():
            x["maan"]["dikhe"] = 1
        box = {}
        for naam, _, x0, y0, x1, y1 in vastu.boxes(world):
            a = box.setdefault(naam, [99, 99, 0, 0])
            a[:] = min(a[0], x0), min(a[1], y0), max(a[2], x1), max(a[3], y1)
        self.assertTrue(all(box["Dabba"][1] >= box[f"Axes ({k})"][3] - 0.01 for k in "abcd"), box)


class Card(unittest.TestCase):
    def texts(self, card, maan, par=None):
        got = vastu.draw(vastu.film_cards()[card], dict(vastu.defaults(vastu.film_cards()[card]), **maan), par)
        return [g["text"] for g in got if g["kind"] == "text" and g["op"] > 0.05]

    def test_a_bar_without_a_name_writes_its_length_alone(self):
        self.assertEqual(self.texts("naap.patti", {"lambai": 30, "ikai": "m"}, vastu.STAND_IN), ["30 m"])
        self.assertEqual(self.texts("naap.patti", {"lambai": 30, "ikai": "m", "naam": "Δx"}, vastu.STAND_IN), ["Δx = 30 m"])

    def test_a_fraction_that_does_not_end_is_rounded_and_says_so(self):
        self.assertEqual(self.texts("naap.bhaag", {"upar": 1, "neeche": 1.5, "ikai": "m"})[-2:], ["≈", "0.67 m"])
        self.assertEqual(self.texts("naap.bhaag", {"upar": 1.9225, "neeche": 0.5, "ikai": "m"})[-2:], ["=", "3.845 m"])

    def test_a_word_half_under_an_area_is_covered_and_one_inside_it_is_not(self):
        things = [dict(AXES, x=50, y=40), {"naam": "L", "card": "naap.vakra", "par": V, "maan": {"a": 3, "b": 0, "se": 0, "tak": 6, "dikhe": 1}}, {"naam": "A", "card": "naap.kshetra", "par": V, "maan": {"y0": 3, "m": 0, "se": 0, "tak": 6, "naam": "area", "ank": 0, "dikhe": 1}}]
        got = vastu.dhake(vastu.things({"tasveer": "neela", "cheezein": things}))
        self.assertIn((V, "t (s)", "A"), got)
        self.assertNotIn("area", [t for _, t, _ in got])

    def test_words_that_touch_are_read_as_one(self):
        def world(gap):
            return vastu.things({"tasveer": "neela", "cheezein": [{"naam": k, "card": "naap.dabba", "x": x, "y": 40, "maan": {"naam": "SLOPE", "chaudai": 12, "dikhe": 1}} for k, x in (("A", 40), ("B", 40 + gap))]})
        wide = next(b[4] - b[2] for b in vastu.boxes(world(30)) if b[1] == "SLOPE")
        self.assertEqual((vastu.crowded(world(wide + 0.3)), len(vastu.crowded(world(wide + 0.3), 0.7)), vastu.crowded(world(wide + 3), 0.7)), ([], 1, []))


if __name__ == "__main__":
    unittest.main()
