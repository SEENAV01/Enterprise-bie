"""What a line says happens is seen happening (bie/brain/hote_hue.py, NIYAM TG-248; 2 January 2027). A balloon on a table, a kettle, an umbrella in the sun, a workshop: our own, and no lesson of BIE's."""
import json
import sys
import tempfile
import unittest
from unittest import mock
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools"), str(ROOT / "tests")]

import film_build  # noqa: E402
from bie.brain import chhaya_film, hote_hue, studio_film, tasveer_karo  # noqa: E402

GOL = lambda x, y, r: [[x + r, y], [x + .7 * r, y + 1.25 * r], [x, y + 1.78 * r], [x - .7 * r, y + 1.25 * r], [x - r, y], [x - .7 * r, y - 1.25 * r], [x, y - 1.78 * r], [x + .7 * r, y - 1.25 * r]]
area = lambda x, y, r: {"poly": GOL(x, y, r), "box": [x - r, y - 1.78 * r, x + r, y + 1.78 * r], "share": 9.0}
MAPS = {"worlds": {
    "Mez": {"picture": "mez-1", "type": "photo", "at": {"Gubbara": [50, 45], "Nal": [12, 20]}, "areas": {"Gubbara": area(50, 45, 16)}, "haalat_naam": {"mez-1": "tana", "mez-2": "pichka"}, "haalat_at": {"mez-2": {"at": {}, "areas": {"Gubbara": area(50, 52, 9)}}}},
    "Chulha": {"picture": "chulha", "type": "cutaway", "at": {"Ketli": [50, 60], "Tonti": [52, 40], "Hawa": [60, 8]}, "areas": {}},
    "Chhat": {"picture": "chhat-1", "type": "photo", "at": {"Chhaata": [60, 45], "Suraj": [20, 6], "zameen": [80, 78]}, "areas": {"Chhaata": area(60, 45, 12)}, "haalat_naam": {"chhat-1": "khula", "chhat-2": "simta"}, "haalat_at": {"chhat-2": {"at": {}, "areas": {"Chhaata": {"poly": [], "box": []}}}}},
    "Karkhana": {"picture": "karkhana", "type": "cutaway", "at": {"Enzymes": [40, 60], "ghol": [50, 40], "bahar": [85, 60]}, "areas": {"ghol": area(50, 40, 22)}},
    "Takhta": {"vastu": [{"card": "x"}], "at": {}}}}
KOSH = [{"naam": "Paani", "scale": "anu", "smiles": "O", "sutra": "H2O"}, {"naam": "Bhaap", "scale": "anu", "smiles": "O", "sutra": "H2O"}, {"naam": "Roshni", "scale": "anu"}, {"naam": "Gubbara", "scale": "roz"}, {"naam": "Sugar", "scale": "anu"}, {"naam": "Ghuli cheezein", "scale": "anu"}, {"naam": "Enzymes", "scale": "anu"}]


def form(world, rows, scale="roz"):
    """``rows``: [(the line's words, its kriya, its entries)] -> the entries after ``form_mein``, line by line."""
    tags = {"vastu_kosh": KOSH, "duniya": [{"naam": world, "scale": scale}], "lines": [{"n": n, "duniya": world, "kriya": k} for n, (_, k, _) in enumerate(rows, 1)]}
    out = hote_hue.form_mein({str(n): es for n, (_, _, es) in enumerate(rows, 1)}, tags, json.loads(json.dumps(MAPS)), [t for t, _, _ in rows])
    return [out[str(n)] for n in range(1, len(rows) + 1)]


def likha(world, rows, scale="roz"):
    """The lines through the writer: (sentences, report)."""
    full = [{"n": n, "duniya": world, "kriya": k, "kaam": ["samjhaana"], "shape": "kram", "shabd": "", "raasta": "", "badlaav": "", "dekhna": "", "cheezein": [], "karo": es} for n, (_, k, es) in enumerate(rows, 1)]
    film, report = chhaya_film.write({"duniya": [{"naam": world, "scale": scale}], "vastu_kosh": KOSH, "lines": full}, json.loads(json.dumps(MAPS)), [{"roman": t} for t, _, _ in rows])
    return [s for sh in film["shots"] for s in sh["sentences"]], report


