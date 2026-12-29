"""The measuring lines of a film written in the fixed form by code, from the soch (28 December 2026; step 3 of the order Navin
locked: the film form is written by code). The faults named here were seen by eye on 2.2's first tries."""
import copy
import unittest

from bie.brain import naap_aankh, soch_film, soch_karo, vastu
from bie.brain.saancha import gati

G, W = "Graph ke axes", "Gati ka graph"
MODEL = gati.for_heading("2.2", "Class 11 Physics (NCERT), Chapter 2")


def on(naam, card, **more):
    return dict({"naam": naam, "card": card, "par": G}, **more)


THINGS = [
    {"naam": G, "card": "naap.graph", "maan": {"x_se": 2, "x_tak": 6, "y_se": 0, "y_tak": 20, "x_naam": "t (s)", "y_naam": "x (m)", "dikhe": 1}},
    on("Curve", "naap.vakra", maan={"dikhe": 1}),
    on("Chord AB", "naap.jeeva", maan={"beech": 4, "gap": 2, "lamba": 0.5, "ank": 0}),
    on("Chord CD", "naap.jeeva", maan={"beech": 4, "gap": 1, "lamba": 0.5, "ank": 0}),
    on("Tangent", "naap.jeeva", maan={"beech": 4, "gap": 0, "lamba": 1, "ank": 0}),
    on("A", "naap.bindu", saath="Chord AB", kahan="pehla", maan={"naam": "A"}), on("B", "naap.bindu", saath="Chord AB", kahan="doosra", maan={"naam": "B"}),
    on("P", "naap.bindu", kahan="4", maan={"naam": "P"}),
    on("Tikona", "naap.tikona", saath="Chord AB"),
    on("Interval", "naap.patti", saath="Chord AB", maan={"naam": "Δt", "ikai": "s"}),
    {"naam": "Sadak", "card": "naap.rekha", "maan": {"se": 0, "tak": 20, "naam": "x (m)"}},
    {"naam": "Gaadi", "card": "naap.gaadi", "par": "Sadak", "maan": {"maan": 0.64}},
]


def pal(word, thing, act="dikhna", seen="", tak="", se=""):
    return dict({"shabd": word, "cheez": thing, "kriya": act, "dikhe": seen}, **({"tak": tak} if tak else {}), **({"se": se} if se else {}))


def film(rows, things=THINGS, name=W, points=None, **kiska):
    """{line: entries}, {line: why}, and the world as each line leaves it."""
    lines = [r[0] for r in rows]
    form = {"kiska": dict({"Curve": "gaadi", "Chord AB": "gaadi", "Gaadi": "gaadi"}, **kiska), "saamaan": {name: copy.deepcopy(things)},
            "lines": [{"n": i, "pal": list(r[1:]), "maan": []} for i, r in enumerate(rows, 1)]}
    tags = {"duniya": [{"naam": name, "scale": "abstract"}], "lines": [{"n": i, "duniya": name} for i in range(1, len(rows) + 1)]}
    got = soch_karo.likho(form, tags, lines, MODEL, points or ["k1"] * len(rows))
    world, stands = vastu.things(got["karo"]["duniya"][name]), {}
    for n, entries in got["karo"]["lines"].items():
        for e in entries:
            if e.get("badlo"):
                vastu.change(world, e["badlo"], e["maan"])
        stands[int(n)] = {k: dict(x["maan"]) for k, x in world.items()}
    return got["karo"]["lines"], got["baaki"], stands


