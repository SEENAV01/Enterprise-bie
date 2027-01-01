"""A numerical is told in the world where it happens, each thing on its word (31 December 2026, the rehearsal of 2.4 g: over "yahan y₀ = 45 m, y = 0, v₀ = 0" the same ball went up and came down twice). The sentences here are our own."""
import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from bie.brain import manch, naap_aankh, saamaan, soch, soch_film, soch_karo, vastu  # noqa: E402
from tests.test_saamaan import LINE, MARK, MODEL, W, pal, there  # noqa: E402

KHADI = {**LINE, "maan": dict(LINE["maan"], khadi=1)}
UPAR = {"naam": "B (upar)", "card": "naap.nishan", "par": LINE["naam"], "maan": {"maan": 45, "naam": "B"}}
NEECHE = {"naam": "C (zameen)", "card": "naap.nishan", "par": LINE["naam"], "maan": {"maan": 0, "naam": "C"}}
GEND = {"naam": "Laal gend", "card": "naap.bindu", "par": LINE["naam"], "maan": {"maan": 25}}
CHAAL = {"naam": "Gend ka teer", "card": "naap.teer", "par": LINE["naam"], "maan": {"naam": "v", "ikai": "m/s"}}
UTHAAN = {"naam": "Uthaan", "card": "naap.teer", "par": LINE["naam"], "maan": {"maan": 20, "naam": "h", "ikai": "m", "disha": 90}}
BOARD = {"naam": "Hisaab", "card": "naap.board", "maan": {"naam": "Hisaab", "panktiyan": 5}}
RAASTA = {"naam": "Gend ka raasta", "card": "naap.raasta", "par": LINE["naam"], "maan": {}}
KIS = {"Laal gend": "ball", "Gend ka teer": "ball", "Gend ka raasta": "ball"}


def film(rows, things, kiska=None, worlds=None):
    """Like tests.test_saamaan.film, with each row's own ``maan`` and, where they are given, its world. (lines, why, the world after each line)."""
    where = worlds or [W] * len(rows)
    given = things if isinstance(things, dict) else {W: things}
    form = {"kiska": KIS if kiska is None else kiska, "saamaan": copy.deepcopy(given), "lines": [{"n": i, "pal": [p for p in r[1:] if "shabd" in p], "maan": [m for m in r[1:] if "likho" in m]} for i, r in enumerate(rows, 1)]}
    tags = {"duniya": [{"naam": w, "scale": "abstract"} for w in given], "lines": [{"n": i, "duniya": w} for i, w in enumerate(where, 1)]}
    got = soch_karo.likho(form, tags, [r[0] for r in rows], MODEL, ["k1"] * len(rows))
    world, stands = {w: vastu.things(got["karo"]["duniya"][w]) for w in given}, {}
    for i, w in enumerate(where, 1):
        for e in got["karo"]["lines"].get(str(i)) or []:
            if e.get("badlo"):
                vastu.change(world[w], e["badlo"], e["maan"])
        stands[i] = copy.deepcopy(world[w])
    return got["karo"]["lines"], got["baaki"], stands


def likha(entries):
    return [(e["likho"], e["par"]) for e in entries or [] if "likho" in e]


class WhatIsNotKnownYet(unittest.TestCase):
    def test_a_number_that_is_kept_back_waits_for_the_line_that_says_it(self):
        rows = [("Yahan se wahan tak ki oonchai h hai", pal("oonchai h", "Uthaan", seen="neeche se upar teer", ), {"likho": "20 m", "screen": False}),
                ("Yeh h kitni hogi?", pal("kitni", "Uthaan", seen="teer ke paas '?'")),
                ("Toh h = 20 m nikli", pal("h = 20 m", "Uthaan", seen="teer par label: 20 m", tak="20 m"))]
        _, _, stands = film(rows, [KHADI, MARK, UPAR, UTHAAN])
        self.assertEqual([float(stands[i]["Uthaan"]["maan"]["ank"]) for i in (1, 2, 3)], [0, 0, 1])
        self.assertTrue(all(there(stands[i], "Uthaan") for i in (1, 2, 3)))

    def test_only_the_same_quantity_gives_it_up(self):
        rows = [{"n": 1, "maan": [{"likho": "20 m", "screen": False}]}, {"n": 2, "maan": []}, {"n": 3, "maan": []}]
        for said, held in (("Gend 20 m/s se chali", [(20, "m")]), ("Gend 20 m gayi", [])):
            self.assertEqual(soch_karo.abhi_chhupe(rows, 2, ["Kitni?", said, "Aur?"]), held, said)
        self.assertEqual(soch_karo.abhi_chhupe([rows[0], {"n": 2, "maan": [{"likho": "20 m", "screen": True}]}], 1, ["Kitni?", "Dekho"]), [])


