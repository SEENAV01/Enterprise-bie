"""From one heading to the one before it by asking why (bie/brain/kyun_paar.py). The village, its pump, field and mill are our own."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from bie.brain import kyun_paar as kp  # noqa: E402


def parchi(naam, cheez, jagah, hisse):
    return {"schema": "bie.dhaara-parchi/1", "point": naam, "naam": naam, "drishya": naam, "sach": [], "cheez": {c: {"nishan": "", "rang": "blue", **r} for c, r in cheez.items()},
            "jagah": {n: {"naam": r.pop("naam", n), "kahan": n, **r} for n, r in ((n, dict(r)) for n, r in jagah.items())}, "hisse": [{"kahan": h["naam"], "srot": "ours", **h} for h in hisse]}


KUAN = parchi("Kuan", {"paani": {}, "bijli": {"ling": "f"}}, {"zameen": {"hai": {"paani": 30}}, "tanki": {"naam": "Tanki", "hai": {"paani": 4}}, "taar": {"hai": {"bijli": 9}}},
              [{"naam": "Pump", "leta": {"paani@zameen": 1, "bijli@taar": 1}, "deta": {"paani@tanki": 1}}])
KHET = parchi("Khet", {"paani": {}, "beej": {}, "anaj": {}, "bhoosa": {}}, {"hauz": {"naam": "Tanki", "hai": {"paani": 9}}, "beejghar": {"hai": {"beej": 20}}, "khaliyan": {"hai": {"anaj": 2}}, "chhappar": {"hai": {"bhoosa": 0}}},
              [{"naam": "Kisaan ka khet", "leta": {"paani@hauz": 2, "beej@beejghar": 1}, "deta": {"anaj@khaliyan": 3, "bhoosa@chhappar": 1}}])
CHAKKI = parchi("Chakki", {"anaj": {}, "aata": {}, "bhoosa": {}, "roti": {"ling": "f"}}, {"bori": {"hai": {"anaj": 8}}, "thaila": {"hai": {"aata": 5}}, "bada": {"hai": {"bhoosa": 6}}, "tawa": {"hai": {"roti": 0}}},
                [{"naam": "Chakki", "leta": {"anaj@bori": 1}, "deta": {"aata@thaila": 1}}, {"naam": "Rasoi", "leta": {"aata@thaila": 1}, "deta": {"roti@tawa": 2}}])
GAON = [("1", KUAN), ("2", KHET), ("3", CHAKKI)]


class FromWhyToWhy(unittest.TestCase):
    def setUp(self):
        self.k = kp.jodo(GAON)

    def test_it_goes_back_through_the_headings_step_by_step(self):
        way = kp.seedhi(self.k, "roti", "bijli")
        self.assertEqual([(x["h"], x["naam"], x["kami"]) for x in way], [("3", "Rasoi", "aata@thaila"), ("3", "Chakki", "anaj@bori"), ("2", "Kisaan ka khet", "paani@hauz"), ("1", "Pump", "bijli@taar")])
        self.assertEqual([kp.bolo(self.k, x, "bijli") for x in way], ["Rasoi ko aata nahi mila.", "Chakki ko anaj nahi mila.", "Kisaan ke khet ko paani nahi mila.", "Pump ko bijli nahi mili."])

    def test_every_step_is_a_fact_of_a_slip(self):
        by = {h["naam"]: h for _, p in GAON for h in p["hisse"]}
        for band in ("bijli", "beej", "Pump", "Kisaan ka khet"):
            for a, b in zip(way := kp.seedhi(self.k, "roti", band), way[1:]):
                self.assertIn(a["kami"], by[a["naam"]]["leta"])
                self.assertIn(a["kami"].split("@")[0], {k.split("@")[0] for k in by[b["naam"]]["deta"]})      # who comes next is who would have given it

    def test_what_does_not_hang_on_it_goes_on(self):
        stop = kp.ruke(self.k, "beej")
        self.assertNotIn("Pump", {self.k["hisse"][i]["naam"] for i in stop})
        self.assertIsNone(kp.seedhi(self.k, "roti", "bhoosa"))                    # nobody lives on straw here
        self.assertIsNone(kp.seedhi(self.k, "sona", "bijli"))

    def test_how_far_it_runs_on(self):
        self.assertEqual([(x["h"], x["naam"]) for x in kp.aage(self.k, "Pump", "1")], [("2", "Kisaan ka khet"), ("3", "Chakki"), ("3", "Rasoi")])
        self.assertEqual(kp.aage(self.k, "Rasoi", "3"), [])

    def test_a_round_keeps_itself_going_and_its_stop_goes_round(self):
        ghoom = parchi("Bagh", {"beej": {}, "phal": {}, "khaad": {"ling": "f"}}, {"tokri": {"hai": {"beej": 6}}, "chatai": {"hai": {"phal": 0}}, "dher": {"hai": {"khaad": 9}}},
                       [{"naam": "Maali", "leta": {"beej@tokri": 1, "khaad@dher": 1}, "deta": {"phal@chatai": 1}}, {"naam": "Chhilne wala", "leta": {"phal@chatai": 1}, "deta": {"beej@tokri": 1}}])
        k = kp.jodo([("1", ghoom)])
        self.assertEqual(kp.ruke(k, "bijli"), {})
        self.assertEqual([x["naam"] for x in kp.seedhi(k, "beej", "khaad")], ["Chhilne wala", "Maali"])
        self.assertEqual(kp.seedhi(k, "beej", "khaad")[1]["kami"], "khaad@dher")   # not the seed, which ran out only later

    def test_two_places_that_a_heading_keeps_apart_stay_apart(self):
        """H⁺ that is made in the lumen is not the H⁺ that is taken in the stroma."""
        do = parchi("Do tanki", {"paani": {}, "ghol": {}}, {"upar": {"naam": "Upar", "hai": {"paani": 5}}, "neeche": {"naam": "Neeche", "hai": {"paani": 5}}, "dibba": {"hai": {"ghol": 3}}}, [{"naam": "Chhanni", "leta": {"ghol@dibba": 1}, "deta": {"paani@neeche": 1}}])
        peena = parchi("Peena", {"paani": {}}, {"u": {"naam": "Upar", "hai": {"paani": 5}}, "gilas": {"hai": {}}}, [{"naam": "Mez", "leta": {"paani@u": 1}, "deta": {}}])
        k = kp.jodo([("1", do), ("2", peena)])
        self.assertEqual(kp.dete(k, 1, "paani@u"), [])
        peena["jagah"]["u"]["naam"] = "Matka"                                     # a place that the other heading does not know: it is water that is made there
        self.assertEqual(kp.dete(kp.jodo([("1", do), ("2", peena)]), 1, "paani@u"), [0])

    def test_light_is_shut_too(self):
        patti = parchi("Patti", {"dhoop": {"roshni": True}, "sugar": {"ling": "f"}}, {"upar": {"hai": {"dhoop": 1}}, "ghar": {"hai": {"sugar": 0}}}, [{"naam": "Patti", "ling": "f", "leta": {"dhoop@upar": 1}, "deta": {"sugar@ghar": 1}}])
        k = kp.jodo([("1", patti)])
        self.assertEqual([kp.bolo(k, x, "roshni") for x in kp.seedhi(k, "sugar", "roshni")], ["Patti par roshni nahi padi."])


if __name__ == "__main__":
    unittest.main()
