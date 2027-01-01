"""A card says itself which words of a line change it (bie/brain/kahe.py). The lines here are our own."""
import unittest

from bie.brain import chhaya_film, kahe, soch_karo, vastu

CARDS = vastu.cards()
PLANE = [{"naam": "Plane", "card": "naap.tal"}, {"naam": "A", "card": "naap.sadish", "par": "Plane", "maan": {"naam": "A", "lambai": 4, "kon": 0}},
         {"naam": "B", "card": "naap.sadish", "par": "Plane", "maan": {"naam": "B", "lambai": 3, "kon": 90}}, {"naam": "Resultant", "card": "naap.sadish", "par": "Plane", "maan": {"naam": "R"}}]
STAR = [{"naam": "Hydrogen ke star", "card": "anu.star", "maan": {"kahan": 3}}, {"naam": "Spectrum", "card": "prakash.patti", "maan": {"khula": 0}}]


def rows(*lines) -> list:
    return [{"n": n, "pal": [dict(zip(("shabd", "cheez", "kriya", "tak"), p)) for p in pal]} for n, pal in enumerate(lines, 1)]


def chalao(got: dict) -> list:
    """Each thing's numbers after each line."""
    world, out = vastu.things(got["vastu"]), []
    for n in sorted(got["n"], key=int):
        for e in got["n"][n]:
            if e.get("badlo"):
                vastu.change(world, e["badlo"], e["maan"])
        assert (vastu.outside(world), vastu.crowded(world)) == ([], []), (n, vastu.outside(world), vastu.crowded(world))
        out.append({k: dict(x["maan"]) for k, x in world.items()})
    return out


class TheCardsOwnWords(unittest.TestCase):
    def test_every_rule_reads_its_own_example(self):
        mine = [c for c in CARDS.values() if "kahe" in c]
        self.assertGreaterEqual(len(mine), 7)
        for card in mine:
            self.assertEqual(kahe.card_problems(card), [], card["id"])
        star = CARDS["anu.star"]
        self.assertTrue(kahe.card_problems(dict(star, kahe=[{"shabd": "xyz", "bolo": "n = 2", "maan": {"kahan": 2}}])))
        self.assertTrue(kahe.card_problems(dict(star, kahe=[{"shabd": "n", "bolo": "n = 2", "maan": {"nahi_hai": 2}}])))

    def test_small_letters_are_read_as_they_are_said(self):
        orbital = CARDS["anu.orbital"]
        now = vastu.defaults(orbital)
        for said in ("2pₓ", "2p_x ka badal", "2px"):
            self.assertEqual(kahe.padho(orbital, now, said)["pehle"]["roop2"], 4, said)
        both = kahe.padho(orbital, now, "2pₓ aur 2p_z saath")
        self.assertEqual((both["pehle"]["roop"], both["pehle"]["roop2"], both["pehle"]["jagah_le"]), (4, 6, 0))
        self.assertEqual(kahe.padho(orbital, now, "gola sa dikhe"), {"pehle": {}, "maan": {}})


class OnAPlane(unittest.TestCase):
    def test_an_arrow_slides_to_the_others_tip_and_their_sum_is_worked_out(self):
        got = kahe.ek_duniya("Plane", PLANE, rows([("A", "A", "dikhna", "")], [("B", "B", "dikhna", "")], [("nok", "B", "sarakna", "A ki nok par")], [("jod", "Resultant", "dikhna", "A aur B ka jod")],
                                                  [("ulta", "B", "palatna", "ulta")], [("guna", "A", "badhna", "1.5 guna")]))
        self.assertEqual(got["baaki"], {})
        seen = chalao(got)
        self.assertEqual([k for k, m in seen[0].items() if m["dikhe"]], ["Plane", "A"])      # the plane comes with what first stands on it, and nothing else
        self.assertEqual((seen[2]["B"]["x0"], seen[2]["B"]["y0"], seen[2]["B"]["kon"]), (4, 0, 90))      # it slid, it did not turn
        self.assertAlmostEqual(seen[3]["Resultant"]["lambai"], 5)
        self.assertAlmostEqual(seen[3]["Resultant"]["kon"], 36.869898, places=4)
        self.assertEqual(seen[4]["B"]["lambai"], -3)
        self.assertEqual(seen[5]["A"]["lambai"], 6)
        plane = next(x for x in got["vastu"]["cheezein"] if x["naam"] == "Plane")["maan"]
        self.assertTrue(plane["x_se"] < 0 and plane["x_tak"] > 6 and plane["y_se"] < -3 and plane["y_tak"] > 3)      # wide enough for all that will stand on it

    def test_an_arrow_grows_from_its_tail_at_its_own_angle(self):
        first = kahe.ek_duniya("Plane", PLANE, rows([("B", "B", "dikhna", "")]))["n"]["1"]
        self.assertEqual([e["maan"] for e in first if e["badlo"] == "B"], [{"dikhe": 1, "lambai": 0}, {"lambai": 3}])