class WhereItStands(unittest.TestCase):
    def test_the_ball_is_where_the_form_says_it_stands(self):
        rows = [("Gend zameen par aa gayi", pal("aa gayi", "Laal gend", "aana-jaana", "gend neeche aaye", tak="C (zameen)", se="B (upar)")),
                ("Yahan se girna shuru: v₀ = 0", pal("v₀ = 0", "Gend ka teer", "bas dikhana", "B par gend ke saath koi teer nahi, label: v₀ = 0"))]
        got, _, stands = film(rows, [KHADI, UPAR, NEECHE, GEND, CHAAL])
        self.assertAlmostEqual(stands[1]["Laal gend"]["maan"]["maan"], 0)
        self.assertAlmostEqual(stands[2]["Laal gend"]["maan"]["maan"], 45)
        self.assertEqual([e["kshan"] for e in got["2"] if e.get("badlo") == "Laal gend"], [2.0])
        self.assertAlmostEqual(float(stands[2]["Gend ka teer"]["maan"]["maan"]), 0)
        rows[1] = ("Us pal bhi a zero nahi", pal("Us pal", "Laal gend", "bas dikhana", "gend B par ek pal ruki"))
        self.assertAlmostEqual(film(rows, [KHADI, UPAR, NEECHE, GEND, CHAAL])[2][2]["Laal gend"]["maan"]["maan"], 45)

    def test_a_part_of_the_way_keeps_its_name(self):
        rows = [("Upar jaane mein p lagta hai, neeche aane mein q", pal("Upar", "Laal gend", "aana-jaana", "gend upar chale, us hisse par label: p", tak="B (upar)", se="A (chhat)"),
                 pal("neeche", "Laal gend", "aana-jaana", "gend neeche aaye, us hisse par label: q", tak="C (zameen)", se="B (upar)"))]
        got, _, stands = film(rows, [KHADI, MARK, UPAR, NEECHE, GEND])
        bars = {k: x["maan"] for k, x in stands[1].items() if k.endswith(" wala hissa")}
        self.assertEqual({k: (m["naam"], float(m["shuru"]), float(m["lambai"]), float(m["dikhe"]), float(m["sirf_naam"])) for k, m in bars.items()},
                         {"p wala hissa": ("p", 25, 20, 1, 1), "q wala hissa": ("q", 45, -45, 1, 1)})      # both are seen, and neither says a length: p and q are times
        self.assertNotEqual(bars["p wala hissa"]["rang"], bars["q wala hissa"]["rang"])
        self.assertEqual(likha(got["1"]), [])

    def test_what_is_no_part_between_two_marks_is_left_as_it_was(self):
        things = [KHADI, MARK, GEND]
        for p in (pal("a", "Laal gend", "aana-jaana", "gend chale, us hisse par label: p", tak="kahin", se="A (chhat)"), pal("a", "Laal gend", "aana-jaana", "gend chale", tak="B", se="A (chhat)"), pal("a", "Kuchh", seen="us hisse par label: p")):
            self.assertEqual(saamaan.hissa(copy.deepcopy(things), p), [p])
        self.assertEqual(saamaan.hissa(None, pal("a", "Kuchh", seen="us hisse par label: p")), [pal("a", "Kuchh", seen="us hisse par label: p")])

    def test_a_way_that_breaks_has_two_colours_from_there(self):
        _, _, stands = film([("Poora raasta dekho", pal("raasta", "Gend ka raasta", seen="raasta poora", tak="t = 5 s wali jagah")), ("Raaste ko do hisson mein todo", pal("todo", "Gend ka raasta", "tootna", "raasta B par toot kar do rang ka"))], [KHADI, UPAR, GEND, RAASTA])
        self.assertAlmostEqual(float(stands[2]["Gend ka raasta"]["maan"]["tod"]), 2.0)
        card, m = stands[2]["Gend ka raasta"]["card"], stands[2]["Gend ka raasta"]["maan"]
        drawn = vastu.draw(card, dict(m, tak=5), vastu._chain(stands[2], stands[2]["Gend ka raasta"])[3])
        self.assertEqual(len({g["rang"] for g in drawn if g["kind"] == "curve"}), 2)


