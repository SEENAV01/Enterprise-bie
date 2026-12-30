"""The chain game of separate things (bie/brain/ghatna_khel.py), its living world (bie/brain/jeeti.py) and its page. The chains are our own: the mill of
test_dhaara_parchi, one step longer, and sacks between a field, a shed and a home."""
import json
import re
import shutil
import subprocess
import tempfile
import unittest
from collections import Counter
from copy import deepcopy
from pathlib import Path

from bie.brain import dhaara_parchi as dp
from bie.brain import ghatna_khel as gk
from bie.brain import jeeti
from bie.brain.saancha import ghatna
from tests.test_dhaara_parchi import PARCHI, WORLD, _box

LAMBI = deepcopy(PARCHI)                                              # the mill, and an oven after it
LAMBI["cheez"]["roti"] = {"nishan": "r", "rang": "orange", "ling": "f", "bahut": "rotiyan"}
LAMBI["jagah"]["gali"] = {"naam": "Gali", "kahan": "Gali", "seat": {"aata": 3}}
LAMBI["jagah"]["ghar"] = {"hai": {"roti": 0}}
LAMBI["hisse"].append({"naam": "Tava", "kahan": "Tava", "leta": {"aata@gali": 1}, "deta": {"roti@ghar": 2}, "srot": "ours"})
LAMBI["sach"] = [LAMBI["sach"][1]]
NAKSHA = deepcopy(WORLD)
NAKSHA["at"].update({"Gali": [91, 50], "Tava": [91, 78]})
NAKSHA["areas"].update({"Gali": _box(85, 20, 98, 68), "Tava": _box(86, 69, 97, 90)})

ANAJ = {"schema": dp.SCHEMA, "point": "anaj", "naam": "Bori ghar tak", "duniya": "jeeti", "cheez": {"bori": {"naam": "bori", "bahut": "boriyan", "ling": "f", "roop": "bori"}},
        "jagah": {"khet": {"naam": "Khet", "roop": "khet", "hai": {"bori": 5}}, "mandi": {"naam": "Mandi", "roop": "shed", "hai": {"bori": 1}, "seat": {"bori": 3}},
                  "store": {"naam": "Gaon ka godaam", "roop": "godaam", "hai": {"bori": 1}, "seat": {"bori": 3}}, "ghar": {"naam": "Ghar", "roop": "ghar", "hai": {"bori": 0}}},
        "hisse": [{"naam": "Bailgaadi", "ling": "f", "roop": "bailgaadi", "gaadi": {"kitni": 2, "bhaar": 2, "chal": 6, "laad": 2}, "leta": {"bori@khet": 1}, "deta": {"bori@mandi": 1}, "srot": "ours"},
                  {"naam": "Mandi ka truck", "roop": "truck", "gaadi": {"kitni": 1, "bhaar": 4, "chal": 4, "laad": 1.4}, "leta": {"bori@mandi": 1}, "deta": {"bori@store": 1}, "srot": "ours"},
                  {"naam": "Parivaar", "roop": "paidal", "gaadi": {"kitni": 3, "bhaar": 1, "chal": 5, "laad": 1}, "leta": {"bori@store": 1}, "deta": {"bori@ghar": 1}, "srot": "ours"}],
        "sach": [{"kya": "bori@ghar", "hota": "badhta", "srot": "ours"}]}

DOODH = {"schema": dp.SCHEMA, "point": "doodh", "naam": "Doodh ghar tak", "duniya": "jeeti", "cheez": {"kan": {"naam": "doodh ka kanastar", "bahut": "kanastar", "roop": "kanastar"}, "crate": {"naam": "crate", "roop": "crate"}},
         "jagah": {"baada": {"naam": "Baada", "tirchha": "Baade", "roop": "baada", "hai": {"kan": 5}}, "dairy": {"naam": "Dairy", "roop": "kaarkhana", "ling": "f", "hai": {"kan": 1}, "seat": {"kan": 3}},
                   "maal": {"naam": "Dairy ka chabutra", "tirchha": "Dairy ke chabutre", "par": True, "paas": "dairy", "hai": {"crate": 1}, "seat": {"crate": 3}},
                   "haat": {"naam": "Doodh ki dukaan", "tirchha": "Doodh ki dukaan", "ling": "f", "roop": "haat", "kahan": "taak", "par": True, "hai": {"crate": 1}, "seat": {"crate": 4}}, "ghar": {"naam": "Ghar", "roop": "ghar", "hai": {"crate": 0}}},
         "hisse": [{"naam": "Tractor", "roop": "tractor", "gaadi": {"kitni": 2, "bhaar": 2, "chal": 6, "laad": 2.4}, "leta": {"kan@baada": 1}, "deta": {"kan@dairy": 1}, "srot": "ours"},
                   {"naam": "Dairy ki machine", "tirchha": "Dairy ki machine", "ling": "f", "leta": {"kan@dairy": 1}, "deta": {"crate@maal": 1}, "mashine": {"banta": "packet", "kitne": 6, "se": "doodh"}, "srot": "ours"},
                   {"naam": "Doodh ki van", "tirchha": "Doodh ki van", "ling": "f", "roop": "van", "gaadi": {"kitni": 1, "bhaar": 3, "chal": 4, "laad": 1.5}, "leta": {"crate@maal": 1}, "deta": {"crate@haat": 1}, "srot": "ours"},
                   {"naam": "Parivaar", "roop": "paidal", "kaun": "mahila", "band_nahi": True, "gaadi": {"kitni": 3, "bhaar": 1, "chal": 5, "laad": 1}, "leta": {"crate@haat": 1}, "deta": {"crate@ghar": 1}, "srot": "ours"}],
         "sach": [{"kya": "crate@ghar", "hota": "badhta", "srot": "ours"}]}


