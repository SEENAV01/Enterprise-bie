"""The shelf of a book's living worlds (bie/brain/duniya_almaari.py), and what the first heading that went back into an earlier one's world showed of the telling: a whole round, a thing's hands as a place, what is listed, what is written of a part.
The worlds are our own light meter and its wire (tests/test_ghatna_kahani.py); no lesson of BIE's stands here."""
import copy
import json
import unittest

from bie.brain import dhaara_shot, duniya_almaari as da
from bie.brain import ghatna_film as gf
from bie.brain import ghatna_kahani as gk
from bie.brain.saancha import ghatna
from tests.test_ghatna_kahani import NAKSHA, PARCHI, line

MODEL = ghatna.se_parchi(PARCHI)
SHELF = {"duniyaen": [{"kitaab": "Bijli ki kitaab", "h": "2.9", "run": "purani"}, {"kitaab": "Bijli ki kitaab", "h": "2.10.1", "run": "nayi"}, {"kitaab": "Doosri kitaab", "h": "1.1", "run": "aur"}]}
MEZ = {"naam": "Mez par meter", "scale": "roz", "jagahen": ["Photocell", "Harkara", "Ammeter", "Plate", "Collector (jaal)", "Taar", "electron"]}
CHAL = [line(1, "Pichhli baar ka meter yaad karo, uski plate par roshni padti hai.", ("roshni", "Roshni", "aana-jaana", None, "Photocell", "roshni photocell par gire")),
        line(2, "Plate ka electron collector tak jaata hai, aur wahan ruk jaata hai.", ("collector", "Electron", "aana-jaana", "Plate", "Collector", "electron collector par aaye")),
        line(3, "Phir Harkara use taar tak le aata hai, aur chhod deta hai.", ("taar", "Electron", "aana-jaana", "Collector", "Taar", "electron taar tak aaye")),
        line(4, "Aur Ammeter use wapas plate mein pahuncha deta hai.", ("wapas plate", "Electron", "aana-jaana", "Taar", "Plate", "electron plate tak aaye"))]


def film(*lines):
    return gf.banao(PARCHI, list(lines))


def asks(f, n):
    return [a for a in f["asks"] if a["n"] == n - 1]


class TheShelf(unittest.TestCase):
    def test_only_the_headings_before_it_in_the_same_book_the_nearest_first(self):
        self.assertEqual([r["h"] for r in da.pehle("NEET + Bijli ki kitaab, Chapter 2", "2.11", SHELF)], ["2.10.1", "2.9"])      # 2.10 comes after 2.9
        self.assertEqual([r["h"] for r in da.pehle("Bijli ki kitaab", "2.10", SHELF)], ["2.9"])
        self.assertEqual(da.pehle("Koi aur kitaab", "9.9", SHELF), [])
        self.assertEqual(da.pehle("Bijli ki kitaab", None, SHELF), [])

    def test_the_shelf_in_the_repository_is_a_shelf(self):
        rows = json.loads(da.FILE.read_text(encoding="utf-8"))["duniyaen"]
        self.assertTrue(all(r["kitaab"] and da.kram(r["h"]) and r["run"].startswith("vm-") for r in rows))

    def test_a_run_that_cannot_be_read_gives_nothing(self):
        seen = []

        def read(base, name):
            seen.append(base)
            raise OSError("not there")
        self.assertEqual(da.lao("Bijli ki kitaab", "3.1", "https://x/runs/aaj", read, read, SHELF), [])
        self.assertEqual({b.rsplit("/", 1)[0] for b in seen}, {"https://x/runs"})      # they lie beside this heading's own run, and nowhere else

    def test_the_very_place_and_not_one_like_it(self):
        self.assertTrue(da.isi_jagah(MEZ, PARCHI))
        self.assertFalse(da.isi_jagah({**MEZ, "jagahen": ["Photocell", "Ammeter ki khaali jagah", "Harkara", "Plate"]}, PARCHI))      # there the ammeter is said to be missing: a world that has one would show what is false
        self.assertFalse(da.isi_jagah({**MEZ, "jagahen": ["Photocell", "deewar", "khidki"]}, PARCHI))
        self.assertFalse(da.isi_jagah({"naam": "Khaali"}, PARCHI))
        self.assertTrue(da.isi_jagah({**MEZ, "jagahen": ["Photocell", "Harkara (chalta)", "Ammeter", "Battery ki khaali jagah"]}, PARCHI))      # what is said to be missing there is missing in the world too
        self.assertFalse(da.isi_jagah({**MEZ, "scale": "abstract"}, PARCHI))                          # a drawing about the place is not the place
        self.assertFalse(da.isi_jagah({**MEZ, "jagahen": ["Photocell", "pahunchane wali kadi", "deewar", "khidki"]}, PARCHI))
        self.assertTrue(da.isi_jagah({**MEZ, "jagahen": ["Photocell", "pahunchane wali kadi", "Ammeter", "khidki"]}, PARCHI, {"pahunchane wali kadi": "f2"}))


