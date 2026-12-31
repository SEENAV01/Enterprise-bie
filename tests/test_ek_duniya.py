"""One living world for all of a heading that speaks of its place (31 December 2026): of 188 lines on the Calvin cycle fifteen were told on its world, those of one point of thirteen; the others that spoke of the very same place stood on a painted
picture of it for five to eight seconds each. The garden is our own (tests/test_ghatna_jama.py)."""
import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for p in (str(ROOT), str(ROOT / "tests")):
    if p not in sys.path:
        sys.path.insert(0, p)

from bie.brain import dhaara_shot as ds  # noqa: E402
from bie.brain import ghatna_film as gf  # noqa: E402
from bie.brain import ghatna_kahani as gk  # noqa: E402
from bie.brain.saancha import ghatna  # noqa: E402
from test_ghatna_jama import BAGH  # noqa: E402
from test_ghatna_kahani import line  # noqa: E402

GOL = ["beej@tokri", "f1", "paudha@kyari", "f2", "phal@chatai", "f4", "beej@tokri"]
MODEL = ghatna.se_parchi(BAGH)


def ask(film, n, kya=None):
    return [a for a in film["asks"] if a["n"] == n - 1 and (kya is None or a["kya"] == kya)]


class WhatIsSaidOfACycle(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.film = gf.banao(BAGH, [
            line(1, "Maali har baar kuchh beej lagata hai, aur woh beej kharch ho jaate hain, dhyan se dekho.", ("kharch", "Beej", "mitna", None, None, "tokri se beej kam ho jaayein")),
            line(2, "Yeh raasta seedhi line nahi, ek gol chakkar hai: jahan se shuru hota hai, ghoom kar wahin lautta hai, isiliye ise chakkar kehte hain.", ("gol chakkar", "Chakkar ka teer", "aana-jaana", "tokri", "tokri", "teer poora ghoome")),
            line(3, "Yaad rakho: pehla kadam Maali ka hai, aur aakhri kadam Beej nikalne wala karta hai, bas itna hi.", ("Maali", "Chakkar ka teer", "chamakna", None, None, "maali chamke"), ("Beej nikalne wala", "Chakkar ka teer", "chamakna", None, None, "chamke")),
            line(4, "Gamla godaam se Maali ke paas aata hai, aur wahin lag jaata hai.", ("Gamla", "Gamla", "aana-jaana", "Godaam", "Maali", "gamla maali tak jaaye")),
            line(5, "Gamla mein lage beej se hi haat ke phal bante hain, kyunki sirf yahi chakkar unhe bana sakta hai, aur koi nahi.", ("Gamla", "Gamla", "aana-jaana", "Godaam", "haat", "godaam se haat tak teer"))])
        cls.k = cls.film["kahani"]
        cls.d = gk.dikhao(cls.k, cls.film)

    def test_it_is_told_and_everything_in_it_is_seen(self):
        self.assertEqual((self.film["baaki"], gf.jaanch(self.film, MODEL)), ([], []))

    def test_what_is_used_up_is_seen_as_the_turn_of_the_one_that_uses_it(self):
        """"One RuBP is used up for each" was read as "the one that makes it stands still", and the whole film lost its telling for it."""
        self.assertEqual([(a.get("haal"), a.get("badal")) for a in ask(self.film, 1)], [("badal", "f1")])
        na = gf.maang(BAGH, MODEL, gf.Naam(BAGH, MODEL), line(1, "Beej dobara na bane to kya hoga?", ("na bane", "Beej", "mitna", None, None, "beej kharch ho kar khatam")))
        self.assertEqual((na[0]["kya"], na[0]["hissa"]), ("band", "f4"))                 # "is not made again": who makes it is shut, as before

    def test_what_comes_of_a_turn_comes_on_the_word_that_says_so(self):
        """"ATP aur NADPH ke kharche se 3-PGA triose phosphate ban jaate hain" was over in the first third of its line, and the rest of it stood still (11.7.2, 31 December 2026)."""
        self.assertEqual(gf._phal_shabd("Dhoop ke kharche se yeh paudhe phal ban jaate hain.", "ke kharche se")[0], "phal ban")
        self.assertIsNone(gf._phal_shabd("Yahan phal ban jaate hain dhoop se.", "dhoop se"))      # said before it: there is nothing to wait for
        words = "Doosre kadam mein Maali ke haath se ek beej, dheere dheere aur poori dekhbhaal ke saath, paudha ban jaata hai."
        film = gf.banao(BAGH, [line(1, "Yeh bagh hai, isme maali rehta hai.", ("bagh", "Paudha", "dikhna", None, None, "bagh")), line(2, words, ("Maali ke haath", "Beej", "roop badalna", None, "paudha", "beej paudha bane"))])
        change, k = next(a for a in film["asks"] if a.get("badal")), film["kahani"]
        turn = [g for g in k.ghatna if g["kya"] == "de" and g["f"] == change["badal"]][-1]
        self.assertGreater(change["bane"], change["kab"] + 2)
        self.assertLessEqual(abs(turn["b"] - k.shuru - min(change["bane"] + gk.DER, change["ant"] - 0.35)), 0.1)
        self.assertLess(turn["a"] - k.shuru, change["kab"] + 1.5)                        # it is at its work from its own word on

    def test_a_place_on_its_own_word_and_the_way_on_the_words_that_tell_it(self):
        """"Upar dekho, yeh Atmosphere hai, yaani hawa; wahan se teer isliye aata hai, kyunki CO₂ hawa se hi patti mein aata hai": the CO₂ had come in at "Atmosphere", and the rest of the line stood still (11.7.2 d, line 16)."""
        naam, said = gf.Naam(BAGH, MODEL), line(1, "Dekho, yeh Bhandaar hai, yaani godaam; sab kuchh isi par tika hai, kyunki gamla yahin se maali ke paas aata hai.", ("Bhandaar", "Gamla", "aana-jaana", "Bhandaar", "Maali", "bhandaar chamke; gamla maali tak"))
        self.assertFalse(naam.kaun("Bhandaar"))
        self.assertEqual(gf.gawaah(BAGH, MODEL, naam, [said]), {"Bhandaar": "@godaam"})      # the line itself says what it means
        first, then = gf.maang(BAGH, MODEL, naam, said)
        self.assertEqual((first["kya"], first["dekho"], first["shabd"]), ("dekho", ["@godaam"], "Bhandaar"))
        self.assertEqual((then["cheez"], then["shabd"]), ("gamla", "gamla yahin se"))
        self.assertGreater(then["u"], first["u"] + .4)
        one = gf.maang(BAGH, MODEL, naam, line(1, "Bhandaar se gamla maali ke paas aata hai.", ("Bhandaar se", "Gamla", "aana-jaana", "Bhandaar", "Maali", "gamla maali tak")))
        self.assertEqual(len(one), 1)                        # told at once: one ask, on its word

    def test_of_two_that_use_the_same_the_one_that_uses_all_that_is_named(self):
        """"ATP aur NADPH kharch hokar ADP aur NADP⁺ ban jaate hain": regeneration uses ATP too, so nobody was seen to do it (11.7.2 e, line 25)."""
        two = {"hisse": [{"id": "f1", "leta": ["aata@dabba", "paani@matka"], "deta": ["roti@thali", "bhaap@hawa"]}, {"id": "f2", "leta": ["aata@dabba"], "deta": ["roti@thali"]}]}
        self.assertEqual(gf._banane_wala(two, {"=aata"}, {"=roti", "=bhaap"}, {"=aata", "=paani", "=roti", "=bhaap"}), "f1")
        self.assertIsNone(gf._banane_wala(two, {"=aata"}, {"=roti"}, {"=aata", "=roti"}))      # both of them do that: nobody is chosen
        self.assertIsNone(gf._banane_wala(two, {"=aata"}, {"=roti"}))

    def test_the_whole_round_is_gone_by_a_ring_that_comes_home(self):
        self.assertEqual(gk.gol(MODEL), GOL)
        way = [r for r in self.d["yaad"] if len(r) == 5 and r[4] == GOL]
        self.assertEqual(len(way), 1)
        self.assertTrue(self.k.when[1][0] <= way[0][2] - self.k.shuru < way[0][3] - self.k.shuru <= self.k.when[1][1] + 0.01)
        eye = next(r for r in self.film["nazar"] if r["n"] == 1)["aankh"]
        self.assertLessEqual({"f1", "f2", "f4", "@tokri", "@kyari", "@chatai"}, set(eye))      # all of its way is in the picture
        from test_dhaara_parchi import PARCHI
        self.assertEqual(gk.gol(ghatna.se_parchi(PARCHI)), [])                           # a road that does not come back is no round

    def test_the_arrow_of_the_round_is_lit_at_the_part_whose_name_is_said(self):
        self.assertEqual([a["dekho"] for a in ask(self.film, 3)], [["f1"], ["f4"]])

    def test_what_a_part_takes_from_where_it_lies_has_come_when_that_part_has_had_its_turn(self):
        self.assertEqual([(a["kya"], a.get("badal")) for a in ask(self.film, 4)], [("haal", "f1")])

    def test_what_becomes_another_on_its_way_is_followed_by_a_ring(self):
        way = ["gamla@godaam", "f1", "paudha@kyari", "f2", "phal@chatai", "f3", "phal@haat"]
        self.assertEqual(gk.raah_tak(MODEL, "gamla", ["@godaam"], ["@haat"]), way)
        self.assertEqual(ask(self.film, 5)[0]["raah"], way)
        self.assertIn(way, [r[4] for r in self.d["yaad"] if len(r) == 5])
        self.assertEqual(gk.raah_tak(MODEL, "phal", ["@haat"], ["@tokri"]), [])

    def test_where_the_thing_does_not_lie_where_the_line_has_it_from_its_coming_is_told(self):
        got = gf.maang(BAGH, MODEL, gf.Naam(BAGH, MODEL), line(1, "Paudha kyari se Dhoop tak.", ("Paudha", "Paudha", "aana-jaana", "Godaam", "Dhoop", "x")))[0]
        self.assertEqual((got["se"], got["tak"]), ([], ["f2"]))                          # no plant lies in the store: the line's writer had it from there

    def test_the_round_stops_when_none_of_its_parts_works(self):
        film = gf.banao(BAGH, [line(1, "Beej dobara na bane to socho kya hoga?", ("na bane", "Beej", "mitna", None, None, "beej na bane")),
                               line(2, "Tab gamle to pade rahenge, phir bhi thodi hi der mein poora chakkar ruk jaayega, aur koi kaam nahi karega.", ("ruk jaayega", "Chakkar ka teer", "bas dikhana", None, None, "chakkar ruk jaaye"))])
        k = film["kahani"]
        self.assertEqual(film["baaki"], [])
        i = next(i for i, a in enumerate(film["asks"]) if a.get("sab"))
        now = gk.ab(k.chalao(k.mila[i]["world"] + 0.2))
        self.assertFalse({"f1", "f2", "f4"} & set(now.haath))
        self.assertFalse([f for _, f, _ in gk.aage(k.model, now, ["f4"]) if f in ("f1", "f2", "f4")])
        worn = [r["a"] for r in film["nazar"] if any(m[1] == "ruka" for m in r["nishan"])]
        self.assertGreater(k.mila[i]["film"] - k.mila[i]["film_se"], 1)
        self.assertGreaterEqual(min(worn), k.mila[i]["film"] - 0.15)                      # "stopped" stands over a part from when it has stopped

    def test_without_a_thing_it_is_gone_and_nobody_is_shut(self):
        """"CO₂ ke bina yeh chakkar chal hi nahi sakta": over that line the ring of the round had gone on turning (11.7.2 d, 31 December 2026)."""
        bina = line(1, "Gamle ke bina yeh chakkar chal hi nahi sakta, aur chakkar ke bina na phal bante hain, na beej.", ("Gamle ke bina", "Gamla", "mitna", None, None, "aate gamle mit jaayein"), ("na phal bante", "Chakkar ka teer", "bas dikhana", None, None, "teer ruka, phal par ✕"))
        film = gf.banao(BAGH, [bina, line(2, "Gamla milta rahe to chakkar bina ruke chalta rehta hai.", ("chalta rehta", "Chakkar ka teer", "aana-jaana", "tokri", "tokri", "teer lagaataar ghoome"))])
        self.assertEqual([(a["kya"], a.get("bina"), a.get("haal")) for a in film["asks"]], [("band", "gamla@godaam", None), ("haal", None, "ruka"), ("kholo", None, None)])
        first = [r["nishan"] for r in film["nazar"] if r["n"] == 0]
        self.assertIn(["gamla@godaam", "nahi", "Gamla nahi"], first[0] + first[-1])
        self.assertFalse(any(m[1] == "band" for r in film["nazar"] for m in r["nishan"]))      # nothing in it is shut: a thing is not there
        self.assertIn(["f1", "ruka"], first[-1])
        self.assertFalse(any(m[1] == "nahi" for r in film["nazar"] if r["n"] == 1 and r["a"] > film["kahani"].when[1][0] + 1.5 for m in r["nishan"]))
        again = gf.banao(BAGH, [line(1, "Yeh bagh phir se dekho.", ("bagh", "Beej", "dikhna", None, None, "bagh"))], pehle=gf.banao(BAGH, [bina])["kahani"])
        self.assertEqual(again["kahani"].band(), [])                                     # the next shot is not told of its want
        do = gf.banao(BAGH, [line(1, "Beej nikalne wala na ho to kya hoga, yeh baad mein.", ("baad", "Beej", "dikhna", None, None, "beej")), bina])      # (in the notes the lines of several shots are told in one breath)
        self.assertEqual([m for r in do["nazar"][-1:] for m in r["nishan"] if m[1] == "nahi"], [["gamla@godaam", "nahi", "Gamla nahi"]])
        self.assertIsNone(gf._bina(MODEL, "phal"))                                       # what is made here has no store that could be empty

    def test_what_it_becomes_outside_is_not_here_but_it_goes_out(self):
        """"The arrow says sucrose, starch; the sugar that was earned goes this way": over a picture in which nothing moved (11.7.2 d)."""
        got = gf.maang(BAGH, MODEL, gf.Naam(BAGH, MODEL), line(1, "Neeche ka teer kehta hai achaar; bacha hua phal isi taraf jaata hai.", ("achaar", "Achaar", "aana-jaana", "chatai", "Achaar", "neeche ke teer par chale")))[0]
        self.assertEqual((got["kya"], got["cheez"], got["se"], got["tak"]), ("safar", "phal", ["@chatai"], ["@haat"]))
        got = gf.maang(BAGH, MODEL, gf.Naam(BAGH, MODEL), line(1, "Yahan se achaar jaata hai.", ("achaar", "Achaar", "aana-jaana", "kyari", "Achaar", "x")))[0]
        self.assertNotEqual(got["kya"], "safar")                                         # from there nothing leaves the round

    def test_what_stops_has_stopped_before_the_next_line_opens_it(self):
        """A store ran dry five seconds into the next line, and "it goes on and on" was said over a world that stood still (11.7.2 c)."""
        film = gf.banao(BAGH, [line(1, "Beej dobara na bane to socho kya hoga?", ("na bane", "Beej", "mitna", None, None, "beej na bane")), line(2, "Tab thodi der mein chakkar ruk jaayega.", ("ruk jaayega", "Chakkar ka teer", "bas dikhana", None, None, "chakkar ruk jaaye")),
                            line(3, "Beej bante rahein to chakkar bina ruke chalta rehta hai, har din.", ("Beej bante rahein", "Chakkar ka teer", "aana-jaana", "tokri", "tokri", "teer lagaataar ghoome"))], sec={1: 9.0})
        k = film["kahani"]
        for r in film["nazar"]:                                      # what is shut stays marked, also while the eye goes over to what the next line needs
            if k.mila[0]["film"] + .1 < r["a"] < k.when[2][0] - .5:
                self.assertIn("band", [m[1] for m in r["nishan"]])
        got = {a["n"]: k.mila[i]["film"] for i, a in enumerate(film["asks"]) if a["kya"] in ("haal", "kholo")}
        self.assertLess(got[1], k.when[2][0] + 0.2)
        self.assertLess(got[2], k.when[2][0] + 1.0)

    def test_a_turn_that_gives_many_is_over_with_the_last_of_them(self):
        """Eight things from one turn (three RuBP, three ADP, two phosphates): the next part was sent on with the first of them, and a turn was then "seen" that was only the rest of the one before."""
        k = self.k
        self.assertEqual([k.ek_ek[f] for f in ("f1", "f2")], [round(ghatna.bari_ka(6) * 5, 2), 0.0])
        self.assertLess(ghatna.bari_ka(8) * 7, 1.9)
        turns = [g for g in k.ghatna if g["f"] == "f1" and g["kya"] == "de"]
        gave = [e["t1"] for e in self.film["runs"]["r0"].kaam if e["k"] == "do" and e["f"] == "f1" and e["t1"] <= turns[0]["b"] + 0.15]
        self.assertEqual(len(gave), 6)
        self.assertEqual(len(turns), 2)                                                 # line 1 and line 4: a turn of its own for each


class TheHeadingsOtherPoints(unittest.TestCase):
    """The chain is point b-k1's; b-k2 speaks of the same garden, b-k3 of a town."""
    LINES = {"b1": ["Maali beej lagata hai.", "Paudha phal ban jaata hai.", "Phal haat tak jaate hain."], "b2": ["Shehar mein log phal khaate hain.", "Phal chatai se haat tak jaate hain.", "Shehar bada hai."]}
    POINT = {"b1": ["b-k1", "b-k1", "b-k1"], "b2": ["b-k3", "b-k2", "b-k3"]}
    GHAR = {"b1": ["Bagh", "Bagh", "Bagh"], "b2": ["Shehar", "Bagh", "Shehar"]}
    PAL = {"b1": [[{"shabd": "beej", "cheez": "Beej", "kriya": "mitna", "dikhe": "beej kharch"}], [{"shabd": "phal", "cheez": "Paudha", "kriya": "roop badalna", "tak": "phal", "dikhe": "phal bane"}], [{"shabd": "haat", "cheez": "Phal", "kriya": "aana-jaana", "se": "Chatai", "tak": "haat", "dikhe": "x"}]],
           "b2": [[{"shabd": "log", "cheez": "Log", "kriya": "dikhna", "dikhe": "x"}], [{"shabd": "haat", "cheez": "Phal", "kriya": "aana-jaana", "se": "Chatai", "tak": "haat", "dikhe": "x"}], [{"shabd": "Shehar", "cheez": "Shehar", "kriya": "dikhna", "dikhe": "x"}]]}

    def setUp(self):
        self.slip = {**copy.deepcopy(BAGH), "point": "b-k1"}
        self.soch = {"films": {f: {"lines": [{"n": n, "pal": p} for n, p in enumerate(rows, 1)]} for f, rows in self.PAL.items()}}
        self.md = "\n".join(f"== {f}: x\n" + "\n".join(f"{n}. [{self.POINT[f][n - 1]}] {t}" for n, t in enumerate(rows, 1)) + "\n" for f, rows in self.LINES.items())
        self.films = {f: {"lines": rows, "tags": {"lines": [{"n": n, "duniya": d} for n, d in enumerate(self.GHAR[f], 1)]}} for f, rows in self.LINES.items()}

    def stage(self, film, ghar):
        plan = {"khel": [{"id": "dhaara-1", "parchi": self.slip, **({"ghar": ghar} if ghar is not None else {})}], "nahi": [], "soch": self.soch, "lines_md": self.md}
        out = ds.on_stage({"duniya": [], "lines": [{"n": n, "duniya": d} for n, d in enumerate(self.GHAR[film], 1)]}, plan, [{"roman": t} for t in self.LINES[film]])
        return [r["duniya"] for r in out["lines"]], plan

    def test_the_place_of_the_chains_own_lines_is_found_in_the_form(self):
        self.assertEqual(ds.ghar(self.slip, self.films, self.soch, self.md), "Bagh")
        self.assertEqual(ds.ghar({**self.slip, "point": "b-k9"}, self.films, self.soch, self.md), "")

    def test_a_line_of_another_point_that_speaks_of_that_place_is_told_there(self):
        self.LINES = {**self.LINES, "b2": [self.LINES["b2"][0], self.LINES["b2"][1], "Aur bache phal se beej banta hai."]}
        self.POINT, self.GHAR = {**self.POINT, "b2": ["b-k3", "b-k2", "b-k2"]}, {**self.GHAR, "b2": ["Shehar", "Bagh", "Bagh"]}
        self.PAL = {**self.PAL, "b2": [*self.PAL["b2"][:2], [{"shabd": "beej", "cheez": "Beej", "kriya": "aana-jaana", "se": "Beej nikalne wala", "tak": "Beej ki tokri", "dikhe": "x"}]]}
        self.setUp()
        home, plan = self.stage("b2", "Bagh")
        self.assertEqual(home, ["Shehar", "Dhaara: Beej ka chakkar", "Dhaara: Beej ka chakkar"])
        self.assertEqual(plan["shots"]["Dhaara: Beej ka chakkar"]["points"], {"2": "b-k2", "3": "b-k2"})
        self.assertEqual(self.stage("b2", None)[0], ["Shehar", "Bagh", "Bagh"])           # a run of before, whose plan does not say the place: as it was
        self.assertEqual(self.stage("b1", "Bagh")[0], ["Dhaara: Beej ka chakkar"] * 3)

    def test_one_line_alone_does_not_open_the_world(self):
        self.assertEqual(self.stage("b2", "Bagh")[0], ["Shehar", "Bagh", "Shehar"])


class TheBooksFigureIsTheLivingWorld(unittest.TestCase):
    """The book's drawing of the round, whose lines stood on a row of boxes; its sum stands on a board too, and stays there."""
    LINES = {"b1": ["Maali beej lagata hai.", "Paudha phal ban jaata hai."],
             "b2": ["Figure mein beej tokri se nikle.", "Phir paudha phal banta hai.", "Phal chatai se haat tak jaate hain.", "Yeh haat door hai.", "Paanch aur ek, kul chhe.", "Chhe aur do, kul aath.", "Aath mein se teen gaye."]}
    GHAR = {"b1": ["Bagh"] * 2, "b2": ["Figure 3 ka chakkar"] * 4 + ["Hisaab"] * 3}
    HAAT = {"shabd": "haat", "cheez": "Phal", "kriya": "aana-jaana", "se": "Chatai", "tak": "haat", "dikhe": "x"}
    PAL = {"b1": [[{"shabd": "beej", "cheez": "Beej", "kriya": "mitna", "dikhe": "beej kharch"}], [{"shabd": "phal", "cheez": "Paudha", "kriya": "roop badalna", "tak": "phal", "dikhe": "phal bane"}]],
           "b2": [[{"shabd": "beej", "cheez": "Beej", "kriya": "mitna", "dikhe": "beej kharch"}], [{"shabd": "phal", "cheez": "Paudha", "kriya": "roop badalna", "tak": "phal", "dikhe": "phal bane"}], [HAAT], [{"shabd": "door", "cheez": "Sadak", "kriya": "dikhna", "dikhe": "x"}],
                  *[[{"shabd": "kul", "cheez": "Ginti ka board", "kriya": "ginna", "dikhe": "x"}]] * 3]}

    def setUp(self):
        self.slip = {**copy.deepcopy(BAGH), "point": "b-k1"}
        self.soch = {"films": {f: {"lines": [{"n": n, "pal": p} for n, p in enumerate(rows, 1)]} for f, rows in self.PAL.items()}}
        self.md = "\n".join(f"== {f}: x\n" + "\n".join(f"{n}. [{'b-k1' if f == 'b1' else 'b-k2'}] {t}" for n, t in enumerate(rows, 1)) + "\n" for f, rows in self.LINES.items())
        self.duniya = [{"naam": "Bagh", "scale": "roz"}, {"naam": "Figure 3 ka chakkar", "scale": "abstract"}, {"naam": "Hisaab", "scale": "abstract"}]
        self.films = {f: {"lines": rows, "tags": {"duniya": self.duniya, "lines": [{"n": n, "duniya": d} for n, d in enumerate(self.GHAR[f], 1)]}} for f, rows in self.LINES.items()}

    def test_the_board_that_draws_the_same_round_is_known_and_the_sum_is_not_taken(self):
        self.assertEqual(ds.naqshe(self.slip, self.films, self.soch, self.md), ["Figure 3 ka chakkar"])
        self.duniya[1]["scale"] = "roz"                                              # a painted place is no board
        self.assertEqual(ds.naqshe(self.slip, self.films, self.soch, self.md), [])
        self.assertEqual(ds.naqshe(self.slip, {}, None, ""), [])

    def test_its_lines_are_told_on_the_living_world_and_what_is_not_in_it_goes_along(self):
        plan = {"khel": [{"id": "dhaara-1", "parchi": self.slip, "ghar": "Bagh", "naqshe": ["Figure 3 ka chakkar"]}], "nahi": [], "soch": self.soch, "lines_md": self.md}
        out = ds.on_stage({"duniya": self.duniya, "lines": [{"n": n, "duniya": d} for n, d in enumerate(self.GHAR["b2"], 1)]}, plan, [{"roman": t} for t in self.LINES["b2"]])
        self.assertEqual([r["duniya"] for r in out["lines"]][:3] + [r["duniya"] for r in out["lines"]][4:], ["Dhaara: Beej ka chakkar"] * 3 + ["Hisaab"] * 3)

    def test_code_writes_no_boxes_for_the_lines_that_went(self):
        from bie.brain import soch_karo
        coded = {"karo": {"schema": "bie.karo/1", "duniya": {"Figure 3 ka chakkar": {}, "Hisaab": {}}, "lines": {"1": [], "5": []}}, "bane": {1, 5}, "baaki": {2: ["cannot"], 6: ["cannot"]}}
        got = soch_karo.bina(coded, [1, 2, 3], {"Hisaab", "Dhaara: Beej ka chakkar"})
        self.assertEqual((list(got["karo"]["duniya"]), list(got["karo"]["lines"]), got["bane"], list(got["baaki"])), (["Hisaab"], ["5"], {5}, [6]))
        self.assertEqual((soch_karo.bina({}, [1], set()), soch_karo.bina(coded, range(9), set())), ({}, {}))
        self.assertEqual(len(coded["karo"]["lines"]), 2)

    def test_a_world_is_found_again_as_the_lines_told_elsewhere_left_it(self):
        from bie.brain import soch_karo
        gaya = {"badlo": "kheenchav", "maan": {"dikhe": 0}, "shabd": "Ab"}
        coded = {"karo": {"schema": "bie.karo/1", "duniya": {"Hisaab": {"cheezein": [{"naam": "kheenchav"}, {"naam": "patti"}]}, "Doosra": {"cheezein": [{"naam": "gola"}]}},
                          "lines": {"1": [{"badlo": "patti", "maan": {"dikhe": 1}, "shabd": "patti"}], "2": [gaya], "3": [{"badlo": "gola", "maan": {"dikhe": 1}, "shabd": "gola"}], "4": [{"badlo": "patti", "maan": {"dikhe": .4}, "shabd": "halki"}],
                                    "5": [{"badlo": "patti", "maan": {"dikhe": 0}, "shabd": "gayi"}]}}, "bane": {1, 2, 3, 4, 5}, "baaki": {}}
        kahan, texts = {1: "Hisaab", 2: "Manch: Gend", 3: "Doosra", 4: "Hisaab", 5: "Hisaab"}, ["Yeh patti dekho.", "Ab gend upar jaati hai.", "Ek gola aata hai.", "Phir patti halki hui.", "Patti gayi."]
        got = soch_karo.bina(coded, [2], {"Hisaab", "Doosra"}, kahan, texts)["karo"]["lines"]
        self.assertEqual(got["4"], [{"badlo": "kheenchav", "maan": {"dikhe": 0}, "shabd": "Phir"}, *coded["karo"]["lines"]["4"]])      # line 2 took the pull away while the stage was shown: the board comes back without it
        self.assertEqual((sorted(got), got["3"], got["5"]), (["1", "3", "4", "5"], coded["karo"]["lines"]["3"], coded["karo"]["lines"]["5"]))
        self.assertEqual(soch_karo.bina(coded, [2], {"Hisaab", "Doosra"})["karo"]["lines"]["4"], coded["karo"]["lines"]["4"])


if __name__ == "__main__":
    unittest.main()
