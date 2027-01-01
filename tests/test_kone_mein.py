"""What goes looks like what it is at the size it is seen, goes by the way the picture has, and how much of it there is stands on a gauge in a corner (bie/brain/tasveer_karo.py, pal_karo.py; NIYAM TG-229; 1 January 2027). The lesson here is our own: a house with a tank on its roof."""
import json
import unittest

from bie.brain import chhaya_film, gyaan, pal_karo, parda_bhasha, studio_film, tasveer_karo, vastu

GHAR, MOLECULE = "Ghar ki tanki", "Paani ke molecule"
AT = {"Tanki": [70, 14], "Nal": [30, 52], "Aangan": [30, 66], "Khidki": [52, 40], "Munna": [14, 44], "paani ki naali": [[68, 18], [62, 20], [56, 24], [48, 30], [40, 38], [33, 46]], "Deewar": [90, 50]}
MAPS = {"worlds": {GHAR: {"picture": "ghar-1", "at": AT}, MOLECULE: {"picture": "anu-1", "at": {"Tanki ka paani": [30, 40], "hawa": [70, 20]}}}}
KOSH = [{"naam": n, "scale": s, "rang": "blue"} for n, s in (("Paani", "anu"), ("Tanki", "roz"), ("Nal", "roz"), ("Khidki", "roz"), ("Munna", "roz"), ("Thandi hawa", "roz"), ("Paani ki tanki", "roz"), ("Tanki ka thermometer", "roz"), ("Boondein", "roz"), ("Purani soch", "abstract"))]


def likho(rows):
    """``rows``: [(line, the world, moments...)]: what code writes of them, without their words."""
    form = {"lines": [{"n": n, "pal": list(p)} for n, (_, _, *p) in enumerate(rows, 1)]}
    tags = {"duniya": [{"naam": GHAR, "scale": "roz"}, {"naam": MOLECULE, "scale": "anu"}], "lines": [{"n": n, "duniya": w, "kriya": p[0]["kriya"], "shabd": p[0]["shabd"], "cheezein": [p[0]["cheez"]]} for n, (_, w, *p) in enumerate(rows, 1)]}
    got = pal_karo.likho(form, tags, [r[0] for r in rows], json.loads(json.dumps(MAPS)), KOSH, {}, [{"id": "S1", "lines": list(range(1, len(rows) + 1))}], {})
    return {int(n): [{k: v for k, v in e.items() if k != "shabd"} for e in es] for n, es in got["lines"].items()}, got


def pal(shabd, cheez, kriya, dikhe, **more):
    return {"shabd": shabd, "cheez": cheez, "kriya": kriya, "dikhe": dikhe, **more}


class WhatItLooksLike(unittest.TestCase):
    def test_water_in_a_house_is_drops_and_a_molecule_by_a_molecule(self):
        self.assertEqual(tasveer_karo.kya("Paani", {}, {"naap": "roz"})[0], "drop")
        self.assertEqual(tasveer_karo.kya("Paani", {}, {"naap": "anu"})[0], "H2O")
        self.assertEqual(tasveer_karo.kya("Paani", {})[0], "H2O")

    def test_its_own_name_says_its_form(self):
        for naam, what in (("Boondein", "drop"), ("Nadi ki dhaar", "water"), ("Kettle ki bhaap", "bhaap"), ("Taazi hawa", "hawa"), ("Jeb ke sikke", "sikka"), ("Laal gend", "gend"), ("Kursi", "")):
            self.assertEqual(tasveer_karo.kya(naam, {})[0], what, naam)
        self.assertEqual([tasveer_karo.kya(n, {})[1] for n in ("Thandak", "Garam hawa", "Hawa")], ["blue", "red", "white"])
        for what in ("bhaap", "hawa", "sikka", "gend"):
            self.assertIn(what, studio_film.SPRITES)

    def test_the_size_of_each_world_is_told_to_its_map(self):
        maps = json.loads(json.dumps(MAPS))
        got = tasveer_karo.naapwali(maps, {"duniya": [{"naam": GHAR, "scale": "roz"}]})
        self.assertEqual(got[chhaya_film.norm(GHAR)]["naap"], "roz")
        self.assertEqual(maps, MAPS)                                                      # the map that was given stays as it was


