"""What a line speaks of is what is seen, lit or crossed (NIYAM TG-173; 1 January 2027): the faults that Claude found by looking through every line of Physics 2.4's films a, b, e and h.
The sentences here are our own; the motion is BIE's own form of 2.4, which the forms on these films are measured by."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from bie.brain import ek_pal, maang, saamaan, soch_film, soch_karo, vastu, zameen  # noqa: E402
from tests.test_apni_jagah import BOARD, film  # noqa: E402
from tests.test_saamaan import BALL, FIELD, LINE, MODEL, pal, there  # noqa: E402

SADAK = {"naam": "Sadak", "card": "naap.rekha", "maan": {"se": 90, "tak": 150, "kadam": 10, "naam": "x (m)"}}
GAADI = {"naam": "Laal gaadi", "card": "naap.gaadi", "par": "Sadak", "maan": {"maan": 100}}
TEER = {"naam": "Gaadi ka teer", "card": "naap.teer", "par": "Sadak", "maan": {"maan": 20, "ikai": "m/s", "naam": "v"}}
METER = {"naam": "Sui", "card": "naap.meter", "maan": {"maan": 20, "se": 0, "tak": 25, "kadam": 5, "ikai": "m/s", "naam": "v"}}
GHADI = {"naam": "Ghadi", "card": "naap.ghadi", "maan": {"pal": 0}}
AKSH = {"naam": "Axes", "card": "naap.graph", "maan": {"x_se": 0, "x_tak": 5, "y_se": 0, "y_tak": 25, "x_naam": "t (s)", "y_naam": "v (m/s)"}}
SEEDHI = {"naam": "Line AB", "card": "naap.tukde", "par": "Axes", "maan": {"x1": 0, "y1": 5, "x2": 4, "y2": 15, "kone": 2}}
KHADA = {"naam": "Khadi lakeer", "card": "naap.khadi", "par": "Axes", "maan": {"maan": 4}}
D = {"naam": "Point D", "card": "naap.bindu", "par": "Axes", "maan": {"maan": 4, "uncha": 0, "naam": "D"}}


def rakho(world):
    """The board's lines and which of them is lit."""
    m = world["Hisaab"]["maan"]
    return [str(m[f"p{i}"]) for i in range(1, 6) if str(m[f"p{i}"])], int(m["roshan_p"])


