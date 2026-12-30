"""A chain that comes back to its start (a cyclic flow): what goes round is never used up, so a shut part has it all stuck before it. The part behind has then no room and
nothing to work on: two true reasons at once (bie/brain/saancha/ghatna.py, ``aur``). BIE's writer's four slips of 11.6.2 were refused for want of this (30 December 2026).
The ring is our own: buckets round a well."""
import unittest
from copy import deepcopy

from bie.brain import dhaara_parchi as dp
from bie.brain import ghatna_khel as gk
from bie.brain.saancha import ghatna
from tests.test_ghatna_khel import ANAJ, DOODH, LAMBI


def ring(there, seats=(2, 2, 2)):
    """Three who hand buckets round: ``there``: how many stand at the well, on the wall and by the field at first."""
    places = {n: {"naam": naam, "kahan": n, "hai": {"balti": k}, "seat": {"balti": s}, "chhota": True} for (n, naam), k, s in zip((("kuaan", "Kuaan"), ("munder", "Munder"), ("med", "Med")), there, seats)}
    return {"schema": dp.SCHEMA, "point": "x", "naam": "Balti ka chakkar", "cheez": {"balti": {"ling": "f", "bahut": "baltiyan"}, "dhoop": {}, "paani": {}},
            "jagah": {**places, "aasman": {"naam": "Aasman", "kahan": "s", "hai": {"dhoop": 14}}, "nala": {"naam": "Nala", "kahan": "n", "hai": {"paani": 14}}, "khet": {"naam": "Khet", "kahan": "k", "hai": {"paani": 0}}, "bahar": {"hai": {"dhoop": 0}}},
            "hisse": [{"naam": "Ramu", "kahan": "1", "leta": {"dhoop@aasman": 1, "balti@kuaan": 1}, "deta": {"balti@munder": 1, "dhoop@bahar": 1}, "srot": "ours"},
                      {"naam": "Shyam", "kahan": "2", "leta": {"balti@munder": 1}, "deta": {"balti@med": 1}, "srot": "ours"},
                      {"naam": "Gopal", "kahan": "3", "leta": {"balti@med": 1, "paani@nala": 1}, "deta": {"balti@kuaan": 1, "paani@khet": 1}, "srot": "ours"}],
            "sach": [{"kya": "paani@khet", "hota": "badhta", "srot": "ours"}]}


class ARing(unittest.TestCase):
    def test_what_lacks_two_things_goes_again_only_when_it_has_both(self):
        model = ghatna.se_parchi(ring((1, 1, 1)))
        run = ghatna.ruki_duniya(model, "f1")
        link = ghatna.kyun(model, "f1", "f3", run)[0]
        self.assertEqual((link["wajah"], link["key"], link["aur"]), ("bhara", "balti@kuaan", [["khaali", "balti@med"]]))
        self.assertTrue(ghatna.kaato(model, "f1", link, run))
        self.assertFalse(ghatna.kaato(model, "f1", {k: v for k, v in link.items() if k != "aur"}, run))      # one of the two is not enough
        self.assertFalse(ghatna.kaato(model, "f1", dict(link, key="balti@munder"), run))                      # and a place that is no cause is none, whatever else is given
        self.assertNotIn("aur", ghatna.kyun(model, "f2", "f1", ghatna.ruki_duniya(model, "f2"))[0])

    def test_both_answers_are_right_and_the_story_tells_both(self):
        for there, seats in (((1, 1, 1), (2, 2, 2)), ((2, 0, 1), (2, 2, 2)), ((2, 1, 1), (2, 2, 2)), ((2, 1, 1), (2, 2, 3))):
            game = gk.banao(ring(there, seats), kitne=3, seedhi=False)
            self.assertEqual(gk.andhe(game["kadam"]), [])
            self.assertGreaterEqual(sum(k["kism"] == "kaise" for k in game["kadam"]), 1)      # there is something to choose
            two = [(k, f) for k in game["kadam"] for f, v in (k.get("haal") or {}).items() if len(v) > 1]
            for k, f in two:
                self.assertEqual(k["haal"][f], ["bhara", "khaali"])
                said = [b["bol"] for b in k["kahani"][f]]
                self.assertTrue(any("saari baltiyan to" in s and "hi atki hain" in s for s in said), said)
                self.assertFalse(any("kise de?" in s for s in said))                              # one that holds nothing is not asked to whom it would give
        self.assertTrue(gk.banao(ring((1, 1, 1)), kitne=3))

    def test_a_chain_with_two_ends_is_told_as_before(self):
        for slip in (ANAJ, DOODH, LAMBI):
            slip = gk.ek_ling(deepcopy(slip))
            model = ghatna.se_parchi(slip)
            for h in model["hisse"]:
                run = ghatna.ruki_duniya(model, h["id"])
                for f in ghatna.kaun_ruka(model, h["id"]):
                    self.assertFalse(any("aur" in link for link in ghatna.kyun(model, h["id"], f, run)), (slip["naam"], h["id"], f))


if __name__ == "__main__":
    unittest.main()