class TheWayItGoes(unittest.TestCase):
    def world(self, **more):
        return dict(json.loads(json.dumps(MAPS["worlds"][GHAR])), naap="roz", **more)

    def test_water_goes_along_the_painted_pipe_and_a_ball_does_not(self):
        w = self.world()
        way = tasveer_karo.raah_tasveer(w, "Paani", AT["Tanki"], AT["Nal"])
        self.assertEqual((way[0], way[-1]), ([68.0, 18.0], [33.0, 46.0]))
        self.assertLessEqual(len(way), 6)
        self.assertEqual(tasveer_karo.raah_tasveer(w, "Gend", AT["Tanki"], AT["Nal"]), [])
        back = tasveer_karo.raah_tasveer(w, "Paani", AT["Nal"], AT["Tanki"])
        self.assertEqual(back[0], [33.0, 46.0])
        self.assertEqual(tasveer_karo.raah_tasveer(w, "Paani", AT["Munna"], AT["Deewar"]), [])

    def test_the_flow_that_the_form_drew_is_a_way_too(self):
        w = self.world(flow={"what": "doodh patli naali se neeche", "points": [[60, 20], [60, 30], [60, 40], [60, 60]]})
        self.assertEqual(tasveer_karo.raah_tasveer(w, "Doodh", [60, 18], [60, 62])[0], [60.0, 20.0])

    def test_what_goes_is_found_in_the_words_when_only_who_takes_it_is_named(self):
        got, _ = likho([("Nal tanki se paani leta hai", GHAR, pal("leta", "Nal", "aana-jaana", "tanki ka paani nal mein utre", tak="Nal", se="Tanki"))])
        self.assertEqual(got[1], [{"chale": "Paani", "se": "Tanki", "tak": "Nal", "kitne": 5, "phir": "rahe"}])

    def test_outside_a_thing_that_has_a_place_is_beside_it(self):
        got, all_ = likho([("Thandi hawa deewar tak aati hai", GHAR, pal("hawa", "Thandi hawa", "aana-jaana", "hawa deewar par ruke", se="khidki ke bahar", tak="Deewar"))])
        self.assertEqual((got[1][0]["se"], got[1][0]["phir"]), ("khidki ke bahar", "atke"))
        self.assertIn("khidki ke bahar", all_["jagah"][GHAR])

    def test_what_follows_goes_on_from_where_the_line_before_it_ended(self):
        got, _ = likho([("Paani nal tak aata hai aur aangan mein girta hai", GHAR, pal("nal", "Paani", "aana-jaana", "paani nal tak", se="Tanki", tak="Nal"), pal("girta", "Boondein", "aana-jaana", "boondein aangan mein girein", tak="Aangan"))])
        self.assertEqual([(e["se"], e["tak"]) for e in got[1]], [("Tanki", "Nal"), ("Nal", "Aangan")])

    def test_what_spreads_goes_from_it_into_what_is_round_it(self):
        got, _ = likho([("Khidki se hawa failti hai", GHAR, pal("failti", "Khidki", "failna", "khidki se thandi hawa ghar mein faile"))])
        self.assertEqual((got[1][0]["chale"], got[1][0]["se"], got[1][0]["kitne"]), ("Thandi hawa", "Khidki", 6))


