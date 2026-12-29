"""A thing of many pieces on a picture (bie/brain/jaal_drishya.py): what is drawn is what the model does, and a step's words are held to it."""
import json
import shutil
import subprocess
import unittest
from copy import deepcopy
from pathlib import Path

from bie.brain import jaal_drishya as jd
from bie.brain import vastu
from bie.brain.saancha import jaal

ROOT = Path(__file__).resolve().parents[1]


def dori():
    model = {"schema": jaal.SCHEMA, "kahan_se": "baayein sire se", "T": 0.0155, "bhaar": 0.005, "hisse": [{"id": "t", "tak": 0.72, "tanaav": 60}],
             "sire": [{"kya": "dhakka", "kitna": 0.012, "der": 0.0024}, {"kya": "bandha"}], "nishaan": {"yahan": 0.36}}
    look = {"roop": "dori", "naam": "Dori", "kahan": {"se": [10, 50], "tak": [90, 50]}, "nishaan": {"yahan": {"naam": "Yeh tukda"}},
            "kadam": [{"tak": 0.0039, "der": 4, "bol": "a", "kahe": {"lehar": ["daayein", "seedha"], "yahan": "ruka"}},
                      {"tak": 0.0065, "der": 4, "bol": "b", "kahe": {"yahan": ["upar", "wapas"], "lehar": "daayein"}},
                      {"tak": 0.0142, "der": 6, "bol": "c", "kahe": {"yahan": ["neeche", "wapas"], "lehar": ["baayein", "ulta"]}}]}
    return model, look


def hawa():
    model = {"schema": jaal.SCHEMA, "kahan_se": "baayein sire se", "T": 0.0028, "hisse": [{"id": "h", "tak": 1.0, "dabaav": 1.013e5, "gamma": 1.4, "ghanatva": 1.29}],
             "sire": [{"kya": "dhakka", "kitna": 1e-5, "der": 0.0011}, {"kya": "bandha"}], "nishaan": {"yahan": 0.45}}
    return model, {"roop": "parat", "kahan": {"se": [12, 50], "tak": [88, 50]}, "mota": 11, "nishaan": {"yahan": {}},
                   "kadam": [{"tak": 0.0028, "der": 6, "bol": "a", "kahe": {"lehar": "daayein", "yahan": ["daayein", "wapas"]}}]}


def rod():
    model = {"schema": jaal.SCHEMA, "kahan_se": "bhatti se", "T": 1400, "hisse": [{"id": "s", "tak": 0.15, "K": 50.2, "area": 2e-4, "garmi_m3": 3.6e6}, {"id": "c", "tak": 0.25, "K": 385, "area": 1e-4, "garmi_m3": 3.4e6}],
             "sire": [{"kya": "bandha", "kitna": 300}, {"kya": "bandha", "kitna": 0}], "nishaan": {"jod": 0.15}}
    return model, {"roop": "taap", "kahan": {"se": [18, 50], "tak": [84, 50]}, "mota": [9, 6], "nishaan": {"jod": {}}, "kadam": [{"tak": 1400, "der": 6, "bol": "a", "kahe": {"jod": "badha"}}]}


def samundar():
    model = {"schema": jaal.SCHEMA, "kahan_se": "baayein sire se", "T": 7600, "hisse": [{"id": "p", "tak": 8e5, "g": 9.8, "gehrai": [[0, 4000], [4.3e5, 4000], [7e5, 60], [8e5, 60]]}],
             "sire": [{"kya": "dhakka", "kitna": 1.0, "der": 900}, {"kya": "sokhta"}], "nishaan": {"gehra": 3e5}}
    return model, {"roop": "paani", "kahan": {"se": [0, 36], "tak": [91, 36]}, "tal": [[0, 88], [48, 88], [78, 47], [91, 47]], "nishaan": {"gehra": {}},
                   "kadam": [{"tak": 1500, "der": 5, "bol": "a", "kahe": {"gehra": "ruka"}}, {"tak": 2700, "der": 7, "bol": "b", "kahe": {"gehra": ["daayein", "upar", "wapas"]}}, {"tak": 7000, "der": 7, "bol": "c", "kahe": {"lehar": "daayein"}}]}


ALL = (dori, hawa, rod, samundar)


def painted(got, u):
    """Every thing's pieces at a screen second, by the thing's name."""
    world = vastu.things({"cheezein": got["cheezein"]})
    world[jd.GHADI]["maan"]["pal"] = u
    vastu.follow(world)
    return {n: vastu.draw(x["card"], x["maan"], {k: vastu.taar(v) for k, v in x["taar"].items()}) for n, x in world.items() if n != jd.GHADI}


