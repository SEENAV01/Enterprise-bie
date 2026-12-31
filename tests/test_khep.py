"""Things that go from one place to another when the lines say so (bie/brain/khep.py, bie/brain/khel/ghatna_khep.js). "Shaam ko poonji wapas thaili mein rakh leta hai" had a ring round a heap (11.7.2, 31 December 2026). The post office and the piggy bank are our own."""
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from bie.brain import chitra_suchi as cs  # noqa: E402
from bie.brain import ghatna_film as gf  # noqa: E402
from bie.brain import khep  # noqa: E402

GULLAK = {"naam": "Gullak", "scale": "roz", "jagahen": ["gullak", "mummy ka purse", "dukaan", "mez"], "misaal_ka_mel": "bachat = jama starch (raat ke liye); jeb-kharch = aaj ki sugar"}
KOSH = [{"naam": "Bachat ke sikke", "asli_shakal": "sikkon ka dher", "rang": "neela ghera"}, {"naam": "Jeb-kharch", "asli_shakal": "ek sikka", "rang": "laal ghera"}, {"naam": "Dukaan ki rasid", "asli_shakal": "chhota kaagaz"}]
DAAK = {"naam": "Daakghar", "scale": "roz", "jagahen": ["laal dabba", "daakghar", "gaon"]}


def pal(shabd, cheez, kriya, dikhe="", se=None, tak=None):
    return {"shabd": shabd, "cheez": cheez, "kriya": kriya, "dikhe": dikhe, "se": se, "tak": tak}


ROZ = [{"n": 1, "bol": "Roz purse se bachat gullak mein jaati hai, aur mahine ke ant mein wapas purse mein.", "pal": [pal("bachat gullak mein", "Bachat ke sikke", "aana-jaana", "sikke gullak mein", "mummy ka purse", "gullak"), pal("wapas purse", "Bachat ke sikke", "aana-jaana", "sikke wapas", "mez", "mummy ka purse")]},
       {"n": 2, "bol": "Dukaan sirf jeb-kharch jaata hai.", "pal": [pal("jeb-kharch", "Jeb-kharch", "aana-jaana", "ek sikka dukaan ki or", "mummy ka purse", "dukaan")]},
       {"n": 3, "bol": "Dukaan rasid deti hai.", "pal": [pal("rasid", "Dukaan ki rasid", "dikhna", "dukaan ke paas rasid")]}]
GINTI = [{"n": 4, "bol": "Baarah rupaye ki bachat, do rupaye aur; kul chaudah: baarah wapas purse mein, do dukaan ko.", "pal": [pal("Baarah rupaye", "Bachat ke sikke", "ginna", "mummy ke purse ke sikke gine", None, "₹12"), pal("do rupaye aur", "Jeb-kharch", "ginna", "mez ke sikke", None, "₹14"),
          pal("baarah wapas", "Bachat ke sikke", "aana-jaana", "wapas", "gullak", "mummy ka purse"), pal("do dukaan", "Muft ka sikka", "aana-jaana", "dukaan ki or", "gullak", "dukaan")]}]