class GoneBackInto(unittest.TestCase):
    def go(self, world=MEZ, lines=CHAL, raasta={}, **khel):
        md = "== g1: Meter (4 lines) ==\n" + "\n".join(f"{x['n']}. [p9] {x['bol']}" for x in lines)
        plan = {"khel": [{"id": "h2-9-dhaara-1", "parchi": PARCHI, "world": NAKSHA, "tasveer": None, "ghar": "", "naqshe": [], "pehle": "2.9", **khel}], "nahi": [],
                "soch": {"films": {"g1": {"lines": [{"n": x["n"], "pal": x["pal"]} for x in lines]}}}, "lines_md": md}
        chhaya = {"duniya": [copy.deepcopy(world)], "lines": [{"n": x["n"], "duniya": world["naam"], "kriya": "dikhna", "raasta": raasta.get(x["n"], "")} for x in lines]}
        return dhaara_shot.on_stage(chhaya, plan, [{"roman": x["bol"]} for x in lines]), plan

    def test_its_lines_are_told_on_the_world_of_the_heading_before(self):
        """11.6.2 speaks of the Z scheme of 11.6 on thirty-nine lines, and had it painted once more (31 December 2026)."""
        out, plan = self.go()
        self.assertEqual({r["duniya"] for r in out["lines"]}, {dhaara_shot.DUNIYA + PARCHI["naam"]})
        self.assertEqual((plan["khel"][0]["gharon"], plan["baaki"]), (["Mez par meter"], []))
        self.assertIn("h2-9-dhaara-1", dhaara_shot.likho(plan))

    def test_a_second_name_for_the_place_of_its_own_world(self):
        """11.6.2 called the place of its round "Cyclic figure" in one film and "Stroma lamellae ki membrane" in the next; the second was painted beside the living world, and told as a painting."""
        out, plan = self.go(pehle=None, ghar="Meter ka chitra")
        self.assertEqual([x["ghar"] for x in da.zinda(plan["khel"])], ["Meter ka chitra", "Mez par meter"])      # both names stand on its picture
        self.assertEqual({r["duniya"] for r in out["lines"]}, {dhaara_shot.DUNIYA + PARCHI["naam"]})

    def test_where_nothing_is_nothing_is_wanting(self):
        far = lambda tak: film(line(1, "Electron taar se aage jaata hi nahi, wahan kuch hai hi nahi.", ("aage jaata", "Electron", "aana-jaana", "Taar", tak, "electron taar par rahe")))["asks"][0].get("kami")
        self.assertIn("nothing of this world", far("battery"))
        self.assertIsNone(far("battery ki khaali jagah"))

    def test_a_place_that_lacks_one_of_its_parts_keeps_its_own_picture(self):
        out, plan = self.go({**MEZ, "jagahen": [*MEZ["jagahen"][:2], "Ammeter ki khaali jagah", "Plate"]})
        self.assertEqual({r["duniya"] for r in out["lines"]}, {"Mez par meter"})
        self.assertNotIn("gharon", plan["khel"][0])

    def test_its_places_bear_this_headings_names_on_its_picture_too(self):
        _, plan = self.go()
        row = da.zinda(plan["khel"])[0]
        self.assertEqual((row["ghar"], row["world"]["at"]["Collector (jaal)"]), ("Mez par meter", NAKSHA["at"]["Collector"]))
        self.assertEqual(row["world"]["at"]["electron"], NAKSHA["at"]["Plate"])                       # a thing lies where it lies
        self.assertNotIn("Collector (jaal)", NAKSHA["at"])                                          # and the world's own map is left as it was
        self.assertEqual(da.zinda([{"id": "a", "ghar": "Ghar", "world": None}]), [{"id": "a", "ghar": "Ghar", "world": None}])