FULL, FLAT = {"haalat": "mez-1", "shabd": "bhara", "kiska": "Gubbara"}, {"haalat": "mez-2", "shabd": "ghata", "kiska": "Gubbara"}


class WhatItWasBefore(unittest.TestCase):
    def test_what_fills_begins_flat_and_what_it_holds_comes_in(self):
        (got,) = form("Mez", [("Gubbara paani se bhara", "bharna-khaali", [FULL])])
        self.assertEqual([e.get("haalat") for e in got[:2]], ["mez-2", "mez-1"])
        self.assertEqual({k: v for k, v in got[2].items() if k != "shabd"}, {"ginti": "Paani", "par": "Gubbara", "pehle": 2, "kitne": 9, "chaal": "dheema"})

    def test_what_only_stands_so_stays(self):
        for kriya, e in (("dikhna", FULL), ("bharna-khaali", dict(FULL, jhat=1)), ("bharna-khaali", {k: v for k, v in FULL.items() if k != "kiska"})):
            self.assertEqual(form("Mez", [("Gubbara paani se bhara", kriya, [e])]), [[e]])

    def test_nor_what_the_line_before_has_left_full(self):
        got = form("Mez", [("Gubbara paani se bhara", "bharna-khaali", [FULL]), ("Woh bhara hi rehta hai", "bharna-khaali", [FULL])])
        self.assertEqual(got[1], [FULL])

    def test_a_board_is_left_alone(self):
        rows = [{"badlo": "x", "maan": {"a": 1}}]
        self.assertEqual(form("Takhta", [("Gubbara bhara", "bharna-khaali", rows)]), [rows])

    def test_the_state_before_is_found_by_its_name(self):
        names = {"a": "khula", "b": "band", "c": "aadha khula"}
        self.assertEqual((hote_hue.ulta("b", names), hote_hue.ulta("a", names), hote_hue.ulta("x", {"x": "laal", "y": "neela"})), ("a", "b", ""))


class APushIsSeenToPush(unittest.TestCase):
    PUSH = {"dabaav": "Gubbara", "disha": "bahar", "zor": 2, "shabd": "dabaav"}

    def test_the_wall_gives_and_the_arrows_stay(self):
        """Navin, 2 January 2027, 10:16: the arrows and needles go on beside what happens."""
        rows = [("Paani se bhara gubbara deewar par dabaav dalta hai", "bharna-khaali", [FULL, self.PUSH])]
        (got,) = form("Mez", rows)
        push = next(e for e in got if e.get("dabaav"))
        self.assertEqual(push["phool"], "mez-2")
        (s,), report = likha("Mez", [(rows[0][0], rows[0][1], got)])
        self.assertEqual(report["phool"], {1: ["mez-2", "dabaav"]})
        self.assertEqual(sum(x["kind"] == "arrow" for x in s["sketch"]), tasveer_karo.TEER)

    def test_when_it_empties_the_push_goes_with_what_pushed(self):
        got = form("Mez", [("Paani se bhara gubbara dabaav dalta hai", "bharna-khaali", [FULL, self.PUSH]), ("Paani ghata, toh gubbara dheela pad gaya", "bharna-khaali", [dict(FULL, shabd="ghata"), FLAT])])
        gone = next(e for e in got[1] if e.get("dabaav"))
        self.assertEqual((gone["hate"], "phool" in gone), ("gubbara", False))
        out = next(e for e in got[1] if e.get("ginti"))
        self.assertEqual((out["pehle"], out["kitne"]), (9, 2))
        (s,), _ = likha("Mez", [("Paani ghata, toh gubbara dheela pad gaya", "bharna-khaali", got[1])])
        arrows = [x for x in s["sketch"] if x["kind"] == "arrow"]
        self.assertEqual(({x["on"] for x in arrows}, {u["id"] for u in s["unsketch"]} >= {x["id"] for x in arrows}), ({""}, True))

    def test_a_push_on_a_thing_of_one_state_keeps_its_arrows_alone(self):
        self.assertEqual(form("Chhat", [("Hawa chhaate par dabaav dalti hai", "dabna", [{"dabaav": "Chhaata", "disha": "andar", "zor": 1}])]), [[{"dabaav": "Chhaata", "disha": "andar", "zor": 1}]])


