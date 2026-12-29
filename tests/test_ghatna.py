"""A world of separate things and its diary (bie/brain/saancha/ghatna.py). The chains are our own: a mill, and a cart between a field and a shed."""
import json
import unittest
from copy import deepcopy
from unittest import mock

from bie.brain.saancha import ghatna
from tests.test_dhaara_parchi import PARCHI

GAADI = {"cheez": {"bori": {}}, "jagah": {"khet": {"naam": "Khet", "roop": "khet", "hai": {"bori": 5}}, "shed": {"naam": "Shed", "roop": "shed", "hai": {"bori": 1}, "seat": {"bori": 3}}, "ghar": {"naam": "Ghar", "roop": "ghar", "hai": {"bori": 0}}},
         "hisse": [{"naam": "Gaadi", "gaadi": {"kitni": 2, "bhaar": 2, "chal": 5, "laad": 1}, "leta": {"bori@khet": 1}, "deta": {"bori@shed": 1}},
                   {"naam": "Log", "gaadi": {"kitni": 2, "bhaar": 1, "chal": 4, "laad": 1}, "leta": {"bori@shed": 1}, "deta": {"bori@ghar": 1}}]}
# a round of cups that never wait, driven by a wheel: water from a well to a tank, and a tap on the tank
RAHAT = {"cheez": {"paani": {}}, "jagah": {"kuaan": {"naam": "Kuaan", "kahan": "k", "hai": {"paani": 9}}, "haudi": {"naam": "Haudi", "kahan": "h", "seat": {"paani": 3}}, "khet": {"naam": "Khet", "kahan": "f", "hai": {"paani": 0}}},
         "hisse": [{"naam": "Dol", "gaadi": {"kitni": 2, "bhaar": 1, "chal": 2, "laad": 0.5, "rukti": False}, "leta": {"paani@kuaan": 1}, "deta": {"paani@haudi": 1}}, {"naam": "Chakka", "chalata": ["Dol"]},
                   {"naam": "Nal", "leta": {"paani@haudi": 1}, "deta": {"paani@khet": 1}}]}


class TheDiary(unittest.TestCase):
    def test_nothing_is_lost_and_nothing_is_at_two_places(self):
        for slip in (PARCHI, GAADI, RAHAT):
            model = ghatna.se_parchi(slip)
            for band in [None, *[h["id"] for h in model["hisse"]]]:
                self.assertEqual(ghatna.sach(ghatna.chalao(model, band=band, T=80)), [], band)

    def test_a_diary_that_lies_is_caught(self):
        run = ghatna.chalao(ghatna.se_parchi(PARCHI), T=30)
        for bend, says in ((lambda k: next(e for e in k if e["k"] == "do").update(slot=2), "two are put on|is not there|leave"), (lambda k: next(e for e in k if e["k"] == "do").update(nag=1), "never made or took"),
                           (lambda k: k.remove(next(e for e in k if e["k"] == "do")), "still in its hands")):
            was = deepcopy(run.kaam)
            bend(run.kaam)
            self.assertRegex(" ".join(ghatna.sach(run)), says)
            run.kaam = was
        shut = ghatna.chalao(ghatna.se_parchi(PARCHI), band="f2", T=30)
        shut.band_se = 3.0
        self.assertRegex(" ".join(ghatna.sach(shut)), "f2 is shut and works")

    def test_what_finds_no_room_stays_in_the_hand_and_a_full_place_is_seen_full(self):
        slip = deepcopy(PARCHI)
        slip["hisse"][0]["deta"] = {"aata@aangan": 2}                 # two at a time into three seats
        model = ghatna.se_parchi(slip)
        run = ghatna.ruki_duniya(model, "f2")
        self.assertEqual(run.ginti("aata@aangan", run.T), 3)
        self.assertEqual([len(e["haath"]) for e in run.kaam if e.get("f") == "f1" and e.get("haath")], [1])

    def test_a_cart_waits_loaded_before_a_full_place_and_the_next_one_behind_it(self):
        model = ghatna.se_parchi(GAADI)
        run = ghatna.ruki_duniya(model, "f2")
        waits = {who: why[0][0] for a, b, why, who in run.ruka["f1"] if b >= run.T - 1e-6}
        self.assertEqual(set(waits.values()), {"bhara", "qataar"})
        loaded = [e for e in run.kaam if e["k"] == "jaana" and e["f"] == "f1"]
        self.assertTrue(all(e["bed"] for e in loaded[-2:]))
        self.assertEqual(len({e["g"] for e in run.kaam if e["k"] == "utaar"}), 2)      # each cart's load is its own

    def test_where_it_can_be_seen_someone_walks_there_with_it(self):
        mill = {"cheez": {"bori": {}, "peti": {}}, "jagah": {"khet": {"naam": "Khet", "roop": "khet", "hai": {"bori": 3}}, "mill": {"naam": "Mill", "roop": "kaarkhana", "hai": {"peti": 0}}},
                "hisse": [{"naam": "Machine", "leta": {"bori@khet": 1}, "deta": {"peti@mill": 1}}]}
        took = lambda p: {round(e["t1"] - e["t0"], 2) for e in ghatna.chalao(ghatna.se_parchi(p), T=20).kaam if e["k"] == "do"}
        self.assertEqual(took(mill), {ghatna.DENA})
        self.assertEqual(took({**mill, "duniya": "jeeti"}), {ghatna.LE_JAANA})

    def test_going_round_and_round_keeps_no_world_awake(self):
        model = ghatna.se_parchi(RAHAT)
        run = ghatna.ruki_duniya(model, "f3")
        self.assertLess(run.T, 200)
        self.assertEqual(ghatna.bekaar(model, run), {"f1": "bhara"})
        self.assertNotIn("f1", ghatna.kaun_ruka(model, "f3"))          # it has not stopped: it goes round full