DEEWAR = {"naam": "Deewar par do tasveerein", "scale": "roz", "jagahen": ["Photocell", "Ammeter ki khaali jagah", "ghadi"]}
YAHAN = [line(1, "Baayein ghadi dekho, uska kaanta chalta hai.", ("kaanta", "Ghadi", "ghoomna", None, None, "ghadi ka kaanta ghoome")),
         line(2, "Daayein raasta gol hai: Plate se collector, phir taar, phir wapas Plate.", ("gol", "Electron", "aana-jaana", "Plate", "Plate", "electron ghoom kar plate par")),
         line(3, "Harkara use collector se taar tak laata hai.", ("taar tak", "Electron", "aana-jaana", "Collector", "Taar", "electron taar tak aaye")),
         line(4, "Ab phir ghadi dekho, uska kaanta ruk gaya.", ("ruk gaya", "Ghadi", "rukna", None, None, "ghadi ka kaanta thehre"))]


class ARoundToldElsewhere(unittest.TestCase):
    """"Gol raaste mein electron wapas P 700 par aata hai" stood in a place called "Dono raaste", and was told in the world of the straight way (11.6.2, 31 December 2026)."""
    def test_what_is_a_round_and_what_is_not(self):
        row = lambda way: {"raasta": way}
        self.assertEqual(len(dhaara_shot.chakkar(row("Plate → taar → Plate (metal)"), [])), 3)
        self.assertTrue(dhaara_shot.chakkar({}, [{"se": "Plate", "tak": "Plate, do chakkar"}]))
        self.assertFalse(dhaara_shot.chakkar(row("Plate (pehla meter) → taar → Plate (doosra meter)"), []))                     # another of the same name is no coming back
        self.assertFalse(dhaara_shot.chakkar(row("Plate → taar"), [{"se": "Plate"}, {"tak": "Taar"}]))
        self.assertFalse(dhaara_shot.chakkar(row("Plate"), []))

    def go(self, **more):
        return GoneBackInto.go(self, DEEWAR, YAHAN, **more)

    def test_it_goes_to_the_world_that_goes_round_and_what_is_wholly_seen_there_goes_along(self):
        out, plan = self.go()
        there = dhaara_shot.DUNIYA + PARCHI["naam"]
        self.assertEqual([r["duniya"] == there for r in out["lines"]], [False, True, True, False])
        self.assertEqual((list(plan["shots"][there]["lines"]), plan["baaki"]), (["2", "3"], []))
        self.assertNotIn("gharon", plan["khel"][0])                                               # the place itself keeps its own picture,
        self.assertEqual(da.liye_gaye(plan), plan["khel"])                                        # and the world that two of its lines went to is not put away
        self.assertEqual(da.liye_gaye({"khel": plan["khel"], "shots": {}}), [])

    def test_a_stop_that_the_world_does_not_have_keeps_it_where_it_was(self):
        out, _ = self.go(raasta={2: "Plate → battery → Plate"})
        self.assertEqual({r["duniya"] for r in out["lines"]}, {DEEWAR["naam"]})


GHOOMA = line(5, "Electron ne ek gol chakkar poora kiya: Plate se collector, phir taar, phir wapas Plate.", ("gol chakkar", "Electron", "aana-jaana", "Plate", "Plate", "electron poora chakkar lagaye"))


