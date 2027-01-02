"""A painted world's lines written by code from the form's moments (bie/brain/pal_karo.py, NIYAM TG-228; 1 January 2027). The lesson here is our own: a room with a window, a lamp and dust."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import vm_claude_film  # noqa: E402

from bie.brain import pal_karo  # noqa: E402

KAMRA, SADAK = "Khidki wala kamra", "Dhuaan wali sadak"
AT = {"bahar ki gali": [14, 30], "Khidki": [44, 40], "kamre ke andar": [78, 52], "Diye": [[66, 30], [90, 30]], "Parda": [44, 26], "Kursi": [84, 66], "suraj (upar)": [10, 6], "farsh": [60, 70]}
MAPS = {"worlds": {KAMRA: {"picture": "kamra-1", "at": AT, "haalat_naam": {"kamra-1": "khuli", "kamra-2": "band"}}}}
KOSH = [{"naam": n, "scale": s, "rang": "gold"} for n, s in (("O₂", "anu"), ("Dhool", "kan"), ("Roshni", "anu"), ("Khidki", "roz"), ("Parda", "roz"), ("Kursi", "roz"), ("Diye", "roz"), ("Purani soch", "abstract"), ("Dar", "roz"))]


def pal(shabd, cheez, kriya, dikhe, **more):
    return {"shabd": shabd, "cheez": cheez, "kriya": kriya, "dikhe": dikhe, **more}


def likho(rows, flips=None, states=("kamra-1", "kamra-2")):
    """``rows``: [(line, its row's own fields, moments...)]."""
    texts = [r[0] for r in rows]
    form = {"lines": [{"n": n, "pal": list(p)} for n, (_, _, *p) in enumerate(rows, 1)]}
    tags = {"duniya": [{"naam": KAMRA, "scale": "roz"}], "lines": [{"n": n, "duniya": KAMRA, "kriya": p[0]["kriya"], "shabd": p[0]["shabd"], "cheezein": [p[0]["cheez"]], **own} for n, (_, own, *p) in enumerate(rows, 1)]}
    shots = [{"id": "S1", "lines": list(range(1, len(rows) + 1))}]
    got = pal_karo.likho(form, tags, texts, json.loads(json.dumps(MAPS)), KOSH, {f"S1|{k - 1}": [f"{x}.png" for x in way] for k, way in (flips or {}).items()}, shots, {KAMRA: list(states)})
    bare = {n: [{k: v for k, v in e.items() if k != "shabd"} for e in es] for n, es in got["lines"].items()}
    return bare, got


class WhatGoes(unittest.TestCase):
    def one(self, text, **more):
        own = more.pop("own", {})
        got, all_ = likho([(text, own, pal(text.split()[0], more.pop("cheez", "O₂"), "aana-jaana", more.pop("dikhe"), **more))])
        return (got.get("1") or [None])[0], all_

    def test_from_where_to_where_how_many_and_what_becomes_of_it(self):
        e, _ = self.one("O₂ khuli khidki se andar aati hai", dikhe="O₂ ke moti khidki se kamre ke andar", se="bahar ki gali", tak="kamre ke andar")
        self.assertEqual(e, {"chale": "O₂", "se": "bahar ki gali", "tak": "kamre ke andar", "kitne": 3, "phir": "rahe"})
        e, _ = self.one("O₂ band khidki se lautti hai", dikhe="do moti khidki se takra kar laute", se="bahar ki gali", tak="Khidki")
        self.assertEqual((e["kitne"], e["phir"]), (2, "laute"))
        e, _ = self.one("Dhool parde mein atakti hai", cheez="Dhool", dikhe="dhool parde mein phans jaaye", se="bahar ki gali", tak="Parda")
        self.assertEqual((e["phir"], e["kitne"]), ("atke", 1))
        e, _ = self.one("Roshni lagaataar aati hai", cheez="Roshni", dikhe="roshni ki kiranein tez farsh par", own={"raasta": "suraj (upar) → farsh"})
        self.assertEqual((e["se"], e["tak"], e["kitne"], e["chaal"]), ("suraj (upar)", "farsh", 6, "tez"))

    def test_the_clause_of_its_own_thing_says_how_many(self):
        e, _ = self.one("O₂ bahar jaati hai", dikhe="O₂ lagaataar nikle, andar roshni kam", se="kamre ke andar", tak="bahar ki gali")
        self.assertEqual(e["kitne"], 6)

    def test_what_is_made_comes_out_to_a_free_place(self):
        e, got = self.one("O₂ kursi se nikalti hai", dikhe="ek moti nikle", se="Kursi", tak="O₂")
        self.assertEqual(e["tak"], "O₂ ki jagah")
        x, y = got["jagah"][KAMRA]["O₂ ki jagah"]["at"]
        for q in [v for v in AT.values() if not isinstance(v[0], list)]:
            self.assertGreater(abs(q[0] - x) + abs(q[1] - y), 10)

    def test_what_is_not_told_is_said_and_not_guessed(self):
        for more, why in ((dict(dikhe="moti jaaye", se="Khidki"), "where it goes"), (dict(cheez="Kursi", dikhe="kursi khidki tak sarke", tak="Khidki"), "no drawing")):
            e, got = self.one("O₂ aati hai", **more)
            self.assertIsNone(e)
            self.assertIn(why, got["baaki"][1][0])


    def test_what_comes_from_no_told_place_comes_from_beside_and_light_from_above(self):
        for more in (dict(dikhe="moti aaye", tak="kamre ke andar"), dict(dikhe="moti andar", se="kamre ke andar", tak="kamre ke andar")):      # no place told, or the picture has the two as one
            e, got = self.one("O₂ aati hai", **more)
            self.assertEqual(e["tak"], "kamre ke andar")
            x, y = got["jagah"][KAMRA][e["se"]]["at"]
            self.assertGreater(abs(x - AT["kamre ke andar"][0]) + abs(y - AT["kamre ke andar"][1]), 15)
        got, all_ = likho([("Dhoop kursi par girti hai", {}, pal("Dhoop", "Dhoop", "aana-jaana", "kirnein kursi par girein", tak="Kursi"))])
        e = got["1"][0]
        self.assertEqual((e["chale"], e["se"]), ("Dhoop", "Kursi ke upar"))
        self.assertLess(all_["jagah"][KAMRA]["Kursi ke upar"]["at"][1], AT["Kursi"][1] - 15)


class OneThingTakenAway(unittest.TestCase):
    """A trial leaves one thing out at a time (11.1, 1 January 2027: "kabhi aag bujhao, kabhi tawa hatao, kabhi aata")."""
    WORLD = {"picture": "rasoi-1", "at": {"Tawa": [50, 50], "Aata": [20, 60], "Choolhe ki aag": [50, 68]},
             "parts": [{"id": "tawa", "name": "Tawa", "looks": "an iron griddle", "box": [40, 46, 60, 54]}, {"id": "aata", "name": "Aata", "looks": "dough in a dish", "box": [12, 54, 28, 66]}]}

    def likho(self, *rows):
        lines = [{"n": i, "duniya": "Rasoi", "kriya": p[0]["kriya"], "shabd": p[0]["shabd"]} for i, (_, *p) in enumerate(rows, 1)]
        got = pal_karo.likho({"lines": [{"n": i, "pal": list(p)} for i, (_, *p) in enumerate(rows, 1)]}, {"duniya": [{"naam": "Rasoi", "scale": "roz"}], "lines": lines}, [r[0] for r in rows], {"worlds": {"Rasoi": json.loads(json.dumps(self.WORLD))}},
                             [{"naam": n, "scale": "roz"} for n in ("Tawa", "Aata", "Choolhe ki aag")] + [{"naam": "CO₂", "scale": "anu"}], {}, [{"id": "S1", "lines": list(range(1, len(rows) + 1))}], {})
        return {n: [{k: v for k, v in e.items() if k != "shabd"} for e in es] for n, es in got["lines"].items()}, got["baaki"]

    def test_it_goes_and_is_back_when_it_is_spoken_of_again(self):
        got, baaki = self.likho(("Kabhi tawa hatao", pal("tawa", "Tawa", "mitna", "tawa gaayab")), ("Kabhi aata hatao, tawa rakho", pal("aata", "Aata", "mitna", "parat se aata gaayab"), pal("tawa", "Tawa", "dikhna", "tawa apni jagah")))
        self.assertEqual(got["1"], [{"hatao": "Tawa"}], baaki)
        self.assertEqual(got["2"][:2], [{"laao": "Tawa"}, {"hatao": "Aata"}])

    def test_a_fire_goes_out_and_what_bie_draws_is_gone_one_by_one(self):
        got, _ = self.likho(("Aag bujha do", pal("bujha", "Choolhe ki aag", "mitna", "choolhe ki aag bujh jaaye")), ("Hawa mein CO₂ nahi bachti", pal("nahi", "CO₂", "mitna", "CO₂ ke molecule ek-ek karke gaayab")))
        self.assertEqual(got["1"], [{"lau": "Choolhe ki aag", "pehle": 1.0, "kitni": 0.0}])
        self.assertEqual({k: got["2"][0][k] for k in ("ginti", "pehle", "kitne")}, {"ginti": "CO₂", "pehle": 4, "kitne": 0})


class HowMany(unittest.TestCase):
    def test_what_stands_there_is_remembered_and_grows_or_falls(self):
        got, _ = likho([("Bahar O₂ bahut hai", {}, pal("bahut", "O₂", "ginna", "bahar O₂ ke bahut moti", tak="20 moti", chuna="bhara dikhe")),
                        ("Andar sirf do hain", {}, pal("do", "O₂", "ginna", "kamre ke andar moti gine jaayein", tak="2 moti")),
                        ("Andar paanch ho gaye", {}, pal("paanch", "O₂", "ginna", "kamre ke andar moti badhein", tak="5 moti")),
                        ("Andar ek bacha", {}, pal("ek", "O₂", "ginna", "kamre ke andar moti ghatein", tak="1 moti"))])
        self.assertEqual([(got[n][0]["par"], got[n][0]["pehle"], got[n][0]["kitne"]) for n in "1234"], [("bahar ki gali", 0, 12), ("kamre ke andar", 0, 2), ("kamre ke andar", 2, 5), ("kamre ke andar", 5, 1)])

    def test_a_number_that_the_line_says_is_never_shown_as_another(self):
        got, all_ = likho([("Kamre mein teen sau moti hain", {}, pal("teen sau", "O₂", "ginna", "kamre ke andar teen sau moti", tak="300 moti"))])
        self.assertEqual(got, {})
        self.assertIn("300 are too many", all_["baaki"][1][0])
        got, all_ = likho([("Bottle mein 30 ml hai", {}, pal("30", "O₂", "ginna", "kamre ke andar", tak="30 ml"))])
        self.assertIn("not told how many", all_["baaki"][1][0])

    def test_a_thing_painted_more_than_once_is_pointed_at_one_by_one(self):
        got, all_ = likho([("Kamre mein do diye hain", {}, pal("do", "Diye", "ginna", "dono diye"))])
        self.assertEqual(got["1"], [{"chamke": "Diye 1"}, {"chamke": "Diye 2"}])
        self.assertEqual(all_["jagah"][KAMRA]["Diye 2"]["at"], [90, 30])

    def test_a_lively_crowd_slows_down(self):
        got, _ = likho([("Andar dhool tez udti hai", {}, pal("tez", "Dhool", "dikhna", "kamre ke andar bahut saare daane, jagah-jagah chamak")),
                        ("Ab uska udna ghat gaya", {}, pal("ghat", "Dhool", "ghoomna", "dhool ka udna dheema pade"))])
        self.assertEqual((got["1"][0]["kitne"], got["1"][0]["chamak"], got["2"][0]["chaal"], got["2"][0]["pehle"]), (12, 1, ["tez", "dheema"], 12))


    def test_it_stays_only_while_the_next_line_speaks_of_it(self):
        """11.10.4 b, rehearsal: two CO₂ that line 20 had counted stood in the cell for five more lines, with twelve beads over them."""
        got, _ = likho([("Andar do O₂ hain", {}, pal("do", "O₂", "ginna", "kamre ke andar moti", tak="2 moti")), ("Ab teen ho gaye", {}, pal("teen", "O₂", "ginna", "kamre ke andar moti", tak="3 moti")),
                        ("Khidki dekho", {}, pal("Khidki", "Khidki", "chamakna", "khidki chamke")), ("Phir do O₂ aaye", {}, pal("do", "O₂", "ginna", "kamre ke andar moti", tak="2 moti"))])
        self.assertEqual([(got[n][0].get("rahe"), got[n][0]["pehle"]) for n in "124"], [(2, 0), (None, 2), (None, 0)])


class HowFastAndHowMuch(unittest.TestCase):
    """What the silent viewer could not tell in 11.10.4 b's first two films: that a thing comes less, or stops; that one acts much and another little; how much room a surface takes."""

    def one(self, text, *p, **own):
        got, all_ = likho([(text, own, *p)])
        return got.get("1") or [], all_

    def test_a_stream_thins_stops_or_grows_on_the_word(self):
        e, _ = self.one("O₂ ka aana kam ho gaya", pal("kam", "O₂", "aana-jaana", "O₂ ki dhaar patli ho", se="bahar ki gali", tak="kamre ke andar"))
        self.assertEqual(e, [{"raftaar": "O₂", "se": "bahar ki gali", "tak": "kamre ke andar", "pehle": 3, "kitne": 1}])
        e, _ = self.one("O₂ ka aana ruk gaya", pal("ruk", "O₂", "aana-jaana", "O₂ ki dhaar patli ho kar ruke", se="bahar ki gali", tak="kamre ke andar"))
        self.assertEqual((e[0]["pehle"], e[0]["kitne"]), (3, 0))
        e, _ = self.one("O₂ ka aana badh gaya", pal("badh", "O₂", "aana-jaana", "O₂ ki dhaar moti ho", se="bahar ki gali", tak="kamre ke andar"))
        self.assertEqual((e[0]["pehle"], e[0]["kitne"]), (1, 3))

    def test_what_is_made_less_comes_out_of_where_it_is_made(self):
        e, got = self.one("Kursi se O₂ banna ruk gaya", pal("ruk", "O₂", "aana-jaana", "O₂ banna ruke", tak="Kursi"))
        self.assertEqual((e[0]["raftaar"], e[0]["se"], e[0]["kitne"]), ("O₂", "Kursi", 0))
        self.assertIn(e[0]["tak"], got["jagah"][KAMRA])                                  # and goes to where there is room

    def test_what_does_not_stop_is_not_shown_to_stop(self):
        """11.5 c line 25 and 11.2 b line 25: "bina ruke" stopped the rays at the glass."""
        for dikhe in ("kiranein khidki ke paar bina ruke andar", "kiranein andar jaayein, kahin na rukein", "kiranein andar, ruke nahi"):
            e, _ = self.one("Roshni andar aati hai", pal("Roshni", "Roshni", "aana-jaana", dikhe, se="bahar ki gali", tak="kamre ke andar"))
            self.assertEqual(e[0]["phir"], "rahe", dikhe)
        e, _ = self.one("O₂ hawa mein laut jaati hai", pal("laut", "O₂", "aana-jaana", "kamre se O₂ wapas gali mein", se="kamre ke andar", tak="bahar ki gali"))
        self.assertEqual(e[0]["phir"], "rahe")                                            # it goes back to where it is told, and is not turned away there

    def test_the_air_of_a_place_that_no_drawn_state_shows_growing_less_is_counted_down(self):
        """11.10.4 b line 38: "Paani ghate" had lost its drawn state, which was not true, and nothing of it was seen any more."""
        got, _ = likho([("Kamre ki hawa mein O₂ hai", {}, pal("hawa", "O₂", "chamakna", "kamre ke andar ki hawa chamke")),
                        ("O₂ ghate, toh diye bujhte hain", {}, pal("O₂ ghate", "O₂", "bharna-khaali", "hawa ghate, diye dheeme", tak="aadhi hawa")),
                        ("O₂ badhe toh tez jalte hain", {}, pal("badhe", "O₂", "bharna-khaali", "kamre ke andar hawa badhe"))])
        self.assertEqual([(got[n][0]["ginti"], got[n][0]["par"], got[n][0]["pehle"], got[n][0]["kitne"]) for n in "123"], [("O₂", "kamre ke andar", 0, 5), ("O₂", "kamre ke andar", 5, 2), ("O₂", "kamre ke andar", 2, 5)])
        got, _ = likho([("O₂ ghate", {}, pal("ghate", "O₂", "bharna-khaali", "hawa ghate"))], {1: ["kamra-1", "kamra-2"]})      # a drawn state shows it: nothing beside it
        self.assertNotIn("ginti", json.dumps(got))
        got, _ = likho([("O₂ pehle se kam hai", {}, pal("kam", "O₂", "bharna-khaali", "kamre ke andar O₂ ki parat patli"))])      # line 12: there was less of it already
        self.assertEqual((got["1"][0]["par"], got["1"][0]["kitne"]), ("kamre ke andar", 2))

    def test_what_a_thing_will_do_is_asked_by_a_mark_beside_it(self):
        got, _ = likho([("Khidki ab kya karegi?", {}, pal("Khidki", "Khidki", "khulna-band", "khidki thodi hile, faisla na ho, '?'"))])
        self.assertEqual(got["1"], [{"likho": "?", "par": "Khidki"}])

    def test_a_gas_at_a_shut_door_is_never_one_molecule(self):
        e, _ = self.one("O₂ band khidki se lautti hai", pal("lautti", "O₂", "aana-jaana", "O₂ khidki se takra kar laute", se="bahar ki gali", tak="Khidki"))
        self.assertEqual((e[0]["kitne"], e[0]["phir"]), (3, "laute"))

    def test_much_and_little_are_a_thick_and_a_thin_arrow_from_one_place(self):
        e, got = self.one("Dhoop ka asar zyada khidki par, kursi par kam", pal("khidki", "Khidki", "chamakna", "khidki ki taraf mota teer chamke"), pal("kursi", "Kursi", "bas dikhana", "kursi ki taraf patla teer"))
        self.assertEqual(e[0], {"likho": "Dhoop", "par": pal_karo.ASAR_NAAM})                  # whose effect it is, once
        self.assertEqual([(x["teer"], x["mota"], x["likho"]) for x in e[1:]], [([pal_karo.ASAR, "Khidki"], 3, "zyada asar"), ([pal_karo.ASAR, "Kursi"], 1, "kam asar")])
        e, got = self.one("Dhoop ka asar zyada khidki par, seedhe saans par kam", pal("khidki", "Khidki", "chamakna", "khidki ki taraf mota teer chamke"), pal("seedhe", "O₂", "bas dikhana", "kone mein O₂, uski taraf patla teer"))
        at = got["jagah"][KAMRA]
        self.assertEqual(at["O₂ ki jagah"]["at"][0], at[pal_karo.ASAR]["at"][0])          # what stands in the corner is over it: no arrow crosses the picture

    def test_a_surface_is_laid_out_in_squares_and_a_needle_says_that_it_grows_less(self):
        e, _ = self.one("Parde ki sateh itni jagah gherti hai", pal("jagah", "Parda", "naapna", "parde ki sateh par ghera, andar rang"))
        self.assertEqual(e, [{"chamke": "Parda", "khane": 1}])
        e, _ = self.one("Parda simta, surface area ghata", pal("surface area", "Parda", "naapna", "khuli sateh ka naap chhota"))
        self.assertEqual((e[0]["khane"], e[1]["paimana"], e[1]["pehle"] > e[1]["kitne"]), (1, "surface area", True))

    def test_some_of_the_light_falls_on_it_and_the_rest_goes_by(self):
        e, got = self.one("Parda kam roshni pakadta hai", pal("Parda", "Parda", "chamakna", "parda chamke"), pal("roshni", "Roshni", "aana-jaana", "kiranein sirf us hisse par, baaki seedhe farsh par", tak="farsh", se="suraj (upar)"))
        rays = [x for x in e if x.get("chale") == "Roshni"]
        self.assertEqual(sorted((x["tak"].split(" (")[0], x["kitne"]) for x in rays), [("Parda", 2), ("farsh", 4)])

    def test_a_state_that_no_moment_changes_stands_from_the_first(self):
        _, all_ = likho([("Khidki se O₂ aati hai", {}, pal("O₂", "Khidki", "chamakna", "khidki chamke")), ("Ab khidki band", {}, pal("band", "Khidki", "khulna-band", "khidki band"))], {1: ["kamra-2"], 2: ["kamra-2"]})
        self.assertEqual([all_["lines"][n][0].get("jhat") for n in "12"], [1, None])


class WhatIsSaidOfIt(unittest.TestCase):
    def test_words_marks_and_a_thing_without_a_place(self):
        got, all_ = likho([("Yeh khidki hai, kamre ki naak", {}, pal("khidki", "Khidki", "chamakna", "khidki chamke, label: khidki = naak")),
                           ("Ise ventilation kehte hain", {}, pal("ventilation", "Khidki", "dikhna", "bade shabd: VENTILATION; khidki dikhti rahe")),
                           ("Par O₂ ka kya hoga?", {}, pal("O₂", "O₂", "bas dikhana", "kone mein O₂ par '?'")),
                           ("Khidki ke paas O₂ hai", {}, pal("O₂", "O₂", "chamakna", "khidki ke paas O₂ ka molecule chamke"))])
        self.assertEqual(got["1"], [{"chamke": "Khidki"}, {"likho": "khidki = naak", "par": "Khidki"}])
        self.assertEqual(got["2"], [{"bada": "VENTILATION"}])
        self.assertEqual(got["3"], [{"ginti": "O₂", "par": "O₂ ki jagah", "pehle": 0, "kitne": 1}, {"likho": "?", "par": "O₂ ki jagah"}])
        self.assertGreater(all_["jagah"][KAMRA]["O₂ ki jagah"]["at"][1], 30)            # a question's card lies over the top of the picture
        self.assertEqual(got["4"][0]["ginti"], "O₂")

    def test_the_big_word_of_the_line_before_stands_on_when_the_next_line_speaks_under_it(self):
        """11.10.4 b lines 3 and 4: REACTANTS had gone when the line said which of them water is."""
        said = [("Inhe reactants kehte hain", {}, pal("reactants", "O₂", "dikhna", "bade shabd: REACTANTS")), ("Unme se ek O₂ hai", {}, pal("O₂", "O₂", "chamakna", "REACTANTS ke neeche 'O₂' chamke"))]
        got, _ = likho(said)
        self.assertEqual(got["2"][0], {"bada": "REACTANTS", "par": "O₂ ki jagah"})      # and over the thing that is one of them (TG-245)
        got, _ = likho([said[0], ("Khidki dekho", {}, pal("Khidki", "Khidki", "chamakna", "khidki chamke")), said[1]])      # not after another line
        self.assertNotIn("bada", json.dumps(got["3"]))

    def test_a_wrong_thought_stands_and_breaks_on_its_word(self):
        got, all_ = likho([("Hum sochte hain parda roshni rokta hai, par aisa nahi", {"kriya": "tootna"}, pal("sochte", "Purani soch", "dikhna", "soch ke badal mein teer: parda → andhera kamra"), pal("aisa nahi", "Purani soch", "tootna", "✕ se toote")),
                        ("Yeh garmi se bachav hai, chor ka dar nahi.", {"kriya": "mitna"}, pal("nahi", "Dar", "mitna", "chor ka chehra ✕ ke saath mit jaaye"))])
        self.assertEqual(got["1"], [{"soch": "parda → andhera kamra", "rahe": 1}, {"soch_toot": 1}])
        self.assertEqual({k: got["2"][0][k] for k in ("likho", "kaata")}, {"likho": "chor ka dar", "kaata": "nahi"})
        self.assertEqual(all_["lines"]["2"][0]["shabd"], "chor")                      # it is there as it is said, and is struck out on the "nahi"

    def test_two_words_at_one_place_do_not_lie_on_each_other(self):
        got, all_ = likho([("Khidki, yaani naak, hawa deti hai", {}, pal("Khidki", "Khidki", "dikhna", "label: khidki"), pal("naak", "Khidki", "dikhna", "label: khidki = naak")),
                           ("Khidki bhi, darwaza bhi", {}, pal("Khidki", "Khidki", "dikhna", "label: pehla raasta"), pal("darwaza", "Khidki", "dikhna", "label: doosra raasta"))])
        self.assertEqual(got["1"], [{"likho": "khidki", "par": "Khidki", "hate": "naak"}, {"likho": "khidki = naak", "par": "Khidki"}])      # the first is there on its own word, and goes as the second comes
        self.assertEqual([e["par"] for e in got["2"]], ["Khidki", "Khidki ke neeche"])


class TheDrawnStates(unittest.TestCase):
    def test_the_picture_goes_from_state_to_state_on_the_word(self):
        rows = [("Khidki band hoti hai aur O₂ laut jaati hai", {}, pal("band", "Khidki", "khulna-band", "khidki band"), pal("laut", "O₂", "aana-jaana", "O₂ takra kar laute", se="bahar ki gali", tak="Khidki")),
                ("Khuli khidki dekho", {}, pal("Khuli", "Khidki", "khulna-band", "khidki khuli rahe")), ("Kursi sookh gayi", {}, pal("sookh", "Kursi", "roop badalna", "kursi ka rang ude"))]
        got, all_ = likho(rows, {1: ["kamra-1", "kamra-2"], 2: ["kamra-1"], 3: ["kamra-1"]})
        self.assertEqual(got["1"][:2], [{"haalat": "kamra-1"}, {"haalat": "kamra-2", "kiska": "Khidki"}])      # and whose state it is: the camera looks there while the word is waited for
        self.assertEqual(all_["lines"]["1"][1]["shabd"], "band")
        self.assertEqual(got["1"][2]["phir"], "laute")
        self.assertEqual(got["2"], [{"haalat": "kamra-1", "kiska": "Khidki"}])                       # the state that stands is the one the moment names
        self.assertNotIn("3", got)                                                # the chair's colour is in no state: the line is shown as before, and it is said
        self.assertIn("no drawn state", all_["baaki"][3][0])

    def test_what_a_surface_is_is_seen_on_the_thing_while_it_is_open(self):
        """"Surface area yaani patti ki sateh kitni jagah gherti hai" was shown on a leaf that had rolled itself up on the line before: there was nothing to fill (11.10.4 b line 32, 2 January 2027)."""
        text, moment = "Surface area yaani parde ki sateh kitni jagah gherti hai", pal("jagah", "Parda", "naapna", "parde ki sateh par ghera, andar rang")
        got, _ = likho([("Parda simat gaya", {}, pal("simat", "Parda", "roop badalna", "parda simte", tak="band")), (text, {"kaam": ["matlab"]}, moment)], {1: ["kamra-1", "kamra-2"], 2: ["kamra-2"]})
        self.assertEqual(got["2"], [{"haalat": "kamra-1", "kiska": "Parda", "jhat": 1}, {"chamke": "Parda", "khane": 1}])
        got, _ = likho([("Parda simat gaya", {}, pal("simat", "Parda", "roop badalna", "parda simte", tak="band")), (text, {"kaam": ["daava"]}, moment)], {1: ["kamra-1", "kamra-2"], 2: ["kamra-2"]})
        self.assertEqual(got["2"][0]["haalat"], "kamra-2")                     # a line that says what has become of it stays by what has become

    def test_a_line_whose_main_happening_is_not_written_is_left_as_it_was(self):
        got, all_ = likho([("O₂ tootkar bijli deti hai", {"kriya": "tootna"}, pal("tootkar", "O₂", "tootna", "moti toote"), pal("bijli", "Khidki", "chamakna", "khidki chamke"))])
        self.assertEqual(got, {})
        self.assertTrue(all_["baaki"][1])


class InAFilmsRun(unittest.TestCase):
    def test_they_join_what_is_written_already_and_say_which_they_are(self):
        with tempfile.TemporaryDirectory() as tmp:
            run, work = Path(tmp) / "run", Path(tmp) / "work"
            [x.mkdir() for x in (run, work)]
            texts = ["Khidki chamakti hai", "O₂ andar aati hai"]
            form = {"lines": [{"n": 1, "pal": [pal("Khidki", "Khidki", "chamakna", "khidki chamke")]}, {"n": 2, "pal": [pal("O₂", "O₂", "aana-jaana", "moti andar", se="bahar ki gali", tak="kamre ke andar")]}]}
            (run / "soch.json").write_text(json.dumps({"films": {"f1": form}}), encoding="utf-8")
            (work / "maps.json").write_text(json.dumps(MAPS), encoding="utf-8")
            (work / "shots.json").write_text(json.dumps([{"id": "S1", "lines": [1, 2]}]), encoding="utf-8")
            his = [{"chamke": "Parda"}]
            (work / "karo.json").write_text(json.dumps({"schema": "bie.karo/1", "duniya": {}, "lines": {"1": his}}), encoding="utf-8")
            shadow = {"duniya": [{"naam": KAMRA}], "vastu_kosh": KOSH, "lines": [{"n": 1, "duniya": KAMRA, "kriya": "chamakna"}, {"n": 2, "duniya": KAMRA, "kriya": "aana-jaana"}]}
            question = {"teacher_lines": [{"roman": t} for t in texts]}
            self.assertEqual(vm_claude_film.pal_ki_lines(work, str(run), "f1", shadow, question), {"lines": 1, "baaki": {}})
            karo = json.loads((work / "karo.json").read_text(encoding="utf-8"))
            self.assertEqual((karo["lines"]["1"], karo["lines"]["2"][0]["chale"], karo["se_pal"]), (his, "O₂", [2]))      # a maker's line stays his
            self.assertEqual(vm_claude_film.pal_ki_lines(work, str(run), "f9", shadow, question), {})


if __name__ == "__main__":
    unittest.main()