class VapourLightAndWork(unittest.TestCase):
    def test_vapour_goes_as_vapour_and_less_of_it_when_it_is_stopped(self):
        got = form("Chulha", [("Ketli se bhaap nikalti hai", "aana-jaana", [{"chale": "Bhaap", "se": "Ketli", "tak": "Hawa", "kitne": 6}]), ("Dhakkan se bhaap rukti hai", "aana-jaana", [{"raftaar": "Bhaap", "se": "Ketli", "tak": "Hawa", "pehle": 3, "kitne": 0}])])
        self.assertEqual([(e["bhaap"], e["pehle"], e["kitne"]) for (e,) in got], [("Bhaap", 1.0, 1.0), ("Bhaap", 1.0, 0.0)])
        little = lambda **more: form("Chulha", [("Ketli se bhaap", "aana-jaana", [{"chale": "Bhaap", "se": "Ketli", "tak": "Hawa", **more}])])[0][0]
        self.assertEqual((little(kitne=2)["kitne"], little(kitne=3, phir="atke")["kitne"]), (.5, 0.0))      # "less water flies off" is less of it; what is held back stops
        (s, _), _ = likha("Chulha", [("Ketli se bhaap nikalti hai", "aana-jaana", got[0]), ("Aur bas", "dikhna", [])])
        h = s["hote"][0]
        self.assertEqual((h["kya"], h["what"], h["muh"]), ("bhaap", "drop", [52.0, 40.0]))           # out at the spout, and by the eye seen as drops
        self.assertLess(h["tak"][1], h["muh"][1])

    def test_what_stops_it_is_seen_to_shut(self):
        """11.10.4 b, line 21: "the door shut, and the water flew off less" began with vapour going through a shut door."""
        MAPS["worlds"]["Chulha"].update(picture="chulha-1", haalat_naam={"chulha-1": "khula", "chulha-2": "band"}, haalat_at={"chulha-2": {"at": {}}})
        self.addCleanup(lambda: [MAPS["worlds"]["Chulha"].pop(k) for k in ("haalat_naam", "haalat_at")])
        rows = [("Dhakkan band hua", "khulna-band", [{"haalat": "chulha-2", "shabd": "band", "jhat": 1}]), ("Dhakkan band hua toh bhaap kam ho gayi", "aana-jaana", [{"raftaar": "Bhaap", "se": "Ketli", "tak": "Hawa", "pehle": 3, "kitne": 1, "shabd": "kam"}])]
        for more in ([], [{"haalat": "chulha-2", "shabd": "kam", "jhat": 1}]):             # said again that it stands shut, or not
            got = form("Chulha", [rows[0], (rows[1][0], rows[1][1], more + rows[1][2])])[1]
            self.assertEqual([(e.get("haalat"), e.get("kiska"), e.get("shabd")) for e in got[:2]], [("chulha-1", None, "kam"), ("chulha-2", "Tonti", "kam")])
            self.assertEqual(("bhaap" in got[2], len(got)), (True, 3))

    def test_light_falls_side_by_side_and_what_shrinks_is_first_seen_wide(self):
        rows = [("Simta chhaata roshni bhi kam rokta hai", "aana-jaana", [{"haalat": "chhat-2", "shabd": "simta", "jhat": 1}, {"chale": "Roshni", "se": "Suraj", "tak": "zameen", "kitne": 4}, {"chale": "Roshni", "se": "Suraj", "tak": "Chhaata", "kitne": 2, "shabd": "roshni"}])]
        (got,) = form("Chhat", rows)
        self.assertEqual([e["haalat"] for e in got if e.get("haalat")], ["chhat-1", "chhat-2"])
        with mock.patch.dict(MAPS["worlds"]["Chhat"], {"haalat_naam": {"chhat-0": "naya", **MAPS["worlds"]["Chhat"]["haalat_naam"]}}):                             # and not as it was before its first picture
            self.assertEqual([e["haalat"] for e in form("Chhat", rows)[0] if e.get("haalat")], ["chhat-1", "chhat-2"])
        rays = [e for e in got if e.get("kirnein")]
        self.assertEqual((len(rays), rays[0]["kirnein"], rays[0]["shabd"], any(e.get("chale") for e in got)), (1, "Chhaata", "", False))
        (s,), _ = likha("Chhat", [(rows[0][0], rows[0][1], got)])
        self.assertEqual((s["hote"][0]["kya"], len(s["hote"][0]["poly"])), ("kirnein", 8))

    def test_light_on_open_ground_goes_as_before(self):
        row = [{"chale": "Roshni", "se": "Suraj", "tak": "zameen", "kitne": 4}]
        self.assertEqual(form("Chhat", [("Roshni zameen par aati hai", "aana-jaana", row)]), [row])

    def test_each_ray_is_asked_until_when_the_thing_is_there(self):
        wide, thin = GOL(50, 50, 16), GOL(50, 50, 5)
        stands = hote_hue.nishan(wide)
        shrinks = hote_hue.nishan(wide, [(1.0, GOL(50, 50, 10)), (2.0, thin)])
        caught = lambda rows, t: sum(t < q[2] for q in rows)
        self.assertGreater(caught(stands, 0), 20)
        self.assertEqual(caught(stands, 0), caught(stands, 50))
        self.assertGreater(caught(shrinks, 0), caught(shrinks, 1.5))
        self.assertGreater(caught(shrinks, 1.5), caught(shrinks, 2.5))
        self.assertGreater(caught(shrinks, 2.5), 0)

    def test_an_enzyme_that_slows_is_seen_at_its_work_and_its_needle_falls_with_it(self):
        (got,) = form("Karkhana", [("Enzymes ka kaam dheema padta hai", "dheema", [{"paimana": "Enzymes ka kaam", "roop": "meter", "pehle": .85, "kitne": .2, "shabd": "dheema"}])], "anu")
        self.assertEqual([next(iter(e)) for e in got], ["paimana", "kaam"])
        self.assertGreater(got[1]["pehle"], got[1]["kitne"])
        self.assertEqual(got[0]["shabd"], got[1]["shabd"])
        (two,) = form("Karkhana", [("Sateh ghatti hai aur enzymes ka kaam bhi", "dheema", [{"paimana": "sateh", "pehle": .9, "kitne": .4, "shabd": "Sateh"}, {"paimana": "Enzymes ka kaam", "pehle": .85, "kitne": .2, "shabd": "kaam"}])], "anu")
        self.assertEqual([e["shabd"] for e in two], ["Sateh", "kaam", "kaam"])        # each needle on the word of what it measures
        (made,) = form("Karkhana", [("Sugar dheere banti hai", "dheema", [{"raftaar": "Sugar", "se": "Enzymes", "tak": "bahar", "pehle": 3, "kitne": 1, "shabd": "dheere"}])], "anu")
        self.assertEqual((made[0]["kaam"], made[0]["de"], any(e.get("raftaar") for e in made)), ("Enzymes", ["Sugar"], False))
        (s,), _ = likha("Karkhana", [("Enzymes ka kaam dheema padta hai", "dheema", got)], "anu")
        self.assertEqual((s["hote"][0]["kya"], s["hote"][0]["jagah"][0][:2]), ("kaam", [40, 60]))

    def test_what_is_dissolved_is_all_over_the_water(self):
        (got, after) = form("Karkhana", [("Reactions paani mein ghuli cheezon ke beech hoti hain", "jamna", [{"ginti": "Paani", "par": "ghol", "pehle": 0, "kitne": 5}, {"chale": "Ghuli cheezein", "se": "ghol", "tak": "Enzymes", "kitne": 3}]),
                                      ("Paani ghat gaya", "kam", [{"ginti": "Paani", "par": "ghol", "pehle": 5, "kitne": 2}])], "anu")
        self.assertEqual([(e["ginti"], e["par"], e["faile"]) for e in got], [("Paani", "ghol", 1), ("Ghuli cheezein", "ghol", 1)])
        self.assertEqual(after[0]["faile"], 1)                                    # on the next line they stand where they stood
        (s, t), _ = likha("Karkhana", [("Reactions paani mein ghuli cheezon ke beech hoti hain", "jamna", got), ("Paani ghat gaya", "kam", after)], "anu")
        water, other = (d["spots"] for d in s["dher"])
        self.assertEqual(water, t["dher"][0]["spots"])
        self.assertGreater(max(q[0] for q in water) - min(q[0] for q in water), 20)
        near = lambda p, q: ((p[0] - q[0]) ** 2 + ((p[1] - q[1]) * .5625) ** 2) ** .5
        self.assertGreater(min(near(p, q) for p in water for q in other), 3)