class AWholeRound(unittest.TestCase):
    def test_each_part_has_its_turn_on_the_word_that_names_where_it_brings_it(self):
        """"P 700 se acceptor, phir kadi, phir wapas P 700" stood still for seven seconds: whence and whither are one place, and the way between them was thrown away (11.6.2, 31 December 2026)."""
        f = film(*CHAL, GHOOMA)
        k, mine = f["kahani"], asks(f, 5)
        self.assertEqual([(a["badal"], a["shabd"]) for a in mine], [("f1", "collector"), ("f2", "taar"), ("f3", "wapas Plate")])
        turns = [g for g in k.ghatna if g["n"] == 4 and g["kya"] == "de"]
        self.assertEqual([g["f"] for g in turns], ["f1", "f2", "f3"])
        a, b = k.when[4]
        self.assertGreaterEqual(turns[0]["a"] - k.shuru, a - 0.05)
        self.assertLessEqual(turns[-1]["b"] - k.shuru, b + 0.35)                                       # it is home when the line has said so
        self.assertEqual([x for x in gk.teen_pal(f)["kami"] if x.startswith("line 5,")], [])

    def test_a_round_whose_stops_are_not_named_is_gone_round_all_the_same(self):
        """"Electron PS I se ghoom kar wahin lautta hai" moved one electron over the last third of its way (11.7.2, film e, line 9)."""
        gol = line(1, "Is raaste mein electron Plate se ghoom kar wahin lautta hai, aur kahin nahi rukta.", ("ghoom kar", "Electron", "aana-jaana", "Plate", "Plate", "electron Plate se ghoom kar wahin laute"))
        f = film(gol)
        self.assertEqual([(a.get("phera"), a.get("badal")) for a in f["asks"]], [(0, "f1"), (1, "f2"), (2, "f3")])
        self.assertEqual(len(f["mila"]), 3)
        self.assertLessEqual(max(m["film"] for m in f["mila"].values()), f["lines"][0]["b"] + 0.45)      # and it is home in the silence after the line at the latest
        two = film(gol, line(2, "Isi ghoomne se is raaste ka naam pada.", ("ghoomne", "Electron", "aana-jaana", "Plate", "Plate", "electron phir ghoome")))
        self.assertEqual([a.get("chale") for a in asks(two, 2)], [True])                             # told of again at once: the ring

    def test_what_happens_after_it_happens_on_its_own_word(self):
        """The form gave one moment two events: "electron PS I se ghoom kar wahin laute; sirf ATP bane"."""
        p = gf.gk.ek_ling(PARCHI)
        n = gf.Naam(p, MODEL)
        said = {"bol": "Electron ghoom kar laut aata hai, aur Electron banta hai.", "pal": []}
        got = gf._baad_mein(MODEL, n, {"shabd": "ghoom kar", "dikhe": "electron laute; electron bane"}, said, {"shabd": "ghoom kar", "gol": True})
        self.assertEqual(got, [])                                                                    # three parts give it on: none of them is the one that makes it
        self.assertEqual(gf._baad_mein(MODEL, n, {"shabd": "ghoom kar", "dikhe": "electron laute; ATP bane"}, said, {}), [])

    def test_told_of_again_at_once_the_ring_goes_round(self):
        f = film(*CHAL, GHOOMA, line(6, "Isi gol chakkar ki wajah se ise chakkar wala current kehte hain, aur kuchh nahi.", ("gol chakkar ki wajah", "Electron", "aana-jaana", "Plate", "Plate", "electron ek chakkar aur")))
        self.assertEqual([(a["kya"], a.get("chale")) for a in asks(f, 6)], [("dekho", True)])
        self.assertFalse([g for g in f["kahani"].ghatna if g["n"] == 5])

    def test_a_world_in_which_nothing_comes_round_does_not_pretend(self):
        seedha = copy.deepcopy(PARCHI)
        seedha["hisse"][2]["deta"] = {"e⁻@zameen": 1}
        seedha["jagah"]["zameen"] = {"naam": "Zameen", "kahan": "Zameen", "hai": {"e⁻": 0}}
        got = gf.maang(seedha, ghatna.se_parchi(seedha), gf.Naam(seedha, ghatna.se_parchi(seedha)), line(1, "Electron Collector se ghoom kar wahin lautta hai.", ("ghoom kar", "Electron", "aana-jaana", "Collector", "Collector", "electron wahin laute")))
        self.assertIn("nothing goes round", got[0]["kami"])

    def test_a_way_that_cannot_be_gone_just_now_is_gone_by_the_ring(self):
        f = film(line(1, "Yeh photocell hai, jiski plate par abhi roshni nahi hai.", ("photocell", "Photocell", "chamakna", None, None, "photocell chamke")))
        k = f["kahani"]
        ask = {"kya": "safar", "cheez": "e⁻", "se": ["@patti"], "tak": ["f3"], "n": 0, "kab": 1.0, "ant": 4.0}
        self.assertEqual(k.ring(ask), ["e⁻@patti", "f1", "e⁻@jaal", "f2", "e⁻@taar", "f3"])
        self.assertEqual(k.ring({**ask, "kai": 3}), [])