class WhatIsWritten(unittest.TestCase):
    def test_an_arrow_says_its_own_number_and_nobody_says_it_again(self):
        rows = [("Gend 20 m/s se uthi", pal("20 m/s", "Gend ka teer", seen="A par upar ka teer, label: 20 m/s", tak="20 m/s"))]
        got, _, stands = film(rows, [KHADI, MARK, GEND, CHAAL])
        self.assertAlmostEqual(float(stands[1]["Gend ka teer"]["maan"]["maan"]), 20)
        self.assertEqual(likha(got["1"]), [])
        arrow = {"T": {"card": {"id": "naap.teer"}, "maan": {"dikhe": 1, "ank": 1, "naam": "v", "ikai": "m/s", "maan": 0}}}
        ran = [{"badlo": "T", "maan": {"maan": 20}}]
        for note, says in (("10 m/s", True), ("20 m/s", True), ("30 m/s", False), ("10 m", False), ("20 m/s (upar)", False), ("v = 20 m/s", False)):
            self.assertEqual(soch_karo.teer_kehta(arrow, ran, {"likho": note}), says, note)
        self.assertFalse(soch_karo.teer_kehta({"T": {**arrow["T"], "maan": dict(arrow["T"]["maan"], ank=0)}}, ran, {"likho": "20 m/s"}))      # its number is not to be read

    def test_a_sum_that_is_said_stands_by_the_thing_it_is_said_of(self):
        clock = {"naam": "Gend ki ghadi", "card": "naap.ghadi", "maan": {}}
        got, _, _ = film([("Kul time p + q = 2 s + 3 s = 5 s lagta hai", pal("p + q", "Gend ki ghadi", seen="ghadi chale", tak="5 s"))], [KHADI, GEND, clock], {**KIS, "Gend ki ghadi": "ball"})
        self.assertIn(("p + q = 2 s + 3 s = 5 s", "Gend ki ghadi"), likha(got["1"]))
        self.assertIsNone(soch_karo.JOD.search("Zameen se gend 25 + 20 = 45 m upar hai"))      # no letters: what stands for what is seen in the picture

    def test_a_law_waits_on_its_board_while_the_world_says_its_numbers(self):
        rows = [("Ab y = y₀ + v₀t + ½at² lo", pal("y = y₀ + v₀t + ½at²", "Hisaab", tak="y = y₀ + v₀t + ½at²")), ("Yahan y₀ = 45 m hai", pal("y₀ = 45 m", "B (upar)", seen="B par label: y₀ = 45 m")),
                ("Toh 0 = 45 − 5t² bana", pal("0 = 45 − 5t²", "Hisaab", tak="0 = 45 − 5t²"))]
        _, _, stands = film(rows, {W: [KHADI, UPAR, GEND], "Board": [BOARD]}, worlds=["Board", W, "Board"])
        self.assertEqual([vastu.bina_chinh(stands[3]["Hisaab"]["maan"][f"p{i}"]) for i in (1, 2)], ["y = y₀ + v₀t + ½at²", "0 = 45 − 5t²"])
        rows[2] = ("Yaad rakho: sirf constant a", pal("sirf constant a", "Hisaab", tak="sirf constant a"))      # a new list is no working of the law
        _, _, stands = film(rows, {W: [KHADI, UPAR, GEND], "Board": [BOARD]}, worlds=["Board", W, "Board"])
        self.assertEqual([stands[3]["Hisaab"]["maan"][f"p{i}"] for i in (1, 2)], ["sirf constant a", ""])
        for last, waits in (("v² = v₀² + 2a(y − y₀)", True), ("0 = 20 − 10t₁", False), ("t₁ = 2 s", False), ("", False)):
            self.assertEqual(soch_karo.x_adhura({"card": {"id": "naap.board"}, "maan": {"p1": last}}), waits, last)