class TheNet(unittest.TestCase):
    NET = {"x": [0, 1], "t": [0, 2], "nx": 4, "nt": 3, "k": 0.5, "v": [0, 2, 4, 6, 0, 0, 0, 0, 1, -1, 5, 3]}

    def test_it_gives_its_own_numbers_at_its_own_places_and_stays_beyond_them(self):
        f = vastu.taar(self.NET)
        for j in range(3):
            for i in range(4):
                self.assertAlmostEqual(f(i / 3, j), 0.5 * self.NET["v"][4 * j + i])
        self.assertAlmostEqual(f(0.5, 0), 1.5)
        self.assertEqual(f(9, 9), 1.5)
        self.assertEqual(f(-3, -3), 0)

    def test_a_net_that_is_none_is_refused(self):
        for bad in ({"nx": 1}, {"v": [1]}, {"x": [1, 0]}, {"k": "a"}, {"nt": 9000}, {"aur": 1}):
            with self.assertRaises(vastu.VastuError):
                vastu.dhaage({"kh": dict(self.NET, **bad)}, "x")


class OnThePicture(unittest.TestCase):
    def test_each_look_is_drawn_and_its_words_hold(self):
        for make in ALL:
            got = jd.drishya(*make())
            for u in (0, 3.3, sum(k["ms"] for k in got["kadam"]) / 1000):
                for name, pieces in painted(got, u).items():
                    self.assertTrue(pieces, (make.__name__, name, u))
            self.assertLess(len(json.dumps(got["cheezein"])), 170_000)

    def test_the_line_is_where_the_model_says_and_its_bits_do_not_go_along_it(self):
        got = jd.drishya(*dori())
        line = painted(got, 6.0)["Dori"][2]["at"]
        xs, ys = line[::2], line[1::2]
        self.assertTrue(all(abs(b - a - 0.5) < 1e-6 for a, b in zip(xs, xs[1:])))
        self.assertAlmostEqual(min(ys), 0.5 * vastu.HIGH - jd.UNCHA["dori"], delta=0.15)          # up is up, and as far as the eye needs
        bit = [p["at"] for p in painted(got, 6.0)["Yeh tukda"] if p["kind"] == "circle"][1]
        self.assertAlmostEqual(bit[0], 50, delta=1e-6)
        self.assertAlmostEqual(bit[1], min(ys, key=lambda y: abs(y - bit[1])), delta=0.2)           # the bit is on the line

    def test_the_water_stands_on_its_bed_and_the_bit_goes_round(self):
        got = jd.drishya(*samundar())
        top = painted(got, 9.0)["Cheez"][-1]["at"]
        self.assertGreater(max(top[1::2]) - min(top[1::2]), 2)
        ends = painted(got, 9.0)["Cheez"][0]["at"]
        self.assertAlmostEqual(max(ends[1::2]), 0.88 * vastu.HIGH, delta=0.5)
        self.assertGreater(got["bada"]["across"], got["bada"]["along"])

    def test_words_that_are_not_what_the_picture_does_are_refused(self):
        for make, step, who, said, word in ((dori, 1, "yahan", "daayein", "upar"), (dori, 0, "lehar", "baayein", "daayein"), (dori, 2, "lehar", "seedha", "ulta"), (hawa, 0, "yahan", "upar", "daayein"),
                                            (hawa, 0, "yahan", "ruka", "daayein"), (rod, 0, "jod", "ghata", "badha"), (samundar, 0, "gehra", "upar", "ruka")):
            model, look = make()
            look["kadam"][step]["kahe"] = {who: said}
            with self.assertRaises(jd.Galat) as caught:
                jd.drishya(model, look)
            self.assertIn(word, str(caught.exception))

    def test_what_cannot_be_shown_is_said(self):
        for make, spoil, word in ((dori, {"roop": "parat"}, None), (dori, {"roop": "paani"}, "not water"), (rod, {"roop": "dori"}, "across"), (dori, {"kahan": {"se": [10, 50], "tak": [15, 50]}}, "long"), (dori, {"kahan": "rassi"}, "map"),
                                  (dori, {"nishaan": {"koi": {}}}, "marks no"), (samundar, {"tal": None}, "bed"), (dori, {"kadam": []}, "steps"), (dori, {"kadam": [{"tak": 9, "bol": "a"}]}, "end")):
            model, look = make()
            look.update(spoil)
            if word is None:
                jd.drishya(model, dict(look, kadam=[{"tak": 0.004, "bol": "a"}]))      # a string's wave seen as a push along it is refused by its words, not by its look
                continue
            with self.assertRaises(jd.Galat) as caught:
                jd.drishya(model, look)
            self.assertIn(word, str(caught.exception))

    def test_the_hand_goes_with_the_end_it_holds(self):
        model, look = dori()
        look["dhakka"] = {"hissa": "haath", "box": [0, 43, 21, 15]}
        got = jd.drishya(model, look)
        for u in (0.0, 1.0, 1.4, 5.0):
            drawn = painted(got, u)
            hand, line = drawn["Dhakka"][0], drawn["Dori"][2]["at"]
            self.assertEqual(hand["src"], "haath")
            self.assertAlmostEqual(hand["at"][1] - 0.43 * vastu.HIGH, line[1] - 0.5 * vastu.HIGH, delta=0.25)
        with self.assertRaises(jd.Galat):
            jd.drishya(rod()[0], dict(rod()[1], dhakka=look["dhakka"]))

    def test_a_number_is_written_only_when_nothing_under_it_was_chosen(self):
        model, look = rod()
        look["nishaan"] = {"jod": {"naam": "Jod", "ank": "°C"}}
        got = jd.drishya(model, look)
        said = [p["text"] for p in painted(got, 6)["Jod"] if p["kind"] == "text"]
        self.assertEqual(said, ["Jod", "44 °C"])
        with self.assertRaises(jd.Galat) as caught:
            jd.drishya(dict(model, chuna=["hisse.0.garmi_m3"]), look)
        self.assertIn("chosen", str(caught.exception))

    def test_the_rope_is_not_the_colour_of_the_wall(self):
        from PIL import Image
        for wall in ((200, 150, 90), (30, 60, 110), (240, 235, 220), (40, 90, 50), (120, 40, 40)):
            rang = jd.dori_ka_rang(Image.new("RGB", (400, 225), wall), {"se": [10, 50], "tak": [90, 50]})["rang"]
            self.assertGreater(sum(abs(a - int(rang[i:i + 2], 16)) for a, i in zip(wall, (1, 3, 5))), 150, (wall, rang))

    def test_a_place_is_taken_from_the_pictures_own_map(self):
        model, look = dori()
        world = {"picture": "aangan", "areas": [{"name": "dori ki jagah", "at": [50, 50], "poly": [[10, 48], [90, 48], [90, 52], [10, 52]]}]}
        a, b = jd.drishya(model, dict(look, kahan="dori ki jagah"), world), jd.drishya(model, look)
        self.assertEqual(a["cheezein"][1]["maan"]["x1"], b["cheezein"][1]["maan"]["x1"])
        self.assertEqual(a["tasveer"], "aangan")

    def test_no_writer_of_a_film_is_told_of_these_cards(self):
        self.assertFalse([i for i in vastu.film_cards() if i.startswith("jaal.")])