class OnTheBoard(unittest.TestCase):
    LIKHA = [("Pehla niyam v = v₀ + at", pal("v = v₀ + at", "Hisaab", seen="pehla niyam", tak="v = v₀ + at")), ("Doosra v² = v₀² + 2ax", pal("v² = v₀² + 2ax", "Hisaab", seen="doosra niyam", tak="v² = v₀² + 2ax"))]

    def test_the_equation_that_is_named_is_lit_and_not_the_last(self):
        rows = self.LIKHA + [("Pehli nahi badli, usme jagah aati nahi", pal("Pehli", "Hisaab", "chamakna", "v = v₀ + at chamke, label: koi badlaav nahi", "v = v₀ + at"), pal("jagah", "Hisaab", "chamakna", "us line mein jagah dhoondhe, kahin na mile"))]
        lines, _, after = film(rows, [BOARD], {})
        self.assertEqual([rakho(after[i])[1] for i in (1, 2, 3)], [1, 2, 1])
        self.assertIn("koi badlaav nahi", [e.get("likho") for e in lines["3"]])

    def test_a_whole_equation_is_lit_whole(self):
        rows = self.LIKHA + [("Yaad karo v = v₀ + at", pal("v = v₀ + at", "Hisaab", "chamakna", "board par v = v₀ + at chamke"))]
        _, _, after = film(rows, [BOARD], {})
        self.assertEqual(rakho(after[3]), (["v = v₀ + at", "v² = v₀² + 2ax"], 1))          # not "v = v₀ +" of it

    def test_a_word_on_the_exam_is_no_step_of_the_working(self):
        rows = self.LIKHA + [("Exam mein yeh poochha jaata hai", pal("Exam", "Hisaab", seen="label: Exam: dono niyam nikaalo")), ("Ab v₀ = 0 rakho", pal("v₀ = 0", "Hisaab", seen="teesri line", tak="v² = 2ax"))]
        lines, _, after = film(rows, [BOARD], {})
        self.assertIn("Exam: dono niyam nikaalo", [e.get("likho") for e in lines["3"]])
        self.assertEqual(rakho(after[4])[0], ["v = v₀ + at", "v² = v₀² + 2ax", "v² = 2ax"])

    def test_words_that_ask_are_words_also_when_they_are_crossed(self):
        self.assertEqual(maang.likhe("niyam ke neeche label: rukne tak doori?"), "rukne tak doori?")
        self.assertEqual(maang.likhe("neeche: gaadi ruk jaaye"), "")
        rows = self.LIKHA + [("Yeh rukne ki doori nahi batata", pal("nahi", "Hisaab", "chamakna", "v = v₀ + at ke neeche label: rukne tak doori? ✕"))]
        lines, why, _ = film(rows, [BOARD], {})
        self.assertEqual(why, {})
        self.assertEqual([e["likho"] for e in lines["3"] if "likho" in e], ["✕ rukne tak doori?"])

    def test_a_crossed_word_has_one_cross(self):
        rows = [("Yeh x nahi hai", pal("x nahi", "Gaadi ka teer", seen="teer ke neeche label: x ✕"))]
        lines, _, _ = film(rows, [SADAK, GAADI, TEER], {"Laal gaadi": "gaadi", "Gaadi ka teer": "gaadi"})
        self.assertEqual([e["likho"] for e in lines["1"] if "likho" in e], ["✕ x"])

    def test_what_cancels_is_struck_and_its_line_stays(self):
        """"dono dx kat-te dikhein": the whole line went from the board under "baat wahi rehti hai" (2.4 f line 3)."""
        rows = [("a = dv/dt ko dekho", pal("a = dv/dt", "Hisaab", tak="a = dv/dt")), ("Ise aise likho: a = (dv/dx)(dx/dt)", pal("a = (dv/dx)(dx/dt)", "Hisaab", "roop badalna", "do tukde", "a = (dv/dx)(dx/dt)")),
                ("dx upar bhi hai aur neeche bhi, toh baat wahi hai", pal("upar bhi", "Hisaab", "chamakna", "upar ka dx aur neeche ka dx ek saath chamkein"), pal("baat wahi", "Hisaab", "mitna", "dono dx kat-te dikhein, peeche dv/dt bache"))]
        entries, _, after = film(rows, [BOARD], {})
        lit = [e["maan"] for e in entries["3"] if e.get("badlo") == "Hisaab" and any("dx" in str(v) for v in e["maan"].values())]
        self.assertEqual([next(v for v in m.values() if "dx" in str(v)) for m in lit], ["a = (dv/⟦dx⟧)(⟦dx⟧/dt)", "a = (dv/⦃dx⦄)(⦃dx⦄/dt)"])
        self.assertEqual([vastu.bina_chinh(x) for x in rakho(after[3])[0]], ["a = dv/dt", "a = (dv/dx)(dx/dt)"])
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn("'text-decoration':'line-through'", page)

    def test_a_sign_is_looked_for_in_the_line_that_is_read(self):
        """"usme y aur v chamkein": "y" was found at the foot of the board, in another line; and words written beside the board lit the second line (2.4 i lines 10 and 19)."""
        rows = [("Teesri: v² = 2gy", pal("v² = 2gy", "Hisaab", tak="v² = 2gy")), ("Phir likho y = 3 + 4", pal("y = 3 + 4", "Hisaab", tak="y = 3 + 4")),
                ("Yeh v² = 2gy distance ki baat hai", pal("v² = 2gy", "Hisaab", "chamakna", "v² = 2gy chamke"), pal("distance", "Hisaab", "chamakna", "usme y aur v chamkein, t kahin nahi")),
                ("Ghabrao mat", pal("Ghabrao", "Hisaab", "bas dikhana", "uske paas halke: \"v minus?\", phir ✕"))]
        entries, _, after = film(rows, [BOARD], {})
        self.assertEqual(entries["3"][-1]["maan"].get("p1"), "⟦v⟧² = 2g⟦y⟧")
        self.assertEqual(int(after[3]["Hisaab"]["maan"]["roshan_p"]), 1)
        self.assertEqual(int(after[4]["Hisaab"]["maan"]["roshan_p"]), 1)

    def test_a_crossed_line_of_the_board_has_its_sign_first(self):
        _, _, after = film([("Pehle tha v = v₀ + at, par yahan nahi", pal("v = v₀ + at", "Hisaab", "dikhna", "purani equation aaye aur kat jaaye", "v = v₀ + at ✕"))], [BOARD], {})
        self.assertEqual(rakho(after[1])[0], ["✕ v = v₀ + at"])