class HowMuch(unittest.TestCase):
    def test_a_painted_gauge_has_one_that_moves(self):
        got, _ = likho([("Tanki ka paani garam hota hai", GHAR, pal("garam", "Tanki ka thermometer", "bharna-khaali", "paara upar chadhe")), ("Phir woh thanda ho jaata hai", GHAR, pal("thanda", "Tanki ka thermometer", "bharna-khaali", "paara utre"))])
        self.assertEqual(got[1], [{"paimana": "Tanki ka thermometer", "roop": "thermometer", "pehle": 0.12, "kitne": 0.85}])
        self.assertEqual((got[2][0]["pehle"], got[2][0]["kitne"]), (0.85, 0.2))

    def test_half_is_half_and_a_thing_that_tells_no_level_has_no_gauge(self):
        got, _ = likho([("Tanki aadhi bachi", GHAR, pal("aadhi", "Paani ki tanki", "bharna-khaali", "tanki aadhi bhari rahe", tak="aadhi", se="poori"))])
        self.assertEqual((got[1][0]["roop"], got[1][0]["pehle"], got[1][0]["kitne"]), ("gilaas", 1.0, 0.5))
        got, all_ = likho([("Tanki purani hai", GHAR, pal("purani", "Paani ki tanki", "bharna-khaali", "tanki purani lage"))])
        self.assertEqual(got, {})

    def test_one_in_a_hundred_is_seen(self):
        got, _ = likho([("Paani ko sau hisson mein baanto", GHAR, pal("sau", "Boondein", "ginna", "paani sau boondon mein bante", tak="100 boondein")),
                        ("Usme se ek hissa peene mein lagta hai", GHAR, pal("ek hissa", "Boondein", "chamakna", "sau mein se ek boond chamke")),
                        ("Tees hisse beh jaate hain", GHAR, pal("Tees", "Boondein", "ginna", "kuch boondein hat jaayein", tak="70 boondein"))])
        self.assertEqual([got[n][0] for n in (1, 2, 3)], [{"sau": "Boondein", "kitne": 0, "gaye": 0}, {"sau": "Boondein", "kitne": 1, "gaye": 0}, {"sau": "Boondein", "kitne": 1, "gaye": 30}])

    def test_it_comes_as_its_line_begins_moves_on_its_word_and_goes_with_the_next(self):
        g = {"naam": "Paara", "card": "naap.star", "maan": {"bhara": .1, "dikhe": 1}, "baad": {"bhara": .9}, "on": "garam", "x": "left", "neeche": False, "ms": 1200}
        shots = [{"sentences": [{"kone": [g]}, {"kone": [dict(g, baad={"bhara": .2})]}, {}]}]
        tasveer_karo.kone(shots)
        self.assertEqual([(k["naam"], k["maan"]["dikhe"], k["maan"]["bhara"]) for k in shots[0]["kona"]], [("Paara", 0, .1)])
        b = [s.get("badlo") for s in shots[0]["sentences"]]
        self.assertEqual([x["maan"] for x in b[0]], [{"dikhe": 1}, {"bhara": .9}])
        self.assertEqual([x["maan"] for x in b[1]], [{"bhara": .2}])
        self.assertEqual([x["maan"] for x in b[2]], [{"dikhe": 0}])
        self.assertNotIn("kone", shots[0]["sentences"][0])

    def test_one_that_comes_again_begins_where_its_line_begins_it(self):
        """11.10.4 b, line 38: the needle had gone down two lines before; it came again, stood low from the first, and the line's word moved nothing."""
        g = {"naam": "Diye ka kaam", "card": "naap.meter", "maan": {"maan": .85, "dikhe": 1}, "baad": {"maan": .2}, "on": "dheema", "x": "left", "neeche": False, "ms": 1200}
        shots = [{"sentences": [{"kone": [dict(g)]}, {}, {"kone": [dict(g)]}]}]
        tasveer_karo.kone(shots)
        self.assertEqual([x["maan"] for x in shots[0]["sentences"][2]["badlo"]], [{"dikhe": 1, "maan": .85}, {"maan": .2}])

    def test_it_stands_on_the_side_from_which_the_named_things_are_far(self):
        self.assertEqual(tasveer_karo.khaali_kona({"at": {"Tanki": [80, 20]}}), "left")
        self.assertEqual(tasveer_karo.khaali_kona({"at": {"Tanki": [20, 20]}}), "right")

    def test_both_cards_are_sound_and_no_writer_is_told_of_them(self):
        for i in ("naap.star", "naap.sau"):
            self.assertEqual(vastu.card_problems(vastu.cards()[i]), [])
            self.assertNotIn(i, vastu.film_cards())
        star = vastu.cards()["naap.star"]
        high = lambda roop, full: max((p["at"][3] for p in vastu.draw(star, dict(vastu.defaults(star), roop=roop, bhara=full)) if p["kind"] == "rect" and p["rang"] == "blue"), default=0)
        self.assertGreater(high(3, .9), high(3, .3) * 2)
        sau = vastu.cards()["naap.sau"]
        dots = [p for p in vastu.draw(sau, dict(vastu.defaults(sau), roshan_n=1, gaye=30)) if p["kind"] == "circle"]
        self.assertEqual((len(dots), sum(p["rang"] == "gold" for p in dots), sum(p["rang"] == "white" for p in dots)), (100, 1, 30))

    def test_its_name_is_put_into_the_language_of_the_screen(self):
        shots = [{"kona": [{"naam": "Paara", "card": "naap.star", "maan": {"naam": "Garmi ka paara"}}], "sentences": []}]
        self.assertIn("Garmi ka paara", parda_bhasha.texts({"shots": shots}))

    def test_the_form_refuses_what_it_cannot_show(self):
        w = {"at": AT, "naap": "roz"}
        bad = lambda e, verb: tasveer_karo.galti(e, verb, w, [], "line", {})
        self.assertEqual(bad({"paimana": "Paara", "roop": "thermometer", "kitne": .4}, "paimana"), [])
        self.assertTrue(bad({"paimana": "Paara", "roop": "ghadi", "kitne": .4}, "paimana"))
        self.assertTrue(bad({"paimana": "Paara", "roop": "meter", "kitne": 4}, "paimana"))
        self.assertTrue(bad({"sau": "Paani", "kitne": 60, "gaye": 50}, "sau"))
        self.assertTrue(bad({"bole": "Aao!"}, "bole"))


