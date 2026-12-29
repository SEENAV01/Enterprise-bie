"""A curve given by its points: the graphs of every heading that has no motion model (a price, a plant, a year's rain). Until 29 December
2026 code drew no graph, table or board of such a heading: all of Biology's went to a maker. The sentences here are our own."""
import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from bie.brain import kiski, soch, soch_karo, vastu  # noqa: E402
from bie.brain.saancha import gati, taar  # noqa: E402

W = "Naap ki duniya"
AXES = {"naam": "Graph", "card": "naap.graph", "maan": {"x_se": 0, "x_tak": 100, "y_se": 0, "y_tak": 100, "x_naam": "daam (₹)", "y_naam": "bikri (kg)"}}
CURVE = {"naam": "Demand curve", "card": "naap.vakra", "par": "Graph"}
BIKRI = {"bikri": {"naam": "aam ki bikri daam ke saath", "points": [[10, 120], [20, 90], [40, 55], [60, 35], [80, 22], [100, 15]], "srot": "kitab"}}
RATE = {"rate": {"naam": "raftaar roshni ke saath", "points": [[0, 0], [5, 4.2], [10, 7.4], [15, 9.2], [20, 9.9], [24, 10], [30, 10]], "srot": "shakl"}}


def pal(word, thing, act="dikhna", seen="", tak=""):
    return dict({"shabd": word, "cheez": thing, "kriya": act, "dikhe": seen}, **({"tak": tak} if tak else {}))


def dot(name, at, **maan):
    return {"naam": name, "card": "naap.bindu", "par": "Graph", "maan": dict({"maan": at}, **maan)}


def film(rows, things, aur, model=None, **kiska):
    form = {"kiska": kiska, "saamaan": {W: copy.deepcopy(things)}, "gati_aur": aur, "lines": [{"n": i, "pal": list(r[1:]), "maan": []} for i, r in enumerate(rows, 1)]}
    tags = {"duniya": [{"naam": W, "scale": "abstract"}], "lines": [{"n": i, "duniya": W} for i in range(1, len(rows) + 1)]}
    got = soch_karo.likho(form, tags, [r[0] for r in rows], model, ["k1"] * len(rows))
    world, stands = vastu.things(got["karo"]["duniya"][W]), {}
    for n, entries in got["karo"]["lines"].items():
        for e in entries:
            if e.get("badlo"):
                vastu.change(world, e["badlo"], e["maan"])
        stands[int(n)] = copy.deepcopy(world)
    return got, stands, form, tags


class PointsBecomeALine(unittest.TestCase):
    def test_it_goes_through_every_point_and_never_above_them(self):
        points = [[1, 14], [2, 17], [3, 22], [5, 33], [6, 34], [7, 31], [9, 29], [10, 26], [12, 15]]
        model, wrong = gati.jodo(None, {"tapman": {"naam": "saal bhar ka tapman", "points": points, "srot": "kitab"}})
        self.assertEqual(wrong, [])
        line = vastu.taar(taar.gati_ki(model, "tapman"))
        self.assertTrue(all(abs(line(x) - y) < 1e-9 for x, y in points))
        for (a, ya), (b, yb) in zip(points, points[1:]):
            inside = [line(a + (b - a) * i / 50) for i in range(51)]
            self.assertTrue(min(ya, yb) - 1e-9 <= min(inside) and max(inside) <= max(ya, yb) + 1e-9)      # no hill the book has not

    def test_a_straight_run_stays_straight_and_a_level_one_level(self):
        model, _ = gati.jodo(None, {"seedha": {"naam": "s", "points": [[0, 0], [2, 4], [5, 10]], "srot": "kitab"}, "leta": {"naam": "l", "points": [[0, 3], [2, 3], [5, 3]], "srot": "kitab"}})
        a, b = (vastu.taar(taar.gati_ki(model, n)) for n in ("seedha", "leta"))
        self.assertTrue(all(abs(a(t / 7) - 2 * t / 7) < 1e-9 and abs(b(t / 7) - 3) < 1e-9 for t in range(36)))

    def test_what_is_no_curve_is_said(self):
        for g, why in (({"naam": "q", "points": [[0, 0], [1, 1], [2, 4]]}, "srot"), ({"naam": "q", "points": [[0, 0], [1, 1]], "srot": "kitab"}, "3 to 24"),
                       ({"naam": "q", "points": [[0, 0], [2, 1], [1, 4]], "srot": "kitab"}, "each x more than the last"), ({"naam": "q", "points": [[0, 0], [1, 1], [2, 4]], "srot": "kitab", "rang": "red"}, "nothing else")):
            self.assertIn(why, " ".join(gati.jodo(None, {"ek_curve": g})[1]))
        nine = {f"curve{i}": {"naam": "q", "points": [[0, 0], [1, 1], [2, 4]], "srot": "kitab"} for i in range(9)}
        self.assertIn("8 curves", " ".join(gati.jodo(None, nine)[1]))
        self.assertEqual(gati.jodo(None, None), (None, []))