class SochKaro(unittest.TestCase):
    def test_an_average_acceleration_is_not_taken_for_an_average_velocity(self):
        car = gati.for_heading("2.3", "Class 11 Physics (NCERT), Chapter 2")
        self.assertAlmostEqual(soch_karo._asked("0 s se 10 s wala average acceleration", car, "car"), 25 / 9)
        self.assertAlmostEqual(soch_karo._asked("0 s se 10 s wala average", car, "car"), float(gati.nikalo(car, {"ausat_v": "car", "t": [0, 10]})))

    def test_an_interval_said_in_words_is_a_middle_and_a_gap(self):
        _, left, at = film([("Δt ko 2 s se ghataakar 1 s karo, yaani 3.5 s se 4.5 s", pal("ghataakar 1 s", "Interval", "roop badalna", "patti sikude", "Δt = 1 s", "Δt = 2 s"),
                             pal("3.5 s se 4.5 s", "Interval", "dikhna", "sire 3.5 s aur 4.5 s par"))])
        self.assertEqual(left, {})
        self.assertEqual((at[1]["Interval"]["shuru"], at[1]["Interval"]["lambai"]), (3.5, 1.0))

    def test_what_the_voice_says_is_where_something_stands(self):
        # 2.2c line 18 in the first try: "Δt = 2 s ... 3 s se 5 s" over a bar left at 1 s, and every check passed it
        rows = [("Interval chhota karo", pal("chhota karo", "Interval", "roop badalna", "patti sikude", "Δt = 1 s")),
                ("Ab Δt = 2 s lo, 3 s se 5 s tak", pal("Δt = 2 s", "Interval", "dikhna", "chaudi patti"), pal("3 s se 5 s", "Interval", "dikhna", "patti ke sire"))]
        _, left, at = film(rows)
        self.assertEqual((left, at[2]["Interval"]["shuru"], at[2]["Interval"]["lambai"]), ({}, 3.0, 2.0))
        _, left, _ = film([("Yeh point 5.5 s par hai", pal("point", "P", "chamakna", "P chamke"))])
        self.assertIn("the voice says 5.5 s and nothing on the screen stands there", left[1])

    def test_an_end_named_with_its_moment_sets_its_chord(self):
        rows = [("Interval chhota", pal("chhota", "Interval", "roop badalna", "", "Δt = 1 s")),
                ("3 s par A hai aur 5 s par B", pal("A", "A", "dikhna", "3 s ke upar A"), pal("B", "B", "dikhna", "5 s ke upar B"))]
        _, left, at = film(rows)
        self.assertEqual((left, at[2]["A"]["maan"], at[2]["B"]["maan"]), ({}, 3.0, 5.0))

    def test_a_chord_turns_into_another_and_only_one_line_stands(self):
        rows = [("Yeh chord AB hai", pal("chord AB", "Chord AB")),
                ("AB ki jagah CD aa jaati hai", pal("AB ki jagah", "Chord AB", "mitna"), pal("CD aa jaati", "Chord CD", "roop badalna", "", "Chord CD")),
                ("Gap zero ki taraf, line tangent ban jaati hai", pal("tangent ban", "Tangent", "roop badalna", "chord tangent bane", "Tangent"))]
        _, left, at = film(rows)
        self.assertEqual(left, {})
        shown = lambda n: [k for k in ("Chord AB", "Chord CD", "Tangent", "A", "B") if at[n][k].get("dikhe")]
        self.assertEqual((shown(1), shown(2), shown(3)), (["Chord AB", "A", "B"], ["Chord CD"], ["Tangent"]))        # named by its ends, it has them on it
        self.assertEqual(at[3]["Tangent"]["gap"], 0)       # "4 s par" in a label never gives a tangent a width

    def test_a_chord_that_comes_back_by_name_is_that_chord_again(self):
        # 2.2d lines 14 and 15: "chord ka nahi ... do points ke beech ka average" over a chord 0.01 s wide, 100 times enlarged
        rows = [("Yeh AB hai", pal("AB", "Chord AB")), ("Gap 0.5 s karo", pal("Gap", "Chord AB", "roop badalna", "", "Δt = 0.5 s")),
                ("Yeh tangent ban gayi", pal("tangent", "Tangent", "roop badalna", "", "Tangent")), ("AB to average deta hai", pal("AB", "Chord AB", "dikhna", "chord"))]
        _, left, at = film(rows)
        self.assertEqual((left, at[2]["Chord AB"]["gap"], at[4]["Chord AB"]["gap"]), ({}, 0.5, 2.0))

    def test_a_name_the_voice_says_is_written(self):
        # 2.2c line 36 in the third try: "T₁ ... T₂" over a tangent with neither name on it, and it was counted as done
        self.assertIn("the voice names T₁, T₂", film([("T₁ neeche hai aur T₂ upar", pal("T₁", "Tangent"))])[1][1][0])
        self.assertEqual(film([("P₁ yahan hai", pal("P₁", "A"))], [dict(x, maan=dict(x["maan"], naam="P₁")) if x["naam"] == "A" else x for x in copy.deepcopy(THINGS)])[1], {})

    def test_the_window_goes_near_and_opens_again(self):
        rows = [("Yeh point P hai", pal("P", "P")),
                ("Paas jaao to curve seedhi dikhe", pal("seedhi", "Curve", "roop badalna", "", "100 guna zoom, P ke dono taraf 0.02 s")),
                ("Chord AB to 2 s ki hai", pal("Chord AB", "Chord AB", "dikhna", "chord"))]
        _, left, at = film(rows)
        self.assertEqual((at[2][G]["x_se"], at[2][G]["x_tak"]), (3.98, 4.02))
        self.assertEqual((left, at[3][G]["x_se"], at[3][G]["x_tak"]), ({}, 2.0, 6.0))

    def test_a_new_point_begins_with_its_own_things(self):
        rows = [("Chord aur uska slope", pal("Chord", "Chord AB"), pal("slope", "Chord AB", "naapna")), ("Ab curve dekho", pal("curve", "Curve", "chamakna"))]
        _, _, at = film(rows, points=["k1", "k2"])
        self.assertTrue(at[1]["Tikona"]["dikhe"])           # a chord measured shows its triangle
        self.assertEqual([k for k in ("Chord AB", "Tikona") if at[2][k].get("dikhe")], [])
        self.assertTrue(at[2]["Curve"]["dikhe"])

    def test_the_example_rides_beside_the_graph(self):
        # Navin, 27 December 2026: the car's scene in a corner while the graph is told (NIYAM PH-10)
        rows = [("Gaadi sadak par tez hoti hai", pal("tez hoti", "Gaadi", "aana-jaana", "", "t = 6 s wali jagah", "t = 4 s wali jagah")), ("Ab curve", pal("curve", "Curve", "chamakna"))]
        entries, left, at = film(rows, points=["k1", "k2"])
        self.assertEqual(left, {})
        self.assertEqual([e["maan"].get("maan") for e in entries["1"] if e.get("badlo") == "Gaadi"], [5.12, 17.28])     # x = 0.08 t³
        self.assertTrue(at[1]["Sadak"]["dikhe"])
        self.assertFalse(at[2]["Sadak"]["dikhe"] or at[2]["Gaadi"]["dikhe"])      # and no empty road stays behind

    def test_a_table_opens_box_by_box_as_the_voice_says_it(self):
        table = [{"naam": "Table", "card": "naap.talika", "maan": {"khaane": 3, "panktiyan": 2, "naam": "Δt | t₁ | Δx", "p1": "2.0 | 3.0 | 7.84", "p2": "1.0 | 3.5 | 3.86"}}]
        rows = [("Yeh khaali table hai", pal("table", "Table", "dikhna", "khaali table")), ("Pehli row: Δt = 2.0, t₁ = 3.0", pal("Δt = 2.0", "Table", "dikhna", "pehle khaane mein 2.0")),
                ("Aur Δx = 7.84", pal("7.84", "Table", "chamakna", "aakhri khaane mein 7.84")), ("Doosri row mein 1.0", pal("1.0", "Table", "dikhna", "doosri row"))]
        _, left, at = film(rows, table)
        self.assertEqual(left, {})
        self.assertEqual([at[n]["Table"]["p1"].replace(" ", "") for n in (1, 2, 3)], ["", "2.0|3.0|", "2.0|3.0|7.84"])
        self.assertEqual((at[4]["Table"]["p2"].replace(" ", ""), at[3]["Table"]["roshan_k"]), ("1.0||", 3))

    def test_a_board_carries_only_what_the_form_says(self):
        board = [{"naam": "Board", "card": "naap.board", "maan": {"panktiyan": 2}}]
        rows = [("v = u + at likho", pal("v = u + at", "Board", "dikhna", "formula aaye")), ("Yeh aage padhoge", pal("aage", "Board", "dikhna", "card kitaab mein band, teer aage")),
                ("a = 2 rakho", pal("rakho", "Board", "roop badalna", "", "v = u + 2 t")), ("Phir t = 3", pal("t = 3", "Board", "dikhna", ""))]
        _, left, at = film(rows, board)
        self.assertEqual(list(left), [2])
        self.assertIn("say in tak the very line that is written on Board", left[2][0])
        self.assertEqual((at[4]["Board"]["p1"], at[4]["Board"]["p2"], at[4]["Board"]["roshan_p"]), ("v = u + at", "v = u + 2 t", 3))      # it is given as many lines as its point writes: the formula stays

    def test_the_wrong_things_graph_and_a_missing_thing_are_named(self):
        form_line = [("Gola 4 s par kahan hai", pal("Gola", "Curve", "chamakna"))]
        form = {"kiska": {"Curve": "gaadi"}, "saamaan": {W: copy.deepcopy(THINGS)}, "lines": [
            {"n": 1, "pal": [form_line[0][1]], "maan": [{"kya": "x", "puch": {"x": "cheez", "t": 4}, "likho": "48.5 m", "screen": False}]},
            {"n": 2, "pal": [pal("camera", "Camera")], "maan": []}]}
        tags = {"duniya": [{"naam": W, "scale": "abstract"}], "lines": [{"n": 1, "duniya": W}, {"n": 2, "duniya": W}]}
        left = soch_karo.likho(form, tags, [form_line[0][0], "Camera click"], MODEL)["baaki"]
        self.assertTrue(any("galat cheez" in w for w in left[1]))
        self.assertIn("Camera is not among this world's things", left[2][0])

    def test_the_list_of_things_is_asked_for_and_checked(self):
        form = {"kiska": {}, "lines": [{"n": 1, "pal": [pal("curve", "Curve")]}]}
        tags = {"duniya": [{"naam": W, "scale": "abstract"}, {"naam": "Sadak", "scale": "roz"}], "lines": [{"n": 1, "duniya": W}]}
        self.assertIn(W, soch_karo.saamaan_problems(form, tags, MODEL)[0])
        self.assertEqual(soch_karo.saamaan_problems(dict(form, saamaan={W: copy.deepcopy(THINGS)}), tags, MODEL),
                         [f"saamaan: {W}: a curve draws the motion of its kiska: say whose each curve is"])
        self.assertEqual(soch_karo.saamaan_problems(dict(form, kiska={"Curve": "gaadi"}, saamaan={W: copy.deepcopy(THINGS)}), tags, MODEL), [])
        self.assertEqual(soch_karo.saamaan_problems(form, {"duniya": [{"naam": "Sadak", "scale": "roz"}], "lines": [{"n": 1, "duniya": "Sadak"}]}, MODEL), [])
        self.assertIn("naap.graph", soch_karo.card_suchi())
        said = soch_karo.card_suchi()                      # what each field means, and none that code sets (11.10.1's writer had to guess, 29 December 2026)
        self.assertIn("a ball (0), a wheel (1) or a box (2)", said)
        self.assertNotRegex(said, r"naam_kahan|naam_hat|dhaaga|roshan")
        table = [{"naam": "Table", "card": "naap.talika", "maan": {"khaane": 5, "panktiyan": 1, "naam": "Δt | t₁ | t₂ | Δx | Δx/Δt", "p1": "2.0 | 3.0 | 5.0 | 7.84 | 3.84"}}]
        wrong = soch_karo.saamaan_problems(dict(form, kiska={"Table": "gaadi"}, saamaan={W: table}), tags, MODEL)
        self.assertIn("r is 3.84, the model gives 3.92", wrong[0])      # the limit's number in the average's box

    # Navin, 28 December 2026, on 2.2d line 12: "do delta t ek ka maan 1 sec aur neeche 0.01 sec hai yeh sahi hai kya". The film's
    # lines were then read against the script one by one; each fault found that way is one of the tests below.
    def test_line_12_a_zoom_line_goes_nearer_and_no_old_interval_is_left_under_it(self):
        rows = [("Jab Δt → 0, chord tangent ban jaati hai", pal("Δt → 0", "Interval", "roop badalna", "patti behisaab chhoti", "Δt = 0.01 s"),
                 pal("tangent ban", "Tangent", "roop badalna", "chord ghoom kar tangent", "Tangent")),
                ("Velocity usi tangent ka slope hai", pal("tangent ka slope", "Tangent", "naapna", "tangent par Δx aur Δt ki seedhi")),
                ("Waise hi curve ko P ke paas zoom karte jao", pal("curve ko P", "Zoom lens", "dhoondhna", "magnifier P par ruke"), pal("zoom karte jao", "Curve", "dikhna", "har zoom par P ke paas ka curve bada")),
                ("Woh seedhi line jaisa dikhta hai", pal("seedhi line", "Curve", "roop badalna", "curve seedha dikhe", "100 guna zoom"))]
        entries, left, at = film(rows)
        self.assertEqual(left, {})
        self.assertEqual((at[1]["Interval"]["lambai"], at[2]["Interval"]["dikhe"]), (0.01, 0))              # the interval's bar goes when the interval is over
        self.assertEqual((at[2]["Tikona Tangent"]["dikhe"], at[2]["Tikona Tangent"]["ank"]), (1, 0))        # a tangent's sides carry names, no width of ours
        self.assertEqual((at[3]["Tikona Tangent"]["dikhe"], at[3]["P"]["dikhe"]), (0, 1))
        wide = [round(at[n][G]["x_tak"] - at[n][G]["x_se"], 6) for n in (2, 3, 4)]
        self.assertEqual(wide, [4, 0.4, 0.04])
        self.assertIn({"chamke": "P", "shabd": "curve ko P"}, entries["3"])

    def test_one_name_never_stands_with_two_values(self):
        world = vastu.things(soch_film.duniya([dict(x, gati="gaadi") for x in THINGS if x["naam"] in (G, "Curve", "Tangent", "Chord AB")] +
                                              [on("Tikona", "naap.tikona", saath="Tangent", chauda=1), on("Interval", "naap.patti", saath="Chord AB", alag=True, maan={"naam": "Δt", "ikai": "s", "lambai": 0.01})], MODEL))
        for k, maan in (("Tangent", {"dikhe": 1}), ("Tikona", {"dikhe": 1}), ("Interval", {"dikhe": 1, "lambai": 0.01})):
            vastu.change(world, k, maan)
        self.assertEqual(naap_aankh.ek_naam(world, "Curve ko P ke paas zoom karte jao"), ["Δt has two values at once: 1 s on Tikona, 0.01 s on Interval"])
        self.assertEqual(naap_aankh.ek_naam(world, "Δt = 1 s se 0.01 s tak"), [])                            # the voice compares the two

    def test_the_bar_is_as_wide_as_the_chord_over_it(self):
        rows = [("Δt = 0.5 s", pal("Δt = 0.5 s", "Interval", "roop badalna", "patti sikude", "Δt = 0.5 s"), pal("Δt", "Chord AB")),
                ("Dono sire chipakte jaate hain", pal("chipakte", "A", "aana-jaana", "dono sire P se chipke", "0.1 s")),
                ("Chord AB ab poori", pal("Chord AB", "Chord CD", "mitna"), pal("ab poori", "Chord AB", "roop badalna", "chord", "3 s se 5 s"))]
        _, left, at = film(rows)
        self.assertEqual((at[2]["Chord AB"]["gap"], at[2]["Interval"]["lambai"]), (0.1, 0.1))
        self.assertEqual((at[3]["Chord AB"]["gap"], at[3]["Interval"]["lambai"]), (2.0, 2.0))
        world = vastu.things(soch_film.duniya([dict(x, gati="gaadi") for x in THINGS if x["naam"] in (G, "Curve", "Chord AB")] + [on("Interval", "naap.patti", saath="Chord AB", alag=True)], MODEL))
        for k, maan in (("Chord AB", {"dikhe": 1}), ("Interval", {"dikhe": 1, "lambai": 0.01})):
            vastu.change(world, k, maan)
        self.assertEqual(len(naap_aankh.alag_chaudai(world)), 1)
        self.assertEqual(naap_aankh.alag_chaudai(world, {"Interval"}), [])                                  # the line that shortens it, before its chord follows

    def test_a_number_the_learner_is_to_find_is_not_given_away_by_a_triangle(self):
        form = {"kiska": {"Curve": "gaadi"}, "saamaan": {W: copy.deepcopy(THINGS)}, "lines": [
            {"n": 1, "pal": [pal("slope", "Chord AB", "naapna", "chord par seedhi")], "maan": [{"kya": "slope", "puch": {"secant": "gaadi", "t": 4, "dt": 2}, "likho": "3.92 m s⁻¹", "screen": False}]},
            {"n": 2, "pal": [pal("3.92", "Chord AB", "naapna", "chord par seedhi")], "maan": []}]}
        tags = {"duniya": [{"naam": W, "scale": "abstract"}], "lines": [{"n": 1, "duniya": W}, {"n": 2, "duniya": W}]}
        got = soch_karo.likho(form, tags, ["Chord AB ka slope nikalo", "Slope 3.92 m s⁻¹ aaya"], MODEL, ["k1", "k1"])
        world = vastu.things(got["karo"]["duniya"][W])
        for n, shown in (("1", 0), ("2", 1)):
            for e in got["karo"]["lines"][n]:
                if e.get("badlo"):
                    vastu.change(world, e["badlo"], e["maan"])
            self.assertEqual((world["Tikona"]["maan"]["dikhe"], world["Tikona"]["maan"]["ank"]), (1, shown))

    def test_a_tangent_is_not_the_colour_of_its_curve_and_the_form_names_the_colour(self):
        spec = soch_karo.ek_duniya(W, THINGS, [{"n": 1, "pal": [pal("tangent", "Tangent", "dikhna", "baingani tangent")]}, {"n": 2, "pal": [pal("chord", "Chord AB", "dikhna", "narangi chord")]}],
                                   ["tangent", "chord"], {"kiska": {"Curve": "gaadi"}, "lines": [{"n": 1, "pal": [pal("tangent", "Tangent", "dikhna", "baingani tangent")]},
                                                                                                 {"n": 2, "pal": [pal("chord", "Chord AB", "dikhna", "narangi chord")]}]}, MODEL)["vastu"]
        rang = {x["naam"]: x["maan"].get("rang") for x in spec["cheezein"]}
        self.assertEqual((rang["Curve"], rang["Tangent"], rang["Chord AB"]), ("cyan", "purple", "#ff9d3b"))
        self.assertEqual(len({rang[k] for k in ("Curve", "Tangent", "Chord AB", "Chord CD")}), 4)

    def test_the_car_is_where_it_is_at_the_moment_of_the_line_on_its_graph(self):
        things = THINGS + [on("Khadi", "naap.khadi", maan={"maan": 4})]
        rows = [("Gaadi chal rahi hai", pal("chal rahi", "Gaadi", "aana-jaana", "gaadi chale", "t = 6 s wali jagah")),
                ("Curve batata hai ki kis pal gaadi kahan thi", pal("kis pal", "Khadi", "dikhna", "khadi lakeer"))]
        _, left, at = film(rows, things, Khadi="gaadi")
        self.assertEqual((left, round(at[1]["Gaadi"]["maan"], 2), round(at[2]["Gaadi"]["maan"], 2)), ({}, 17.28, 5.12))

    def test_a_chord_never_hangs_without_its_curve_and_a_level_line_is_level(self):
        things = [dict(x, maan={}) if x["naam"] == "Curve" else x for x in THINGS] + [on("Seedhi", "naap.tukde", maan={"x1": 2.5, "y1": 4, "x2": 5.5, "y2": 16, "kone": 2})]
        rows = [("Yeh chord AB hai", pal("chord AB", "Chord AB")),
                ("Jo badalta hi nahi, uski rate zero hai", pal("badalta hi nahi", "Seedhi", "dikhna", "seedhi horizontal line"), pal("rate zero", "Seedhi", "naapna", "line par Δx = 0")),
                ("Line neeche gire toh slope minus", pal("neeche gire", "Seedhi", "dikhna", "neeche girti seedhi line"))]
        _, left, at = film(rows, things)
        self.assertEqual(left, {})
        self.assertEqual((at[1]["Curve"]["dikhe"], at[2]["Curve"]["dikhe"]), (1, 0))                        # another motion's line has the graph to itself
        self.assertEqual((at[2]["Seedhi"]["y1"], at[2]["Tikona Seedhi"]["upar_naam"]), (at[2]["Seedhi"]["y2"], "Δx = 0"))
        self.assertGreater(at[3]["Seedhi"]["y1"], at[3]["Seedhi"]["y2"])

    def test_a_board_is_completed_swapped_and_wiped_as_the_form_says(self):
        name = "Sutra"
        board = [{"naam": "Card", "card": "naap.board", "maan": {"panktiyan": 5}}]
        rows = [("Speed yaani distance ÷ time", pal("Speed", "Card", "dikhna", "card par 'speed ='"), pal("distance ÷ time", "Card", "dikhna", "card poora: speed = distance ÷ time")),
                ("Ise Δx/Δt likhte hain", pal("Δx/Δt", "Card", "dikhna", "'distance ÷ time' sikud kar Δx/Δt")),
                ("Likhte hain v = lim Δt→0 Δx/Δt.", pal("v = lim", "Card", "dikhna", "'v = lim' likha jaaye"), pal("Δx/Δt", "Card", "dikhna", "neeche 'Δt→0', daayein 'Δx/Δt'")),
                ("Uska magnitude speed hai", pal("speed", "Card", "dikhna", "neeche: |v| = speed")),
                ("Ab x(4.0) = a + 16b aur x(2.0) = a + 4b", pal("x(4.0)", "Card", "dikhna", "x(4.0) = a + 16b aur x(2.0) = a + 4b")),
                ("Do niyam yaad rakho", pal("Do niyam", "Card", "dikhna", "do khaali niyam card"))]
        _, left, at = film(rows, board, name)
        lines = lambda n: [at[n]["Card"][f"p{i}"] for i in range(1, 6) if at[n]["Card"][f"p{i}"]]
        self.assertEqual(left, {})
        self.assertEqual((lines(1), lines(2)), (["speed = distance ÷ time"], ["speed = Δx/Δt"]))
        self.assertEqual(lines(3)[-1], "v = lim Δt→0 Δx/Δt")
        self.assertEqual(lines(4)[-1], "∣v∣ = speed")                                                       # a plain bar would part the line, and |v| came out as v
        self.assertEqual((lines(5)[-2:], lines(6)), (["x(4.0) = a + 16b", "x(2.0) = a + 4b"], []))
        _, left, _ = film([("Ab x(4.0) = a + 16b aur x(2.0) = a + 4b", pal("x(4.0) = a + 16b", "Card", "dikhna", ""))], board, name)
        self.assertIn("the voice says x(2.0) and it is written nowhere", left[1])
        _, left, _ = film([("Yeh limit hai", pal("limit", "Card", "dikhna", "card: a = b")), ("Isi ko padhte hain", pal("padhte", "Card", "chamakna", "'lim' chamke"))], board, name)
        self.assertIn(2, left)                                                                              # what is not on the board cannot be lit

    def test_it_comes_to_rest_at_the_limits_mark(self):
        name = "Patti"
        things = [{"naam": "Line", "card": "naap.rekha", "maan": {"se": 3.8, "tak": 3.95, "kadam": 0.05, "naam": "Δx/Δt (m/s)", "dikhe": 1}},
                  {"naam": "Number", "card": "naap.bindu", "par": "Line", "maan": {"maan": 3.92, "ank": 1, "dikhe": 1}},
                  {"naam": "limit ka nishaan", "card": "naap.nishan", "par": "Line", "maan": {"maan": 3.84, "naam": "limit", "ank": 1}}]
        _, left, at = film([("Jis value par tikta hai, wahi velocity hai", pal("tikta", "Line", "chamakna", "number line par number tike"), pal("wahi velocity", "Number", "dikhna", "label: velocity"))], things, name)
        self.assertEqual((left, at[1]["Number"]["maan"], at[1]["limit ka nishaan"]["dikhe"], at[1]["Number"]["ank_neeche"]), ({}, 3.84, 1, 1))
        _, left, _ = film([("Yeh number 3.84 ki taraf ja rahe hain", pal("number", "Line", "dikhna", "number line par paanchon number ke nishaan"))], things, name)
        self.assertIn("5 marks are asked for on Line and 2 are listed", left[1][0])

    def test_a_line_glows_whole_and_a_cross_stands_at_its_end(self):
        rows = [("Yeh curve dekho", pal("curve", "Curve", "chamakna", "curve chamke")),
                ("Slope tangent ka hai, chord AB ka nahi", pal("tangent", "Tangent", "dikhna", "tangent"), pal("chord AB", "Chord AB", "dikhna", "chord par ✕")),
                ("P par '4 s ki velocity' nahi", pal("velocity", "P", "dikhna", "'4 s ki velocity' par ✕"))]
        entries, _, at = film(rows)
        self.assertEqual((at[1]["Curve"]["roshan"], at[2]["Curve"]["roshan"]), (1, 0))
        self.assertFalse([e for e in entries["1"] if e.get("chamke")])                                      # a ring at a curve's middle points at a point
        self.assertIn({"kaato": "Chord AB: sira", "shabd": "chord AB"}, entries["2"])
        self.assertIn({"likho": "✕ 4 s ki velocity", "par": "P", "shabd": "velocity"}, entries["3"])        # the words are crossed, not the point

    # Navin, 28 December 2026, 01:39, on 2.2d line 24: "Same delta t = 0.01 sec screen par rehta hai wali galti shayad yha bhi hai"
    def test_a_line_about_every_interval_carries_no_ones_number(self):
        rows = [("Ab interval lo: Δt = 2.0 s, 1.0 s, 0.5 s, 0.1 s aur 0.01 s", pal("Δt = 2.0 s", "Interval", "roop badalna", "patti 2.0 se 0.01 s tak ek ke andar ek", "Δt = 0.01 s")),
                ("Har interval t₁ = t − Δt/2 par shuru hota hai, aur t₂ = t + Δt/2 par khatam", pal("t₁ = t − Δt/2", "Interval", "dikhna", "patti ke baayein sire par t₁ = t − Δt/2"),
                 pal("t₂ = t + Δt/2", "Interval", "dikhna", "daayein sire par t₂ = t + Δt/2")),
                ("Ab Δt = 0.5 s wala dekho", pal("Δt = 0.5 s", "Interval", "roop badalna", "patti sikude", "Δt = 0.5 s"))]
        entries, left, at = film(rows)
        self.assertEqual(left, {})
        self.assertEqual([(e["shabd"], e["maan"]["lambai"]) for e in entries["1"] if "lambai" in (e.get("maan") or {})], [("1.0 s", 1.0), ("0.5 s", 0.5), ("0.1 s", 0.1), ("0.01 s", 0.01)])      # it comes 2 s wide
        self.assertEqual((at[2]["Interval"]["sirf_naam"], at[2]["Interval"]["lambai"]), (1, 2.0))            # one wide enough to see its two ends, and only its name
        self.assertEqual([(e["likho"], e["par"]) for e in entries["2"] if e.get("likho")], [("t₁ = t − Δt/2", "Interval: shuru"), ("t₂ = t + Δt/2", "Interval: sira")])
        self.assertEqual((at[3]["Interval"]["sirf_naam"], at[3]["Interval"]["lambai"]), (0, 0.5))

    def test_a_number_nobody_has_given_is_not_written(self):
        # 2.2g lines 22 and 23: "chhota interval lo" over "Δt = 2 s", a number out of the list of things
        rows = [("Pal ke dono taraf barabar, chhota interval lo", pal("dono taraf", "Interval", "dikhna", "P ke dono taraf barabar patti")),
                ("Us interval ki average velocity nikalo", pal("average velocity", "Chord AB", "naapna", "chord par Δx/Δt ki seedhi")),
                ("Jaise Δt = 2 s par", pal("Δt = 2 s", "Interval", "chamakna", "patti chamke"), pal("par", "Chord AB", "naapna", "chord par seedhi"))]
        _, _, at = film(rows)
        self.assertEqual((at[1]["Interval"]["sirf_naam"], at[2]["Tikona"]["dikhe"], at[2]["Tikona"]["ank"]), (1, 1, 0))
        self.assertEqual((at[3]["Interval"]["sirf_naam"], at[3]["Tikona"]["ank"]), (0, 1))

    def test_a_table_does_not_blink_and_two_columns_are_lit_in_turn(self):
        name = "Table 1"
        things = [{"naam": "Table", "card": "naap.talika", "maan": {"khaane": 3, "panktiyan": 2, "naam": "Δt | t₁ | t₂", "p1": "2.0 | 3.0 | 5.0", "p2": "1.0 | 3.5 | 4.5"}},
                  {"naam": "Card", "card": "naap.board", "maan": {"panktiyan": 3}}]
        rows = [("Yeh khaali table hai", pal("khaali table", "Table", "dikhna", "khaali table")),
                ("Formula hai x = 0.08 t³, x metre mein", pal("x = 0.08 t³", "Card", "dikhna", "card: x = 0.08 t³"), pal("metre", "Card", "dikhna", "x ke saath m, t ke saath s")),
                ("Doosre aur teesre mein t₁ aur t₂ hain", pal("t₁ aur t₂", "Table", "chamakna", "doosra t₁ (s), teesra t₂ (s) chamke"))]
        entries, left, at = film(rows, things, name, points=["k1", "k2", "k2"])
        self.assertEqual((left, [at[n]["Table"]["dikhe"] for n in (1, 2, 3)], at[2]["Card"]["p2"]), ({}, [1, 1, 1], "x (m), t (s)"))
        self.assertEqual([e["maan"]["roshan_k"] for e in entries["3"] if "roshan_k" in (e.get("maan") or {})], [2, 3])

    def test_the_column_the_voice_names_is_the_one_that_is_lit(self):
        name = "Table 1"
        things = [{"naam": "Table", "card": "naap.talika", "maan": {"khaane": 5, "panktiyan": 2, "naam": "Δt | t₁ | t₂ | x(t₁) | x(t₂)", "p1": "2.0 | 3.0 | 5.0 | 2.16 | 10.0", "p2": "1.0 | 3.5 | 4.5 | 3.43 | 7.29", "dikhe": 1}}]
        line = "Chauthe aur paanchve column mein positions hain: x(t₁) = 0.08 t₁³ aur x(t₂) = 0.08 t₂³"
        entries, left, _ = film([(line, pal("x(t₁) = 0.08 t₁³", "Table", "chamakna", "chautha column x(t₁) (m) apne formula ke saath"), pal("x(t₂) = 0.08 t₂³", "Table", "chamakna", "paanchva column x(t₂) (m)"))], things, name)
        self.assertEqual((left, [e["maan"]["roshan_k"] for e in entries["1"] if "roshan_k" in (e.get("maan") or {})]), ({}, [4, 5]))
        _, left, _ = film([(line, pal("x(t₂) = 0.08 t₂³", "Table", "chamakna", "teesra column chamke"))], things, name)
        self.assertIn("the voice speaks of column 4, 5 and what is lit is 3", left[1])

    def test_everything_stands_in_the_picture_without_words_on_words(self):
        for things in (THINGS, [{"naam": "Board", "card": "naap.board", "maan": {"panktiyan": 3}},
                                {"naam": "Rekha", "card": "naap.rekha", "maan": {"se": 0, "tak": 2, "naam": "Δt (s)"}},
                                {"naam": "Dal", "card": "naap.rekha", "maan": {"se": 3.8, "tak": 4, "naam": "ratio"}}]):
            from bie.brain import soch_film
            world = vastu.things(soch_film.duniya([dict(x, gati="gaadi") for x in copy.deepcopy(things)], MODEL))
            for x in world.values():
                if not x["par"]:
                    x["maan"]["dikhe"] = 1
            self.assertEqual((vastu.outside(world), vastu.crowded(world)), ([], []))


if __name__ == "__main__":
    unittest.main()
