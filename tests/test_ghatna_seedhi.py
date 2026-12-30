"""A chain's world opened step by step by the child's own hand (bie/brain/ghatna_seedhi.py; Navin, 30 December 2026, 11:55: "na bahut jyada, na bahut kam, progressive way"). The worlds are ours, of no book."""
import unittest
from copy import deepcopy

from bie.brain import ghatna_khel as gk
from bie.brain import ghatna_jama as gj
from bie.brain import ghatna_seedhi as gs
from bie.brain.saancha import ghatna
from tests.test_dhaara_parchi import PARCHI
from tests.test_ghatna_barabar import BAGH as _B  # noqa: F401  (a cycle that gives something away)
from tests.test_ghatna_khel import LAMBI


def bana(slip):
    p = gk.ek_ling(deepcopy(slip))
    model = ghatna.se_parchi(p)
    return p, model, gs.kadam(p, model)


class EkEkKadam(unittest.TestCase):
    def test_only_one_works_at_a_time_and_nobody_waits_for_ever(self):
        for slip in (LAMBI, PARCHI, _B):
            _, model, _ = bana(slip)
            run = ghatna.chalao(model, T=120.0, ek_ek=True)
            turns = [e for e in run.kaam if e["k"] == "kaam"]
            self.assertEqual({e["f"] for e in turns}, {h["id"] for h in model["hisse"] if h["leta"]}, slip["naam"])
            for a, b in zip(turns, turns[1:]):
                given = [x["t1"] for x in run.kaam if x["k"] == "do" and x["f"] == a["f"] and a["t0"] <= x["t0"] < b["t0"]]
                self.assertGreaterEqual(b["t0"] + 1e-6, max([a["t1"], *given]) + ghatna.THEHRO - 0.05)      # what he gave has come, and has been seen to lie there
            self.assertEqual(ghatna.sach(run), [])
            self.assertGreater(turns[-1]["t0"], 100.0)                                                       # the world does not stand still for one that holds what he cannot put down

    def test_each_step_is_one_new_part_and_the_order_is_the_worlds_own(self):
        for slip in (LAMBI, PARCHI, _B):
            _, model, got = bana(slip)
            self.assertIsNotNone(got, slip["naam"])
            step, run = got[0], got[1]["ek"]
            names = [q["f"] for q in step["padaav"]]
            self.assertEqual(sorted(names), sorted(h["id"] for h in model["hisse"]))                        # every part once, one at a time
            by = {h["id"]: h for h in model["hisse"]}
            for i, q in enumerate(step["padaav"]):
                need = by[q["f"]]["leta"]
                self.assertEqual({k: sum(1 for _, x in q["lena"] if x == k) for k in need}, need)             # what he is asked to bring is what the part takes
                for key, n in need.items():
                    self.assertGreaterEqual(run.ginti(key, q["a"] - 0.02) if i else model["jagah"][key.split("@")[1]]["hai"][key.split("@")[0]], n, (slip["naam"], q["f"], key))      # and it lies there to be brought
                self.assertEqual(bool(q["poochho"]), i >= gs.BATAO)                                          # help goes down
                if i:
                    self.assertGreaterEqual(q["a"], step["padaav"][i - 1]["b"])

    def test_never_more_than_four_things_move_at_once(self):
        """What moves: a thing that is being taken, made, given. Counted in the diary's own time over the steps; what one turn brings forth at once is counted too."""
        for slip in (LAMBI, PARCHI, _B):
            step, run = bana(slip)[2][0], bana(slip)[2][1]["ek"]
            most = 0
            for i in range(int(step["padaav"][-1]["b"] / 0.05)):
                t = i * 0.05
                most = max(most, sum(1 for e in run.kaam if e["k"] == "do" and e["t0"] <= t < e["t1"]) + sum(1 for e in run.kaam if e["k"] == "kaam" and e["t0"] <= t < e["t1"]))
            self.assertLessEqual(most, 4, slip["naam"])

    def test_light_begins_where_it_can(self):
        slip = deepcopy(LAMBI)
        self.assertNotIn("roshni", {k for q in bana(slip)[2][0]["padaav"] for k in q})
        slip["hisse"][0]["bina"] = ["roshni"]
        first = bana(slip)[2][0]["padaav"][0]
        self.assertTrue(first["roshni"])
        self.assertIn("Light", " ".join(b["bol"] for b in first["kaho"]) + "Light" * any("light" in b["bol"] for b in first["kaho"]))

    def test_the_game_begins_with_it_and_asks_little_after_it(self):
        game = gk.banao(LAMBI)
        self.assertEqual([k["kism"] for k in game["kadam"]], ["seedhi", "kaise", "pakdo"])
        self.assertIn("ek", game["runs"])
        self.assertEqual(gk.banao(LAMBI, seedhi=False)["kadam"][0]["kism"], "dekho")                         # as before, where it is asked for so

    def test_what_is_asked_after_it_is_asked_in_the_same_calm_world(self):
        """Never more than four things on their way at once, in any run that the child sees; who stops when a part is shut is worked out anew there, and is the same however long each part takes."""
        hilta = lambda r, t: sum(1 for e in r["kaam"] if e["k"] in ("kaam", "do", "aaya") and e["t0"] <= t < (e["t1"] or r["T"]))
        for slip in (LAMBI, PARCHI):
            game = gk.banao(slip)
            self.assertEqual(game.get("dheere"), 1, slip["naam"])
            self.assertGreaterEqual(len(game["kadam"]), 3)
            for k in game["kadam"][1:]:
                self.assertLessEqual(max(hilta(game["runs"][k["band"]], i * 0.1) for i in range(int(game["runs"][k["band"]]["T"] * 10))) if k.get("band") else 0, 4, (slip["naam"], k["kism"]))
            busy = gk.banao(slip, seedhi=False)
            self.assertNotIn("dheere", busy)
        full = gk.banao(_B, seedhi=False)["runs"][""]
        self.assertGreater(max(hilta(full, i * 0.1) for i in range(300)), 4)                                         # what he saw before, all at once
        self.assertEqual([k["kism"] for k in gk.banao(_B)["kadam"]], ["seedhi", "barabar", "jama", "pakdo"])          # where the calm world has nothing to say beforehand, it is asked in the full one

    def test_one_who_holds_what_he_cannot_put_down_keeps_nobody_waiting(self):
        model = ghatna.se_parchi(gk.ek_ling(deepcopy(_B)))
        for f in ("f1", "f2", "f4"):
            quiet = gs.kadam(deepcopy(_B), model)[2][0]
            run = ghatna.ruki_duniya(quiet, f)
            self.assertEqual(ghatna.sach(run), [])
            stop = ghatna.pakka(quiet, f)
            self.assertTrue(stop)
            self.assertTrue(all(ghatna.kaato(quiet, f, link, run) for g in stop for link in ghatna.kyun(quiet, f, g, run, stop)), f)

    def test_he_who_gives_is_seen_before_he_who_takes(self):
        """The potter's yard, its parts written down in no order and something lying ready at every place: the order is still from the clay on, and nobody is opened before there is what he works on."""
        place = lambda hai, seat=None: {"naam": "", "hai": hai, "seat": seat or {}, "bhare": {}}
        part = lambda i, leta, deta: {"id": i, "naam": i, "leta": leta, "deta": deta, "der": 2.0}
        yard = {"jagah": {"gaddha": place({"mitti": 9}), "chaak_ke_paas": place({"mitti": 0}, {"mitti": 3}), "dhoop": place({"kachcha": 1}, {"kachcha": 4}), "bhatti": place({"sookha": 1}, {"sookha": 4}), "haat": place({"pakka": 1}), "galla": place({"paisa": 0})},
                "hisse": [part("bechna", {"pakka@haat": 1}, {"paisa@galla": 1}), part("pakana", {"sookha@bhatti": 1}, {"pakka@haat": 1}), part("sukhana", {"kachcha@dhoop": 1}, {"sookha@bhatti": 1}),
                          part("chaak", {"mitti@chaak_ke_paas": 1}, {"kachcha@dhoop": 1}), part("khodna", {"mitti@gaddha": 1}, {"mitti@chaak_ke_paas": 1})]}
        run = ghatna.chalao(yard, T=60.0, ek_ek=True)
        self.assertEqual(list(dict.fromkeys(e["f"] for e in run.kaam if e["k"] == "kaam")), ["khodna", "chaak", "sukhana", "pakana", "bechna"])
        self.assertEqual(ghatna.sach(run), [])

    def test_the_same_thing_on_both_sides_is_named_with_its_place(self):
        slip = deepcopy(_B)
        for thing in ("paudha", "beej"):
            slip["cheez"][thing] = {**slip["cheez"][thing], "bahut": "daane"}
        model = ghatna.se_parchi(slip)
        said = lambda q: gj.kadam(q, model, "f2", ghatna.ruki_duniya(model, "f2"), ghatna.kaun_ruka(model, "f2"), gk.Bol(q, model))["jawab"]
        self.assertRegex(said(slip), "Kyari mein daane jama hu.*mein daane")
        self.assertNotIn("Kyari mein", said(_B))                       # where the names differ they are enough

    def test_names_bend_and_signs_keep_their_letters(self):
        self.assertEqual([gk.tirchha(n) for n in ("Paani todne wala", "Pehla acceptor", "FCI ka truck", "Tava", "Seema")], ["Paani todne wale", "Pehle acceptor", "FCI ke truck", "Tava", "Seema"])
        self.assertEqual([gk.bada(n) for n in ("e⁻ acceptor ne", "pH badha", "mRNA bana", "electron gaya", "ऊर्जा")], ["e⁻ acceptor ne", "pH badha", "mRNA bana", "Electron gaya", "ऊर्जा"])

    def test_a_world_with_carts_has_none_yet(self):
        from tests.test_ghatna_sudhaar import ANAJ
        p = gk.ek_ling(deepcopy(ANAJ))
        self.assertIsNone(gs.kadam(p, ghatna.se_parchi(p)))


if __name__ == "__main__":
    unittest.main()