class WhatMoves(unittest.TestCase):
    def test_a_thing_that_has_stopped_came_to_rest_at_a_moment(self):
        """The needle went to 0 and back to 20, and the clock stood still: 0 m/s was at no moment, since the car stands from then on (2.4 a line 29)."""
        self.assertAlmostEqual(ek_pal.kab(MODEL, "gaadi", "v", 0.0, 0.0), 4)
        self.assertEqual(ek_pal.kab(MODEL, "gaadi", "v", 0.0, 5.0), 5.0)                    # while it stands it has it now
        rows = [("Shuru mein 20", pal("20", "Sui", seen="sui 20 par", tak="20 m/s"), pal("Shuru", "Ghadi", seen="ghadi 0 par", tak="0 s")),
                ("Har second barabar ghati, na zyada na kam", pal("ghati", "Sui", "aana-jaana", "sui neeche aaye", "0 m/s", "20 m/s"), pal("zyada", "Sui", "bas dikhana", "har kadam barabar")), ("Ghadi dekho", pal("Ghadi", "Ghadi", "chamakna", "ghadi chamke"))]
        _, _, after = film(rows, [METER, GHADI], {"Sui": "gaadi", "Ghadi": "gaadi"})
        self.assertAlmostEqual(float(after[2]["Sui"]["maan"]["maan"]), 0)
        self.assertAlmostEqual(float(after[2]["Ghadi"]["maan"]["pal"]), 4)

    def test_the_arrow_of_the_only_car_is_at_the_car(self):
        """The form named another run of the same car for its arrow, and the arrow stood in the middle of the road (2.4 a line 26)."""
        own = {"Laal gaadi": "bina_brake", "Gaadi ka teer": "gaadi"}
        spec = soch_film.duniya([dict(x, gati=own[x["naam"]]) if x["naam"] in own else x for x in (SADAK, GAADI, TEER)], MODEL)
        got = vastu.things(spec)
        road = got["Sadak"]["maan"]
        self.assertAlmostEqual(got["Gaadi ka teer"]["maan"]["hat_x"], (100 - 90) / 60 * road["chaudai"] - road["chaudai"] / 2, places=2)

    def test_a_guide_line_stays_until_the_point_where_it_meets(self):
        """"Woh time axis ko jahan chhoti hai, woh D hai": the dashed line had gone before D came (2.4 b line 15)."""
        rows = [("Ek dashed line neeche aati hai", pal("dashed line", "Khadi lakeer", "dikhna", "dashed line neeche khinche")), ("Ab axis dekho", pal("axis", "Line AB", "chamakna", "line AB chamke")),
                ("Jahan woh chhooti hai, woh D hai", pal("D", "Point D", "dikhna", "jahan dashed line time axis ko chhoye, wahan bindu D"))]
        _, _, after = film(rows, [AKSH, SEEDHI, KHADA, D], {})
        self.assertTrue(all(there(after[i], "Khadi lakeer") for i in (1, 2, 3)))
        rows[2] = ("Woh D hai", pal("D", "Point D", "dikhna", "axis par bindu D"))
        self.assertFalse(there(film(rows, [AKSH, SEEDHI, KHADA, D], {})[2][3], "Khadi lakeer"))      # nobody speaks of it: it goes, as before

    def test_a_clock_waits_for_the_thing_that_is_to_go_there_a_word_later(self):
        """"Kul t₁ + t₂ = 5 s": the clock ran to 5 s on the sum while the ball still stood at its top, and the ball fell only after (2.4 g line 46)."""
        rows = [("Do second mein gend sabse upar", pal("gend", "Gend", "aana-jaana", "gend upar jaaye", tak="t = 2 s wali jagah"), pal("second", "Ghadi", "dikhna", "ghadi 2 s par", "2 s")),
                ("Kul do aur teen, yaani 5 s", pal("Kul", "Ghadi", "chamakna", "ghadi 5 s tak", "5 s"), pal("5 s", "Gend", "aana-jaana", "gend neeche tak gire", "t = 5 s wali jagah"))]
        entries, _, after = film(rows, [FIELD, LINE, BALL, GHADI], {"Gend": "ball", "Ghadi": "ball"})
        moved = {(e["badlo"], e["shabd"].lower()): e["maan"] for e in entries["2"] if e.get("badlo") and e["maan"].get("kshan", e.get("kshan")) == 5}
        self.assertEqual(sorted(moved), [("Gend", "5 s"), ("Ghadi", "5 s")])
        self.assertAlmostEqual(float(after[2]["Ghadi"]["maan"]["pal"]), 5)
        alone = [rows[0], ("Kul do aur teen, yaani 5 s", rows[1][1])]                    # the clock alone is told: it runs on its own word, as before
        entries, _, _ = film(alone, [FIELD, LINE, BALL, GHADI], {"Gend": "ball", "Ghadi": "ball"})
        self.assertEqual(sorted((e["badlo"], e["shabd"].lower()) for e in entries["2"] if e.get("badlo") and e["maan"].get("kshan", e.get("kshan")) == 5), [("Ghadi", "kul")])

        back = [rows[0], ("Phir se dekho: ek second par yahan", pal("dekho", "Ghadi", "chamakna", "ghadi 1 s par", "1 s"), pal("yahan", "Gend", "bas dikhana", "gend 1 s wali jagah", "t = 1 s wali jagah"))]
        self.assertAlmostEqual(float(film(back, [FIELD, LINE, BALL, GHADI], {"Gend": "ball", "Ghadi": "ball"})[2][2]["Ghadi"]["maan"]["pal"]), 1)      # an earlier moment is a new beginning: the clock goes there at once