class WhatTheFormCallsIt(unittest.TestCase):
    """The slip of 11.6.2 wrote "Cytochrome", its lines said "kadi": the ways that the form lays down say which part that is (31 December 2026)."""
    def test_a_name_between_two_that_are_known_is_the_one_part_between_them(self):
        p = gf.gk.ek_ling(PARCHI)
        seekha = lambda *ways: gf.raaste_se(p, MODEL, [w.split(" → ") for w in ways])
        self.assertEqual(seekha("Photocell → pahunchane wali kadi → Ammeter"), {"pahunchane wali kadi": "f2"})
        self.assertEqual(seekha("Plate → pahunchane wali kadi → Plate", "Dibba → tokri → Ammeter", "Photocell → Harkara → Ammeter"), {})      # three parts between; a neighbour that is nothing here; a name that is known
        self.assertEqual(seekha("Photocell → woh kadi → Ammeter", "Harkara → woh kadi → Plate"), {})                                       # two ways say two things

    def test_the_lines_find_that_part_under_that_name(self):
        line_ = [line(1, "Electron kadi tak pahunchta hai.", ("kadi tak", "Electron", "aana-jaana", "Collector", "pahunchane wali kadi", "electron kadi mein aaye"))]
        self.assertTrue(any(a.get("kami") or a["kya"] == "dekho" for a in gf.banao(PARCHI, line_)["asks"]))
        self.assertIn("f2", [q for a in gf.banao(PARCHI, line_, seekha={"pahunchane wali kadi": "f2"})["asks"] for q in a["dekho"]])

    def test_one_that_lies_in_a_place_is_shown_in_that_place(self):
        f = film(line(1, "Ab ek electron ko pakad kar chalte hain.", ("ek electron", "Electron", "chamakna", None, None, "Plate mein ek electron chamke, camera uske paas")))
        self.assertEqual([a["dekho"] for a in f["asks"]], [["@patti"]])

    def test_what_a_word_denies_is_struck_out_each_by_its_name(self):
        f = film(line(1, "Aage woh battery mili hi nahi, kyunki yahan battery hai hi nahi.", ("battery hai hi nahi", "Battery", "bas dikhana", None, None, "khaali jagah par ✕")),
                 line(2, "Aur bana kuch nahi: na NADPH, na O₂.", ("na NADPH, na O₂", "NADPH", "dikhna", None, None, "NADPH aur O₂ ki jagah par ✕")))
        self.assertEqual([[(n, k) for n, k, _ in items] for items, *_ in f["soochi"]], [[("Battery", -1)], [("NADPH", -1), ("O₂", -1)]])

    def test_light_said_of_what_is_not_here_falls_on_nothing_else(self):
        """"PS II ka centre lagbhag 680 nm ki roshni chahta hai" had the light fall on PS I (11.6.2, line 24)."""
        roshni = lambda see: [a["kya"] for a in film(line(1, "Doosra meter laal roshni chahta hai, aur jaag jaata hai.", ("Doosra meter", "Doosra dibba", "chamakna", None, None, "doosra dibba chamke"), ("laal roshni", "Roshni", "aana-jaana", None, None, see)))["asks"]]
        self.assertEqual(roshni("laal roshni aaye, doosra dibba jaage"), ["nahi", "nahi"])
        self.assertEqual(roshni("laal roshni aaye"), ["nahi", "roshni"])
        self.assertEqual(roshni("roshni lehar ban kar chale"), ["nahi", "nahi"])                      # a beam has no waves