class WordsAndThoughts(unittest.TestCase):
    def test_a_thought_told_elsewhere_stands_again_and_breaks(self):
        got, _ = likho([("Log sochte hain paani kabhi khatam nahi hoga", GHAR, pal("sochte", "Purani soch", "dikhna", "soch ke badal mein: paani hamesha rahega")), ("Par woh khatam hota hai", MOLECULE, pal("khatam", "Purani soch", "mitna", "soch ka badal ✕ ke saath mite"))])
        self.assertEqual(got[2], [{"soch": "paani hamesha rahega"}, {"soch_toot": 1}])
        got, _ = likho([("Log sochte hain paani kabhi khatam nahi hoga", GHAR, pal("sochte", "Purani soch", "dikhna", "soch ke badal mein: paani hamesha rahega")), ("Par woh khatam hota hai", GHAR, pal("khatam", "Purani soch", "mitna", "soch ka badal ✕ ke saath mite"))])
        self.assertEqual(got[2], [{"soch_toot": 1}])

    def test_what_is_said_aloud_stands_by_who_says_it(self):
        got, _ = likho([("Munna bola nal band karo", GHAR, pal("bola", "Munna", "dikhna", "Munna haath uthaye; bubble: Nal band karo!"))])
        self.assertIn({"bole": "Nal band karo!", "par": "Munna"}, got[1])

    def test_words_by_a_thing_that_cannot_be_shown_are_written_still(self):
        got, _ = likho([("Deewar teen metre oonchi hai", GHAR, pal("teen metre", "Khidki", "pakadna-chhodna", "haath naape, label: 3 m"))])
        self.assertEqual(got[1], [{"likho": "3 m", "par": "Khidki"}])


class WhatIsItsName(unittest.TestCase):
    def test_a_thing_no_eye_has_seen_has_its_name_when_it_lights_first_and_a_tank_has_none(self):
        maps = {"worlds": {"Patti ka cell": {"picture": "cell-1", "at": {"Nucleus": [40, 40], "Gamla": [70, 60]}}}}
        kosh = [{"naam": "Nucleus", "scale": "koshika"}, {"naam": "Gamla", "scale": "roz"}]
        lines = ["Yeh nucleus hai", "Nucleus hi hukm deta hai", "Gamla bahar hai"]
        rows = [pal("nucleus", "Nucleus", "chamakna", "nucleus chamke"), pal("hukm", "Nucleus", "chamakna", "nucleus chamke"), pal("Gamla", "Gamla", "chamakna", "gamla chamke")]
        got = pal_karo.likho({"lines": [{"n": n, "pal": [p]} for n, p in enumerate(rows, 1)]}, {"duniya": [{"naam": "Patti ka cell", "scale": "koshika"}], "lines": [{"n": n, "duniya": "Patti ka cell", "kriya": "chamakna", "shabd": p["shabd"]} for n, p in enumerate(rows, 1)]}, lines, maps, kosh)["lines"]
        self.assertEqual([[k for e in got[n] for k in e if k in ("chamke", "likho")] for n in "123"], [["chamke", "likho"], ["chamke"], ["chamke"]])


class WhereItIsMet(unittest.TestCase):
    def test_water_by_ps_ii_stands_in_the_lumen(self):
        maps = {"worlds": {"PS II paas se": {"picture": "p", "at": {"PS II": [40, 50], "lumen (neeche)": [70, 70], "stroma (upar)": [43, 16]}}}}
        got = pal_karo.likho({"lines": [{"n": 1, "pal": [pal("Paani", "Paani", "dikhna", "paani kone mein")]}]}, {"duniya": [{"naam": "PS II paas se", "scale": "anu"}], "lines": [{"n": 1, "duniya": "PS II paas se", "kriya": "dikhna", "shabd": "Paani"}]}, ["Paani yahan tootta hai"], maps, KOSH)
        self.assertEqual(got["jagah"]["PS II paas se"]["Paani ki jagah"]["at"], [70.0, 70.0])
        self.assertEqual((gyaan.taraf("O₂", "PS II"), gyaan.taraf("Paani", "Tanki")), ("lumen", ""))