class TheAccount(unittest.TestCase):
    def setUp(self):
        self.d = khep.banao(GULLAK, KOSH, ROZ)

    def test_what_goes_and_where_it_lies_at_first(self):
        self.assertEqual(self.d["shuru"], [["Bachat ke sikke", "mummy ka purse", 5], ["Jeb-kharch", "mummy ka purse", 1]])
        self.assertEqual([(v["kism"], v["mel"]) for v in self.d["cheez"].values()], [("sikka", "bachat = jama starch"), ("sikka", "jeb-kharch = aaj ki sugar")])

    def test_it_goes_on_from_where_it_came_to(self):
        there, back = (m["chale"][0] for m in self.d["rows"][0]["pal"])
        self.assertEqual((there["se"], there["tak"], there["n"]), ("mummy ka purse", "gullak", 5))
        self.assertEqual((back["se"], back["se_hokar"], back["tak"], back["n"]), ("gullak", "mez", "mummy ka purse", 5))      # it lay in the gullak, whatever place the form sends it from

    def test_what_is_told_once_more_is_first_quietly_back(self):
        again = khep.banao(GULLAK, KOSH, [ROZ[1], {**ROZ[1], "n": 9}])
        self.assertEqual([(c.get("chup"), c["se"], c["tak"]) for c in again["rows"][1]["pal"][0]["chale"]], [(True, "dukaan", "mummy ka purse"), (None, "mummy ka purse", "dukaan")])

    def test_a_paper_comes_where_it_is_spoken_of(self):
        self.assertEqual(self.d["rows"][2]["pal"][0], {"shabd": "rasid", "kaagaz": ["dukaan"], "naam": "Dukaan ki rasid"})

    def test_a_sum_is_put_together_and_shared_out(self):
        d = khep.banao(GULLAK, KOSH, GINTI)
        a, b, c, e = d["rows"][0]["pal"]
        self.assertEqual((a["gin"]["n"], b["gin"]["n"], b["card"]), (12, 2, "12 + 2 = 14"))
        self.assertEqual([(x["kya"], x["tak"], x["n"]) for x in b["chale"]], [("Bachat ke sikke", "gullak", 12), ("Jeb-kharch", "gullak", 2)])
        self.assertEqual([(x["kya"], x["tak"], x["n"]) for x in c["chale"]], [("Bachat ke sikke", "mummy ka purse", 12)])
        self.assertEqual([(x["kya"], x["naam"], x["tak"], x["n"]) for x in e["chale"]], [("Jeb-kharch", "Muft ka sikka", "dukaan", 2)])      # the two that are left are what goes: none comes from nowhere

    def test_what_others_become_lay_nowhere_before(self):
        self.assertEqual([x[0] for x in khep.banao(GULLAK, KOSH, GINTI)["shuru"]], ["Bachat ke sikke", "Jeb-kharch"])

    def test_what_a_coin_joins_lies_there_already(self):
        rows = [{"n": 1, "bol": "Mummy ka diya ek sikka jeb-kharch hai jo bachat ke saath judta hai.", "pal": [pal("jeb-kharch", "Jeb-kharch", "aana-jaana", "sikka gullak mein", "mummy ka purse", "gullak")]}]
        self.assertEqual(khep.banao(GULLAK, KOSH, rows)["shuru"], [["Jeb-kharch", "mummy ka purse", 1], ["Bachat ke sikke", "gullak", 5]])

    def test_nothing_is_ever_made_or_lost(self):
        for rows in (ROZ, GINTI, [*ROZ, *GINTI]):
            k = khep.Khaata(GULLAK, KOSH, rows)
            for name, _, n in k.shuru:
                self.assertIn(sum(k.hai[name].values()), (0, n), name)

    def test_letters_go_too_and_light_does_not(self):
        rows = [{"n": 1, "bol": "Chitthi laal dabbe se daakghar jaati hai.", "pal": [pal("Chitthi", "Chitthi", "aana-jaana", "chitthi jaaye", "laal dabba", "daakghar")]}]
        self.assertEqual(khep.banao(DAAK, [], rows)["cheez"]["Chitthi"]["kism"], "kaagaz")
        self.assertIsNone(khep.banao(DAAK, [], [{**rows[0], "pal": [pal("Roshni", "Roshni", "aana-jaana", "roshni pade", "gaon", "daakghar")]}]))
        self.assertIsNone(khep.banao(DAAK, [], [{"n": 1, "bol": "Yeh daakghar hai.", "pal": [pal("daakghar", "Daakghar", "dikhna", "daakghar")]}]))


GAON = {"naam": "Gaon", "scale": "roz", "jagahen": ["khet", "kuan", "chakki", "dukaan"], "misaal_ka_mel": ""}
ANAJ = [{"naam": "Gehun", "asli_shakal": "gehun ki bori", "rang": "sunehra"}, {"naam": "Bhusa", "asli_shakal": "sookha bhusa", "rang": "peela"}, {"naam": "Aata", "asli_shakal": "safed aata", "rang": "safed"}, {"naam": "Roti", "asli_shakal": "gol roti", "rang": "bhoora"},
        {"naam": "Paani", "asli_shakal": "paani", "rang": "neela"}, {"naam": "Dhoop", "asli_shakal": "kiran"}]