class WhatGoesInIsWhatCame(unittest.TestCase):
    TOOT = {"badle": ["Paani", "Paani"], "ban": ["O₂", "H⁺"], "par": "Enzymes", "shabd": "toot"}

    def test_to_the_very_place_it_is_the_changes_own_coming_in(self):
        (got,) = form("Karkhana", [("Paani aakar toot jaata hai", "badalna", [{"chale": "Paani", "se": "bahar", "tak": "Enzymes", "kitne": 2, "shabd": "Paani"}, self.TOOT])], "anu")
        self.assertEqual(got, [dict(self.TOOT, se="bahar", shabd="Paani")])
        (s,), _ = likha("Karkhana", [("Paani aakar toot jaata hai", "badalna", got)], "anu")
        self.assertEqual([round(i["from"][1]) for i in s["reacts"][0]["inputs"]], [60, 60])
        self.assertTrue(all(i["from"][0] > 75 for i in s["reacts"][0]["inputs"]))
        self.assertTrue(all(o["to"][0] < s["reacts"][0]["at"][0] for o in s["reacts"][0]["outputs"]))       # and what comes out goes the other way

    def test_beside_it_it_stands_until_its_word_and_its_name_goes_with_it(self):
        world = json.loads(json.dumps(MAPS["worlds"]["Karkhana"]))
        MAPS["worlds"]["Karkhana"]["at"]["darwaza"] = [40, 74]
        self.addCleanup(MAPS["worlds"].__setitem__, "Karkhana", world)
        text = "Jo maal yahan aakar phir toot jaata hai"
        (got,) = form("Karkhana", [(text, "badalna", [{"chale": "Paani", "se": "bahar", "tak": "darwaza", "kitne": 2, "shabd": "maal"}, {"likho": "maal", "par": "darwaza", "shabd": "maal"}, self.TOOT])], "anu")
        self.assertEqual((got[1]["hate"], got[2]["yahin"]), ("toot", "darwaza"))
        (s,), _ = likha("Karkhana", [(text, "badalna", got)], "anu")
        r = s["reacts"][0]
        self.assertEqual(sorted(i["from"] for i in r["inputs"]), sorted(m["points"][-1] for m in s["moves"]))
        self.assertTrue(all(i["held"] for i in r["inputs"]) and all(m["ms"] <= 1300 and m["pahunche"] for m in s["moves"]))
        timed = studio_film.timed([r], text, 6.0)[0]
        self.assertGreaterEqual(timed["delay"], 1.3)                              # it waits for what goes in
        self.assertNotIn("on", timed)
        self.assertEqual(studio_film.held([dict(s["moves"][0])], 9.0)[0]["ms"], s["moves"][0]["ms"])

    def test_what_is_everywhere_did_not_come_out_of_another_reaction(self):
        """11.10.4 b, line 39: "H₂O: Glucose + O₂ › H₂O" stood over the making of sugar."""
        io = lambda *names: [{"what": w, "from": [1, 1], "came": "", "road": []} for w in names]
        out = lambda *names: [{"what": w, "to": [1, 1]} for w in names]
        shots = lambda a, b: [{"id": "S1", "sentences": [{"reacts": [{"inputs": io(*a[0]), "outputs": out(*a[1])}]}, {"reacts": [{"inputs": io(*b[0]), "outputs": out(*b[1])}]}]}]
        film = shots((("glucose", "O2"), ("CO2", "H2O", "ATP")), (("H2O", "ATP"), ("ADP",)))
        studio_film.came_from(film)
        water, atp = film[0]["sentences"][1]["reacts"][0]["inputs"]
        self.assertEqual((water["road"], atp["road"][-1]), ([], "ATP"))


