"""Part 6, step 4: one placement engine (bie/brain/jagah.py) and its check on the screen (tools/film_jagah.py).

Navin, 12 December 2026, 09:41: "screen ke space mein har cheej properly placed ho khichdi na pake ... baat khi ki ho
rahi ho aur cheej khi ho aisa na ho"; his faults: job k12's L7 (H⁺ said inside the balloon, three of eight outside it)
and b6c's L12 (the stroma emptied, its H⁺ gathering there). 10:13: "cheejen ek dusre par na chadhein ... koi hissa dhak
jaaye koi visual dhak jaaye". Three rules: the place is true, nothing hides another, no heap."""
import gzip
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from bie.brain import jagah  # noqa: E402

FIX = ROOT / "tests" / "fixtures" / "passed_outputs" / "code_form"
SQUARE = [[30, 30], [70, 30], [70, 70], [30, 70]]
THIN = [[10, 20], [12, 20], [12, 60], [10, 60]]


def kept(name: str) -> dict:
    return json.load(gzip.open(FIX / name, "rt", encoding="utf-8"))


def balloon_world() -> dict:
    return {"areas": {"Lumen": {"poly": SQUARE, "share": 16.0}, "Stroma": {"poly": [[0, 0], [100, 0], [100, 25], [0, 25]],
                                                                        "share": 25.0},
                      "PQ": {"poly": [[80, 40], [86, 40], [86, 48], [80, 48]], "share": 0.5}},
            "at": {"Lumen": [50, 50], "PQ": [83, 44]}}


class TheClaims(unittest.TestCase):
    """What each line says of where its things are, read from its chhaya."""

    def test_the_passed_films_lines(self):
        k18 = kept("k18-1163b.json.gz")
        got = {(c["line"], c["how"], c["what"], c["area"]) for c in jagah.claims(k18["chhaya"], k18["maps"])}
        self.assertIn((7, "in", "H+", "Gubbara"), got)            # "gubbare ke andar ... jama hon"
        self.assertIn((13, "leaves", "H+", "matrix"), got)        # "matrix se nikal kar"
        self.assertIn((24, "leaves", "H+", "Stroma"), got)        # "stroma se H⁺ utha kar"
        self.assertIn((35, "in", "H+", "lumen"), got)             # "wapas lumen mein laut aayein"
        self.assertFalse(any(c[3] in ("kam", "zyada") for c in got))     # relative words are not places

    def test_inside_the_balloon_is_the_lines_own_space(self):
        """job k12: the eyes outlined the balloon's inside as "Lumen", the line said "gubbare ke andar"."""
        chhaya = {"lines": [{"n": 1, "duniya": "Balti", "kriya": "bharna-khaali", "cheezein": ["H⁺", "Gubbara", "Lumen"],
                             "badlaav": "gubbare ke andar H⁺ badhe", "dekhna": "gubbare ke andar H⁺ ek-ek kar jama hon"}]}
        got = jagah.claims(chhaya, {"worlds": {"Balti": balloon_world()}})
        self.assertEqual([(c["how"], c["area"]) for c in got], [("in", "Lumen")])

    def test_hinglish_forms_and_roads(self):
        self.assertTrue(__import__("re").search(jagah._loose("Gubbara"), "gubbare ke andar"))
        self.assertTrue(__import__("re").search(jagah._loose("dono membrane ka beech"), "dono membrane ke beech"))
        chhaya = {"lines": [{"n": 1, "duniya": "Balti", "kriya": "le jaana", "cheezein": ["H⁺", "PQ"],
                             "raasta": "stroma → PQ", "dekhna": "PQ stroma ke H⁺ le jaaye; 14 par virale"}]}
        got = {(c["how"], c["area"]) for c in jagah.claims(chhaya, {"worlds": {"Balti": balloon_world()}})}
        self.assertIn(("in", "PQ"), got)                          # a short name as a road's last stop
        self.assertFalse(any(a == "14" for _, a in got))          # a number on a scale is no place