class WhoShowsTheLine(unittest.TestCase):
    PLAN = {"scenes": [{"naam": "Chhat se gend", "lines": [0, 1, 2], "anchor": [0, "0"], "moments": [[0, "0"], [2, "5"]], "facts": [{"kya": "a", "lines": [0]}, {"kya": "b", "lines": [0, 2]}]}], "waiting": []}

    def karo(self, place=True, second=None):
        things = [KHADI, GEND] + ([{"naam": "Jagah", "card": "jagah.peeche", "par": KHADI["naam"]}] if place else [])
        return {"duniya": {W: {"cheezein": things}}, "lines": {"1": [{"badlo": "Laal gend", "maan": {"dikhe": 1}, "shabd": "gend"}], "2": second if second is not None else [{"likho": "45 m", "par": "B", "shabd": "45"}]}}

    def test_a_line_that_its_own_world_shows_in_the_same_place_stays_there(self):
        rows = {"lines": [{"n": 1, "duniya": W}, {"n": 2, "duniya": W}, {"n": 3, "duniya": W}]}
        got = manch.apni_jagah(self.PLAN, rows, self.karo())["scenes"][0]
        self.assertEqual((got["lines"], got["anchor"], got["moments"], got["facts"]), ([2], None, [[2, "5"]], [{"kya": "b", "lines": [2]}]))      # the third line has nothing of its own: the scene has it
        self.assertEqual(self.PLAN["scenes"][0]["lines"], [0, 1, 2])
        only_goes = manch.apni_jagah(self.PLAN, rows, self.karo(second=[{"badlo": "Laal gend", "maan": {"dikhe": 0}, "shabd": "x"}]))["scenes"][0]
        self.assertEqual(only_goes["lines"], [1, 2])                                  # to take something away is not to show the line

    def test_a_board_between_them_does_not_become_the_scene(self):      # with the scene's own lines gone, the boards were most of what was left of it, and the ball ran over v = v₀ + at (2.4 g line 40)
        rows = {"lines": [{"n": 1, "duniya": W, "cheezein": ["Laal gend"]}, {"n": 2, "duniya": W, "cheezein": ["Laal gend"]}, {"n": 3, "duniya": "Board", "cheezein": ["Hisaab"]}]}
        got = manch.apni_jagah({"scenes": [dict(self.PLAN["scenes"][0], model="keph102_2_4", cheez=["ball"])]}, rows, self.karo())
        self.assertEqual((got["scenes"], got["apart"]), ([], {"2": "Board"}))

    def test_with_no_place_behind_its_line_the_scene_keeps_it(self):
        rows = {"lines": [{"n": i, "duniya": W} for i in (1, 2, 3)]}
        self.assertEqual(manch.apni_jagah(self.PLAN, rows, self.karo(place=False)), self.PLAN)
        self.assertEqual(manch.apni_jagah(self.PLAN, rows, None), self.PLAN)
        every = {**self.karo(), "lines": {str(i): [{"likho": "x", "par": "B", "shabd": "x"}] for i in (1, 2, 3)}}
        self.assertEqual(manch.apni_jagah(self.PLAN, rows, every)["scenes"], [])


