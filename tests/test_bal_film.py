"""A film's world that forces move, asked for in the line form (bie/brain/bal_film.py). The throws and blocks here are our own."""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from bie.brain import bal_film, chhaya_film, soch_karo, vastu  # noqa: E402

PHENK = json.loads(bal_film.TASK.split("Example: ")[1])["Maidan"]
LINES = [("Gend haath se chhoot-ti hai aur upar udti hai.", [{"shabd": "udti", "cheez": "Cricket ball", "kriya": "udna", "tak": "t = 0.5 s"}]),
         ("Uski velocity ke do hisse hain.", [{"shabd": "velocity", "cheez": "Velocity teer", "kriya": "dikhna"}, {"shabd": "hisse", "cheez": "vₓ teer", "kriya": "dikhna"},
                                              {"shabd": "hisse", "cheez": "v_y teer", "kriya": "dikhna"}]),
         ("Sabse upar pahunchte hi upar wala hissa zero hai.", [{"shabd": "upar", "cheez": "Cricket ball", "kriya": "pahunchna", "tak": "sabse upar"}]),
         ("Phir zameen tak: poora raasta ek parabola hai.", [{"shabd": "zameen", "cheez": "Cricket ball", "kriya": "girna", "tak": "zameen par"}, {"shabd": "raasta", "cheez": "Gend ka raasta", "kriya": "dikhna"}]),
         ("Ise phir se dekho, pehle second tak.", [{"shabd": "phir", "cheez": "Cricket ball", "kriya": "udna", "se": "shuru", "tak": "1 s"}, {"shabd": "second", "cheez": "vₓ teer", "kriya": "mitna"}])]


def form(lines=LINES, spec=PHENK) -> tuple:
    """(the film's soch form, its tags, its lines' words)."""
    return ({"schema": "bie.chhaya-soch/1", "bal": {"Maidan": spec}, "lines": [{"n": n, "pal": pal} for n, (_, pal) in enumerate(lines, 1)], "baatein": []},
            {"film": "h3-9a", "heading": "3.9", "duniya": [{"naam": "Maidan", "scale": "abstract"}], "vastu_kosh": [],
             "lines": [{"n": n, "duniya": "Maidan", "shape": "phy.force", "kriya": pal[0]["kriya"], "shabd": pal[0]["shabd"], "cheezein": [pal[0]["cheez"]], "dekhna": ""} for n, (_, pal) in enumerate(lines, 1)]},
            [t for t, _ in lines])


def chalao(got: dict):
    """The world after each line: [(what can be seen, the numbers of every thing)]."""
    world = vastu.things(got["vastu"] if "vastu" in got else got["karo"]["duniya"]["Maidan"])
    for n in sorted(got.get("n") or got["karo"]["lines"], key=int):
        for e in (got.get("n") or got["karo"]["lines"])[n]:
            if e.get("badlo"):
                vastu.change(world, e["badlo"], e["maan"])
        yield {k for k, x in world.items() if x["maan"].get("dikhe", 1) > 0.5}, {k: dict(x["maan"]) for k, x in world.items()}, world


