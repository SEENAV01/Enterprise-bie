"""What stands on the screen of one moving thing is of one moment (NIYAM TG-190, TG-191, TG-192; 1 January 2027: two films of 2.3 that nobody had looked at before). The sentences here are our own."""
import unittest

from bie.brain import ek_pal, soch_film, vastu
from tests.test_apni_jagah import BOARD, GEND, KHADI, film
from tests.test_saamaan import MODEL, pal
from tests.test_soch_karo import film as chitra

ANK = {"naam": "Ank", "card": "naap.ank", "maan": {"naam": "v", "ikai": "m/s", "maan": -10}}
GHADI = {"naam": "Ghadi", "card": "naap.ghadi", "maan": {"pal": 0}}
KIS = {"Laal gend": "ball", "Ank": "ball", "Ghadi": "ball"}


def khada(**maan):
    """The ball's line, the ball, its number and its clock, as they stand: y = 25 + 20t − 5t²."""
    world = vastu.things({"tasveer": "neela", "cheezein": [{"naam": "y ki lambi line", "card": "naap.rekha", "x": 50, "y": 40, "maan": dict(KHADI["maan"], dikhe=1)}]
                          + [dict(x, x=50, y=40, maan=dict(x["maan"], dikhe=0)) for x in (GEND, ANK, GHADI)]})
    for k, v in maan.items():
        k = k.replace("_", " ")
        vastu.change(world, k, {"dikhe": 1, "pal" if k == "Ghadi" else "maan": v})
    return world


class OfOneMoment(unittest.TestCase):
    def test_a_place_and_a_speed_that_never_go_together(self):
        self.assertEqual(ek_pal.jhagda(khada(Laal_gend=40, Ank=10, Ghadi=1), KIS, MODEL), [])
        self.assertEqual(ek_pal.jhagda(khada(Laal_gend=40, Ank=-10, Ghadi=3), KIS, MODEL), [])      # at 40 m again, coming down
        found = ek_pal.jhagda(khada(Laal_gend=40, Ank=20), KIS, MODEL)
        self.assertEqual(len(found), 1)
        self.assertEqual({found[0][0], found[0][2]}, {"Laal gend", "Ank"})

    def test_the_other_way_called_plus_and_what_is_only_supposed(self):
        g = {"naam": "Ank", "card": "naap.ank", "maan": {"naam": "v", "ikai": "m/s"}}
        two = khada(Ank=-10)
        two["Teer"] = dict(two["Ank"], maan=dict(two["Ank"]["maan"], naam="a", ikai="m/s²", maan=10))      # v −10 and a +10: down is plus, at 1 s
        self.assertEqual(ek_pal.jhagda(two, dict(KIS, Teer="ball"), MODEL), [])
        self.assertEqual(ek_pal.jhagda(khada(Laal_gend=40, Ank=77), KIS, MODEL), [], g)      # it never has 77: supposed

    def test_about_there_is_the_nearest_whole_moment(self):
        world, abhi, moved = khada(Laal_gend=45, Ank=0), {"ball": 2.0}, []
        moments = [{"shabd": "raaste", "cheez": "Laal gend", "kriya": "aana-jaana", "tak": {"maan": 41.0}, "andaz": 1}]
        vastu.change(world, "Laal gend", {"maan": 41.0})
        more = ek_pal.saath(world, moments, KIS, MODEL, abhi, lambda k, m: (moved.append(k), vastu.change(world, k, m)), shuru="Woh")
        self.assertEqual((moments[-1]["tak"]["maan"], moments[-1]["kshan"]), (40.0, 1.0))      # not 41, under v = 8.94
        self.assertEqual((moments[0]["tak"]["maan"], moments[0]["kshan"]), (25.0, 0.0))        # it had been at its top: it starts again
        self.assertEqual([p["tak"]["maan"] for p in more if p["cheez"] == "Ank"], [20.0, 10.0])
        self.assertEqual(ek_pal.jhagda(world, KIS, MODEL), [])

    def test_alone_it_stands_where_it_was_said_to_stand(self):
        world = khada(Laal_gend=41)
        moments = [{"shabd": "raaste", "cheez": "Laal gend", "kriya": "aana-jaana", "tak": {"maan": 41.0}, "andaz": 1}]
        self.assertEqual(ek_pal.saath(world, moments, KIS, MODEL, {"ball": 0.0}, lambda k, m: None, shuru="Woh"), [])
        self.assertEqual(moments[0]["tak"]["maan"], 41.0)