class OfAnAtom(unittest.TestCase):
    def test_a_step_has_its_own_light_on_the_arrow_and_on_the_strip(self):
        got = kahe.ek_duniya("Star", STAR, rows([("teesre", "Hydrogen ke star", "dikhna", "n = 3")], [("girta", "Hydrogen ke star", "girna", "n = 3 se n = 2"), ("laal", "Spectrum", "dikhna", "656 nm ki line")],
                                                [("4", "Hydrogen ke star", "girna", "n = 4 se n = 2"), ("neeli", "Spectrum", "aana", "486 nm ki line")]))
        self.assertEqual(got["baaki"], {})
        one, two, three = chalao(got)
        self.assertEqual((one["Hydrogen ke star"]["kahan"], two["Hydrogen ke star"]["kahan"]), (3, 2))
        red, green_blue = (tuple(int(x["Hydrogen ke star"]["teer_rang"][i:i + 2], 16) for i in (1, 3, 5)) for x in (two, three))
        self.assertTrue(red[0] > 200 and max(red[1:]) < 40)
        self.assertTrue(green_blue[0] < 40 and min(green_blue[1:]) > 200)
        self.assertEqual([two["Spectrum"][f"h{k}"] for k in range(1, 5)], [0, 0, 0, 1])
        self.assertEqual([three["Spectrum"][f"h{k}"] for k in range(1, 5)], [0, 0, 1, 1])

    def test_a_word_the_card_does_not_know_is_said_with_what_it_knows(self):
        got = kahe.ek_duniya("Star", STAR, rows([("x", "Hydrogen ke star", "dikhna", "")], [("y", "Hydrogen ke star", "jaana", "chaand tak")], [("z", "Proton", "dikhna", "")]))
        self.assertIn("n = 3 se n = 2", got["baaki"][2][0])
        self.assertIn("Proton is not among", got["baaki"][3][0])


class OfYears(unittest.TestCase):
    LINE = [{"naam": "Raja ki rekha", "card": "naap.kaal", "maan": {"se": -300, "tak": 500, "kadam": 100, "v1": -268, "t1": "raaj shuru", "v2": -232, "t2": "raaj khatam", "v3": 320, "t3": "naya raaj"}}]

    def test_an_event_stands_at_its_year_and_the_gap_is_counted(self):
        got = kahe.ek_duniya("K", self.LINE, rows([("a", "Raja ki rekha", "dikhna", "-268")], [("b", "Raja ki rekha", "dikhna", "-232")], [("c", "Raja ki rekha", "naapna", "-268 aur -232 ke beech")], [("d", "Raja ki rekha", "zoom", "-300 se -200 paas se")],
                                                  [("e", "Raja ki rekha", "dikhna", "poori rekha")]))
        self.assertEqual(got["baaki"], {})
        seen = [x["Raja ki rekha"] for x in chalao(got)]
        self.assertEqual([[m[f"h{k}"] for k in (1, 2, 3)] for m in seen], [[1, 0, 0], [1, 1, 0], [1, 1, 0], [1, 1, 0], [1, 1, 1]])      # no year before it is told
        card = CARDS["naap.kaal"]
        words = lambda m: [p["text"] for p in vastu.draw(card, m) if p["kind"] == "text"]
        self.assertIn("36 saal", words(seen[2]))
        self.assertIn("268 BCE", words(seen[0]))
        self.assertEqual((seen[3]["w_se"], seen[3]["w_tak"], seen[4]["w_se"], seen[4]["w_tak"]), (-300, -200, -300, 500))
        self.assertIn("-280", [w.replace("−", "-") for w in words(seen[3])])      # nearer, its marks are finer


class InTheForm(unittest.TestCase):
    def form(self, saamaan: list) -> tuple:
        lines = rows([("A", "A", "dikhna", "")], [("B", "B", "dikhna", "")])
        return ({"saamaan": {"Plane": saamaan}, "lines": lines}, {"film": "x", "heading": "3.4", "duniya": [{"naam": "Plane", "scale": "abstract"}], "vastu_kosh": [],
                                                                  "lines": [{"n": r["n"], "duniya": "Plane", "shape": "x", "kriya": "dikhna", "shabd": r["pal"][0]["shabd"], "cheezein": [r["pal"][0]["cheez"]], "dekhna": ""} for r in lines]})

    def test_code_writes_the_film_from_it(self):
        soch, tags = self.form(PLANE)
        self.assertEqual(soch_karo.saamaan_problems(soch, tags, None), [])
        got = soch_karo.likho(soch, tags, ["Yeh A hai.", "Aur yeh B."])
        self.assertEqual((got["bane"], got["baaki"]), ([1, 2], {}))
        spec = got["karo"]["duniya"]["Plane"]
        maps = {"worlds": {"Plane": {"type": "cutaway", "picture": "v", "at": vastu.places(spec), "areas": {}, "parts": [], "vastu": spec}}}
        film, report = chhaya_film.write(dict(tags, lines=[dict(r, karo=got["karo"]["lines"][str(r["n"])]) for r in tags["lines"]]), maps, [{"roman": t, "voice": "यह लाइन है।"} for t in ("Yeh A hai.", "Aur yeh B.")])
        self.assertEqual(report["karo"], [1, 2])

    def test_such_things_stand_among_themselves(self):
        soch, tags = self.form([*PLANE, {"naam": "Graph", "card": "naap.graph"}])
        self.assertIn("cannot stand with Graph", soch_karo.saamaan_problems(soch, tags, None)[0])

    def test_the_writer_is_told_how_to_speak_to_each(self):
        said = next(x for x in soch_karo.card_suchi("Class 11 Physics").split("\n") if x.startswith("  naap.sadish"))
        self.assertIn("A ki nok par", said)


if __name__ == "__main__":
    unittest.main()