class WhatBurns(unittest.TestCase):
    """The flame is BIE's own: it is lit, grows small, goes out on its word and stays so; a painted one cannot go out (1 January 2027, on a heading never met)."""
    WORLD = {"picture": "mez-1", "at": {"Diya": [40, 50], "Khidki": [80, 30]}, "parts": [{"id": "diya", "name": "Diya", "looks": "A small clay lamp with a dark wick, no flame", "box": [36, 44, 44, 56]}]}

    def likho(self, *rows, world=None):
        form = {"lines": [{"n": n, "pal": [p]} for n, (_, p) in enumerate(rows, 1)]}
        tags = {"duniya": [{"naam": "Mez", "scale": "roz"}], "lines": [{"n": n, "duniya": "Mez", "kriya": p["kriya"], "shabd": p["shabd"]} for n, (_, p) in enumerate(rows, 1)]}
        got = pal_karo.likho(form, tags, [r[0] for r in rows], {"worlds": {"Mez": json.loads(json.dumps(world or self.WORLD))}}, [{"naam": "Diya", "scale": "roz"}], {}, [{"id": "S1", "lines": [1]}], {})
        return [[{k: v for k, v in e.items() if k != "shabd"} for e in got["lines"].get(str(n)) or []] for n in range(1, len(rows) + 1)]

    def test_it_burns_goes_out_and_is_lit_again(self):
        got = self.likho(("Mez par ek jalta diya hai", pal("jalta diya", "Diya", "dikhna", "diya ki lau seedhi jalti rahe")), ("Hawa aate hi woh bujh gaya", pal("bujh", "Diya", "mitna", "lau chhoti hokar bujhe, dhuan uthe")),
                         ("Bujha diya ab kya karega", pal("bujha diya", "Diya", "dikhna", "bujha diya mez par")), ("Maachis se woh phir jal uthta hai", pal("jal uthta", "Diya", "chamakna", "lau dobara jal uthe")))
        self.assertEqual([[(e["pehle"], e["kitni"]) for e in es if "lau" in e] for es in got], [[(1.0, 1.0)], [(1.0, 0.0)], [(0.0, 0.0)], [(0.0, 1.0)]])
        self.assertEqual(self.likho(("Diya dheema padta hai", pal("dheema", "Diya", "roop badalna", "lau chhoti ho jaaye")))[0][0]["kitni"], .4)

    def test_a_painted_flame_is_left_to_its_states(self):
        lit = json.loads(json.dumps(self.WORLD))
        lit["parts"][0]["looks"] = "A small clay lamp with a bright yellow flame"
        self.assertTrue(tasveer_karo.lau_chitra_mein(lit, "Diya"))
        self.assertFalse(tasveer_karo.lau_chitra_mein(self.WORLD, "Diya"))
        self.assertFalse(any("lau" in e for e in self.likho(("Woh bujh gaya", pal("bujh", "Diya", "mitna", "lau bujhe")), world=lit)[0]))
        self.assertIn("painted", tasveer_karo.galti({"lau": "Diya", "kitni": 0}, "lau", lit, [], "", {})[0])

    def test_it_stands_on_the_lines_between_as_the_last_one_left_it(self):
        norm = chhaya_film.norm

        class W:
            worlds, lau_khadi, dher_khade = {norm("Mez"): self.WORLD}, {}, {}
            rows = [{"n": 1, "duniya": "Mez"}, {"n": 2, "duniya": "Mez", "karo": [{"lau": "Diya", "pehle": 1, "kitni": 0}]}, {"n": 3, "duniya": "Mez"}, {"n": 4, "duniya": "Bazaar"}]
        levels = []
        for row in W.rows:
            s = {}
            if row["n"] == 2:
                tasveer_karo.dikhao(type("V", (W,), {"duniya": {}, "vastu": {}}), s, row, self.WORLD, "bujh gaya", row["karo"][0], "lau", "karo2-0", "bujh")
            tasveer_karo.khade(W, s, row)
            levels.append([(d["pehle"], d["kitni"]) for d in s.get("lau") or []])
        self.assertEqual(levels, [[(1.0, 1.0)], [(1.0, 0.0)], [], []])        # it burns before the line that puts it out, and not after
        self.assertEqual(tasveer_karo.lau_kahan(self.WORLD, "Diya")["jagah"], [40.0, 44.6])      # on the upper end of what burns


class WhatIsLiftedAndLookedFor(unittest.TestCase):
    WORLD = {"picture": "mez-1", "at": {"Gamla": [20, 60], "Khidki": [80, 30], "Mez": [60, 60]}, "parts": [{"id": "gamla", "name": "Gamla", "looks": "a clay pot", "box": [14, 50, 26, 70]}]}

    def one(self, text, p):
        got = pal_karo.likho({"lines": [{"n": 1, "pal": [p]}]}, {"duniya": [{"naam": "Kamra", "scale": "roz"}], "lines": [{"n": 1, "duniya": "Kamra", "kriya": p["kriya"], "shabd": p["shabd"]}]}, [text], {"worlds": {"Kamra": json.loads(json.dumps(self.WORLD))}},
                             [{"naam": n, "scale": "roz"} for n in ("Gamla", "Khidki", "Magnifier")], {}, [{"id": "S1", "lines": [1]}], {})
        return [{k: v for k, v in e.items() if k != "shabd"} for e in got["lines"].get("1") or []], got["baaki"]

    def test_the_painted_thing_itself_goes_from_where_it_stands(self):
        self.assertEqual(self.one("Gamla khidki par rakh do", pal("rakh do", "Gamla", "aana-jaana", "gamla uth kar khidki par rakha jaaye", se="Mez", tak="Khidki"))[0], [{"chale": "Gamla", "tak": "Khidki"}])
        self.assertEqual(self.one("Gamla apni jagah par", pal("apni jagah", "Gamla", "aana-jaana", "gamla apni jagah par", tak="Gamla"))[0], [])      # it is there already: that is told, and not shown as a going

    def test_a_glass_goes_to_where_something_is_looked_for(self):
        got, _ = self.one("Mez par kuchh mila?", pal("mila", "Magnifier", "dhoondhna", "sheesha mez par ghoome, '?'"))
        self.assertEqual([(e.get("chale"), e.get("tak")) for e in got if "chale" in e], [("Magnifier", "Mez")])
        self.assertIn({"likho": "?", "par": "Mez"}, got)

    def test_bubbles_bacteria_and_a_glass_have_their_looks(self):
        for naam, what in (("Bulbule", "bubble"), ("Aerobic bacteria", "jeevanu"), ("Magnifier", "lens"), ("Chamakta bindu", "dot")):
            self.assertEqual(tasveer_karo.kya(naam, {}, {"naap": "roz"})[0], what, naam)
            self.assertIn(what, studio_film.SPRITES)