class TheEngine(unittest.TestCase):
    """jagah.settle: one pass over a written film."""

    def film(self, sentence: dict) -> list:
        return [{"id": "S1", "place": "Balti", "sentences": [dict({"moves": [], "pins": [], "sketch": []}, **sentence)]}]

    def chhaya(self, dekhna: str) -> dict:
        return {"lines": [{"n": 1, "duniya": "Balti", "kriya": "bharna-khaali", "cheezein": ["H⁺", "Lumen"],
                           "dekhna": dekhna}]}

    def maps(self) -> dict:
        return {"worlds": {"Balti": balloon_world()}}

    def h(self, a, b, **more) -> dict:
        return dict({"what": "H+", "points": [a, b], "count": 1, "ms": 1600, "loop": False, "to": "", "by": "",
                     "size": 1.6, "stay": True}, **more)

    def test_a_thing_the_line_puts_in_a_place_ends_well_inside_it(self):
        shots = self.film({"moves": [self.h([50, 10], [50, 85]), self.h([40, 10], [31, 50])]})
        jagah.settle(shots, self.chhaya("lumen mein H⁺ jama hon"), self.maps())
        for m in shots[0]["sentences"][0]["moves"]:
            end = m["points"][-1]
            self.assertTrue(32 <= end[0] <= 68 and 32 <= end[1] <= 68, end)

    def test_one_the_line_sends_elsewhere_by_name_stays_there(self):
        shots = self.film({"moves": [self.h([50, 10], [83, 44], to="PQ")]})
        jagah.settle(shots, self.chhaya("lumen mein H⁺ jama hon"), self.maps())
        self.assertEqual(shots[0]["sentences"][0]["moves"][0]["points"][-1], [83, 44])

    def test_a_place_the_line_empties_keeps_none(self):
        shots = self.film({"moves": [self.h([50, 10], [50, 15], stay=False)]})
        jagah.settle(shots, self.chhaya("stroma ke H⁺ virale hote jaayein"), self.maps())
        self.assertGreater(shots[0]["sentences"][0]["moves"][0]["points"][-1][1], 25)

    def test_no_heap(self):
        """b2's L12: two H⁺ ended on one point; L2: two electrons set off together on one road."""
        twins = [dict(self.h([10, 60], [86, 62]), what="e-", stay=False), dict(self.h([10, 60], [87, 63]), what="e-",
                                                                                stay=False)]
        shots = self.film({"moves": [self.h([10, 10], [50, 50]), self.h([12, 10], [50, 50])] + twins})
        jagah.settle(shots, self.chhaya("dikhe"), self.maps())
        ms = shots[0]["sentences"][0]["moves"]
        e0, e1 = ms[0]["points"][-1], ms[1]["points"][-1]
        self.assertGreaterEqual(((e0[0] - e1[0]) ** 2 + (e0[1] - e1[1]) ** 2) ** 0.5, jagah.GAP - 1e-6)
        s0, s1 = ms[2]["points"][0], ms[3]["points"][0]
        self.assertGreaterEqual(((s0[0] - s1[0]) ** 2 + (s0[1] - s1[1]) ** 2) ** 0.5, jagah.GAP - 0.01)

    def test_a_thing_in_a_full_thin_place_stays_in_it(self):
        """job k7's L14 (the exam's floor on main, 12 December 2026): an H⁺ of the band between two membranes was put
        below the band to keep it apart from its neighbour."""
        band = {"Intermembrane space": {"poly": [[60, 70], [95, 70], [95, 72.5], [60, 72.5]], "share": 1.0}}
        maps = {"worlds": {"Balti": {"areas": band}}}
        ms = [self.h([70, 40], [70 + 3.0 * k, 71.2]) for k in range(8)]
        shots = self.film({"moves": ms})
        jagah.settle(shots, self.chhaya("dikhe"), maps)
        for m in shots[0]["sentences"][0]["moves"]:
            self.assertTrue(70 <= m["points"][-1][1] <= 72.5, m["points"][-1])

    def test_a_persons_bubble_stands_by_its_speaker(self):
        """cf5r's L15: "Koi molecule hai hi nahi!" was moved off the people who said it."""
        maps = self.maps()
        bubble = {"id": "bol15", "kind": "bubble", "points": [[70, 60], [83, 44]], "text": "Koi molecule hai hi nahi!"}
        shots = self.film({"sketch": [bubble]})
        jagah.settle(shots, self.chhaya("dikhe"), maps)
        self.assertEqual(shots[0]["sentences"][0]["sketch"][0]["points"][1], [83, 44])

    def test_a_push_moves_aside_whole_and_ends_where_it_stood(self):
        """b2's L33: three H⁺ pushed up and back, three apart, lay one on the other with an H⁺ already there."""
        trip = self.h([59, 52], [59, 52])
        trip["points"] = [[59, 52], [59, 46], [59, 52]]
        shots = self.film({"moves": [self.h([10, 10], [59, 52]), trip]})
        jagah.settle(shots, self.chhaya("dikhe"), self.maps())
        pts = shots[0]["sentences"][0]["moves"][1]["points"]
        other = shots[0]["sentences"][0]["moves"][0]["points"][-1]
        self.assertEqual(pts[0], pts[-1])                                            # still out and back
        self.assertEqual(pts[1][1] - pts[0][1], -6)                                  # the same push
        self.assertGreaterEqual(abs(pts[-1][0] - other[0]), jagah.GAP - 1e-6)        # beside the other

    def test_a_name_points_inside_what_it_names(self):
        """b2's L13: "neeche ka paani = stroma" pointed above the lower water."""
        shots = self.film({"pins": [{"label": "Lumen = gubbare ka andar", "x": 80, "y": 80, "card": False}]})
        jagah.settle(shots, self.chhaya("dikhe"), self.maps())
        pin = shots[0]["sentences"][0]["pins"][0]
        self.assertTrue(30 < pin["x"] < 70 and 30 < pin["y"] < 70, pin)

    def test_a_names_card_keeps_off_a_small_part(self):
        """b2's L13: the lower water's name, pointing into the water, laid its card on the turbine."""
        maps = self.maps()
        maps["worlds"]["Balti"]["areas"]["turbine"] = {"poly": [[48, 61], [56, 61], [56, 69], [48, 69]], "share": 0.6}
        shots = self.film({"pins": [{"label": "Lumen = gubbare ka andar", "x": 66, "y": 70, "card": False}]})
        jagah.settle(shots, self.chhaya("dikhe"), maps)
        pin = shots[0]["sentences"][0]["pins"][0]
        x0, y0, x1, y1 = jagah.card_box(pin["x"], pin["y"], pin["label"])
        turbine = maps["worlds"]["Balti"]["areas"]["turbine"]["poly"]
        self.assertLess(jagah.covered([x0, y0, x1 - x0, y1 - y0], turbine) / jagah.poly_area(turbine), jagah.PART_COVER / 2)
        self.assertTrue(30 < pin["x"] < 70 and 30 < pin["y"] < 70, pin)          # still inside what it names

    def test_a_bubble_keeps_off_a_small_part(self):
        """k18's L13 and L18: the feelings' bubbles stood on an ETS protein and on cytochrome b6f."""
        bubble = {"id": "bhaav1", "kind": "bubble", "points": [[70, 60], [83, 44]], "text": "I'm free!"}
        shots = self.film({"sketch": [bubble]})
        jagah.settle(shots, self.chhaya("dikhe"), self.maps())
        at = shots[0]["sentences"][0]["sketch"][0]["points"][1]
        box = jagah._bubble_box(at, "I'm free!")
        pq = balloon_world()["areas"]["PQ"]["poly"]
        self.assertLess(jagah.covered(box, pq) / jagah.poly_area(pq), jagah.PART_COVER / 2)