class AGraphOfAnySubject(unittest.TestCase):
    def test_a_demand_curve_with_the_books_numbers(self):
        got, seen, form, tags = film([
            ("Ek dukaan par aam ke daam aur bikri likhi hai.", pal("daam", "Graph")),
            ("Daam 20 rupaye tha, to 90 kilo bike.", pal("20", "Pehla din", tak="20 rupaye")),
            ("Dinon ko jodo, to 60 rupaye tak yeh curve banta hai.", pal("curve", "Demand curve", seen="curve neeche utarta hai", tak="60 rupaye")),
            ("Daam aur badhao, to curve neeche hi jaata hai.", pal("badhao", "Demand curve", tak="100")),
            ("60 ke baad ka hissa dekho.", pal("hissa", "Demand curve", "chamakna", "60 ke baad ka hissa"))], [AXES, CURVE, dot("Pehla din", 20)], BIKRI, **{"Demand curve": "bikri", "Pehla din": "bikri"})
        self.assertEqual(got["baaki"], {})
        self.assertAlmostEqual(seen[2]["Pehla din"]["maan"]["uncha"], 90, places=6)          # the dot stands at the book's own number
        self.assertEqual([seen[n]["Demand curve"]["maan"]["tak"] for n in (3, 4)], [60, 100])
        self.assertEqual((seen[5]["Demand curve"]["maan"]["r_se"], seen[5]["Demand curve"]["maan"]["r_tak"]), (60, 100))
        self.assertGreaterEqual(seen[1]["Graph"]["maan"]["y_tak"], 120)                      # as high as its curve goes
        self.assertEqual(soch_karo.saamaan_problems(form, tags, None), [])

    def test_a_curve_whose_shape_alone_is_known_has_no_number_on_the_screen(self):
        axes = dict(AXES, maan=dict(AXES["maan"], x_tak=30, y_tak=12, x_naam="roshni", y_naam="raftaar"))
        got, seen, _, _ = film([
            ("Roshni badhao, to raftaar badhti hai.", pal("Roshni", "Graph"), pal("badhti", "Rate ki curve", seen="curve upar chadhta hai", tak="12")),
            ("Phir raftaar rukne lagti hai.", pal("rukne", "Rate ki curve", seen="curve leti hone lagta hai", tak="30")),
            ("Isse zyada raftaar nahi hoti.", pal("zyada", "Sabse zyada", seen="label: ab nahi badhega")),
            ("B se pehle roshni ne roka hai.", pal("B", "B"), pal("pehle", "Rate ki curve", "chamakna", "B se pehle ka hissa"))],
            [axes, dict(CURVE, naam="Rate ki curve"), {"naam": "Sabse zyada", "card": "naap.leti", "par": "Graph", "maan": {"maan": 10}}, dot("B", 20, naam="B")], RATE, **{"Rate ki curve": "rate", "B": "rate"})
        self.assertEqual(got["baaki"], {})
        for world in seen.values():
            words = [w for _, w, *_ in vastu.boxes(world) if w]
            self.assertFalse([w for w in words if any(c.isdigit() for c in w)], words)
            self.assertNotIn("average", " ".join(words))
        self.assertEqual(seen[4]["Rate ki curve"]["maan"]["r_tak"], 20)

    def test_a_line_against_its_words_is_still_caught(self):
        got, *_ = film([("Daam badhne par bikri badhti hai.", pal("badhti", "Demand curve", seen="curve upar chadhta hai", tak="100"))], [AXES, CURVE], BIKRI, **{"Demand curve": "bikri"})
        self.assertIn("goes up is asked for and the one drawn goes down", " ".join(got["baaki"].get(1) or got["baaki"].get("1") or []))
        self.assertEqual(kiski.ulta("naap.vakra", {}, 0, 30, "x", "curve leti hone lagta hai", dhaaga=taar.gati_ki(gati.jodo(None, RATE)[0], "rate")), [])

    def test_a_tangent_touches_it_and_an_area_under_it_is_refused_with_the_reason(self):
        tangent = {"naam": "Tangent", "card": "naap.jeeva", "par": "Graph", "maan": {"beech": 50, "gap": 0}}
        rows = [("Curve dekho.", pal("Curve", "Demand curve")), ("Yahan tangent kheencho.", pal("tangent", "Tangent"))]
        got, seen, *_ = film(rows, [AXES, CURVE, tangent], BIKRI, **{"Demand curve": "bikri", "Tangent": "bikri"})
        self.assertEqual(got["baaki"], {})
        m, line = seen[2]["Tangent"]["maan"], vastu.taar(taar.gati_ki(gati.jodo(None, BIKRI)[0], "bikri"))
        at = lambda x: sum(m[c] * x ** i for i, c in enumerate("abcd"))
        self.assertTrue(abs(at(50) - line(50)) < 1e-6 and abs((at(50.01) - at(49.99)) - (line(50.01) - line(49.99))) < 1e-6)
        area = {"naam": "Area", "card": "naap.kshetra", "par": "Graph", "maan": {"se": 20, "tak": 60}}
        for thing, why in ((dict(tangent, maan={"beech": 40, "gap": 10}), "between two of them"), (area, "area under a curve given by its points")):
            got, *_ = film([rows[0], ("Yeh dekho.", pal("Yeh", thing["naam"]))], [AXES, CURVE, thing], BIKRI, **{"Demand curve": "bikri", thing["naam"]: "bikri"})
            self.assertIn(why, json.dumps(got["baaki"]))

    def test_only_a_curve_must_say_which_it_is(self):
        rows = [{"n": 1, "pal": [pal("daam", "Graph"), pal("curve", "Demand curve"), pal("din", "Dukaan")]}]
        model = gati.jodo(None, BIKRI)[0]
        form = {"saamaan": {W: [AXES, CURVE]}, "lines": rows, "kiska": {}}
        self.assertIn("whose are Demand curve?", " ".join(soch.malik_problems(form, model)))
        self.assertEqual(soch.malik_problems(dict(form, kiska={"Demand curve": "bikri"}), model), [])
        self.assertEqual(soch.malik_problems(form, None), [])


class TheWriterIsAsked(unittest.TestCase):
    def test_every_heading_is_asked_for_its_measuring_things(self):
        import vm_claude_tags as stage
        from bie.brain import sawaal
        lists = sawaal.load()
        bare, moving = stage.soch_task(lists, None, ""), stage.soch_task(lists, gati.for_heading("2.4", "Class 11 Physics (NCERT), Chapter 2"), "")
        for said in ('"saamaan"', "naap.talika", "GIVEN BY ITS POINTS", '{"rate": {"naam"'):
            self.assertIn(said, bare)
        self.assertNotIn("MOTION MODEL (one motion", bare)
        self.assertIn("MOTION MODEL (one motion", moving)
        self.assertNotIn("GIVEN BY ITS POINTS", moving)
        self.assertNotIn("{{", bare + moving)


if __name__ == "__main__":
    unittest.main()