class ASpeedIsNoVelocity(unittest.TestCase):
    def test_a_number_without_its_sign_has_the_name_of_what_it_is(self):
        rows = [("Girte waqt v minus 10 hai", pal("minus 10", "Ank", "ginna", "v = −10 m/s", "−10 m/s")), ("Uski speed 10 se 20 hui", pal("speed", "Ank", "dikhna", "sign mit jaaye: speed 10 → 20 m/s", "20 m/s")),
                ("Aur velocity minus 20 hai", pal("velocity", "Ank", "ginna", "v = −20 m/s", "−20 m/s"))]
        _, _, after = film(rows, [ANK, BOARD], {})
        self.assertEqual([(after[i]["Ank"]["maan"]["naam"], float(after[i]["Ank"]["maan"]["maan"])) for i in (1, 2, 3)], [("v", -10.0), ("speed", 20.0), ("v", -20.0)])


class WhatIsNotSoYet(unittest.TestCase):
    def test_a_mark_called_by_its_start_does_not_take_the_name_along(self):
        scale = {"naam": "Patri", "card": "naap.rekha", "maan": {"se": -5, "tak": 25, "kadam": 5, "naam": "v (m/s)"}}
        mark = {"naam": "Nishaan", "card": "naap.bindu", "par": "Patri", "maan": {"maan": 20, "naam": "v₀"}}
        rows = [("Shuru mein v₀ 20 hai", pal("v₀", "Nishaan", seen="patri par v₀")), ("Ek second baad velocity 10 reh gayi", pal("10", "Nishaan", "aana-jaana", "nishaan neeche khiske", "10 m/s", "20 m/s")),
                ("Aur shuru par lauto, 20 par", pal("20", "Nishaan", "aana-jaana", "nishaan wapas", "20 m/s"))]
        lines, _, after = film(rows, [scale, mark], {"Nishaan": "ball"})
        self.assertEqual([after[i]["Nishaan"]["maan"]["naam"] for i in (1, 2, 3)], ["v₀", "v", "v₀"])
        self.assertIn(("v₀", "Patri: 20"), [(e.get("likho"), e.get("par")) for e in lines["2"]])

    def test_a_board_is_not_called_by_what_will_be_found_on_it(self):
        rows = [("Pehle a = F/m likho", pal("a = F/m", "Takhta", tak="a = F/m")), ("Dono taraf m se guna karo, F = ma", pal("F = ma", "Takhta", tak="F = ma"))]
        for naam, want in (("F = ma", ""), ("Newton", "Newton")):
            _, _, after = film(rows, [{"naam": "Takhta", "card": "naap.board", "maan": {"naam": naam, "panktiyan": 4}}], {})
            self.assertEqual(after[1]["Takhta"]["maan"]["naam"], want)

    def test_what_people_think_stands_as_their_thought(self):
        rows = [("Aksar hum sochte hain ki bhaari cheez tez girti hai", pal("bhaari cheez", "Laal gend", seen="label: bhaari = tez")), ("Par dono saath girti hain", pal("saath", "Laal gend", seen="label: dono saath"))]
        lines, _, _ = film(rows, [KHADI, GEND])
        self.assertEqual([e["likho"] for n in ("1", "2") for e in lines[n] if "likho" in e], ["“bhaari = tez” ?", "dono saath"])

    def test_how_much_an_area_is_waits_for_the_line_that_finds_it(self):
        axes = {"naam": "Axes", "card": "naap.graph", "maan": {"x_se": 0, "x_tak": 6, "y_se": 0, "y_tak": 8, "x_naam": "t (s)", "y_naam": "v (m/s)"}}
        box = {"naam": "Dabba", "card": "naap.kshetra", "par": "Axes", "maan": {"y0": 5, "m": 0, "se": 0, "tak": 4}}
        fill, found = ("Line ke neeche ek dabba bharta hai, oonchai 5 aur chaudai 4", pal("dabba bharta", "Dabba", "bharna-khaali", "0 se 4 s tak bhare", "4 s")), ("Toh area 5 into 4, yaani 20 hua", pal("5 into 4", "Dabba", "naapna", "area naapo"))
        for naam, prop, hid, shown in (("area = b × h = bh", "naam", "", "area = b × h = bh"), ("+20 m", "ank", 0, 1)):
            last = found if prop == "ank" else ("Toh area b into h, yaani bh hai", pal("b into h", "Dabba", "chamakna", "dabba chamke"))
            lines, _, after = film([fill, last], [axes, dict(box, maan=dict(box["maan"], naam=naam))], {})
            self.assertEqual([after[i]["Dabba"]["maan"][prop] for i in (1, 2)], [hid, shown], naam)
            self.assertEqual([e["shabd"] for e in lines["2"] if prop in (e.get("maan") or {})], ["20" if prop == "ank" else "bh"])
        _, _, alone = film([fill, ("Yahan kuchh aur", pal("aur", "Dabba", "chamakna", "dabba chamke"))], [axes, dict(box, maan=dict(box["maan"], naam="area = b × h = bh"))], {})
        self.assertEqual(alone[1]["Dabba"]["maan"]["naam"], "area = b × h = bh")      # no line says it: it stands there from the start

    def test_a_straight_line_is_drawn_as_far_as_it_is_straight(self):
        axes = {"naam": "Axes", "card": "naap.graph", "maan": {"x_se": 0, "x_tak": 6, "y_se": 0, "y_tak": 20, "x_naam": "t (s)", "y_naam": "x (m)"}}
        line = {"naam": "Lakeer", "card": "naap.tukde", "par": "Axes", "maan": {"x1": 0, "y1": 0, "x2": 4, "y2": 12, "x3": 6, "y3": 8, "kone": 3, "tak": 6}}
        for said, want in (("Yeh ek seedhi line hai", 4.0), ("Yeh line beech mein mudti hai", 6.0), ("Is line ka seedha average lo", 6.0)):
            _, _, after = film([(said, pal("line", "Lakeer", seen="line bane"))], [axes, line], {})
            self.assertEqual(float(after[1]["Lakeer"]["maan"]["tak"]), want, said)


