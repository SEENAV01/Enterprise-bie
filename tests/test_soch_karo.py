"""The measuring lines of a film written in the fixed form by code, from the soch (28 December 2026; step 3 of the order Navin
locked: the film form is written by code). The faults named here were seen by eye on 2.2's first tries."""
import copy
import unittest

from bie.brain import soch_karo, vastu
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
        self.assertEqual((at[4]["Board"]["p1"], at[4]["Board"]["p2"], at[4]["Board"]["roshan_p"]), ("v = u + 2 t", "t = 3", 2))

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
        table = [{"naam": "Table", "card": "naap.talika", "maan": {"khaane": 5, "panktiyan": 1, "naam": "Δt | t₁ | t₂ | Δx | Δx/Δt", "p1": "2.0 | 3.0 | 5.0 | 7.84 | 3.84"}}]
        wrong = soch_karo.saamaan_problems(dict(form, kiska={"Table": "gaadi"}, saamaan={W: table}), tags, MODEL)
        self.assertIn("r is 3.84, the model gives 3.92", wrong[0])      # the limit's number in the average's box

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