class WhatComesOfItOutside(unittest.TestCase):
    """"Chhe turns milkar ek glucose banate hain", "do triose ke chhe moti ek glucose mein": the glucose is made in no world of that heading, and its lines had an empty picture (11.7.2, films c, d and e, 31 December 2026)."""
    def go(self, bol, *pal):
        return [[(n, k) for n, k, *_ in items] for items, *_ in film(line(1, bol, *pal))["soochi"]]

    def test_what_the_slip_calls_otherwise_is_drawn_as_what_it_is(self):
        """"Triose phosphate" stood on the card as two words: the kit has it as G3P."""
        p = {**PARCHI, "cheez": {**PARCHI["cheez"], "G3P": {"naam": "triose phosphate", "nishan": "triose", "rang": "orange"}}, "jagah": {**PARCHI["jagah"], "mez": {"naam": "Mez", "kahan": "Mez", "hai": {"G3P": 2}}}}
        f = gf.banao(p, [line(1, "Do triose phosphate milkar ek Glucose jitne hain.", ("ek Glucose", "Triose phosphate", "judna", None, None, "do triose ke chhe moti ek Glucose mein"))])
        self.assertEqual([[x[0], x[1], *x[3:]] for x in f["soochi"][0][0]], [["Triose phosphate", 2, "G3P"], ["→", None], ["Glucose", 1]])
        world = {**NAKSHA, "at": {**NAKSHA["at"], "Mez": [50, 50]}, "areas": {**NAKSHA["areas"], "Mez": next(iter(NAKSHA["areas"].values()))}}
        self.assertEqual(gf._khel(p, f, world)["saath"], ["G3P", "Glucose", "→"])                   # their molecules are given to the page

    def test_a_molecule_that_no_part_here_makes_stands_on_the_card(self):
        self.assertEqual(self.go("Aakhir mein ek Glucose banta hai.", ("ek Glucose", "Glucose", "dikhna", None, None, "chhe ghumaav ke baad ek Glucose")), [[("Glucose", 1)]])
        self.assertEqual(self.go("Kya ab Glucose banega?", ("Glucose", "Glucose", "dikhna", None, None, "Glucose chamke")), [])                # what is asked is not shown,
        self.assertEqual(self.go("Glucose ki jagah abhi khaali hai.", ("Glucose", "Glucose", "chamakna", None, None, "Glucose ki khaali jagah chamke")), [])
        self.assertEqual(self.go("Ise Glucose kehte hain.", ("Glucose", "Glucose", "dikhna", None, None, "bade shabd: GLUCOSE")), [])           # and a word that is written large is a word

    def test_what_it_is_made_of_comes_before_it(self):
        self.assertEqual(self.go("Do Pyruvate se ek Glucose ban sakta hai.", ("ek Glucose", "Pyruvate", "judna", None, None, "do Pyruvate judkar ek Glucose bane")), [[("Pyruvate", 2), ("→", None), ("Glucose", 1)]])
        self.assertEqual(self.go("ADP aur phosphate se ATP banta hai.", ("ATP", "ADP", "judna", None, None, "ADP aur Pᵢ judkar ATP bane")), [[("ADP", None), ("+", None), ("Pᵢ", None), ("→", None), ("ATP", None)]])
        times = [t for *_, t in film(line(1, "ATP tab banta hai jab ADP aur Pᵢ judein.", ("ATP", "ADP", "judna", None, None, "ADP aur Pᵢ judkar ATP bane")))["soochi"][0][0]]
        self.assertEqual(times, sorted(times))                                                       # whatever the voice says first

    def test_not_six_of_it_is_not_none_of_it(self):
        self.assertEqual(self.go("Chhe Glucose nahi, ek hi Glucose banta hai.", ("Chhe Glucose nahi", "Glucose", "mitna", None, None, "chhe Glucose ki soch ✕ se toote"), ("ek hi Glucose", "Glucose", "dikhna", None, None, "ek Glucose")),
                         [[("6 Glucose", -1), ("Glucose", 1)]])