class AnAreaAndItsWords(unittest.TestCase):
    AREA = {"naam": "Brake ka area", "card": "naap.kshetra", "par": "Axes", "maan": {"y0": 20, "m": -5, "se": 0, "tak": 4, "ikai": "m"}}

    def test_each_word_is_at_the_side_it_measures_or_inside(self):
        """"height 20 m/s" stood over the whole graph, "triangle ke beech bada '?'" under the axis and "40 m" above the triangle it is the area of (2.4 c lines 4, 5 and 7)."""
        rows = [("Yeh hissa ek triangle hai, base 4 s aur height 20 m/s", pal("triangle", "Brake ka area"), pal("base 4 s", "Brake ka area", "naapna", "time axis par 0 se 4 s ka naap, label: 4 s"), pal("height 20 m/s", "Brake ka area", "naapna", "v axis par 0 se 20 m/s ka naap, label: 20 m/s")),
                ("Iska area kitna hai?", pal("area kitna", "Brake ka area", "chamakna", "triangle ke beech bada '?'")),
                ("Area 40 metre hai", pal("40 metre", "Brake ka area", "dikhna", "triangle ke andar label: 40 m")),
                ("Is area ko naam do", pal("naam", "Brake ka area", "chamakna", "area ke upar label: bina brake"))]
        entries, _, after = film(rows, [AKSH, self.AREA], {})
        said = [(e["likho"], e["par"].partition(": ")[2]) for n in "1234" for e in entries[n] if e.get("likho")]
        self.assertEqual(said, [("4 s", "leti"), ("20 m/s", "khadi"), ("?", "beech"), ("40 m", "beech"), ("bina brake", "")])
        got, line = after[4], lambda x: 20 - 5 * x
        axis = got["Axes"]["maan"]
        for place, words in (("leti", "4 s"), ("khadi", "20 m/s"), ("beech", "40 m")):
            wide, name = vastu.lambai(words) * 2.1 + 0.6, f"Brake ka area: {place}"
            x, y = vastu.free_place(got, wide, 2.3, vastu.kshetra_ke_shabd(got, name, wide, 2.3), andar=True)
            at = lambda q: (q - 50 - axis["hat_x"]) / axis["chaudai"] * 5 + 2.5      # percent across -> seconds on the axis
            up = ((axis["hat_y"] + axis["unchai"] / 2 + vastu.HIGH / 2) - y * vastu.HIGH / 100) / axis["unchai"] * 25
            self.assertGreater(at(x - wide / 2) if place != "khadi" else at(x), 0)
            self.assertGreater(up, 0)
            self.assertLess(up, line(at(x + wide / 2)) + 0.5, f"{words} is in the triangle, under the line")
        self.assertEqual(vastu.kshetra_ke_shabd(got, "Brake ka area", 5, 2), [])
        self.assertEqual(vastu.kshetra_ke_shabd(got, "Axes: beech", 5, 2), [])

    def test_how_much_an_area_is_stands_in_it_though_nobody_says_where(self):
        rows = [("Teeno equations isi graph se nikli hain", pal("Teeno", "Brake ka area", "chamakna", "triangle bhare aur chamke, label: 40 m")), ("Yeh 20 m/s wali line hai", pal("20 m/s", "Brake ka area", "chamakna", "area chamke, label: 20 m/s"))]
        entries = film(rows, [AKSH, self.AREA], {})[0]
        self.assertEqual([e["par"] for n in "12" for e in entries[n] if e.get("likho")], ["Brake ka area: beech", "Brake ka area"])      # metres are what this area is counted in; metres per second are not

    def test_two_words_of_one_moment_are_each_where_its_own_part_says(self):
        rows = [("Iska displacement kaise nikle?", pal("displacement", "Brake ka area", "bas dikhana", "patti ki height aur width par '?', beech mein '= metre?'"))]
        self.assertEqual([(e["likho"], e["par"]) for e in film(rows, [AKSH, self.AREA], {})[0]["1"] if e.get("likho")], [("?", "Brake ka area: khadi"), ("= metre?", "Brake ka area: beech")])      # 2.4 b line 3

    def test_a_list_of_units_is_one_label(self):
        """"SI units: m, s, m/s, m/s²" stood on the board as "SI units: m" (2.4 d line 19)."""
        self.assertEqual(maang.likhe("label: SI units: m, s, m/s, m/s²"), "SI units: m, s, m/s, m/s²")
        for seen, says in (("label: t = 0, gend rekha ke 0 par", "t = 0"), ("label: 40 m, hara", "40 m"), ("label: m, laal ho", "m")):
            self.assertEqual(maang.likhe(seen), says)

    def test_two_dots_that_are_named_together_both_come(self):
        """"v₀ aur v ke bindu": only the first came, and its middle with the other was looked for (2.4 c line 16)."""
        line = {"naam": "Velocity ki rekha", "card": "naap.rekha", "maan": {"se": 0, "tak": 25, "kadam": 5, "naam": "v (m/s)"}}
        dots = [{"naam": f"{n} ka bindu", "card": "naap.bindu", "par": "Velocity ki rekha", "maan": {"maan": v, "naam": n}} for n, v in (("v₀", 20), ("v", 0), ("v̄", 20))]
        rows = [("Shuru aur aakhri velocity dekho", pal("Shuru", "v₀ ka bindu", "dikhna", "velocity ki line par v₀ aur v ke bindu"))]
        world = film(rows, [line, *dots], {})[2][1]
        self.assertEqual([there(world, f"{n} ka bindu") for n in ("v₀", "v", "v̄")], [True, True, False])

    def test_a_level_without_a_name_is_only_its_number(self):
        self.assertEqual(vastu.words("{naam} = {maan|~2} {ikai}", {"naam": "", "maan": 10.0, "ikai": "m/s"}), "10 m/s")
        self.assertEqual(vastu.words("{naam} = {maan|~2} {ikai}", {"naam": "v̄", "maan": 10.0, "ikai": "m/s"}), "v̄ = 10 m/s")
        self.assertEqual(vastu.words("{naam} = {maan|~2} {ikai}", {"naam": "1 s", "maan": 1.0, "ikai": "s"}), "1 s")      # not "1 s = 1 s" (2.4 i line 31)
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn("if(q.startsWith('{naam} = ')", page)
        self.assertIn("R.match(/^(.+?) = \\1$/)", page)