class TheRunInTheForm(unittest.TestCase):
    def test_a_line_says_only_till_when_and_everything_is_of_that_moment(self):
        said, tags, texts = form()
        got = soch_karo.likho(said, tags, texts)
        self.assertEqual((got["bane"], got["baaki"], got["naapne"]), ([1, 2, 3, 4, 5], {}, 5))
        seen = list(chalao(got))
        self.assertEqual(seen[0][0], {"Ghadi", "Maidan", "Maidan ki jagah", "gend"})                          # nothing that no line has spoken of yet
        self.assertAlmostEqual(seen[0][1]["gend"]["x"], 12.1, places=3)
        self.assertAlmostEqual(seen[2][1]["gend"]["y"], 0.1 + 14 ** 2 / 19.6, places=3)     # v²/2g over the hand
        self.assertAlmostEqual(seen[2][1]["gend chaal y"]["maan"], 0, places=3)
        self.assertAlmostEqual(seen[2][1]["gend chaal x"]["maan"], 24.2, places=3)
        self.assertAlmostEqual(seen[3][1]["gend"]["x"], 24.2 * 28 / 9.8, places=2)
        self.assertEqual(seen[2][1]["gend chaal v_y"]["maan"], 0)                          # the number beside it is 0, not 0.000004
        ground = next(x for x in got["karo"]["duniya"]["Maidan"]["cheezein"] if x["naam"] == "Maidan")
        self.assertGreater(ground["y"], 65)                                                # the ground is low in the picture and the sky over it
        self.assertIn("gend ka raasta", seen[3][0])
        self.assertNotIn("gend chaal x", seen[4][0])
        self.assertNotIn("gend chaal vₓ", seen[4][0])                                       # its number goes with it
        for _, _, world in chalao(got):
            self.assertEqual((vastu.outside(world), vastu.crowded(world)), ([], []))

    def test_the_clock_never_runs_backwards_through_the_motion(self):
        said, tags, texts = form()
        last = [e for e in soch_karo.likho(said, tags, texts)["karo"]["lines"]["5"] if e.get("badlo") == "Ghadi"]
        self.assertEqual([(e["maan"]["pal"], bool(e.get("jhat"))) for e in last], [(0.0, True), (1.0, False)])

    def test_what_the_form_gets_wrong_is_said_with_what_there_is(self):
        said, tags, _ = form()
        self.assertEqual(bal_film.problems(said, tags), [])
        self.assertEqual(soch_karo.saamaan_problems(said, tags, None), [])
        ask = lambda **pal: bal_film.problems(*form([(LINES[0][0], [dict(LINES[0][1][0], **pal)])])[:2])
        self.assertIn("Car is not in this world's run", ask(cheez="Car")[0])
        self.assertIn("a time up to 2.9 s", ask(tak="t = 9 s")[0])
        self.assertIn("nothing says till when", ask(tak="", dikhe="gend upar jaati hai")[0])
        odd = json.loads(json.dumps(PHENK))
        odd["model"]["bal"][0]["kispar"] = "patthar"
        self.assertTrue(bal_film.problems(form(spec=odd)[0], tags))
        self.assertIn("no line stands in this world", bal_film.problems(dict(said, bal={"Pahaad": PHENK}), tags)[0])

    def test_a_force_is_seen_only_while_it_acts_and_its_line_has_spoken_of_it(self):
        block = {"model": {"T": 4, "kahan_se": "farsh", "cheezein": {"farsh": {"thos": True}, "gutka": {"mass": 2, "r": 0.2, "jagah": [0, 0.2], "chaal": [0, 0]}},
                           "bal": [{"id": "w", "kism": "vazan", "kisne": "farsh", "kispar": "gutka", "g": [0, -10]}, {"id": "haath", "kism": "dhakka", "kisne": "farsh", "kispar": "gutka", "f": [10, 0], "tak": 2}],
                           "lagaav": [{"id": "f", "kism": "satah", "kisne": "farsh", "kispar": "gutka", "n": [0, 1], "ghisav": 0.25, "pakad": 0.3}]},
                 "dikhao": {"cheez": {"gutka": {"roop": "dabba", "kosh": "Box"}}, "teer": [{"kiska": "gutka", "kya": "bal", "kaunsa": "haath", "naam": "push", "kosh": "Dhakke ka teer"}]}}
        lines = [("Box farsh par rakha hai.", [{"shabd": "Box", "cheez": "Box", "kriya": "bas dikhana"}]), ("Haath ise dhakka deta hai.", [{"shabd": "dhakka", "cheez": "Dhakke ka teer", "kriya": "dikhna", "tak": "1 s"}]),
                 ("Haath hat-te hi dhakka gaya, box dheere hoke ruk jaata hai.", [{"shabd": "ruk", "cheez": "Box", "kriya": "rukna", "tak": "ruk jaaye"}])]
        said, tags, texts = form(lines, block)
        self.assertEqual(bal_film.problems(said, tags), [])
        seen = [s for s, _, _ in chalao(soch_karo.likho(said, tags, texts))]
        self.assertEqual(["gutka bal haath" in s for s in seen], [False, True, False])

    def test_it_is_a_film_like_any_other(self):
        said, tags, texts = form()
        karo = soch_karo.likho(said, tags, texts)["karo"]
        spec = karo["duniya"]["Maidan"]
        maps = {"worlds": {"Maidan": {"type": "cutaway", "picture": "vastu-maidan", "at": vastu.places(spec), "areas": {}, "parts": [], "vastu": spec}}}
        chhaya = dict(tags, film="h3-9a", lines=[dict(r, karo=karo["lines"][str(r["n"])]) for r in tags["lines"]])
        film, report = chhaya_film.write(chhaya, maps, [{"roman": t, "voice": "यह लाइन है।"} for t in texts])
        self.assertEqual(report["karo"], [1, 2, 3, 4, 5])
        runs = [b for s in film["shots"] for x in s["sentences"] for b in x.get("badlo") or [] if b["thing"] == "Ghadi"]
        self.assertEqual([round(b["maan"]["pal"], 2) for b in runs], [0.5, 1.43, 2.86, 0.0, 1.0])
        json.dumps(film)