class TheBubble(unittest.TestCase):
    def test_a_bubble_keeps_off_a_standing_line(self):
        """k18's L13, moved off its protein: the ETS bracket drawn on L12 ran through "I'm free!"."""
        line = {"id": "gut0", "kind": "line", "points": [[0, 60], [100, 60]]}
        bubble = {"id": "bhaav2", "kind": "bubble", "points": [[40, 70], [40, 60]], "text": "I'm free!"}
        shots = [{"id": "S1", "place": "P", "sentences": [{"moves": [], "pins": [], "sketch": [line]},
                                                          {"moves": [], "pins": [], "sketch": [bubble]}]}]
        jagah.settle(shots, {"lines": []}, {"worlds": {"P": {"areas": {}}}})
        at = shots[0]["sentences"][1]["sketch"][0]["points"][1]
        self.assertFalse(jagah._through(line["points"], jagah._bubble_box(at, "I'm free!")), at)


class TheScreen(unittest.TestCase):
    """jagah.judge_moment and place_faults: the three rules on what the screen shows (boxes in pixels)."""

    def test_hidings(self):
        world = {"areas": {"PQ": {"poly": [[40, 40], [50, 40], [50, 50], [40, 50]], "share": 1.0}}}
        see = {"world": [0, 0, 1000, 1000],
               "movers": [[0, 90, 90, 30, 30], [1, 92, 91, 30, 30], [2, 300, 300, 12, 12], [3, 290, 290, 60, 60]],
               "words": [["PS I", 400, 400, 80, 80], ["Subah!", 702, 702, 40, 10]],
               "marks": [["b1", "bubble", 700, 700, 100, 30], ["r1", "ring", 90, 90, 40, 40],
                         ["i1", "icon", 410, 410, 60, 60]]}
        got = jagah.judge_moment(see, world)
        self.assertIn(("PS I", "PQ"), got["parts_hidden"])                    # a word on a small part
        self.assertIn(("icon:i1", "PS I"), got["marks_on_words"])              # an icon on a word
        self.assertFalse(any(m.startswith("bubble") for m, _ in got["marks_on_words"]))   # a bubble's own words
        self.assertFalse(any(m.startswith("ring") for m, _ in got["marks_on_things"]))    # a ring hides nothing
        self.assertIn((0, 1), got["heaps"])                                    # two alike, one on the other
        self.assertNotIn((2, 3), got["heaps"])                                 # a small one riding a big one

    def test_three_of_eight_outside_the_balloon_are_found(self):
        world = {"areas": {"Lumen": {"poly": SQUARE, "share": 16.0}}}
        inside = [[k, 400 + 20 * k, 450, 30, 30] for k in range(5)]
        outside = [[5 + k, 800 + 40 * k, 150, 30, 30] for k in range(3)]
        kinds = {str(k): ["H+", 1000, 0] for k in range(8)}
        steps = [{"t": 1.0, "see": {"world": [0, 0, 1000, 1000], "movers": inside + outside, "kinds": kinds}},
                 {"t": 1.1, "see": {"world": [0, 0, 1000, 1000], "movers": [], "kinds": {}}}]   # the cut to the next shot
        claim = {"line": 7, "what": "H+", "area": "Lumen", "how": "in"}
        self.assertEqual(jagah.place_faults(claim, world, steps, 1000),
                         ["3 of 8 H+ end outside Lumen, where the line puts them"])
        flow = {str(k): ["H+", 1000, 1] for k in range(8)}                   # a looping flow is not judged
        steps[0]["see"]["kinds"] = flow
        self.assertEqual(jagah.place_faults(claim, world, steps, 1000), [])

    def test_the_tool_reads_a_look(self):
        import film_jagah
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            look = {"lines": [{"n": 1, "shot": "S1", "place": "Balti", "start": 0, "end": 2, "start_pt": 1000,
                               "text": "x"}]}
            steps = {"1": [{"t": 1.0, "see": {"world": [0, 0, 1000, 1000], "kinds": {"0": ["H+", 1000, 0]},
                                              "movers": [[0, 850, 120, 30, 30]]}}]}
            (d / "look.json").write_text(json.dumps(look), encoding="utf-8")
            (d / "steps.json").write_text(json.dumps(steps), encoding="utf-8")
            (d / "maps.json").write_text(json.dumps({"worlds": {"Balti": balloon_world()}}), encoding="utf-8")
            chhaya = {"lines": [{"n": 1, "duniya": "Balti", "kriya": "bharna-khaali", "cheezein": ["H⁺", "Lumen"],
                                 "dekhna": "lumen mein H⁺ jama hon"}]}
            (d / "chhaya.json").write_text(json.dumps(chhaya), encoding="utf-8")
            self.assertEqual(film_jagah.main([str(d), str(d / "maps.json"), str(d / "chhaya.json")]), 0)
            report = json.loads((d / "jagah.json").read_text(encoding="utf-8"))
        self.assertEqual(report["count"]["place"], 1)