class WordsOnThings(unittest.TestCase):
    def test_what_is_written_on_a_page_is_written_there_and_what_is_wrong_is_struck_out(self):
        at = {"Copy": [30, 50], "Ghada": [70, 50]}
        one = lambda text, p: [{k: v for k, v in e.items() if k != "shabd"} for e in pal_karo.likho({"lines": [{"n": 1, "pal": [p]}]}, {"duniya": [{"naam": "Mez", "scale": "roz"}], "lines": [{"n": 1, "duniya": "Mez", "kriya": p["kriya"], "shabd": p["shabd"]}]}, [text],
                                                                                                     {"worlds": {"Mez": {"picture": "m", "at": at}}}, [{"naam": n, "scale": "roz"} for n in at], {}, [{"id": "S1", "lines": [1]}], {})["lines"].get("1") or []]
        self.assertIn({"likho": "paani bacha", "par": "Copy"}, one("Copy mein likh lo", pal("likh lo", "Copy", "dikhna", "copy ke panne par likha: paani bacha")))
        self.assertEqual(one("Yeh ghada nahi chalega", pal("nahi", "Ghada", "mitna", "ghade par laal ✕")), [{"kaato": "Ghada"}])
        whole = pal_karo.likho({"lines": [{"n": 1, "pal": [pal("copy", "Mez", "dikhna", "purani mez saamne aaye")]}]}, {"duniya": [{"naam": "Mez", "scale": "roz"}], "lines": [{"n": 1, "duniya": "Mez", "kriya": "dikhna", "shabd": "mez"}]}, ["Yeh mez dekho"],
                               {"worlds": {"Mez": {"picture": "m", "at": at}}}, [{"naam": "Mez", "scale": "roz"}], {}, [{"id": "S1", "lines": [1]}], {})["lines"]["1"]
        self.assertEqual([e.get("camera") for e in whole], ["poora"])       # the whole picture is this very thing