class TheWordAndItsThing(unittest.TestCase):
    def test_it_stands_beside_what_has_come_and_goes_with_it(self):
        """11.10.4 b, line 3: "raw material" was written on the protein, and "reactant" stood there for two lines after its water had gone."""
        world = json.loads(json.dumps(MAPS["worlds"]["Karkhana"]))
        MAPS["worlds"]["Karkhana"]["at"]["neeche"] = [50, 77]
        self.addCleanup(MAPS["worlds"].__setitem__, "Karkhana", world)
        rows = [("Jo maal aata hai use kachcha kehte hain", "aana-jaana", [{"chale": "Paani", "se": "bahar", "tak": "neeche", "kitne": 1, "rahe": 1, "shabd": "maal"}, {"likho": "kachcha", "par": "neeche", "rahe": 1, "shabd": "kachcha"}]),
                ("Paani ek aisa maal hai", "dikhna", [{"ginti": "Sugar", "par": "bahar", "pehle": 1, "kitne": 1}])]
        (s, t), _ = likha("Karkhana", rows, "anu")
        word = next(x for x in s["sketch"] if x["kind"] == "text")
        x, y = word["points"][0]
        self.assertEqual(tasveer_karo.kisi_aur_par(MAPS["worlds"]["Karkhana"], "neeche", [x, y]), "")
        self.assertGreater(y, 72)
        self.assertLess(x, 46)                                                    # away from the side on which it comes
        self.assertNotIn("iska", word)