PISAI = [{"n": 1, "bol": "Dhoop mein pake gehun aur bhusa khet se chakki tak jaate hain.", "pal": [pal("Dhoop", "Dhoop", "aana-jaana", "dhoop khet par gire", None, "khet"), pal("chakki tak", "Gehun", "aana-jaana", "gehun aur bhusa khet se chakki tak", "khet", "chakki")]},
         {"n": 2, "bol": "Chakki par gehun aata ban jaata hai, daane daane mein.", "pal": [pal("aata ban", "Gehun", "roop badalna", "chakki par gehun aata bane", None, "aate ke daane")]},
         {"n": 3, "bol": "Phir naya gehun aata hai, aur dukaan par roti banti hai.", "pal": [pal("naya gehun", "Gehun", "aana-jaana", "gehun chakki tak", "khet", "chakki"), pal("roti banti", "Roti", "dikhna", "dukaan mein roti bane")]}]


class WhatIsMadeOnTheWay(unittest.TestCase):
    """"Aaloo tak pahunchi, aur wahan starch banakar jama ho gayi" had the starch made in the open air beside the leaf (11.7.2, 31 December 2026). The mill is our own."""
    def setUp(self):
        self.d = khep.banao(GAON, ANAJ, PISAI)
        self.pal = [p for r in self.d["rows"] for p in r["pal"]]

    def test_it_becomes_another_where_it_lies_and_nowhere_else(self):
        self.assertEqual(self.pal[2]["badle"], [{"kya": [["Gehun", 1]], "ban": [["Aate ke daane", 5]], "jagah": "chakki"}])
        self.assertEqual(self.d["cheez"]["Aate ke daane"]["kism"], "gola")

    def test_what_is_made_lies_nowhere_before(self):
        self.assertEqual({x[0] for x in self.d["shuru"]}, {"Gehun", "Bhusa"})
        rows = [PISAI[0], {"n": 2, "bol": "Chakki par gehun aata banta hai.", "pal": [pal("aata", "Gehun", "roop badalna", "chakki par", None, "Aata")]}, {"n": 3, "bol": "Aata dukaan jaata hai.", "pal": [pal("dukaan", "Aata", "aana-jaana", "aata dukaan tak", "chakki", "dukaan")]}]
        got = khep.banao(GAON, ANAJ, rows)
        self.assertNotIn("Aata", {x[0] for x in got["shuru"]})
        self.assertEqual(got["rows"][2]["pal"][0]["chale"], [{"kya": "Aata", "se": "chakki", "tak": "dukaan", "n": 1}])

    def test_light_falls_and_what_goes_along_goes_along(self):
        self.assertEqual(self.pal[0], {"shabd": "Dhoop", "roshni": "khet"})
        self.assertEqual([(c["kya"], c["tak"]) for c in self.pal[1]["chale"]], [("Gehun", "chakki"), ("Bhusa", "chakki")])
        k = khep.Khaata(GAON, ANAJ, PISAI)
        self.assertEqual(k.saathi({"cheez": "Gehun", "dikhe": "gehun paani ke paas, aur bhusa door"}), [])      # named near it, and not joined to it

    def test_of_what_is_used_up_more_comes_and_a_thing_is_made_at_its_place(self):
        self.assertEqual(self.pal[3]["chale"], [{"kya": "Gehun", "se": "khet", "tak": "chakki", "n": 1, "naya": True}])
        self.assertEqual(self.pal[4]["bana"], [{"kya": "Roti", "jagah": "dukaan", "n": 1}])

    def test_from_both_of_two_places(self):
        two = {"naam": "Do khet", "jagahen": ["bada khet", "chhota khet", "kuan"]}
        rows = [{"n": 1, "bol": "Dono kheton ka paani kuan mein jaata hai.", "pal": [pal("kuan", "Paani", "aana-jaana", "dono kheton se paani kuan tak", None, "kuan")]}]
        self.assertEqual([(c["se"], c["tak"]) for c in khep.banao(two, ANAJ, rows)["rows"][0]["pal"][0]["chale"]], [("bada khet", "kuan"), ("chhota khet", "kuan")])

    def test_a_round_goes_by_the_places_that_were_named_and_gives_what_it_gives(self):
        """"Electron PS I se ghoom kar wahin lautta hai, aur sirf ATP banta hai" stood still for eight seconds (11.7.2)."""
        ek = lambda n, se, tak, dikhe="": {"n": n, "bol": f"Line {n}.", "pal": [pal("Line", "Paani", "aana-jaana", dikhe, se, tak)]}
        rows = [ek(1, "kuan", "khet"), ek(2, "khet", "chakki"), ek(3, "chakki", "kuan"), ek(4, "kuan", "kuan", "paani ghoom kar wahin; aata aur roti dono bane"), ek(5, "kuan", "kuan", "ek chakkar aur; sirf aata bane, roti nahi")]
        got = khep.Khaata(GAON, ANAJ, rows)
        four, five = got.rows[3]["pal"][0], got.rows[4]["pal"][0]
        self.assertEqual(four["chale"], [{"kya": "Paani", "se": "kuan", "tak": "kuan", "n": 1, "gol": ["khet", "chakki"]}])
        self.assertEqual([b["kya"] for b in four["bana"]], ["Aata", "Roti"])
        self.assertEqual((five["hatao"], [b["kya"] for b in five["bana"]]), ([["Aata", "kuan", 1], ["Roti", "kuan", 1]], ["Aata"]))      # what the other round gave is put away
        self.assertEqual(khep.Khaata(GAON, ANAJ, rows[3:4]).rows[0]["pal"][0]["chale"][0]["gol"], [])      # nobody has named its way: a round in the open

    def test_the_next_shot_finds_things_where_this_one_left_them(self):
        one, two, three = khep.tukde(GAON, ANAJ, [PISAI[:1], PISAI[1:2], PISAI[2:]])
        self.assertEqual([x[:2] for x in two["shuru"]], [["Gehun", "chakki"], ["Bhusa", "chakki"]])
        self.assertIn(["Aate ke daane", "chakki", 5], three["shuru"])
        self.assertNotIn("Roti", one["cheez"])                                    # of a later shot: not seen in this one

    def test_what_is_made_where_it_sets_out_was_not_there_before(self):
        rows = [{"n": 1, "bol": "Yeh gaon hai.", "pal": [pal("gaon", "Gaon", "dikhna", "khet aur kuan")]}, {"n": 2, "bol": "Chakki mein aata banta hai, aur dukaan bheja jaata hai.", "pal": [pal("dukaan bheja", "Aata", "aana-jaana", "aata dukaan tak", "chakki", "dukaan")]},
                {"n": 3, "bol": "Paani kuan se khet tak jaata hai.", "pal": [pal("khet tak", "Paani", "aana-jaana", "paani khet tak", "kuan", "khet")]}]
        d = khep.banao(GAON, ANAJ, rows)
        self.assertEqual(d["shuru"], [["Paani", "kuan", 1, 3]])                   # and what is first spoken of on the third line is not seen before it
        self.assertTrue(d["rows"][1]["pal"][0]["chale"][0]["naya"])
        got = khep.for_player({**d, "at": {}}, [{"dur": 5.0, "after": .4, "text": r["bol"]} for r in rows])["g"]["khep"]
        gone = got["rows"][1]["pal"][0]["chale"][0]
        self.assertEqual(got["shuru"][0][:3] + [round(got["rows"][2]["t0"] - .1, 2)], got["shuru"][0])
        self.assertTrue(got["rows"][1]["t0"] < gone["janam"] < gone["t"])         # on its own name it is made, and then it goes

    def test_of_many_alike_another_sets_out_and_none_runs_back(self):
        """"Pehle PS II, phir PS I" after the electron had come to NADP⁺ was told as the same electron running back (11.6.2); of coins these very ones are followed."""
        rows = [{"n": 1, "bol": "Paani kuan se khet tak.", "pal": [pal("khet", "Paani", "aana-jaana", "", "kuan", "khet")]}, {"n": 2, "bol": "Phir chakki se dukaan tak.", "pal": [pal("dukaan", "Paani", "aana-jaana", "", "chakki", "dukaan")]},
                {"n": 3, "bol": "Yeh sab roz hota hai.", "pal": []}, {"n": 4, "bol": "Paani kuan tak.", "pal": [pal("kuan", "Paani", "aana-jaana", "", None, "kuan")]}]
        got = khep.Khaata(GAON, ANAJ, rows).rows
        self.assertEqual([(c["se"], c["tak"], bool(c.get("chup"))) for c in got[1]["pal"][0]["chale"]], [("khet", "chakki", True), ("chakki", "dukaan", False)])
        self.assertEqual(got[3]["pal"], [{"shabd": "kuan"}])                      # nobody says from where: that is not made up

    def test_what_is_made_out_of_it_is_not_it(self):
        k = khep.Khaata(GAON, ANAJ, PISAI)
        self.assertFalse(k.wahi_bane({"cheez": "Aata", "dikhe": "chakki par aata + paani se roti bane"}))
        self.assertTrue(k.wahi_bane({"cheez": "Roti", "dikhe": "dukaan mein roti bane"}))
        k.bol = "Chakki mein gehun aur bhusa bhi bante hain."
        self.assertTrue(k.yahin_bana("Gehun"))
        k.bol = "Gehun se aata banta hai."
        self.assertFalse(k.yahin_bana("Gehun"))

    def test_a_thing_with_a_look_of_its_own_is_no_ball(self):
        film = {"shots": [{"id": "S1", "place": "Gaon", "visual": {"parts": []}, "sentences": [{"roman": r["bol"]} for r in PISAI]}]}
        maps, by = {"worlds": {"Gaon": {"at": {"khet": [20, 60], "kuan": [50, 30], "chakki": [50, 60], "dukaan": [80, 60]}}}}, {str(r["n"]): r["pal"] for r in PISAI}
        self.assertEqual(khep.apply(film, maps, {"duniya": [GAON], "vastu_kosh": [{**ANAJ[0], "scale": "roz"}, *ANAJ[1:]]}, by), [])

    def test_it_is_made_when_what_makes_it_has_come(self):
        rows = [{"n": 1, "bol": "Roti dukaan mein banti hai: aata wahan aata hai.", "pal": [pal("Roti", "Roti", "dikhna", "dukaan mein roti bane"), pal("wahan", "Aata", "aana-jaana", "aata dukaan tak", "chakki", "dukaan")]}]
        d = {**khep.banao(GAON, ANAJ, rows), "at": {}}
        pals = khep.for_player(d, [{"dur": 6.0, "after": .4, "text": rows[0]["bol"]}])["g"]["khep"]["rows"][0]["pal"]
        self.assertGreaterEqual(pals[0]["bana"][0]["t"], pals[1]["chale"][0]["t"] + pals[1]["chale"][0]["d"] - .02)

    def test_the_makers_shot_stands_where_more_happens_in_it(self):
        film = lambda moves: {"shots": [{"id": "S1", "place": "Gaon", "visual": {"parts": []}, "sentences": [{"roman": r["bol"], "moves": [{"what": "Gehun"}] * n} for r, n in zip(PISAI, moves)]}]}
        maps, form, by = {"worlds": {"Gaon": {"at": {"khet": [20, 60], "kuan": [50, 30], "chakki": [50, 60], "dukaan": [80, 60]}}}}, {"duniya": [GAON], "vastu_kosh": ANAJ}, {str(r["n"]): r["pal"] for r in PISAI}
        self.assertEqual(khep.apply(film([1, 0, 1]), maps, form, by), ["S1"])
        self.assertEqual(khep.apply(film([3, 2, 2]), maps, form, by), [])