class AnAxisThatIsSpokenOf(unittest.TestCase):
    def test_it_glows_from_end_to_end_and_goes_out_after(self):
        """A ring at one end of the axis lay on its "0", and under "axis par 1 aur 2 ke nishaan" the whole graph was lit (2.4 i lines 23, 24 and 28)."""
        rows = [("Time ka graph", pal("graph", "Axes", "dikhna", "do axes khinchein")),
                ("Vertical axis par v (m/s) hai, 5 aur 10 ke nishaan, aur horizontal par t (s)", pal("v (m/s)", "Axes", "dikhna", "upar ki axis par label: v (m/s)"), pal("5 aur 10", "Axes", "dikhna", "axis par 5, 10 ke nishaan"), pal("t (s)", "Axes", "dikhna", "daayein axis par label: t (s)")),
                ("Ab line dekho", pal("line", "Line AB", "dikhna", "line khinche"))]
        entries, _, after = film(rows, [AKSH, SEEDHI], {})
        lit = [(e["shabd"], e["maan"]["dhuri"]) for n in "123" for e in entries.get(n) or [] if e.get("badlo") == "Axes" and "dhuri" in e["maan"]]
        self.assertEqual(lit, [("v (m/s)", 2), ("t (s)", 1), ("Ab", 0)])
        self.assertFalse(any("chamke" in e or (e.get("maan") or {}).get("roshan") for e in entries["2"]))
        axes = after[2]["Axes"]
        self.assertEqual([len([g for g in vastu.draw(axes["card"], dict(axes["maan"], dhuri=k)) if g["kind"] == "line" and g.get("mota") == 2.6]) for k in (0, 1, 2, 3)], [0, 1, 1, 2])

    def test_words_over_all_the_graphs_are_not_in_the_first_of_them(self):
        doosra = dict(AKSH, naam="Doosre axes")
        rows = [("Dono graph ka naam hai free fall", pal("Dono", "Doosre axes", "dikhna", "doosra graph aaye"), pal("free fall", "Axes", "dikhna", "dono ke upar card: free fall mein motion"))]
        entries = film(rows, [AKSH, doosra], {})[0]["1"]
        self.assertEqual([e for e in entries if "bada" in e or "likho" in e], [{"bada": "free fall mein motion", "shabd": "free fall"}])