class OneAndMany(unittest.TestCase):
    def test_the_one_is_the_large_one_and_the_many_are_named_too(self):
        world = {"at": {"Khidkiyan": [[20, 40], [50, 40], [80, 40]]}, "apni": {"badi khidki": [50, 40], "Khidkiyan 1": [20, 40], "Khidkiyan 2": [80, 40]}}
        rows = [{"likho": "khidki", "par": "Khidkiyan", "shabd": "khidki"}, {"chamke": "Khidkiyan 1", "shabd": "khidkiyan"}, {"chamke": "Khidkiyan 2", "shabd": "khidkiyan"}]
        got = hote_hue._ek_kai(rows, world, "Ek ho toh khidki, kai hon toh khidkiyan")
        self.assertEqual(got[0]["likho"], "khidki")
        self.assertIn({"likho": "khidkiyan", "par": "Khidkiyan 1", "shabd": "khidkiyan"}, got)
        self.assertEqual(got[-1]["chamke"], "badi khidki")
        self.assertEqual(hote_hue._ek_kai(rows, world, "Khidki khuli hai"), rows)


class InTheFlipBook(unittest.TestCase):
    uri = staticmethod(lambda p, w: str(p))

    def test_a_change_takes_its_time_and_how_it_was_is_seen_first(self):
        way = [f"a__b~b-{k:02d}.webp" for k in range(1, 25)]
        book = film_build.flipbook(["a.png", "b.png"], {("a", "b"): way}, 4.0, self.uri, par=0.0)
        self.assertEqual((book["fps"], len(book["order"])), (24, 96))
        begin = next(i for i, k in enumerate(book["order"]) if k) / 24
        end = next(i for i, k in enumerate(book["order"]) if k == book["order"][-1]) / 24
        self.assertGreaterEqual(begin, .5)
        self.assertTrue(film_build.HOTE[0] <= end - begin <= film_build.HOTE[1] + .1, (begin, end))
        seen = [book["frames"][k] for k in book["order"]]
        self.assertEqual((seen[0], seen[-1]), ("a.png", "b.png"))
        # and where its word is the line's last, it has begun by then and is not rushed through (11.10.4 b, line 26)
        late = film_build.flipbook(["a.png", "b.png"], {("a", "b"): way}, 6.6, self.uri, par=5.2)
        begin, end = (next(i for i, k in enumerate(late["order"]) if (k if z else k == late["order"][-1])) / 24 for z in (1, 0))
        self.assertTrue(4.2 <= begin < 4.6 and end - begin > 1.5, (begin, end))
        back = film_build.flipbook(["b.png", "a.png"], {("a", "b"): way}, 4.0, self.uri, par=1.0)
        self.assertEqual([back["frames"][k] for k in back["order"]][-1], "a.png")
        # stroke by stroke it takes as long as its strokes
        long = film_build.flipbook(["a.png", "b.png"], {("a", "b"): [f"a__b~b-{k:02d}.webp" for k in range(1, 56)]}, 4.0, self.uri, par=1.5)
        moving = [i for i in range(1, len(long["order"])) if long["order"][i] != long["order"][i - 1]]
        self.assertGreater((moving[-1] - moving[0]) / 24, 2.3)

    def test_the_wall_goes_out_and_comes_back_and_never_before_it_is_full(self):
        clip = {"frames": ["a", "m", "b"], "order": [0] * 12 + [1] * 6 + [2] * 78, "fps": 24, "overlay": False}
        book = film_build.dabta(clip, ["p1", "p2", "p3"], 1.2, 4.0, self.uri)
        self.assertEqual(book["order"][:20], clip["order"][:20])
        out = [max(0, k - 2) for k in book["order"]]
        self.assertEqual(max(out), 3)
        self.assertGreaterEqual(sum(a < 2 <= b for a, b in zip(out, out[1:])), 3)           # again and again
        self.assertEqual(film_build.dabta(clip, [], 1.2, 4.0, self.uri), clip)

    def test_the_light_knows_the_thing_as_it_shrinks(self):
        with tempfile.TemporaryDirectory() as tmp:
            ways = [GOL(60, 45, 12 - 1.5 * k) for k in range(6)]
            (Path(tmp) / "a__b~b.json").write_text(json.dumps({"Chhaata": ways}), encoding="utf-8")
            clip = {"fps": 24, "order": [0] * 24 + [1] * 12 + [2] * 12 + [3] * 12 + [4] * 12 + [5] * 24, "frames": []}
            h = {"par": "chhaata", "poly": []}
            got = film_build.badalti(h, [Path("a.png"), Path("b.png")], {}, clip, Path(tmp))
            self.assertEqual((h["poly"], [q[0] for q in got]), (ways[0], [1.5, 2.5]))
            self.assertEqual(film_build.badalti({"par": "Chhaata"}, [Path("b.png"), Path("a.png")], {}, clip, Path(tmp))[0][1], ways[3])
            self.assertEqual(film_build.badalti({"par": "mez"}, [Path("a.png"), Path("b.png")], {}, clip, Path(tmp)), [])


class InTheFilmsPage(unittest.TestCase):
    def test_it_is_stepped_and_cleared_with_its_shot(self):
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        steps = page[page.index("const KADAM=["):]
        self.assertIn("hoteStep", steps[:steps.index("]")])
        clear = page[page.index("function clearShot(){"):]
        self.assertIn("HOTE=[]", clear[:400])
        for kya in hote_hue.KRIYA:
            self.assertIn(f"{kya}:h{kya.capitalize()}", page)


if __name__ == "__main__":
    unittest.main()