class WhereTheQuestionStands(unittest.TestCase):
    """"Yahi ek baat ek badi paheli khadi kar deti hai": the form set its question mark on the empty place of the RuBP, and the picture stood still beside it (11.7.2, film a, line 5)."""
    def kahan(self, see):
        p = gf.gk.ek_ling(PARCHI)
        return gf._prashn(gf.Naam(p, MODEL), MODEL, see)

    def test_at_the_place_that_is_asked_about(self):
        self.assertEqual(self.kahan("Collector ki khaali jagah par bada ? ubhre"), "@jaal")
        self.assertEqual(self.kahan("Collector khaali, us par bada '?'"), "@jaal")
        self.assertEqual(self.kahan("Photocell aur Ammeter ke beech '?'"), "f2")                    # what lies between the two
        self.assertEqual(self.kahan("aage ka raasta dhundhla ?"), "")
        self.assertEqual(self.kahan("battery par ?"), "")

    def test_it_stands_there_from_its_word_till_its_line_is_over(self):
        f = film(line(1, "Ab yahi baat ek paheli hai, dhyan se dekho.", ("paheli", "Sawaal ka nishaan", "dikhna", None, None, "Collector ki khaali jagah par bada ? ubhre")), line(2, "Plate par roshni padti hai.", ("roshni", "Roshni", "aana-jaana", None, "Photocell", "roshni gire")))
        (where, a, b), = f["prashn"]
        self.assertEqual(where, "@jaal")
        self.assertTrue(f["lines"][0]["a"] < a < f["lines"][0]["b"] < b, (a, b, f["lines"][0]))
        self.assertIn("prashn", gf.for_player({"parchi": PARCHI, "world": NAKSHA, "point": "g1", "pal": [f["lines"][0].get("pal") or []]}, [{"text": "Ab yahi baat ek paheli hai.", "dur": 3.0}])["film"])


class WhatIsListed(unittest.TestCase):
    def kya(self, tak, bol="x", yahan=None):
        return gf.soochi({"tak": tak}, bol, yahan or {})

    def test_what_is_a_list_and_what_is_not(self):
        self.assertEqual(self.kya("2: ATP aur NADPH"), [("ATP", None), ("NADPH", None)])
        self.assertEqual(self.kya("5: x, t, v₀, v aur a"), [("x", None), ("t", None), ("v₀", None), ("v", None), ("a", None)])
        self.assertEqual(self.kya("ATP 3, NADPH 2"), [("ATP", 3), ("NADPH", 2)])
        self.assertEqual(self.kya("0 NADPH"), [("NADPH", 0)])
        self.assertEqual(self.kya("3 cheezein", "ATP, NADPH aur O₂ teeno bante hain."), [("ATP", None), ("NADPH", None), ("O₂", None)])
        for tak in ("6 moti", "5 + 5 + 5", "3 = 3", "₹15", "2 photon PS II par", "3: ATP aur NADPH", ""):
            self.assertEqual(self.kya(tak), [], tak)
        self.assertEqual(self.kya("1 electron aur 1 photon", yahan={"e⁻": ["electron"], "photon": ["photon"]}), [])      # this world has them, and shows them itself

    def test_each_comes_on_its_own_word_and_one_line_has_one_card(self):
        """"Toh is raaste mein do cheezein banti hain: ATP aur NADPH" was said over a picture on which nothing stirred; and of "na PS II hai, na NADP⁺" nothing at all was seen."""
        f = film(*CHAL, line(5, "Aur yeh bhi dekho ki is meter mein kya nahi hai: na battery hai, na bulb.", ("na battery", "Battery", "dikhna", None, None, "battery ki khaali jagah par ✕"), ("na bulb", "Bulb", "dikhna", None, None, "bulb ki khaali jagah par ✕")))
        self.assertEqual([[(n, k) for n, k, _ in items] for items, *_ in f["soochi"]], [[("Battery", -1), ("Bulb", -1)]])
        items, till, since = f["soochi"][0]
        self.assertLess(items[0][2], items[1][2])
        self.assertLessEqual(since, items[0][2])
        self.assertEqual(f["baaki"], [])
        self.assertIs(dhaara_shot.dikhta(f)[4], True)
        self.assertEqual(gf._khel(PARCHI, f, NAKSHA)["saath"], ["Battery", "Bulb"])

    def test_what_is_written_of_a_part_stands_with_that_part(self):
        """A card said "kaam mein 1" while PS I stood outlined, which is the second (11.6.2, line 22): each part bears its own."""
        f = film(*CHAL, line(5, "Naam se nahi, kaam ke kram se dekho, Ammeter doosre number par aata hai.", ("doosre number", "Ammeter", "dikhna", None, None, "Photocell par label: kaam mein 1; Ammeter par label: kaam mein 2")))
        self.assertEqual([(i, w) for i, w, *_ in f["par"]], [("f1", "kaam mein 1"), ("f3", "kaam mein 2")])
        self.assertEqual([c for c in f["shabd"] if "kaam mein" in c[2]], [])
        self.assertLessEqual({"f1", "f3"}, set(asks(f, 5)[0]["dekho"]))

    def test_where_a_word_is_to_stand_is_not_read_out(self):
        f = film(*CHAL, line(5, "Isliye ise chakkar wala current kehte hain, aur yahi iska asli naam hai.", ("chakkar wala", "Electron", "dikhna", None, None, "bade shabd: CYCLIC, gol teer ke beech")))
        self.assertEqual([c[2] for c in f["shabd"]], ["CYCLIC"])