class SomewhereReal(unittest.TestCase):
    def test_the_place_lies_behind_the_field_to_its_scale_and_its_ground_is_the_fields(self):
        from bie.brain import zameen
        for wide, T in ((24.2, 2.9), (0.5, 2.9)):                                          # a long throw, and one almost straight up: the place is as wide as the picture
            spec = json.loads(json.dumps(PHENK))
            spec["model"]["cheezein"]["gend"]["chaal"][0] = wide
            world = vastu.things(bal_film.padho(spec)["vastu"])
            field, place = world["Maidan"], world["Maidan ki jagah"]
            self.assertEqual(field["maan"]["zameen"], 0)                                    # no ground is drawn over the real one
            box = vastu.draw(place["card"], place["maan"], vastu._chain(world, place)[3])[0]["at"]
            x, y = field["x"] + box[0], field["y"] + box[1]                                 # (the world's own unit, 100 across and 56.25 down)
            self.assertLessEqual(x, 0)
            self.assertGreaterEqual(x + box[2], 100)
            self.assertLessEqual(y, 0)
            self.assertGreaterEqual(y + box[3], vastu.HIGH)
            self.assertAlmostEqual(y + place["maan"]["gy"] * box[3], field["y"] + vastu.where(field["card"], field["maan"], "zameen")[1], places=4)
        self.assertEqual(zameen.chahiye([{"cheezein": bal_film.padho(PHENK)["vastu"]["cheezein"]}]), ["plate-maidan", "ball-red"])

    def test_where_there_is_no_ground_there_is_no_place(self):
        spec = json.loads(json.dumps(PHENK))
        spec["model"]["lagaav"] = []
        self.assertNotIn("Maidan ki jagah", {x["naam"] for x in bal_film.padho(spec)["vastu"]["cheezein"]})
        self.assertNotIn("Maidan ki jagah", {x["naam"] for x in bal_film.padho(dict(PHENK, jagah=""))["vastu"]["cheezein"]})


class TheAsk(unittest.TestCase):
    def test_only_a_heading_of_physics_or_chemistry_is_told_of_it(self):
        import vm_claude_tags as stage
        from bie.brain import sawaal
        told = lambda course: bal_film.TASK in stage.soch_task(sawaal.load(), None, "", course)
        self.assertEqual([told(f"Class 11 {x} (NCERT), Chapter 3") for x in ("Physics", "Chemistry", "Biology")], [True, True, False])

    def test_the_names_of_a_run_are_names_of_the_heading(self):
        import vm_claude_tags as stage
        said, tags, _ = form()
        kosh = stage.saamaan_kosh({"vastu_kosh": [], "duniya": tags["duniya"]}, {"h3-9a": said})
        self.assertEqual({x["naam"] for x in kosh["vastu_kosh"]}, {"Cricket ball", "Gend ka raasta", "Velocity teer", "vₓ teer", "v_y teer"})


if __name__ == "__main__":
    unittest.main()