class InAFilm(unittest.TestCase):
    def film(self):
        return {"shots": [{"id": "S1", "place": "Gullak", "visual": {"type": "cutaway", "parts": [{"id": "h1", "name": "Bachat ke sikke"}]}, "sentences": [{"roman": r["bol"], "voice": "x", "acts": [{"part": "h1", "do": "go"}]} for r in ROZ]}]}

    def test_the_shot_keeps_its_picture_and_its_lines_and_nothing_else(self):
        film, at = self.film(), {"gullak": [20, 60], "mummy ka purse": [70, 60], "dukaan": [90, 40], "mez": [50, 80]}
        form = {"duniya": [GULLAK], "vastu_kosh": KOSH}
        self.assertEqual(khep.apply(film, {"worlds": {"Gullak": {"at": at}}}, form, {str(r["n"]): r["pal"] for r in ROZ}), ["S1"])
        shot = film["shots"][0]
        self.assertEqual((shot["visual"]["parts"], shot["sentences"][0], shot["ghatna"]["khep"]["at"]["gullak"]), ([], {"roman": ROZ[0]["bol"], "voice": "x"}, [20.0, 60.0]))
        self.assertEqual(khep.apply(self.film(), {"worlds": {"Gullak": {"at": {k: v for k, v in at.items() if k != "dukaan"}}}}, form, {str(r["n"]): r["pal"] for r in ROZ}), [])      # a place that the picture does not have: nothing can go there

    def test_a_place_that_the_eyes_marked_all_along_is_its_middle(self):
        """The lane home came as five points; the shop of 11.7.2 a then stood through five lines without a coin."""
        film, at = self.film(), {"gullak": [20, 60], "mummy ka purse": [70, 60], "dukaan": [[90, 70], [90, 55], [90, 40]], "mez": [50, 80]}
        self.assertEqual(khep.apply(film, {"worlds": {"Gullak": {"at": at}}}, {"duniya": [GULLAK], "vastu_kosh": KOSH}, {str(r["n"]): r["pal"] for r in ROZ}), ["S1"])
        self.assertEqual(film["shots"][0]["ghatna"]["khep"]["at"]["dukaan"], [90.0, 55.0])

    def test_a_place_that_is_a_molecule_is_set_by_bie_beside_its_neighbour(self):
        kosh = [{"naam": "Electron", "scale": "kan"}, {"naam": "ATP", "scale": "anu"}]
        world = {"naam": "Jhilli", "jagahen": ["PS I", "NADP⁺", "kadi"], "cheezon_ki_jagah": "Baayein kadi, daayein PS I aur NADP⁺."}
        rows = [{"n": 1, "bol": "Electron NADP⁺ tak jaata hai.", "pal": [pal("NADP⁺ tak", "Electron", "aana-jaana", "electron NADP⁺ tak; ATP bane", "PS I", "NADP⁺")]}]
        film = lambda: {"shots": [{"id": "S1", "place": "Jhilli", "visual": {"parts": []}, "sentences": [{"roman": rows[0]["bol"]}]}]}
        got, at = film(), {"PS I": [60, 50], "kadi": [30, 50]}
        self.assertEqual(khep.apply(got, {"worlds": {"Jhilli": {"at": at}}}, {"duniya": [world], "vastu_kosh": kosh}, {"1": rows[0]["pal"]}), ["S1"])
        told = got["shots"][0]["ghatna"]["khep"]
        self.assertEqual((told["khud"], told["at"]["NADP⁺"][0] > 60, "NADP⁺" in told["anu"]), ({"NADP⁺": "NADP+"}, True, True))
        self.assertEqual(khep.apply(film(), {"worlds": {"Jhilli": {"at": at}}}, {"duniya": [{**world, "cheezon_ki_jagah": ""}], "vastu_kosh": kosh}, {"1": rows[0]["pal"]}), [])      # nobody says where it is

    def test_what_goes_is_not_painted(self):
        shadow = {"duniya": [GULLAK], "vastu_kosh": KOSH, "lines": [{"n": r["n"], "duniya": "Gullak", "cheezein": [p["cheez"] for p in r["pal"]], "kriya": r["pal"][0]["kriya"], "raasta": "", "dekhna": ""} for r in ROZ]}
        got = cs.maang({"f": (shadow, [{"roman": r["bol"]} for r in ROZ])}, {"f": {str(r["n"]): r["pal"] for r in ROZ}})["Gullak"]
        self.assertLessEqual({"Bachat ke sikke", "Jeb-kharch"}, set(got["apna"]))
        self.assertFalse(set(got["parts"]) & {"Bachat ke sikke", "Jeb-kharch"})

    def khelo(self, rows: list, times: str, world=GULLAK, kosh=KOSH, at=None, people=()) -> list:
        """The stage at these seconds: what lies where, what is written, and that the look finds its way about."""
        film = {"shots": [{"id": "S1", "place": world["naam"], "visual": {"type": "cutaway"}, "sentences": [{"roman": r["bol"]} for r in rows]}]}
        khep.apply(film, {"worlds": {world["naam"]: {"at": at or {"gullak": [20, 60], "mummy ka purse": [70, 60], "dukaan": [90, 40], "mez": [50, 80]}, "people": list(people)}}}, {"duniya": [world], "vastu_kosh": kosh}, {str(i): r["pal"] for i, r in enumerate(rows, 1)})
        g = gf.for_player(film["shots"][0]["ghatna"], [{"dur": 6.0, "after": .4, "text": r["bol"]} for r in rows])["g"]
        read = "".join((ROOT / f"bie/brain/khel/{n}.js").read_text(encoding="utf-8") for n in ("ghatna_anu", "ghatna_khep"))
        script = f"""global.window = {{JAAN: () => ({{golak: () => 0, cheez: () => false}})}}; {read}
const c = new Proxy({{}}, {{get: (o, k) => k in o ? o[k] : k === 'measureText' ? s => ({{width: 10 * s.length}}) : /^create(Radial|Linear)Gradient$/.test(k) ? () => ({{addColorStop() {{}}}}) : () => 0, set: (o, k, v) => (o[k] = v, true)}});
const g = {json.dumps(g)}, F = window.KHEP_FILM(g, {{}}, {{kit: {{}}}}), m = g.khep.rows[0].pal.flatMap(p => p.chale || [])[0], out = [];
for (const f of {times}) {{ F.paint(c, 1280, 720, 1, f, f, 576); out.push({{sab: Object.fromEntries(F.pal(f).cheez.map(x => [x.t, x.sab.map(e => e.jagah)])), kahan: F.pal(f).cheez.flatMap(x => x.sab.filter(e => e.jagah).map(e => [e.jagah, Math.round(e.p[1] / 7.2)])), likha: F.likhe(), aankh: F.aankh(f), dekha: [F.gawah(f), F.jagah(f), F.badla(f), F.wahi(c, 1280, 720, 1, f, 576)]}}); }}
console.log(JSON.stringify(out));"""
        done = subprocess.run(["node", "-e", script], capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr[-1500:])
        return json.loads(done.stdout)

    @unittest.skipUnless(shutil.which("node"), "needs node")
    def test_on_the_stage_each_coin_lies_where_the_account_says(self):
        first, going, there, back, end = self.khelo(ROZ, "[0, m.t + m.d * .5, m.t + m.d + .05, 6.3, 12.7]")
        self.assertEqual([q["sab"]["Bachat ke sikke"] for q in (first, there, back)], [["mummy ka purse"] * 5, ["gullak"] * 5, ["mummy ka purse"] * 5])
        self.assertIn("", going["sab"]["Bachat ke sikke"])
        self.assertEqual(end["sab"]["Jeb-kharch"], ["dukaan"])
        self.assertIn("bachat = jama starch", [l[0] for l in there["likha"]])
        self.assertEqual((there["dekha"][0]["kaun"][0][2:4], len(there["dekha"][1])), ([1, 1], 4))

    @unittest.skipUnless(shutil.which("node"), "needs node")
    def test_on_the_stage_one_becomes_another(self):
        first, there, made, end = [q["sab"] for q in self.khelo(PISAI, "[0, 5.9, 12.6, 19]", GAON, ANAJ, {"khet": [20, 60], "kuan": [50, 30], "chakki": [50, 60], "dukaan": [80, 60]})]
        self.assertEqual((first["Gehun"][0], first["Aate ke daane"], there["Gehun"][0], made["Gehun"][0]), ("khet", [""] * 5, "chakki", ""))
        self.assertEqual((end["Gehun"], end["Roti"], len(end["Aate ke daane"])), (["", "chakki"], ["dukaan"], 5))

    @unittest.skipUnless(shutil.which("node"), "needs node")
    def test_nothing_comes_to_rest_under_the_subtitles(self):
        """CO₂ came down beside ATP and NADPH and lay under the line that spoke of it (11.7.2's film a, line 27)."""
        world, kosh = {"naam": "Mela", "jagahen": ["ped", "chatai"]}, [{"naam": n, "scale": "roz", "asli_shakal": "gol daanon ka dher"} for n in ("Laddu", "Patake", "Khilaune", "Gubbare")]
        rows = [{"n": 1, "bol": "Laddu, patake, khilaune aur gubbare chatai par aa gaye.", "pal": [pal(k["naam"], k["naam"], "aana-jaana", "chatai tak", "ped", "chatai") for k in kosh]}]
        deep = lambda y: max(at for q in self.khelo(rows, "[14]", world, kosh, {"ped": [50, 30], "chatai": [50, y]}) for p, at in q["kahan"] if p == "chatai")
        self.assertLessEqual(deep(76), 82)
        self.assertGreater(deep(50), 53)            # in the open they still lie about their place

    @unittest.skipUnless(shutil.which("node"), "needs node")
    def test_a_paper_is_held_up_beside_a_face_and_not_before_it(self):
        """The shop's bill stood over the shopkeeper's face for the whole of a line (11.7.2's film e, line 29)."""
        rows = [*ROZ, {"n": len(ROZ) + 1, "bol": "Dukaan par bill banta hai, aur mummy use dekhti hain.", "pal": [pal("bill", "Dukaan ka bill", "dikhna", "dukaan par bill", None, None)]}]
        naam = lambda people: next(l for l in self.khelo(rows, f"[{6.4 * len(ROZ) + 5}]", at={"gullak": [20, 60], "mummy ka purse": [70, 60], "dukaan": [50, 50], "mez": [50, 80]}, people=people)[0]["likha"] if l[0] == "Dukaan ka bill")
        free, held = naam([]), naam([{"face": [55, 42]}])
        self.assertTrue(free[1] < .55 * 1280 < free[3])                                  # where it would have been, over that face
        self.assertFalse(held[1] < .55 * 1280 < held[3], held)

    @unittest.skipUnless(shutil.which("node"), "needs node")
    def test_the_frame_cuts_off_nobodys_head(self):
        """The shopkeeper and his customer stood there without heads while the coin went (11.7.2's film b, line 31)."""
        def eye(people, y=66):
            q = self.khelo([{**ROZ[0], "pal": ROZ[0]["pal"][:1]}], "[5]", at={"gullak": [13, y], "mummy ka purse": [30, y - 4], "dukaan": [50, 50], "mez": [50, 80]}, people=[{"face": p} for p in people])[0]
            return q["aankh"], max(at for _, at in q["kahan"])
        bare, _ = eye([])
        close, low = eye([[34, 32], [53, 31.5]])
        top = lambda e: e["y"] - 50 / e["z"]
        self.assertGreater(top(bare), 22)                                    # so it was: the frame began under their hair
        self.assertLessEqual(top(close), 21.6)
        self.assertEqual((close["z"], close["x"], low <= 76), (bare["z"], bare["x"], True))
        self.assertEqual(eye([[80, 20]])[0], bare)                           # who is outside the frame does not move it
        far, low = eye([[34, 24]], 84)                                       # both cannot be had so close: it stands further off
        self.assertLess(far["z"], bare["z"])
        self.assertLessEqual((top(far) <= 14.1, low <= 82), (True, True))

    @unittest.skipUnless(shutil.which("node"), "needs node")
    def test_on_the_stage_a_round_comes_back(self):
        rows = [{"n": 1, "bol": "Paani kuan se ghoom kar wahin lautta hai.", "pal": [pal("ghoom", "Paani", "aana-jaana", "ghoom kar wahin; aata bane", "kuan", "kuan")]}, {"n": 2, "bol": "Phir se ghoomta hai.", "pal": [pal("Phir", "Paani", "aana-jaana", "ek chakkar aur", "kuan", "kuan")]}]
        first, going, back = [q["sab"] for q in self.khelo(rows, "[0, m.t + m.d / 2, m.t + m.d + .02]", GAON, ANAJ, {"khet": [20, 60], "kuan": [50, 60], "chakki": [50, 60], "dukaan": [80, 60]})]
        self.assertEqual((first["Paani"], going["Paani"], back["Paani"], first["Aata"]), (["kuan"], [""], ["kuan"], [""]))

    @unittest.skipUnless(shutil.which("node"), "needs node")
    def test_on_the_stage_a_sum_leaves_no_coin_over(self):
        first, end = self.khelo(GINTI, "[0, 6.6]")
        self.assertEqual({k: len(v) for k, v in first["sab"].items()}, {"Bachat ke sikke": 12, "Jeb-kharch": 2, "Muft ka sikka": 0})
        self.assertEqual((end["sab"]["Bachat ke sikke"], end["sab"]["Jeb-kharch"]), (["mummy ka purse"] * 12, ["dukaan"] * 2))


if __name__ == "__main__":
    unittest.main()