class WhoIsMeant(unittest.TestCase):
    def setUp(self):
        self.naam = gf.Naam(PARCHI, MODEL)

    def test_two_named_together_are_both(self):
        self.assertEqual(self.naam.kaun("Photocell aur Ammeter"), {"f1", "f3"})
        self.assertEqual(self.naam.kaun("Collector aur Taar"), {"@jaal", "@taar"})

    def test_into_a_things_hands_is_to_the_part_that_joins_the_two(self):
        ghar = copy.deepcopy(PARCHI)
        ghar["cheez"]["ion"] = {"nishan": "M⁺", "naam": "ion"}
        ghar["jagah"]["ghol"] = {"naam": "Ghol", "kahan": "Ghol", "hai": {"ion": 2, "dhaatu": 0}}
        ghar["cheez"]["dhaatu"] = {"nishan": "M", "naam": "dhaatu"}
        ghar["hisse"].append({"naam": "Jamaane wala", "kahan": "Jamaane wala", "leta": {"e⁻@taar": 1, "ion@ghol": 1}, "deta": {"dhaatu@ghol": 1}, "srot": "ours"})
        model = ghatna.se_parchi(ghar)
        got = gf.maang(ghar, model, gf.Naam(ghar, model), line(1, "Aakhir mein electron ion ke haath mein pahunchta hai.", ("ion ke haath", "Electron", "aana-jaana", "Taar", "Ion", "electron ion tak pahunche")))
        self.assertEqual((got[0]["kya"], got[0]["tak"]), ("safar", ["f4"]))

    def test_what_both_do_each_does(self):
        do = copy.deepcopy(PARCHI)
        do["hisse"][2]["leta"] = {"photon@dhoop": 1, "e⁻@taar": 1}
        model = ghatna.se_parchi(do)
        names = gf.Naam(do, model)
        got = gf.maang(do, model, names, line(1, "Dono apna ek-ek electron chhod dete hain.", ("chhod dete", "Electron", "aana-jaana", "Photocell aur Ammeter", "hawa", "dono se ek-ek electron nikle")))
        self.assertEqual([(a["kya"], a["badal"]) for a in got], [("haal", "f1"), ("haal", "f3")])
        got = gf.maang(do, model, names, line(1, "Roshni do jagah dhakka deti hai.", ("do jagah", "Roshni", "aana-jaana", None, "Photocell aur Ammeter", "do kiranen"), ("dhakka", "Electron", "aana-jaana", None, "upar wali jagah", "dono jagah electron upar uchhle")))
        self.assertEqual([(a["kya"], a["hissa"]) for a in got if a["kya"] == "josh"], [("josh", "f1"), ("josh", "f3")])


if __name__ == "__main__":
    unittest.main()