@unittest.skipUnless(shutil.which("node"), "node is not installed here")
class InThePlayer(unittest.TestCase):
    def test_the_player_draws_the_same_line_water_air_and_light(self):
        page = (ROOT / "bie/brain/studio_player.html").read_text(encoding="utf-8")
        code = page[page.index("const TOK="):page.index("let TH=null;")]
        jobs, want = [], []
        for make in ALL:
            got = jd.drishya(*make())
            for u in (1.7, 6.4):
                drawn, world = painted(got, u), vastu.things({"cheezein": got["cheezein"]})
                for name, pieces in drawn.items():
                    x = world[name]
                    jobs.append({"C": x["card"], "maan": dict(x["maan"], **({"u": u} if "u" in x["card"]["maan"] else {})), "taar": x["taar"]})
                    want.append([p["at"] + [p["op"]] for p in pieces])
        run = subprocess.run(["node", "-e", code + ";const J=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(J.map(j=>thDraw(j.C,thEnv(j.C,j.maan,thFns(j.taar),0)).map(p=>[...p.at,p.op]))));"],
                             input=json.dumps(jobs), capture_output=True, text=True, timeout=120)
        self.assertEqual(run.returncode, 0, run.stderr[-800:])
        for job, a, b in zip(jobs, want, json.loads(run.stdout)):
            self.assertEqual(len(a), len(b), job["C"]["id"])
            for p, q in zip(a, b):
                self.assertTrue(all(abs(x - y) < 1e-6 for x, y in zip(p, q)), job["C"]["id"])


if __name__ == "__main__":
    unittest.main()