class WhatIsWrittenIsWhatIsSeen(unittest.TestCase):
    """Navin's seven wishes and the playtest of 29 December 2026 (rules TG-30 to TG-37)."""

    def events(self, run, f, kind=None):
        return [e for e in run["kaam"] if e.get("f") == f and (kind is None or e["k"] in kind)]

    def test_loaded_is_not_gone(self):
        for slip in (ANAJ, DOODH):
            game = gk.banao(slip, kitne=2)
            carts = {h["naam"]: h["id"] for h in game["hisse"] if h.get("gaadi") and h["roop"] != "paidal"}
            tirchhe = {h["naam_ka"]: h["id"] for h in game["hisse"]}
            for k in [k for k in game["kadam"] if k["kism"] == "haath"]:
                rest = game["runs"][k["band"]]["T"]
                self.assertNotIn("ko chalao", k["poochho"])
                for c in k["chaal"]:
                    run = game["runs"][c["run"]]
                    for said in re.split(r"[.!] ?", c["bol"]):
                        for name, f in carts.items():
                            if name not in said:
                                continue
                            now = [e for e in self.events(run, f) if rest - 0.05 <= e["t0"] < rest + c["tak"]]
                            if "chal pad" in said or "laut gay" in said:
                                self.assertTrue([e for e in now if e["k"] in ("jaana", "lautna")], c)
                            if "abhi khad" in said:
                                self.assertFalse([e for e in now if e["k"] in ("jaana", "lautna")], c)
                                self.assertRegex(said, r"\d/\d bhar")
                        if " chadh" in said and any(n in said for n in tirchhe):
                            self.assertTrue([e for e in run["kaam"] if e["k"] == "laad" and e["t0"] >= rest - 0.05], c)
                    self.assertTrue(c["kaho"].endswith(("rakho", "hatao")))
                self.assertEqual(len({c["kaho"] for c in k["chaal"]}), len(k["chaal"]))      # no two buttons say the same

    def test_one_that_waited_already_stops_when_it_would_have_gone_on(self):
        for slip in (ANAJ, DOODH, LAMBI):
            game = gk.banao(slip, kitne=2)
            model = ghatna.se_parchi(gk.ek_ling(slip))
            for k in [k for k in game["kadam"] if k.get("se")]:
                run = game["runs"][k.get("run") or k["band"]]
                hand = [{"t": e["t0"], "kya": "lo" if e.get("gaya") else "do", "key": e["key"]} for e in run["kaam"] if e["k"] == "haath"]      # what was changed in it beforehand
                whole = ghatna.chalao(model, T=260, haath=hand)
                for f, row in k["se"].items():
                    self.assertGreaterEqual(run["T"], row["t"] + 2)            # the page lasts long enough to show it
                    work = lambda rows: Counter(e.get("g") for e in rows if e.get("f") == f and e["k"] in ("laad", "utaar", "jaana", "lautna", "kaam", "do"))
                    here, there = work(run["kaam"]), work(e for e in whole.kaam if e["t0"] <= row["t"] + 0.06)
                    self.assertTrue(any(there[g] > here[g] for g in there), (slip["naam"], k["band"], f))      # by then it has done one thing more in the whole world

    def test_it_goes_on_is_a_right_answer_too(self):
        """That answer was not right once in fourteen (playtest): of one part it is now asked how it fares with what it still has, and how a while later."""
        for slip in (ANAJ, DOODH):
            asked = [k for k in gk.banao(slip, kitne=2)["kadam"] if k["kism"] == "kaise"]
            self.assertTrue(any(k["abhi"] for k in asked), slip["naam"])
            for k in [k for k in asked if k["abhi"]]:
                game, a = gk.banao(slip, kitne=2), k["abhi"]
                run = game["runs"][k["band"]]
                self.assertNotIn("chalega", k["haal"][a["f"]])
                self.assertTrue([e for e in self.events(run, a["f"], ("laad", "utaar", "kaam", "do")) if e["t0"] > run["band_se"]], a)
                self.assertRegex(a["kaho"], rf"{a['kitne']} ")

    def test_a_maker_stops_making_and_what_it_made_may_still_lie_there(self):
        by = {h["naam"]: h.get("rukna") for h in gk.banao(DOODH, kitne=1)["hisse"]}
        self.assertEqual(by, {"Tractor": None, "Dairy ki machine": "Naye crate banna ruka", "Doodh ki van": None, "Parivaar": None})

    def test_a_machine_is_seen_at_its_work(self):
        self.assertEqual(dp.dekho(DOODH), [])
        game = gk.banao(DOODH, kitne=1)
        way = [b["bol"] for b in game["kadam"][0]["safar"] if not b.get("chup")]
        for said in ("kanastar Dairy ki machine mein daala gaya", "usi doodh ke 6 packet bhare", "Wahi 6 packet crate mein gire", "Bhara crate Dairy ke chabutre par"):
            self.assertTrue(any(said in w for w in way), (said, way))
        near = [b for b in game["kadam"][0]["safar"] if b.get("paas")]
        self.assertEqual([(a["tak"], b["se"]) for a, b in zip(near, near[1:])], [(a["tak"], a["tak"]) for a in near[:-1]])
        m = gk.manch(game)
        self.assertEqual(m["ghar"]["dairy"]["roop"], "kaarkhana_khaali")
        self.assertTrue({"mashine", "crate_khaali", "packet", "packet_leta"} <= set(jeeti.saaman([dict(game, manch=m)])["cheez"]))
        turn = next(e for e in game["runs"][""]["kaam"] if e["k"] == "kaam" and e["f"] == "f2")
        self.assertGreaterEqual(turn["t1"] - turn["t0"], 1.3 + sum(ghatna.BANANA) + 5 * ghatna.BANANA[1] - 0.05)      # time enough to be seen
        for bad in ({"banta": "packet", "kitne": 9}, {"kitne": 6}, "packet"):
            slip = deepcopy(DOODH)
            slip["hisse"][1]["mashine"] = bad
            self.assertIn("mashine", " ".join(dp.dekho(slip)))
        slip = deepcopy(DOODH)
        slip["jagah"]["dairy"]["roop"] = "shed"
        with self.assertRaisesRegex(gk.KhelError, "stands in a kaarkhana"):
            gk.manch(gk.banao(slip, kitne=1))

    def test_one_pair_of_hands_does_one_thing_at_a_time(self):
        """A person who puts a thing away has not begun with the next one (found on 30 December 2026: a crate and a can on one head)."""
        slip = deepcopy(ANAJ)
        slip["cheez"]["thaila"] = {"naam": "thaila", "bahut": "thaile", "roop": "thaila"}
        slip["jagah"]["store"] = {"naam": "Dukaan", "roop": "dukaan", "kahan": "taak", "hai": {"thaila": 1}, "seat": {"thaila": 4}}
        slip["jagah"]["andar"] = {"naam": "Dukaan ka store", "paas": "store", "hai": {"bori": 1}, "seat": {"bori": 2}}
        slip["jagah"]["ghar"]["hai"] = {"thaila": 0}
        slip["hisse"][1]["deta"] = {"bori@andar": 1}
        slip["hisse"].insert(2, {"naam": "Dukaandaar", "leta": {"bori@andar": 1}, "deta": {"thaila@store": 2}, "srot": "ours"})
        slip["hisse"][3].update({"leta": {"thaila@store": 1}, "deta": {"thaila@ghar": 1}})
        slip["sach"] = [{"kya": "thaila@ghar", "hota": "badhta", "srot": "ours"}]
        run = ghatna.chalao(ghatna.se_parchi(slip), T=140)
        mine = sorted([(e["t0"], e["t0"] + 1.3 if e["k"] == "kaam" else e["t1"]) for e in run.kaam if e.get("f") == "f3"])
        self.assertGreater(len(mine), 6)
        self.assertEqual([(a, b) for a, b in zip(mine, mine[1:]) if b[0] < a[1] - 1e-6], [])

    def test_who_comes_back_turns_about_in_a_round(self):
        """On past the end of its way, over to the way back, and at home the same again: nothing turns on one spot (Navin, 30 December 2026: "tempo truck proper tarike se mudte dikhte")."""
        m = gk.manch(gk.banao(ANAJ, kitne=1))
        for f in ("f1", "f2"):
            way, A, B = m["gaadi"][f]["wapas"], m["gaadi"][f]["A"], m["gaadi"][f]["B"]
            self.assertGreater(max(x for x, _ in way), B[0] + 1.5, f)
            self.assertLess(min(x for x, _ in way), A[0] - 1.5, f)
            self.assertEqual(way[1][1], B[1], f)                      # it leaves the way it looks, and comes in the way it will stand
            self.assertEqual(way[-2][1], A[1], f)