class BarsAndTheirWords(unittest.TestCase):
    DOORI = {"naam": "Doori ki rekha", "card": "naap.rekha", "maan": {"se": 0, "tak": 50, "kadam": 10, "naam": "doori (m)"}}

    def bar(self, naam, shuru, lambai, said):
        return {"naam": naam, "card": "naap.patti", "par": "Doori ki rekha", "maan": {"shuru": shuru, "lambai": lambai, "naam": said, "ikai": "m"}}

    def test_a_bar_named_by_another_quantity_is_not_equal_to_it(self):
        """"20 m/s = 40 m" stood over the bar of the car that came at 20 m/s (2.4 k lines 3, 17 and 21)."""
        self.assertEqual(vastu.words("{naam} = {ek|~4} {ikai}", {"naam": "20 m/s", "ek": 40.0, "ikai": "m"}), "20 m/s: 40 m")
        self.assertEqual(vastu.words("{naam} = {ek|~4} {ikai}", {"naam": "reaction", "ek": 4.0, "ikai": "m"}), "reaction = 4 m")
        self.assertIn("R.replace(' = ',': ')", (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8"))

    def test_the_bars_that_are_added_both_stand_there(self):
        """"4 + 40 = 44 m": the bar of the 40 m had gone, and "44 m" stood at the middle of the line (2.4 l line 35)."""
        rows = [("Reaction mein 4 m, brake mein 40 m", pal("4 m", "Peeli"), pal("40 m", "Laal")), ("Kul 4 + 40 = 44 m", pal("4 + 40", "Peeli", "dikhna", "peeli par 4, laal par 40"), pal("44 m", "Doori ki rekha", "dikhna", "dono ek kul patti, label: 44 m"))]
        entries, _, after = film(rows, [self.DOORI, self.bar("Peeli", 0, 4, "reaction"), self.bar("Laal", 4, 40, "brake")], {})
        self.assertTrue(there(after[2], "Peeli") and there(after[2], "Laal"))
        self.assertFalse(any(e.get("badlo") == "Laal" and e["maan"].get("dikhe") == 0 for e in entries["2"]))
        self.assertEqual([e["par"] for e in entries["2"] if e.get("likho") == "44 m"], ["Doori ki rekha: 44"])

    def test_another_stretch_of_a_cut_bar_is_whole(self):
        """"0.2 se 0.3 second" was read "5 × 0.02 s", from the five pieces of the line before (2.4 l line 29)."""
        line = {"naam": "Doori ki rekha", "card": "naap.rekha", "maan": {"se": 0, "tak": 50, "kadam": 10, "naam": "doori (m)"}}
        rows = [("Ise paanch hisson mein kaato", pal("paanch", "Peeli", "roop badalna", "paanch tukdon mein kate", "5 tukde")), ("Sirf 20 se 30 m tak dekho", pal("20 se 30 m", "Peeli", "chamakna", "yeh jagah chamke", "20 m se 30 m"))]
        after = film(rows, [line, self.bar("Peeli", 0, 50, "")], {})[2]
        self.assertEqual([(m["shuru"], m["lambai"], m["tukde"]) for m in (after[i]["Peeli"]["maan"] for i in (1, 2))], [(0, 50, 5), (20, 10, 1)])

    def test_equal_pieces_are_the_marks_of_the_line_and_carry_its_unit(self):
        """"τ" stood over six of them as if they were one (2.4 j lines 6 and 13)."""
        line = {"naam": "Time ki rekha", "card": "naap.rekha", "maan": {"se": 0, "tak": 6, "kadam": 1, "naam": "t (τ)"}}
        bar = {"naam": "Time patti", "card": "naap.patti", "par": "Time ki rekha", "maan": {"shuru": 0, "lambai": 6, "tukde": 1, "naam": "τ"}}
        after = film([("Barabar time ke tukde dekho", pal("Barabar", "Time patti", "dikhna", "time ki patti barabar tukdon mein kati"))], [line, bar], {})[2]
        self.assertEqual((after[1]["Time patti"]["maan"]["tukde"], after[1]["Time patti"]["maan"]["ikai"]), (6, "τ"))
        said = [g for g in vastu.draw(after[1]["Time patti"]["card"], dict(after[1]["Time patti"]["maan"], sirf_naam=1), vastu._chain(after[1], after[1]["Time patti"])[3]) if g["kind"] == "text"]
        whole = after[1]["Time ki rekha"]["maan"]["chaudai"]
        self.assertAlmostEqual(said[0]["at"][0], -whole / 2 + whole / 12, places=3)

    def test_g_has_no_sign_and_a_number_is_not_written_twice(self):
        things, _ = saamaan.seedha([dict(self.DOORI), {"naam": "g ka teer", "card": "naap.teer", "par": "Doori ki rekha", "maan": {"maan": -9.8, "naam": "g", "ikai": "m/s²"}}, {"naam": "a ka teer", "card": "naap.teer", "par": "Doori ki rekha", "maan": {"maan": -9.8, "naam": "a = −g", "ikai": "m/s²"}},
                                    {"naam": "N", "card": "naap.nishan", "par": "Doori ki rekha", "maan": {"maan": 21.0, "naam": "21.0 m"}}, {"naam": "M", "card": "naap.nishan", "par": "Doori ki rekha", "maan": {"maan": 25, "naam": "A"}}], {}, MODEL, {})
        by = {x["naam"]: x["maan"] for x in things}
        self.assertEqual((by["g ka teer"].get("bina_sign"), by["a ka teer"].get("bina_sign"), by["N"].get("ank"), by["M"].get("ank")), (1, None, 0, None))

    def test_an_area_told_by_how_much_it_is_comes_whole(self):
        """"triangle bhare, tak 40 m": code could not read how far (2.4 l line 37)."""
        area = {"naam": "Area", "card": "naap.kshetra", "par": "Axes", "maan": {"y0": 20, "m": -5, "se": 0, "tak": 4, "ikai": "m"}}
        for tak, why in (("40 m", {}), ("30 m", None)):
            _, left, after = film([("Neeche ka area doori hai", pal("area", "Area", "bharna-khaali", "triangle bhare", tak))], [AKSH, area], {})
            self.assertEqual(left == {}, why == {}, left)


class TheLineOfTheBoardThatIsMeant(unittest.TestCase):
    def test_a_sign_makes_another_equation(self):
        """"Kai jagah ise d = v²/2a likhte hain" lit the line d = −v²/2a (2.4 k line 13); and of two that are one thing both are lit (line 14)."""
        board = dict(BOARD, maan=dict(BOARD["maan"], p1="d = −v²/2a", p2="d = v²/2a"))
        rows = [("Toh d = −v²/2a", pal("d = −v²/2a", "Hisaab", tak="d = −v²/2a")), ("Kai jagah d = v²/2a likhte hain", pal("d = v²/2a", "Hisaab", "dikhna", "p2 likha jaaye", "d = v²/2a")), ("Dono ek hi baat hain", pal("ek hi", "Hisaab", "chamakna", "p1 aur p2 saath chamkein"))]
        _, _, after = film(rows, [board], {})
        self.assertEqual(rakho(after[2]), (["d = −v²/2a", "d = v²/2a"], 2))
        self.assertEqual((int(after[3]["Hisaab"]["maan"]["roshan_kai"]), int(after[3]["Hisaab"]["maan"]["roshan_p"])), (3, 0))

    def test_a_range_does_not_open_one_box(self):
        """"1 se 6 tak ke squares" opened the 1 of the last column, five lines before its turn (2.4 j line 27)."""
        table = {"naam": "Table", "card": "naap.talika", "maan": {"naam": "t | y | ratio", "ikai": " | | ", "khaane": 3, "panktiyan": 3, "p1": "τ | y₀ | 1", "p2": "2τ | 4y₀ | 3", "p3": "3τ | 9y₀ | 5"}}
        rows = [("Table dekho", pal("Table", "Table", "dikhna", "khaali table aaye")), ("Yeh 1 se 6 tak ke squares hain", pal("squares", "Table", "dikhna", "1 se 6 tak ke squares: har number ke paas 1², 2²"))]
        after = film(rows, [table], {})[2]
        self.assertNotIn("1", [c.strip() for i in (1, 2, 3) for c in str(after[2]["Table"]["maan"][f"p{i}"]).split("|")])


class ALineThatGoesFarBelowItsNought(unittest.TestCase):
    def test_no_ground_is_laid_where_a_thing_was_let_go(self):
        """A ball let go at y = 0 fell twenty metres into the photograph's field (2.4 i lines 12 to 16)."""
        ball = {"naam": "Gend", "card": "naap.gola", "par": "y", "maan": {"y": 0}}

        def line(se, tak):
            return {"naam": "y", "card": "naap.rekha", "maan": {"se": se, "tak": tak, "kadam": 5, "naam": "y (m)", "khadi": 1}}
        self.assertEqual(list(zameen.kahan([line(0, 50), ball], {"Gend": "ball"}, MODEL)), ["y"])
        self.assertEqual(list(zameen.kahan([line(-2, 50), ball], {"Gend": "ball"}, MODEL)), ["y"])
        self.assertEqual(zameen.kahan([line(-25, 3), ball], {"Gend": "ball"}, MODEL), {})


class WhenAPictureOpensAgain(unittest.TestCase):
    def test_what_goes_on_its_first_word_is_not_there_and_what_is_not_seen_is_ready(self):
        """Under "A se B: ..." the board of the question before stood for a second with its old lines, went, and only then its own came (2.4 g line 40)."""
        from bie.brain import chhaya_film
        shot = {"vastu": [{"naam": "Pehla", "maan": {"dikhe": 1, "p1": "purani line", "roshan_p": 3}}, {"naam": "Doosra", "maan": {"dikhe": 0, "p1": "", "roshan_p": 0}}, {"naam": "Teer", "maan": {"dikhe": 1, "maan": 5}}],
                "sentences": [{"badlo": [{"thing": "Pehla", "on": "Average", "maan": {"dikhe": 0}}, {"thing": "Doosra", "on": "Average", "maan": {"p1": "v = v₀ + at", "roshan_p": 1}}, {"thing": "Teer", "on": "Average", "maan": {"maan": 9}},
                                         {"thing": "Pehla", "on": "Average", "maan": {"dikhe": 1, "p1": "nayi line"}}, {"thing": "Doosra", "on": "law", "maan": {"dikhe": 1}}]}]}
        chhaya_film.Writer.as_it_opens(chhaya_film.Writer, shot, "Average nikaalo, phir law")
        opens = {x["naam"]: x["maan"] for x in shot["vastu"]}
        self.assertEqual(opens, {"Pehla": {"dikhe": 0, "p1": "purani line", "roshan_p": 3}, "Doosra": {"dikhe": 0, "p1": "v = v₀ + at", "roshan_p": 1}, "Teer": {"dikhe": 1, "maan": 5}})
        self.assertEqual([(b["thing"], b["maan"]) for b in shot["sentences"][0]["badlo"]], [("Teer", {"maan": 9}), ("Pehla", {"dikhe": 1, "p1": "nayi line"}), ("Doosra", {"dikhe": 1})])      # what is seen changes before the learner's eyes

    def test_what_goes_out_on_the_first_word_is_out_when_the_picture_opens(self):
        from bie.brain import chhaya_film
        shot = {"vastu": [{"naam": "Axes", "card": "naap.graph", "maan": {"dikhe": 1, "dhuri": 3, "roshan": 0}}, {"naam": "Line", "card": "naap.vakra", "maan": {"dikhe": 1, "tak": 3}}],
                "sentences": [{"badlo": [{"thing": "Axes", "on": "Acceleration", "maan": {"dhuri": 0}}, {"thing": "Line", "on": "Acceleration", "maan": {"tak": 0}}]}]}
        chhaya_film.Writer.as_it_opens(chhaya_film.Writer, shot, "Acceleration ki line dekho")
        self.assertEqual((shot["vastu"][0]["maan"]["dhuri"], shot["vastu"][1]["maan"]["tak"], [b["thing"] for b in shot["sentences"][0]["badlo"]]), (0, 3, ["Line"]))      # a value that goes to nought goes before the learner's eyes

    def test_a_board_stands_there_until_its_first_line_is_said(self):
        """"A se B: B par velocity zero hai, toh v = v₀ + at": nothing at all was on the screen for three seconds (2.4 g line 40)."""
        from bie.brain import chhaya_film
        khaali = lambda *see: {"vastu": [{"naam": "Doosra", "card": "naap.board", "maan": {"dikhe": 0, "p1": "", "p2": "", "roshan_p": 0}}, *see],
                               "sentences": [{"badlo": [{"thing": "Doosra", "on": "Pehle", "maan": {"p1": "v = v₀ + at", "roshan_p": 1}}, {"thing": "Doosra", "on": "law", "maan": {"dikhe": 1}}, {"thing": "Doosra", "on": "yaani", "maan": {"p2": "t = 2 s", "roshan_p": 2}}]}]}
        shot = khaali()
        chhaya_film.Writer.as_it_opens(chhaya_film.Writer, shot, "Pehle zero, phir law, yaani 2 s")
        self.assertEqual(shot["vastu"][0]["maan"], {"dikhe": 1, "p1": "", "p2": "", "roshan_p": 0})      # the line itself is not told before its word
        self.assertEqual([(b["on"], b["maan"]) for b in shot["sentences"][0]["badlo"]], [("law", {"p1": "v = v₀ + at", "roshan_p": 1}), ("yaani", {"p2": "t = 2 s", "roshan_p": 2})])
        shot = khaali({"naam": "Ghadi", "card": "naap.ghadi", "maan": {"dikhe": 1, "pal": 0}})             # something is there: the board comes on its word, as before
        chhaya_film.Writer.as_it_opens(chhaya_film.Writer, shot, "Pehle zero, phir law, yaani 2 s")
        self.assertEqual((shot["vastu"][0]["maan"]["dikhe"], shot["sentences"][0]["badlo"][0]["maan"]), (0, {"dikhe": 1}))


if __name__ == "__main__":
    unittest.main()