class Why(unittest.TestCase):
    def test_who_stops_in_what_order_and_every_link_is_a_cause(self):
        for slip in (PARCHI, GAADI, RAHAT):
            model = ghatna.se_parchi(slip)
            for h in model["hisse"]:
                run, ruka = ghatna.ruki_duniya(model, h["id"]), ghatna.kaun_ruka(model, h["id"])
                self.assertTrue(ruka or slip is RAHAT, h)
                for f in ruka:
                    way = ghatna.kyun(model, h["id"], f, run, ruka)
                    self.assertEqual((way[0]["f"], way[-1]["se"]), (f, h["id"]))
                    for link in way:
                        self.assertTrue(ghatna.kaato(model, h["id"], link, run), link)
                        self.assertLessEqual(ruka.get(link["se"], run.band_se), ruka.get(link["f"], run.T) + 1e-6, link)      # the cause stood first
        model = ghatna.se_parchi(PARCHI)
        self.assertEqual(sorted(ghatna.kaun_ruka(model, "f3"), key=ghatna.kaun_ruka(model, "f3").get), ["f2", "f1"])      # the jam goes back: the nearer one first
        self.assertEqual([x["wajah"] for x in ghatna.kyun(model, "f3", "f1")], ["bhara", "bhara"])
        self.assertEqual([x["wajah"] for x in ghatna.kyun(model, "f1", "f3")], ["khaali", "khaali"])

    def test_a_false_link_is_cut_and_nothing_happens(self):
        model = ghatna.se_parchi(PARCHI)
        run = ghatna.ruki_duniya(model, "f2")
        self.assertTrue(ghatna.kaato(model, "f2", {"f": "f1", "wajah": "bhara", "key": "aata@aangan", "se": "f2"}, run))
        self.assertFalse(ghatna.kaato(model, "f2", {"f": "f1", "wajah": "bhara", "key": "aata@dukaan", "se": "f2"}, run))      # room in the shop does not help the mill
        self.assertFalse(ghatna.kaato(model, "f2", {"f": "f1", "wajah": "khaali", "key": "gehu@godaam", "se": "f2"}, run))     # nor does more wheat

    def test_what_only_drives_is_a_cause_of_its_own(self):
        model = ghatna.se_parchi(RAHAT)
        way = ghatna.kyun(model, "f2", "f3")
        self.assertEqual([(x["f"], x["wajah"], x["se"]) for x in way], [("f3", "khaali", "f1"), ("f1", "chalak", "f2")])

    def test_who_stops_does_not_hang_on_the_times_code_has_chosen(self):
        self.assertEqual(set(ghatna.pakka(ghatna.se_parchi(PARCHI), "f2")), {"f1", "f3"})
        with mock.patch.object(ghatna, "kaun_ruka", side_effect=lambda m, b, tez=None: {"f1": 1.0} if (tez or {}).get("f3") == 1.8 else {"f1": 1.0, "f3": 2.0}):
            with self.assertRaisesRegex(ghatna.Galat, "hangs on how long f3 takes"):
                ghatna.pakka(ghatna.se_parchi(PARCHI), "f2")

    def test_the_same_world_gives_the_same_diary(self):
        a, b = (ghatna.chalao(ghatna.se_parchi(GAADI), band="f2", T=90) for _ in range(2))
        self.assertEqual(json.dumps(a.kaam), json.dumps(b.kaam))


if __name__ == "__main__":
    unittest.main()