class WhatLivesAndMoves(unittest.TestCase):
    def one(self, text, p, at):
        got = pal_karo.likho({"lines": [{"n": 1, "pal": [p]}]}, {"duniya": [{"naam": "Saans ki nali", "scale": "koshika"}], "lines": [{"n": 1, "duniya": "Saans ki nali", "kriya": p["kriya"], "shabd": p["shabd"]}]}, [text], {"worlds": {"Saans ki nali": {"picture": "p", "at": at}}}, [{"naam": "Cilia", "scale": "koshika"}, {"naam": "Amoeba", "scale": "koshika"}])
        return [{k: v for k, v in e.items() if k != "shabd"} for e in got["lines"].get("1") or []]

    def test_cilia_beat_and_an_amoeba_goes(self):
        self.assertEqual(self.one("Cilia dhool ko bahar dhakelte hain", pal("dhakelte", "Cilia", "ghoomna", "cilia ek lehar mein hilein"), {"Cilia": [50, 50]}), [{"jeev": "cilia", "par": "Cilia", "naam": "Cilia"}])
        self.assertEqual(self.one("Amoeba bhojan tak rengta hai", pal("rengta", "Amoeba", "aana-jaana", "amoeba pair nikaal kar reng kar jaaye", tak="bhojan"), {"Amoeba": [20, 50], "bhojan": [70, 50]})[0], {"jeev": "amoeba", "par": "Amoeba", "tak": "bhojan", "naam": "Amoeba"})
        self.assertNotIn("jeev", (self.one("Yeh cilia hain", pal("cilia", "Cilia", "chamakna", "cilia chamkein"), {"Cilia": [50, 50]}) or [{}])[0])

    def test_they_move_by_their_laws(self):
        """A bend goes from the cell to the tip, a neighbour beats a little later, and an amoeba keeps its size."""
        from pathlib import Path
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("playwright is not installed")
        s = (Path(__file__).resolve().parents[1] / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        js = s[s.index("const jNarm="):s.index("const jRaah=")]
        with sync_playwright() as play:
            try:
                browser = play.chromium.launch()
            except Exception as exc:
                self.skipTest(f"no browser: {type(exc).__name__}")
            got = browser.new_page().evaluate("()=>{" + js + """
                const crest=t=>{let b=0,q=-9;for(let s=3.5;s<7.5;s+=.01){const y=flagAt(s,9,t);if(y>q){q=y;b=s;}}return b;};
                const area=P=>{let A=0;P.forEach((p,i)=>{const q=P[(i+1)%P.length];A+=p[0]*q[1]-q[0]*p[1];});return Math.abs(A/2);};
                let quick=0,slow=0;for(let u=0;u<.34;u+=.01)quick=Math.max(quick,ciliaAt(u+.01)[1]-ciliaAt(u)[1]);for(let u=.36;u<.99;u+=.01)slow=Math.max(slow,ciliaAt(u)[1]-ciliaAt(u+.01)[1]);
                const front=t=>Math.max(...amoebaAt(4,0,t).map(p=>p[0]));
                return {crest:[crest(.02),crest(.06)],area:[0,.7,1.3,2].map(t=>area(amoebaAt(4,0,t))),quick,slow,straight:ciliaAt(.2)[0]===ciliaAt(.2)[1],bent:Math.abs(ciliaAt(.55)[0]-ciliaAt(.55)[1]),front:[front(0),front(1.3)]};}""")
            browser.close()
        self.assertGreater(got["crest"][1], got["crest"][0])
        for a in got["area"]:
            self.assertAlmostEqual(a, 3.14159 * 16, delta=.2)
        self.assertTrue(got["straight"] and got["bent"] > .2 and got["quick"] > got["slow"])
        self.assertGreater(got["front"][1], got["front"][0] + 1.5)


class WhatDividesAndWhatTakesAnotherColour(unittest.TestCase):
    def likho(self, *rows):
        maps = {"worlds": {"Talaab ki boond": {"picture": "p", "at": {"Jeevanu": [40, 40], "paani": [70, 60]}}}}
        kosh = [{"naam": "Jeevanu", "scale": "koshika", "rang": "hara"}, {"naam": "Test tube", "scale": "lab"}]
        tags = {"duniya": [{"naam": "Talaab ki boond", "scale": "koshika"}], "lines": [{"n": n, "duniya": "Talaab ki boond", "kriya": p["kriya"], "shabd": p["shabd"]} for n, (_, p) in enumerate(rows, 1)]}
        got = pal_karo.likho({"lines": [{"n": n, "pal": [p]} for n, (_, p) in enumerate(rows, 1)]}, tags, [t for t, _ in rows], maps, kosh)
        return {n: [{k: v for k, v in e.items() if k != "shabd"} for e in es] for n, es in got["lines"].items()}, got

    def test_one_becomes_two_and_two_become_four(self):
        got, _ = self.likho(("Ek jeevanu do mein bant jaata hai", pal("bant", "Jeevanu", "tootna", "jeevanu do mein bante")), ("Phir do se chaar", pal("chaar", "Jeevanu", "tootna", "dono jeevanu do mein bantein, chaar")))
        self.assertEqual(got["1"], [{"ginti": "Jeevanu", "par": "Jeevanu", "pehle": 1, "kitne": 2, "phoote": 1, "rahe": 2}])
        self.assertEqual((got["2"][0]["pehle"], got["2"][0]["kitne"]), (2, 4))

    def test_a_stone_does_not_divide(self):
        w = pal_karo.Likhne({"worlds": {}}, [{"naam": "Patthar", "scale": "roz"}])
        self.assertEqual(w.bate(pal("toota", "Patthar", "tootna", "patthar do mein toote"), {"at": {}, "apni": {}}, {"n": 1}), [])

    def test_a_liquid_goes_from_one_colour_to_another(self):
        got, _ = self.likho(("Ghol neela ho jaata hai", pal("neela", "Test tube", "roop badalna", "bhoora ghol neela-kaala ho jaaye")))
        self.assertEqual(got["1"], [{"paimana": "Test tube", "roop": "parakhnali", "kitne": .75, "rang": ["bhoora", "neela"]}])
        w = pal_karo.Likhne({"worlds": {}}, [])
        self.assertEqual(w.rang_badle(pal("neela", "Test tube", "roop badalna", "ghol neela ho")), [])      # from which colour is not said
        self.assertEqual(w.rang_badle(pal("neela", "Phool", "roop badalna", "phool laal se neela ho")), [])

    def test_the_test_tube_takes_its_colour_on_the_card(self):
        star = vastu.cards()["naap.star"]
        seen = lambda mila: {p["rang"]: p["op"] for p in vastu.draw(star, dict(vastu.defaults(star), roop=7, bhara=.7, rang="#9a6a3c", rang2="#3a7bdc", mila=mila)) if p["rang"] in ("#9a6a3c", "#3a7bdc")}
        self.assertEqual(seen(0), {"#9a6a3c": 1.0})
        self.assertGreater(seen(1)["#3a7bdc"], .99)


class WhatIsUsedUp(unittest.TestCase):
    def test_it_goes_there_and_is_gone_and_nothing_that_the_line_does_not_say_comes_of_it(self):
        got, _ = likho([("Paani tanki mein kharch hota hai", GHAR, pal("kharch", "Paani", "tootna", "paani gayab ho jaaye"))])
        self.assertEqual((got[1][0]["chale"], got[1][0]["tak"], got[1][0]["phir"]), ("Paani", "Tanki", "ghul"))

    def test_a_crowd_stands_only_to_the_line_that_still_speaks_of_it(self):
        class W:
            rows, worlds, lau_khadi = [], {}, {}
            dher_khade = {(chhaya_film.norm(GHAR), "a"): {"id": "a", "kitne": 3, "tab_tak": 4}, (chhaya_film.norm(GHAR), "b"): {"id": "b", "kitne": 2, "tab_tak": 0}}
        for n, here in ((4, ["a", "b"]), (5, ["b"])):
            s = {}
            tasveer_karo.khade(W, s, {"n": n, "duniya": GHAR})
            self.assertEqual([d["id"] for d in s["dher"]], here)
            self.assertNotIn("tab_tak", s["dher"][0])


class OnTheScreen(unittest.TestCase):
    def test_the_gauge_is_drawn_on_the_screen_and_not_on_the_picture(self):
        import tempfile
        from pathlib import Path

        from tests.test_screen_words import png
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("playwright is not installed")
        root = Path(__file__).resolve().parents[1]
        star = vastu.cards()["naap.star"]
        move = {"colour": "blue", "label": "", "loop": False, "to": "", "by": "", "points": [[20, 60], [60, 40]], "count": 1, "ms": 900, "stay": True, "size": 1.4, "at": 0}
        lines = [{"text": "Paani bhar gaya", "roman": "Paani bhar gaya", "en": "", "dur": 9, "zoom": {"x": 60, "y": 60, "scale": 2}, "moves": [dict(move, what=w) for w in ("hawa", "bhaap", "sikka", "gend", "drop")],
                  "badlo": [{"thing": "Tanki", "maan": {"dikhe": 1}, "at": 0, "ms": 200}, {"thing": "Tanki", "maan": {"bhara": .9}, "at": .5, "ms": 500}]}]
        shots = [{"id": "S1", "img": png(64, 36, lambda x, y: (120, 90, 60)), "parts": [], "kona": [{"naam": "Tanki", "card": "naap.star", "x": 11.5, "y": 16.5, "maan": dict(vastu.defaults(star), roop=4, bhara=.1, naam="Tanki", dikhe=0)}], "sentences": lines}]
        page = studio_film.html({"shots": shots, "kit": studio_film.kit_for(shots), "vastu": vastu.cards_of(["naap.star"])}, (root / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as tmp, sync_playwright() as play:
            at = Path(tmp) / "film.html"
            at.write_text(page, encoding="utf-8")
            try:
                browser = play.chromium.launch()
            except Exception as exc:
                self.skipTest(f"no browser: {type(exc).__name__}")
            tab = browser.new_page(viewport={"width": 1280, "height": 860})
            wrong = []
            tab.on("pageerror", lambda e: wrong.append(str(e)))
            tab.goto(at.as_uri())
            tab.wait_for_function("!!window.BIEFilm", timeout=60000)
            tab.evaluate("()=>{playing=true;show(0,0);}")
            tab.wait_for_timeout(2600)
            full, seen, inside, left = tab.evaluate("(()=>{const it=TH.items['Tanki'],g=document.querySelector('#ssvg g.kona g'),s=document.getElementById('stage').getBoundingClientRect(),r=g.getBoundingClientRect();return [it.now.bhara,+g.style.opacity,!!document.querySelector('#world g.kona'),(r.left-s.left)/s.width]})()")
            self.assertEqual((round(full, 2), seen, inside, wrong), (.9, 1, False, []))
            self.assertLess(left, .1)                                                     # the camera is near the other side, and it stands where it stood
            browser.close()


if __name__ == "__main__":
    unittest.main()