class AHandInTheWorld(unittest.TestCase):
    """One thing put in or taken out, the shut part staying shut: does the child know what the one that stands is waiting for, and where?"""

    def ask(self, slip):
        got = [k for k in gk.banao(slip, kitne=2, seedhi=False)["kadam"] if k["kism"] == "haath"]
        self.assertEqual(len(got), 1, slip["naam"])
        return got[0]

    def test_every_try_is_a_run_of_the_world_and_few_of_them_help(self):
        for slip in (ANAJ, LAMBI):
            game = gk.banao(slip, kitne=2, seedhi=False)
            k = self.ask(slip)
            self.assertIn(k["kise"], k["ruka"])
            self.assertLessEqual(3 * sum(c["sahi"] for c in k["chaal"]), len(k["chaal"]))
            for c in k["chaal"]:
                run = game["runs"][c["run"]]
                rest = game["runs"][k["band"]]["T"]
                touched = [e for e in run["kaam"] if e["k"] == "haath"]
                self.assertEqual([(e["key"], bool(e.get("gaya"))) for e in touched], [(c["key"], c["kya"] == "lo")])
                moved = {e["f"] for e in run["kaam"] if e.get("f") and e["t0"] >= rest - 0.05 and e["k"] != "ruk"}
                self.assertEqual(c["sahi"], k["kise"] in moved, c)
                self.assertNotIn(k["band"], moved)                        # what is shut stays shut
                self.assertLessEqual(rest + c["tak"], run["T"] + 1e-6)

    def test_what_helps_is_what_the_string_of_why_named(self):
        model = ghatna.se_parchi(ANAJ)
        k = self.ask(ANAJ)
        link = ghatna.kyun(model, k["band"], k["kise"])[0]
        self.assertIn((link["key"], {"bhara": "lo", "khaali": "do"}[link["wajah"]]), [(c["key"], c["kya"]) for c in k["chaal"] if c["sahi"]])

    def test_one_more_where_it_all_begins_helps_nobody(self):
        k = self.ask(ANAJ)
        first = next(c for c in k["chaal"] if c["key"] == "bori@khet")
        self.assertEqual((first["kya"], first["sahi"], first["hila"]), ("do", False, []))

    def test_it_is_said_that_it_stops_once_more_only_when_it_does(self):
        model, k = ghatna.se_parchi(ANAJ), self.ask(ANAJ)
        self.assertTrue(k["ant"])
        c, rest = next(c for c in k["chaal"] if c["sahi"]), ghatna.ruki_duniya(model, k["band"]).T
        run = ghatna.chalao(model, band=k["band"], haath={"t": rest, "kya": c["kya"], "key": c["key"], "kitne": 1}, T=rest + 90)
        self.assertLess(max(e["t0"] for e in run.kaam if e.get("f") == k["kise"] and e["k"] != "ruk"), rest + 60)