class InTime(unittest.TestCase):
    def test_a_thing_gets_there_while_its_line_is_on(self):
        """k18's L24, b2's L11: the H⁺ the line drops into the lumen was still in the membrane when the next line began."""
        from bie.brain import studio_film
        late = {"what": "H+", "points": [[46, 14], [52, 58]], "ms": 4836, "at": 2.0, "count": 1}
        flow = dict(late, loop=True)
        held = dict(late, hold=True)
        wake = dict(late, how="jag")
        got = studio_film.in_time([late, flow, held, wake], 5.4)
        self.assertLessEqual(got[0]["at"] + got[0]["ms"] / 1000, 5.2 + 1e-6)
        self.assertEqual([g["ms"] for g in got[1:]], [4836, 4836, 4836])     # a flow, a held one, a waking one stay
        short = studio_film.in_time([dict(late, at=4.8)], 5.4)[0]              # no room left: it keeps its own trip
        self.assertEqual(short["ms"], 4836)
        page = (ROOT / "bie" / "brain" / "studio_film.py").read_text(encoding="utf-8").replace(" ", "").replace("\n", "")
        self.assertIn("woken(in_time(held(", page)


class ThePageAgain(unittest.TestCase):
    def test_an_old_page_takes_todays_form(self):
        """tools/page_again.py: the old page's pictures and voice, today's form (how step 4 was seen on k18 and b2)."""
        import subprocess
        from bie.brain import studio_film
        tpl = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        data = {"title": "t", "question": "q", "qid": "x", "chapter": "c", "tint": "#2c6e87",
                "shots": [{"id": "S1", "img": "", "parts": [], "sentences": [{"text": "Roshni gire.", "audio": "",
                                                                             "dur": 2.0, "pins": [], "moves": []}]}]}
        data["kit"] = studio_film.kit_for(data["shots"])
        form = {"shots": [{"id": "S1", "place": "P", "visual": {"type": "photo"}, "sentences": [
            {"roman": "Roshni gire.", "pins": [{"label": "PQ", "x": 40, "y": 40, "card": False, "bubble": False}],
             "moves": [], "sketch": []}]}]}
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "old.html").write_text(studio_film.html(data, tpl), encoding="utf-8")
            (d / "form.json").write_text(json.dumps(form), encoding="utf-8")
            done = subprocess.run([sys.executable, "-B", str(ROOT / "tools" / "page_again.py"), str(ROOT),
                                   str(d / "old.html"), str(d / "form.json"), str(d / "new.html")],
                                  capture_output=True, text=True, timeout=120)
            self.assertEqual(done.returncode, 0, done.stderr[-400:])
            page = (d / "new.html").read_text(encoding="utf-8")
        self.assertIn('"t":"PQ"', page.replace(" ", ""))           # the form's name, timed on its word


class ThePlayer(unittest.TestCase):
    def test_marks_and_kinds_are_read_and_a_set_aside_picture_keeps_no_old_names(self):
        player = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        look = (ROOT / "tools" / "film_look.py").read_text(encoding="utf-8")
        self.assertIn("g.dataset.kind=String(it.kind||'')", player)
        self.assertIn("cam.aside=!!t.shrink", player)
        self.assertIn("const kinds = {}", look)
        self.assertIn("const marks = []", look)


if __name__ == "__main__":
    unittest.main()