class WhereTheyStand(unittest.TestCase):
    def test_a_clock_stands_beside_a_working_and_over_a_line(self):
        ghadi, board, line = {"naam": "g", "card": "naap.ghadi"}, {"naam": "b", "card": "naap.board", "maan": {"p1": "a = 2"}}, {"naam": "l", "card": "naap.rekha"}
        side = soch_film.khaane_do([ghadi, board])
        self.assertEqual(side["g"][1], side["b"][1])
        self.assertGreater(side["g"][0] - side["g"][2] / 2, side["b"][0] + side["b"][2] / 2)
        over = soch_film.khaane_do([ghadi, line])
        self.assertEqual(over["g"][0], over["l"][0])
        long_ = soch_film.khaane_do([ghadi, dict(board, maan={"p1": "x" * 40})])
        self.assertEqual(long_["g"][0], long_["b"][0])                       # a long line of a working needs the whole width


class TheEndThatIsHeld(unittest.TestCase):
    ROWS = [("B ko 5 s par rakho, A 3 s par", pal("5 s", "B", "aana-jaana", "B 5 s par", "5 s")), ("Phir B ko 4 s par laao", pal("4 s", "B", "aana-jaana", "B 4 s par", "4 s")),
            ("Dobara 3 s se 5 s lo, phir paas laao", pal("3 s se 5 s", "Chord AB", "dikhna", "A aur B ke beech line", "3 s se 5 s"), pal("paas laao", "Chord AB", "roop badalna", "line A ke gird ghoome", "Δt = 0.5 s"))]

    def test_it_stays_held_through_a_new_stretch_from_it(self):
        _, _, after = chitra(self.ROWS)
        for n, want in ((1, (4, 2)), (2, (3.5, 1)), (3, (3.25, 0.5))):
            self.assertEqual((after[n]["Chord AB"]["beech"], after[n]["Chord AB"]["gap"]), want, n)


if __name__ == "__main__":
    unittest.main()