class TheFirstPhysicsFilmOnTheScreen(unittest.TestCase):
    """What the eye found in film 2.4 g when it was whole (1 January 2027; NIYAM TG-205 to TG-207)."""
    GIRNA = {"naam": "Girne ka teer", "card": "naap.teer", "par": LINE["naam"], "maan": {"maan": -10, "naam": "a", "ikai": "m/s²", "disha": 90}}

    def teer(self, line):
        rows = [("Gend sabse upar pahunchi", pal("sabse upar", "Laal gend", "aana-jaana", "gend B tak jaaye", tak="B (upar)")), (line, pal(line.split()[0], "Gend ka teer", seen="ruki gend ke saath teer ki khaali jagah chamke"))]
        return film(rows, [KHADI, UPAR, GEND, CHAAL])[2][2]["Gend ka teer"]["maan"]

    def test_why_it_is_nought_does_not_hide_that_it_is_nought(self):
        self.assertEqual(self.teer("v wahan kitna hai?")["naam"], "v = ?")
        for why in ("v wahan zero kyon?", "v wahan zero kyun?"):
            got = self.teer(why)
            self.assertEqual((got["naam"], got["ank"], float(got.get("maan") or 0)), ("v", 1, 0), why)

    def test_what_never_changes_has_no_values_on_its_way(self):
        rows = [("Gend neeche khinchti hai", pal("khinchti", "Girne ka teer", seen="teer neeche")), ("Agar a zero ho jaata", pal("a zero", "Girne ka teer", "mitna", "soch mein teer mit jaaye")), ("Par a wahi rehta hai", pal("a wahi", "Girne ka teer", seen="teer phir neeche", tak="−10 m/s²"))]
        got = film(rows, [KHADI, GEND, self.GIRNA], {"Laal gend": "ball", "Girne ka teer": "ball"})[0]
        moved = [e for es in got.values() for e in es if e.get("badlo") == "Girne ka teer" and "maan" in e["maan"]]
        self.assertTrue(moved and all(e.get("jhat") == 1 for e in moved), moved)
        swing = {"gati": {"ball": [{"t": [0, 1], "x0": "0", "v0": "0", "a": "2"}, {"t": [1, 2], "a": "0"}]}}
        lines = {"1": [{"badlo": "Girne ka teer", "maan": {"maan": 0.0}, "shabd": "a"}]}
        soch_karo.jhat(lines, [self.GIRNA], {"Girne ka teer": "ball"}, swing)
        self.assertNotIn("jhat", lines["1"][0])                                        # this one does change, and its change is seen

    def test_a_sign_at_a_bar_without_a_name_is_its_name(self):
        """2.4 g line 12: "y" stood by itself in the sky beside "25 m"."""
        bar, named = {"naam": "Oonchai ka naap", "card": "naap.patti", "maan": {"naam": "", "lambai": 30}}, {"naam": "Doosra naap", "card": "naap.patti", "maan": {"naam": "h", "lambai": 5}}
        lines = {"1": [{"likho": "y", "par": "Oonchai ka naap", "shabd": "naapi"}, {"likho": "?", "par": "Oonchai ka naap", "shabd": "kitni"}, {"likho": "s", "par": "Doosra naap", "shabd": "s"}, {"likho": "chhat se", "par": "Oonchai ka naap", "shabd": "chhat"}]}
        soch_karo.naam_naap_par(lines, [bar, named])
        self.assertEqual(lines["1"][0], {"badlo": "Oonchai ka naap", "maan": {"naam": "y"}, "shabd": "naapi"})
        self.assertEqual([e.get("likho") for e in lines["1"][1:]], ["?", "s", "chhat se"])

    def test_the_dots_of_a_way_go_when_it_is_gone_anew_and_come_back_when_spoken_of(self):
        things = [{"naam": "Raah", "card": "naap.raasta", "par": "L", "maan": {"tak": 5}}, {"naam": "Gend", "card": "naap.bindu", "par": "L", "maan": {"kshan": 0}, "chaal": {}},
                  {"naam": "Jaate hue", "card": "naap.bindu", "par": "L", "maan": {"naam": "jaate", "kshan": 1.0, "dikhe": 0}}, {"naam": "Aate hue", "card": "naap.bindu", "par": "L", "maan": {"naam": "aate", "kshan": 3.0, "dikhe": 0}}]
        way = lambda t, w: {"badlo": "Raah", "maan": {"tak": t}, "shabd": w}
        show = lambda c, w: {"badlo": c, "maan": {"dikhe": 1}, "shabd": w}
        lines = {"1": [way(5.0, "girti"), show("Jaate hue", "pehla"), show("Aate hue", "doosra")], "2": [way(0.0, "phir")], "3": [{"chamke": "Aate hue", "shabd": "wahi"}], "10": [way(5.0, "girti")], "11": [way(2.0, "upar")]}
        soch_karo.naya_raasta(lines, things)
        self.assertEqual(lines["2"][1:], [{"badlo": c, "maan": {"dikhe": 0}, "shabd": "phir"} for c in ("Aate hue", "Jaate hue")])
        self.assertEqual(lines["3"], [show("Aate hue", "wahi"), {"chamke": "Aate hue", "shabd": "wahi"}])
        self.assertEqual(lines["11"][1:], [{"badlo": "Aate hue", "maan": {"dikhe": 0}, "shabd": "upar"}])      # it is not at the third second yet
        self.assertEqual(lines["1"][0], way(5.0, "girti"))

    def test_what_ends_where_another_begins_stands_on_it_and_a_measure_stands_by_its_scale(self):
        line = "Oonchai ki patri"
        things = [{"naam": line, "card": "naap.rekha", "maan": {"se": 0, "tak": 50, "khadi": 1, "chaudai": 31}}, *({"naam": n, "card": "naap.patti", "par": line, "maan": {"shuru": a, "lambai": b, "naam": "", "ikai": "m"}} for n, a, b in (("Deewar", 0, 20), ("Seedhi", 20, 15), ("Khamba", 0, 35)))]
        seen = [{line, "Deewar"}, {line, "Deewar", "Seedhi", "Khamba"}]
        apart = soch_film.kataar(things, None, seen)
        tall = {"Deewar": (0, 20), "Seedhi": (20, 35), "Khamba": (0, 35)}
        on = soch_film.kataar(things, None, seen, [{"Deewar": (0, 20)}, tall])
        self.assertEqual(len({apart[n]["hat_x"] for n in tall}), 3)
        self.assertEqual(on["Deewar"]["hat_x"], on["Seedhi"]["hat_x"])                 # 20 and 15 stand on each other ...
        self.assertGreater(on["Khamba"]["hat_x"], on["Deewar"]["hat_x"] + 5)           # ... beside the 35 that they make
        self.assertLess(on["Khamba"]["hat_x"], max(apart[n]["hat_x"] for n in tall))

    def test_plus_the_other_way_turns_the_scale_and_all_that_stands_on_it(self):
        rows = [("Gend chhat par hai", pal("chhat", "A (chhat)", seen="A dikhe")), ("Ab neeche ko plus maano", pal("neeche", LINE["naam"], "ghoomna", "line ulti ghoome, + ab neeche")), ("Phir wahi purani line", pal("wahi", LINE["naam"], "chamakna", "line chamke"))]
        got, why, after = film(rows, [KHADI, MARK, GEND, CHAAL])
        self.assertEqual([int(after[n][LINE["naam"]]["maan"].get("ulta", 0)) for n in (1, 2, 3)], [0, 1, 0])      # for that line alone
        likha_hai = lambda world, c: [g["text"] for g in naap_aankh._marks(world, c) if g["kind"] == "text" and g["op"] > 0]
        up, down = (likha_hai(after[n], LINE["naam"]) for n in (1, 2))
        self.assertTrue("25" in up and "+" not in up, up)
        self.assertTrue("−25" in down and "25" not in down and "+" in down and "0" in down, down)
        self.assertEqual([likha_hai(after[n], "A (chhat)")[0] for n in (1, 2)], ["25", "−25"])
        self.assertEqual(vastu.spot(after[1], "A (chhat)"), vastu.spot(after[2], "A (chhat)"))                       # no thing has moved
        world = copy.deepcopy(after[2])
        vastu.change(world, "Gend ka teer", {"maan": 20, "dikhe": 1, "ank": 1})
        self.assertTrue(any("−20" in t for t in likha_hai(world, "Gend ka teer")), likha_hai(world, "Gend ka teer"))
        self.assertIn("F = 5 N", [g.get("text") for g in vastu.draw(world["Gend ka teer"]["card"], {"maan": 5, "naam": "F", "ikai": "N", "per": 1, "ank": 1})])      # an arrow on no scale is as it was

    def test_a_cross_leaves_the_letter_to_be_read(self):
        box = {"naam": "t ka khaana", "card": "naap.dabba", "maan": {"naam": "t", "neeche": "time"}}
        got = film([("Time ka khaana hai", pal("khaana", "t ka khaana", seen="khaana dikhe")), ("Time poochha hi nahi gaya", pal("poochha", "t ka khaana", "bas dikhana", "t ke khaane par ✕"))], [box])[0]
        self.assertEqual([e["kaato"] for e in got["2"] if "kaato" in e], ["t ka khaana: kona"])
        world = vastu.things({"cheezein": [box], "tasveer": "neela"})
        mid, corner = vastu.spot(world, "t ka khaana"), vastu.spot(world, "t ka khaana: kona")
        self.assertTrue(corner[0] - mid[0] > 5 and corner[1] < mid[1], (mid, corner))      # clear of the letter in the middle


if __name__ == "__main__":
    unittest.main()