class TheStringOfWhy(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model = ghatna.se_parchi(LAMBI)

    def beats(self, band, f):
        return gk.kahani(LAMBI, self.model, band, f)

    def test_each_sentence_stands_with_its_own_event_and_nothing_goes_back(self):
        slip = deepcopy(LAMBI)
        slip["jagah"]["aangan"]["chhota"] = True
        rows = gk.kahani(slip, ghatna.se_parchi(slip), "f2", "f1")
        self.assertEqual([r["bol"] for r in rows][:6], ["Dekho, Aangan ne ek aata le liya.", "Ab Aangan ko yeh Phaatak ko dena hai.", "Lekin Phaatak band hai.", "Isliye aata Aangan ke paas hi reh gaye.",
                                                       "Ab Chakki agla aata kise de?", "Kahin jagah nahi. Isliye Chakki ka kaam bhi ruk gaya."])
        run = ghatna.ruki_duniya(ghatna.se_parchi(slip), "f2")
        put = next(e for e in reversed(run.kaam) if e["k"] == "do" and e["key"] == "aata@aangan")
        self.assertEqual((rows[0]["se"], rows[0]["tak"], rows[0]["nag"]), (round(put["t0"], 2), round(put["t1"], 2), [put["nag"]]))
        for band in ("f1", "f2", "f3", "f4"):
            for f in ghatna.kaun_ruka(self.model, band):
                rows = self.beats(band, f)
                self.assertTrue(all(a["tak"] <= b["se"] + 1e-6 and b["se"] <= b["tak"] for a, b in zip(rows, rows[1:])), (band, f))
                self.assertTrue(rows[-1]["khula"] and rows[-2]["khula"] and not rows[0].get("khula"))      # and last: had it not been shut

    def test_one_noun_has_one_gender(self):
        slip = deepcopy(LAMBI)
        slip["jagah"]["gali"]["ling"] = "f"
        slip["hisse"][-1]["naam"] = "Peeche ki gali"
        got = gk.ek_ling(slip)
        self.assertEqual(got["hisse"][-1]["ling"], "f")
        self.assertNotIn("ling", slip["hisse"][-1])                       # the writer's own slip stays as he wrote it
        self.assertNotIn("ling", got["hisse"][0])

    def test_what_is_written_by_a_sign_is_said_by_its_name(self):
        slip = json.loads(json.dumps(LAMBI).replace('"aata', '"e\\u207b'))
        self.assertEqual(gk.kahani(slip, ghatna.se_parchi(slip), "f2", "f1")[0]["bol"], "Dekho, Aangan mein ek aur electron aa gaya. Ab wahan jagah nahi bachi.")

    def test_a_long_chain_is_told_once_in_full_and_then_shortly(self):
        rows = [r["bol"] for r in self.beats("f4", "f2")]
        self.assertEqual(sum("aage le jaane ka kaam" in r for r in rows), 1)
        self.assertTrue(any("ka kaam to ruk chuka hai, isliye" in r for r in rows))

    def test_a_cart_is_seen_to_stand_and_the_next_one_behind_it(self):
        model = ghatna.se_parchi(ANAJ)
        said = [r["bol"] for r in gk.kahani(ANAJ, model, "f2", "f1")]
        self.assertTrue(any(re.search(r"kahan utaare\?$", r) for r in said), said)
        self.assertIn("Kahin jagah nahi. Isliye Bailgaadi wahin khadi reh gayi.", said)
        self.assertIn("Yahan se boriyan aage le jaane ka kaam Mandi ke truck ka hai.", said)
        self.assertIn("Uske peeche doosri Bailgaadi bhi aakar ruk gayi.", said)

    def test_one_thing_is_followed_from_its_beginning_to_its_end(self):
        rows = gk.safar(ANAJ, ghatna.se_parchi(ANAJ), ghatna.chalao(ghatna.se_parchi(ANAJ), T=150))
        said = [r["bol"] for r in rows if not r.get("chup")]
        self.assertEqual((said[0], said[1], said[-1]), ("Bori Bailgaadi par rakhi gayi.", "Bailgaadi Mandi ki taraf chali.", "Bori Ghar mein pahunch gayi."))
        self.assertEqual(len({r["nag"][0] for r in rows}), 1)
        rows = gk.safar(LAMBI, self.model, ghatna.chalao(self.model, T=90))
        self.assertEqual(len({r["nag"][0] for r in rows}), 3)          # wheat, flour, bread: what it becomes is followed on
        self.assertTrue(rows[-1]["bol"].startswith("Usse roti bani"))


class TheAsks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.game = gk.banao(LAMBI, seedhi=False)

    def test_a_closer_look_never_speaks_over_a_clock_that_stands(self):
        """"O₂ se 2 H₂O bane" was said while nothing went on: its seconds were made for a slower turn."""
        seen = 0
        for many in (1, 2, 4):
            slip = deepcopy(LAMBI)
            slip["hisse"][-1]["deta"] = {"roti@ghar": many}                # of four things in a turn the first comes early
            model = ghatna.se_parchi(slip)
            for b in gk.andar(slip, model, ghatna.chalao(model, T=60)):
                self.assertGreaterEqual(b["tak"] - b["se"], 0.25, b["bol"])
                seen += 1
        self.assertGreaterEqual(seen, 6)

    def test_no_answer_for_all_wins_and_every_answer_is_the_diarys(self):
        model = ghatna.se_parchi(LAMBI)
        self.assertEqual(self.game["kadam"][0]["kism"], "dekho")
        self.assertEqual(gk.andhe(self.game["kadam"]), [])
        for k in [k for k in self.game["kadam"][1:] if k["kism"] not in ("haath", "andar")]:
            stopped = set(ghatna.kaun_ruka(model, k["band"]))
            self.assertEqual({f for f, v in k["haal"].items() if v != ["chalega"]}, stopped)
            self.assertEqual(set(k["kahani"]), stopped)
            if k["kism"] == "kaise":
                self.assertGreater(len({tuple(v) for v in k["haal"].values()}), 1)
        self.assertEqual(gk.andhe([{"kism": "kaise", "haal": {"a": ["bhara"], "b": ["bhara"]}}]), ["step 1: 'bhara' for all of them is right"])

    def test_after_a_wrong_guess_a_question_that_can_be_answered_by_looking(self):
        seen = 0
        for k in [k for k in self.game["kadam"] if k["kism"] == "pakdo"]:
            for kaha, q in k["farq"].items():
                run, his = self.game["runs"][k["band"]], ghatna.ruki_duniya(ghatna.se_parchi(LAMBI), kaha)
                real = ghatna.ruki_duniya(ghatna.se_parchi(LAMBI), k["band"])
                self.assertNotEqual(real.ginti(q["key"], real.T), his.ginti(q["key"], his.T))      # the place does look otherwise
                order = ["f1", "f2", "f3", "f4"]
                place = {"gehu@godaam": 0, "aata@aangan": 1, "aata@dukaan": 2, "aata@gali": 3}[q["key"]]
                self.assertEqual(q["sahi"], "pehle" if order.index(k["band"]) < place else "baad")
                self.assertIn(k["band"], q["yahan"])                   # what is left to choose from still holds the true one
                self.assertEqual(run["band"], k["band"])
                seen += 1
        self.assertGreaterEqual(seen, 4)

    def test_a_heart_beats_on_when_what_its_cups_carry_finds_no_room(self):
        slip = {"schema": dp.SCHEMA, "point": "rahat", "naam": "Rahat", "cheez": {"paani": {}, "phasal": {}},
                "jagah": {"kuaan": {"naam": "Kuaan", "kahan": "a", "hai": {"paani": 9}}, "haudi": {"naam": "Haudi", "kahan": "b", "hai": {"paani": 1}, "seat": {"paani": 2}}, "khet": {"naam": "Khet", "kahan": "c", "hai": {"paani": 1}, "seat": {"paani": 3}}, "bahar": {"hai": {"phasal": 0}}},
                "hisse": [{"naam": "Dol", "gaadi": {"kitni": 2, "bhaar": 1, "chal": 2, "laad": 0.5, "rukti": False}, "leta": {"paani@kuaan": 1}, "deta": {"paani@haudi": 1}, "srot": "ours"},
                          {"naam": "Chakka", "kahan": "d", "chalata": ["Dol"], "srot": "ours"}, {"naam": "Nal", "kahan": "e", "leta": {"paani@haudi": 1}, "deta": {"paani@khet": 1}, "srot": "ours"},
                          {"naam": "Paudhe", "kahan": "f", "leta": {"paani@khet": 1}, "deta": {"phasal@bahar": 1}, "srot": "ours"}],
                "sach": [{"kya": "phasal@bahar", "hota": "badhta", "srot": "ours"}], "ruke": [{"band": "Paudhe", "ruka": ["Nal"], "chala": ["Chakka"], "srot": "ours"}]}
        self.assertEqual(dp.dekho(slip), [])
        asks = {k["band"]: k["haal"] for k in gk.banao(slip)["kadam"] if k["kism"] == "kaise"}
        self.assertEqual(asks["f4"]["f2"], ["chalega"])
        self.assertEqual(asks["f4"]["f3"], ["bhara"])
        self.assertRegex(dp.dekho(dict(slip, hisse=[dict(slip["hisse"][1], chalata=["Nal"]), *slip["hisse"][2:], slip["hisse"][0]]))[0], "'Nal' is no hissa with gaadi")

    def test_what_the_source_says_is_asked_of_the_diary(self):
        slip = dict(deepcopy(LAMBI), ruke=[{"band": "Phaatak", "chala": ["Tava"], "srot": "ours"}])
        with self.assertRaisesRegex(gk.KhelError, "the source says Tava goes on when Phaatak is shut; in this slip's world it stops"):
            gk.banao(slip)


class OnAPicture(unittest.TestCase):
    def test_everything_has_its_place_and_the_picture_is_told_what_it_lacks(self):
        self.assertEqual(gk.tasveer_jaanch(LAMBI, NAKSHA), [])
        m = gk.manch(gk.banao(LAMBI), NAKSHA)
        self.assertEqual(len(m["jagah"]["aangan"]["spots"]["aata"]), 3)
        gone = deepcopy(NAKSHA)
        del gone["at"]["Tava"]
        self.assertRegex(gk.tasveer_jaanch(LAMBI, gone)[0], "not found on the picture's map: Tava")
        far = deepcopy(NAKSHA)
        far["areas"]["Tava"], far["at"]["Tava"] = _box(2, 92, 12, 99), [7, 95]
        self.assertRegex(gk.tasveer_jaanch(LAMBI, far)[0], "'Tava' does not touch 'Gali'")


    def test_a_seat_inside_another_part_is_reached_at_that_parts_edge(self):
        """BIE's writer put the P700 inside its photosystem, and the carrier stood at the photosystem's side: "does not touch" (job bi2-d)."""
        deep = deepcopy(NAKSHA)
        deep["areas"]["Dukaan"], deep["at"]["Dukaan"] = _box(76, 45, 80, 55), [78, 50]
        deep["areas"]["Khidki"], deep["at"]["Khidki"] = _box(59, 20, 85, 90), [62, 80]
        said = [s for s in gk.tasveer_jaanch(LAMBI, deep) if "touch" in s]
        self.assertEqual(said, [])
        deep["areas"]["Khidki"] = _box(76, 20, 85, 90)
        deep["at"]["Khidki"] = [84, 80]
        self.assertRegex(" ".join(gk.tasveer_jaanch(LAMBI, deep)), "'Phaatak' does not touch 'Dukaan'")

    def test_a_row_of_beads_has_a_seat_on_each_bead(self):
        beads = deepcopy(NAKSHA)
        beads["areas"]["Aangan"]["mid"] = [[33, 50], [40, 50], [47, 50]]
        spots = gk.manch(gk.banao(LAMBI), beads)["jagah"]["aangan"]["spots"]["aata"]
        self.assertEqual([round(x) for x, _ in spots], [33, 40, 47])

    def test_a_places_name_does_not_stand_on_a_part(self):
        crowd = deepcopy(NAKSHA)
        crowd["areas"]["Chakki"], crowd["at"]["Chakki"] = _box(2, 20, 30, 40), [26, 30]      # over the top of the first place
        m = gk.manch(gk.banao(LAMBI), crowd)
        x, y = m["jagah"]["godaam"]["naam_at"]
        poly = m["hisse"]["f1"]["poly"]
        self.assertFalse(min(p[0] for p in poly) < x < max(p[0] for p in poly) and min(p[1] for p in poly) < y < max(p[1] for p in poly), (x, y))


class ALivingWorld(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.game = gk.banao(ANAJ)
        cls.game["manch"] = gk.manch(cls.game)

    def test_it_is_laid_out_whole_and_inside(self):
        m = self.game["manch"]
        self.assertEqual([m["ghar"][n]["pankti"] for n in ("khet", "mandi", "store", "ghar")], [0, 0, 0, 1])
        for f, g in m["gaadi"].items():
            self.assertEqual((g["raah"][0], g["raah"][-1], g["wapas"][0], g["wapas"][-1]), (g["A"], g["B"], g["B"], g["A"]), f)
            self.assertTrue(all(0 <= x <= jeeti.W and 0 <= y <= jeeti.H for x, y in g["raah"] + g["wapas"]), f)
        for n, j in m["jagah"].items():                                # what lies in a house lies within its walls
            q = m["ghar"][j["ghar"]]
            if q["roop"] in ("shed", "godaam"):
                self.assertTrue(all(abs(x - q["x"]) < q["m"] / 2 and y < q["y"] for x, y in j["spots"]["bori"]), n)
        self.assertEqual(dp.hukm(ANAJ), "")                           # nothing is to be drawn for it

    def test_every_kept_place_mover_and_thing_can_be_played(self):
        places, movers, things = [p for p in jeeti.JAGAHEN if p != "khet"], [m for m in jeeti.LAMBAI if m != "paidal"], list(jeeti.CHEEZEIN)
        for i in range(max(len(places), len(movers), len(things))):
            slip = deepcopy(ANAJ)
            slip["jagah"]["mandi"]["roop"], slip["jagah"]["store"]["roop"] = places[i % len(places)], places[(i + 3) % len(places)]
            slip["hisse"][0]["roop"], slip["hisse"][1]["roop"], slip["cheez"]["bori"]["roop"] = movers[i % len(movers)], movers[(i + 1) % len(movers)], things[i % len(things)]
            game = gk.banao(slip, kitne=1)
            m = gk.manch(game)
            for j in m["jagah"].values():
                for q in j["spots"].values():
                    self.assertTrue(all(0 < x < jeeti.W and 4 < y < 20 for x, y in q))
                    self.assertEqual(len({tuple(p) for p in q}), len(q))
            self.assertTrue(jeeti.saaman([dict(game, manch=m)])["cheez"])

    def test_a_thing_bie_does_not_keep_is_named(self):
        slip = deepcopy(ANAJ)
        slip["jagah"]["mandi"]["roop"] = "hawai adda"
        got, found = dp.bina_tasveer(slip)
        self.assertIsNone(got)
        self.assertRegex(found[0], "keeps no such thing yet: hawai adda; it has khet, shed")

    def test_the_kept_things_are_whole(self):
        kept = json.loads((jeeti.GHAR / "saamaan.json").read_text(encoding="utf-8"))
        def pictures(row):
            return {v for v in row.values() if isinstance(v, str) and v.endswith(".webp")} | {q for v in row.values() if isinstance(v, dict) for q in pictures(v)}
        files = pictures(kept)
        self.assertEqual(files, {p.name for p in jeeti.GHAR.glob("*.webp")})
        self.assertTrue(all((jeeti.GHAR / f).read_bytes()[8:12] == b"WEBP" for f in files))
        self.assertEqual(set(jeeti.SAAMAAN), set(kept["cheez"]))
        self.assertEqual(set(jeeti.SAWAARI), set(jeeti.LAMBAI))
        self.assertTrue({*jeeti.JAGAHEN, *jeeti.CHEEZEIN, *jeeti.LAMBAI} - {"khet", "paidal"} <= set(kept["cheez"]))
        for roop in set(jeeti.LAMBAI) - {"paidal"}:
            row = kept["cheez"][roop]
            self.assertTrue(all(0 < v < 1 for wheel in row["pahiye"] for v in wheel) and row["bed"][0] < row["bed"][1], roop)
        self.assertLess(sum((jeeti.GHAR / f).stat().st_size for f in files), 2_100_000)

    def test_he_walks_the_walk_of_bies_own_body(self):
        walk = jeeti.chaal()
        self.assertTrue(0.5 < walk["kadam"] < 0.9)                     # two steps, in heights
        thigh = [row[walk["ang"].index("jaangh.paas") * 3 + 2] for row in walk["fr"]]
        self.assertTrue(min(thigh) < -10 < 15 < max(thigh))
        self.assertTrue(all(abs(a - b) < 36 for a, b in zip(thigh, thigh[1:] + thigh[:1])), thigh)      # it goes round, and its end is led into its beginning


class ThePage(unittest.TestCase):
    def test_it_is_whole_and_its_scripts_read(self):
        a, b = gk.banao(ANAJ, kitne=1), gk.banao(LAMBI, kitne=1)
        a["manch"], b["manch"] = gk.manch(a), gk.manch(b, dict(NAKSHA, picture="chakki"))
        with tempfile.TemporaryDirectory() as box:
            out = Path(box) / "khel.html"
            got = gk.page([a, b], {"chakki": "data:image/png;base64,"}, out, "namuna")
            text = out.read_text(encoding="utf-8")
        self.assertEqual(got["kadam"], [k["kism"] for g in (a, b) for k in g["kadam"]])
        self.assertNotIn("/*__", text)
        self.assertIn("MANCH.jeeti", text)
        self.assertIn("MANCH.sukshm", text)
        self.assertNotIn(".webp", text)                                # every picture goes with it
        self.assertIsNone(jeeti.saaman([b]))
        if shutil.which("node"):
            for name in ("ghatna_khel.js", "ghatna_kaal.js", "ghatna_sukshm.js", "ghatna_jeeti.js"):
                self.assertEqual(subprocess.run(["node", "--check", str(gk.KHEL / name)], capture_output=True).returncode, 0, name)

    def test_what_was_stopped_on_its_way_is_still_in_hand(self):
        """The diary says the place is empty; so must the eye: a thing being put down when its carrier was stopped is not yet there (29 December 2026, found beside "it is empty")."""
        if not shutil.which("node"):
            self.skipTest("no node here")
        run = ghatna.ruki_duniya(ghatna.se_parchi(ANAJ), "f1")
        held = [e for e in run.kaam if e.get("ruki") and e["k"] in ("laad", "utaar")]
        rows = held + [{**e, "k": k, "ruki": [e["t0"] + part * 2, e["t0"] + 60], "t1": e["t0"] + 62.05} for e in run.kaam if e["k"] == "laad" for k in ("laad", "utaar") for part in (0.1, 0.45, 0.9)][:12]
        self.assertTrue(held or rows)
        js = "globalThis.window={};" + (gk.KHEL / "ghatna_kaal.js").read_text(encoding="utf-8") + ";const K=window.Kaal;console.log(JSON.stringify(" + json.dumps(rows) + ".map(e=>[e.k,K.haath(e,e.t0),K.haath(e,e.ruki[1],.5,.5),K.haath(e,e.t1),Array.from({length:40},(_,i)=>K.haath(e,e.t0+(e.t1-e.t0)*i/39)).every((v,i,a)=>!i||v>=a[i-1]-1e-9)])))"
        got = subprocess.run(["node", "-e", js.replace("window.Kaal = class", "window.Kaal = globalThis.Kaal = class")], capture_output=True, text=True)
        self.assertEqual(got.returncode, 0, got.stderr[-400:])
        for kind, first, stopped, last, onward in json.loads(got.stdout):
            self.assertAlmostEqual(first, 0)
            self.assertAlmostEqual(last, 1, places=3)
            self.assertTrue(onward)                                       # it never goes back
            self.assertTrue(stopped > 0.499 if kind == "laad" else stopped < 0.501, (kind, stopped))

    def test_no_subject_is_known_to_the_code(self):
        root = Path(gk.__file__).parent
        for path in (root / "ghatna_khel.py", root / "saancha" / "ghatna.py", root / "khel" / "ghatna_khel.js", root / "khel" / "ghatna_kaal.js", root / "khel" / "ghatna_sukshm.js"):
            code = re.sub(r'""".*?"""|#[^\n]*|//[^\n]*', "", path.read_text(encoding="utf-8"), flags=re.S)
            self.assertEqual(re.findall(r"(?i)\b(membrane|heart|enzyme|thylakoid|proton|electron|mandi|bori)\b", code), [], path.name)


if __name__ == "__main__":
    unittest.main()
