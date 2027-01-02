"""The states of a heading's pictures (bie/brain/chitra_haalat.py; NIYAM TG-217; 1 January 2027): which worlds change, what the writer is asked, what the edit changed by the way, and which state stands on which line of a film. The world is an umbrella shop,
of no chapter; the writer, the painter and the eyes are plain objects."""
import io
import json
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
for p in (str(ROOT), str(ROOT / "tools")):
    if p not in sys.path:
        sys.path.insert(0, p)
import film_tween  # noqa: E402
import vm_claude_film  # noqa: E402
import vm_claude_tags  # noqa: E402
import vm_khel_tasveer as vk  # noqa: E402
import vm_studio  # noqa: E402
from bie.brain import beech  # noqa: E402
from bie.brain import chitra_haalat as ch  # noqa: E402
from bie.brain import chitra_suchi as cs  # noqa: E402
from bie.brain.chhaya_film import Writer  # noqa: E402


def form(film, rows, scale="roz"):
    return {"schema": "bie.line-tags/1", "film": film, "vastu_kosh": [], "duniya": [{"naam": w, "scale": scale, "jagahen": []} for w in dict.fromkeys(r[0] for r in rows)],
            "lines": [{"n": n, "duniya": w, "kriya": kriya, "cheezein": ["Chhaata"], "shabd": shabd, "dekhna": dekhna, "raasta": "", "kaam": ["samjhaana"]} for n, (w, kriya, shabd, dekhna) in enumerate(rows, 1)]}


ONE = form("f1", [("Chhaate ki dukaan", "dikhna", "khula", "chhaata khula"), ("Chhaate ki dukaan", "khulna-band", "band", "chhaata band ho"), ("Chhaate ki dukaan", "dikhna", "paani", "paani seedha gire"), ("Sadak", "aana-jaana", "log", "log chalein")])
TWO = form("f2", [("Chhaate ki dukaan", "chamakna", "aadha", "aadha khula chhaata chamke"), ("Chhaate ki dukaan", "khulna-band", "phir", "chhaata khule")])
LINES = {"f1": [{"roman": x} for x in ("Chhaata khula hai.", "Ab chhaata band hota hai.", "Toh paani seedha girta hai.", "Log chal dete hain.")], "f2": [{"roman": x} for x in ("Chhaata aadha khula hai.", "Phir khulta hai.")]}
FILMS = {"f1": (ONE, LINES["f1"]), "f2": (TWO, LINES["f2"])}
ROWS = {"world": "Chhaate ki dukaan", "haalat": [{"naam": "khula"}, {"naam": "aadha", "hai": "the red umbrella is half folded, its ribs hanging down at a slant"}, {"naam": "band", "hai": "the red umbrella is shut, a thin closed stick standing upright"}],
        "kab": {"f1": {"2": ["khula", "band"]}, "f2": {"1": ["aadha"], "2": ["aadha", "khula"]}}}


class WhichWorldsChange(unittest.TestCase):
    def test_a_world_of_which_one_line_says_so_comes_with_all_its_lines(self):
        got = ch.kaunsi(FILMS)
        self.assertEqual(list(got), ["Chhaate ki dukaan"])                          # on the road nothing painted changes
        self.assertEqual([(x["film"], x["n"], x["badle"]) for x in got["Chhaate ki dukaan"]], [("f1", 1, False), ("f1", 2, True), ("f1", 3, False), ("f2", 1, False), ("f2", 2, True)])
        said = ch.poochho(got, {"Chhaate ki dukaan": "A shop with a red umbrella."}, "Baarish", "/w")
        self.assertIn("- Chhaate ki dukaan\n  its picture: A shop with a red umbrella.", said)
        self.assertIn("f1 2 *: Ab chhaata band hota hai. [seen: chhaata band ho]", said)
        self.assertIn("f1 3: Toh paani", said)
        self.assertNotIn("goes on behind", said.split("THE WORLDS:")[1])
        self.assertIn("goes on behind the lines: drops fall", ch.poochho(got, {"Chhaate ki dukaan": "A shop."}, "Baarish", "/w", {"Chhaate ki dukaan": "drops fall"}))

    def test_measuring_worlds_and_bies_own_are_not_among_them(self):
        self.assertEqual(ch.kaunsi({"f": (form("f", [("Naap", "bharna-khaali", "x", "y")], "abstract"), [{"roman": "Bhar gaya."}])}), {})
        self.assertEqual(ch.kaunsi({"f": (form("f", [("Dhaara: Gaon", "khulna-band", "x", "y")]), [{"roman": "Khul gaya."}])}), {})

    def test_the_answer_is_read_against_the_lines(self):
        want = ch.kaunsi(FILMS)
        got, bad = ch.parkho({"worlds": [ROWS]}, want)
        self.assertEqual((bad, got["Chhaate ki dukaan"]["kab"]), ([], {"f1": {2: [1, 3]}, "f2": {1: [2], 2: [2, 1]}}))
        self.assertEqual(got["Chhaate ki dukaan"]["haalat"][0], {"naam": "khula"})
        wrong = lambda **more: "; ".join(ch.parkho({"worlds": [{**ROWS, **more}]}, want)[1])
        self.assertIn("f1 4 is no line of this world", wrong(kab={"f1": {"4": ["band"]}}))
        self.assertIn("names of its states", wrong(kab={"f1": {"2": ["toota"]}}))
        self.assertIn("for no line", wrong(kab={}))
        self.assertIn("no film f9", wrong(kab={"f9": {"1": ["band"]}}))
        self.assertIn("1 states", wrong(haalat=[{"naam": "khula"}]))
        self.assertIn("\"hai\" has 1 words", wrong(haalat=[{"naam": "khula"}, {"naam": "band", "hai": "shut"}]))
        self.assertIn("nothing is said of it", "; ".join(ch.parkho({"worlds": []}, want)[1]))
        self.assertEqual(ch.parkho({"worlds": [{"world": "chhaate ki dukaan", "ek_hi": "only drops are counted"}]}, want), ({"Chhaate ki dukaan": {"ek_hi": "only drops are counted"}}, []))


class OnTheLinesOfAFilm(unittest.TestCase):
    KAB, SHOTS = {"f1": {2: [1, 3], 7: [1]}}, [{"id": "S1", "world": "Chhaate ki dukaan", "lines": [1, 2, 3]}, {"id": "S2", "world": "Sadak", "lines": [4]}, {"id": "S3", "world": "chhaate ki dukaan", "lines": [5, 6, 7]}]

    def test_every_line_has_its_state_and_a_change_goes_through_those_between(self):
        ways, opens = ch.flips("g", self.KAB, "f1", self.SHOTS, "Chhaate ki dukaan", [2, 3])
        self.assertEqual(ways, {"S1|0": ["g-1.png"], "S1|1": ["g-1.png", "g-2.png", "g-3.png"], "S1|2": ["g-3.png"], "S3|0": ["g-3.png"], "S3|1": ["g-3.png"], "S3|2": ["g-1.png"]})
        self.assertEqual(opens, {"S1": "g-1", "S3": "g-3"})                          # back in the shop later: as it was left

    def test_a_state_that_was_not_drawn_is_passed_over(self):
        self.assertEqual(ch.flips("g", self.KAB, "f1", self.SHOTS, "Chhaate ki dukaan", [3])[0]["S1|1"], ["g-1.png", "g-3.png"])
        self.assertEqual(ch.flips("g", self.KAB, "f1", self.SHOTS, "Chhaate ki dukaan", [2])[0]["S1|1"], ["g-1.png"])
        self.assertEqual(ch.flips("g", self.KAB, "f1", self.SHOTS, "Chhaate ki dukaan", []), ({}, {}))
        self.assertEqual(ch.flips("g", self.KAB, "f2", self.SHOTS, "Chhaate ki dukaan", [2, 3]), ({}, {}))

    def test_the_film_takes_its_states_with_its_picture(self):
        suchi = {"pictures": [{"id": "ghar-chhaata", "world": "Chhaate ki dukaan", "prompt": "p", "haalat": ROWS["haalat"], "kab": {"f1": {"2": [1, 3]}}}]}
        maps = {"worlds": {"Chhaate ki dukaan": {"picture": "ghar-chhaata", "type": "photo", "at": {"chhaata": [50, 40], "counter": [20, 60]}, "haalat": [{"k": 3, "naam": "band", "at": {"chhaata": [50, 80]}}]}}}
        wants = {"Chhaate ki dukaan": {"names": ["chhaata"]}}
        got = cs.film_ke(suchi, maps, self.SHOTS[:2], wants, film="f1")
        self.assertEqual((got["pictures"][0]["haalat"], got["shots"], got["flips"]["S1|1"]), ([1, 3], {"S1": "ghar-chhaata-1"}, ["ghar-chhaata-1.png", "ghar-chhaata-3.png"]))
        there = got["worlds"]["Chhaate ki dukaan"]
        self.assertEqual((there["picture"], there["haalat_at"]), ("ghar-chhaata-1", {"ghar-chhaata-3": {"at": {"chhaata": [50, 76.0]}}}))      # above the subtitles
        self.assertNotIn("haalat", there)
        other = cs.film_ke(suchi, maps, self.SHOTS[:2], wants, film="f9")               # a film in which it does not change has the one picture
        self.assertEqual((other["pictures"][0].get("haalat"), other["shots"], other["flips"]), (None, {"S1": "ghar-chhaata"}, {}))

    def test_a_line_finds_the_thing_where_it_is_in_its_state(self):
        maps = {"worlds": {"Chhaate ki dukaan": {"picture": "g-1", "type": "photo", "at": {"Chhaata": [30, 30]}, "haalat_at": {"g-3": {"at": {"Chhaata": [70, 60]}, "areas": {"Chhaata": {"poly": [[65, 50], [75, 50], [75, 70], [65, 70]]}}}}}}}
        w = Writer(ONE, maps, LINES["f1"], {"lines": {"S1|0": ["g-1.png"], "S1|1": ["g-1.png", "g-3.png"], "S1|2": ["g-3.png"]}})
        world = w.worlds["chhaate ki dukaan"]
        self.assertIs(w.haalat_ka(world, "S1|0"), world)
        self.assertEqual(w.haalat_ka(world, "S1|1")["at"]["Chhaata"], [70, 60])
        self.assertEqual(w.haalat_ka(world, "S1|2")["areas"]["Chhaata"]["poly"][0], [65, 50])
        self.assertEqual(world["at"]["Chhaata"], [30, 30])
        self.assertTrue(w.shots())
        # what was cut out of the first picture is no more where its cut was (a leaf that had dropped was ringed on the bare wall, an1-i, 2 January 2027)
        cut = dict(world, parts=[{"id": "chhaata", "name": "Chhaata", "box": [22, 20, 38, 40]}, {"id": "counter", "name": "Counter", "box": [5, 70, 60, 90]}])
        from bie.brain.chhaya_film import karo_point
        self.assertEqual((karo_point(w.haalat_ka(cut, "S1|0"), "Chhaata"), karo_point(w.haalat_ka(cut, "S1|2"), "Chhaata")), ([30.0, 30.0], [70, 60]))
        self.assertEqual([p["id"] for p in w.haalat_ka(cut, "S1|2")["parts"]], ["counter"])

    def test_the_lines_own_form_says_in_which_state_it_is(self):
        maps = {"worlds": {"Chhaate ki dukaan": {"picture": "g-1", "type": "photo", "at": {"Chhaata": [30, 30]}, "haalat_at": {"g-3": {"at": {"Chhaata": [70, 60]}}}}}}
        flips = {"lines": {"S1|0": ["g-1.png"], "S1|1": ["g-1.png", "g-3.png"], "S1|2": ["g-3.png"]}}
        n = next(r["n"] for r in ONE["lines"][2:3])
        form = dict(ONE, lines=[dict(r, karo=[{"haalat": "g-1", "jhat": 1}, {"chamke": "Chhaata"}]) if r["n"] == n else r for r in ONE["lines"]])
        w = Writer(form, maps, LINES["f1"], flips)
        w.shots()
        self.assertEqual((w.khadi_haalat["S1|1"], w.khadi_haalat["S1|2"]), ("g-3", "g-1"))

    def test_two_pictures_of_one_thing_are_in_one_state(self):
        """Outside the shop its umbrella was shut on one line, and inside it stood open on the next, where the writer had said nothing."""
        dukaan = {"naam": ["khula", "aadha", "band"], "hain": [1, 2, 3], "kab": {"f1": {"2": [1, 3], "7": [1]}}, "at": ["Chhaata", "counter"]}
        andar = {"naam": ["khula", "band", "toota"], "hain": [1, 2, 3], "kab": {"f1": {"9": [3]}}, "at": ["chhaata", "Deewar"]}
        kamra = {"naam": ["khula", "band"], "hain": [1, 2], "kab": {}, "at": ["Darwaza"]}                 # a door that is shut is no umbrella
        shots = [{"id": "S1", "world": "Dukaan", "lines": [1, 2, 3]}, {"id": "S2", "world": "Andar", "lines": [4, 5]}, {"id": "S3", "world": "Kamra", "lines": [6]}, {"id": "S4", "world": "dukaan", "lines": [7]}, {"id": "S5", "world": "Andar", "lines": [8, 9, 10]}]
        ghar = {"Dukaan": dukaan, "Andar": andar, "Kamra": kamra}
        self.assertEqual(ch.saath_ke(ghar, "f1", shots), {"Andar": {4: [2], 5: [2], 8: [1]}})       # shut with the other, open with it again, and then the writer's own
        self.assertEqual(ch.saath_ke({**ghar, "Andar": {**andar, "hain": [1, 3]}}, "f1", shots).get("Andar", {}).get(4), None)   # a state that was not drawn is not stood in
        self.assertEqual(ch.saath_ke(ghar, "f2", shots), {})

    def test_nothing_streams_through_what_is_shut(self):
        rows = [("Chhaate ki dukaan", "aana-jaana", "paani", "paani gire"), ("Chhaate ki dukaan", "khulna-band", "band", "paani ruke"), ("Chhaate ki dukaan", "aana-jaana", "paani", "paani phir gire")]
        shadow = form("f1", rows)
        shadow["duniya"][0]["peeche_chalti"] = "paani girta rahe"
        said = [{"roman": x} for x in ("Paani girta hai.", "Ab paani band hai.", "Phir paani girta hai.")]
        suchi = {"pictures": [{"id": "g", "world": "Chhaate ki dukaan", "prompt": "p", "haalat": [{"naam": "khula"}, {"naam": "band", "hai": "x", "ruka": 1}], "kab": {"f1": {"2": [1, 2], "3": [1]}}}]}
        maps = {"worlds": {"Chhaate ki dukaan": {"picture": "g", "type": "photo", "at": {"Chhaata": [30, 30]}, "flow": {"what": "water", "points": [[30, 10], [30, 70]]}, "haalat": [{"k": 2, "naam": "band", "at": {}}]}}}
        got = cs.film_ke(suchi, maps, [{"id": "S1", "world": "Chhaate ki dukaan", "lines": [1, 2, 3]}], {"Chhaate ki dukaan": {"names": ["Chhaata"]}}, film="f1")
        self.assertEqual(got["worlds"]["Chhaate ki dukaan"]["haalat_at"], {"g-2": {"at": {}, "ruka": 1}})
        lines = Writer(shadow, {"worlds": got["worlds"]}, said, {"lines": got["flips"]}).shots()[0]["sentences"]
        self.assertEqual([bool(x.get("hush")) for x in lines], [False, True, False])


def shop(band=False, kona=(40, 40, 40), shade=0):
    """A shop's picture: an open or a shut umbrella in the middle, a stone in the corner, a light."""
    im = Image.new("RGB", (640, 360), tuple(min(255, v + shade) for v in (200, 190, 170)))
    d = ImageDraw.Draw(im)
    d.rectangle((20, 300, 60, 340), fill=kona)
    d.rectangle((310, 90, 330, 260), fill=(150, 30, 30)) if band else d.pieslice((220, 80, 420, 280), 180, 360, fill=(150, 30, 30))
    return im


class NothingMovesButWhatTheLineSpeaksOf(unittest.TestCase):
    def test_what_the_edit_changed_by_the_way_is_put_back(self):
        import numpy as np
        first, new = shop(), shop(True, shade=6)
        got, share = ch.jodo(first, new)
        a, b = np.asarray(first, dtype=int), np.asarray(got, dtype=int)
        self.assertTrue(0.03 < share < 0.3, share)
        self.assertEqual(int(abs(a[:, :180] - b[:, :180]).max()), 0)                    # left of the umbrella nothing is another
        self.assertLess(int(abs(b[170, 250] - np.array([200, 190, 170])).max()), 4)     # where the umbrella was open there is the wall, in the light of the first picture
        self.assertLess(int(abs(b[200, 320] - np.array([150, 30, 30])).max()), 8)

    def test_another_picture_altogether_is_left_as_it_is(self):
        other = Image.new("RGB", (640, 360), (250, 250, 250))
        for x in range(0, 640, 80):
            for y in range(0, 360, 80):
                other.paste((5, 60, 5), (x + 80 * (y // 80 % 2) // 2, y, x + 80 * (y // 80 % 2) // 2 + 40, y + 80))
        got, share = ch.jodo(shop(), other)
        self.assertGreater(share, ch.POORA)
        self.assertEqual(got.tobytes()[:150], other.tobytes()[:150])

    def test_only_the_part_that_changed_is_drawn_between(self):
        with tempfile.TemporaryDirectory() as tmp:
            a, b, c = (Path(tmp) / x for x in ("g-1.png", "g-2.png", "c.png"))
            shop().save(a)
            ch.jodo(shop(), shop(True))[0].save(b)
            Image.effect_noise((640, 360), 90).convert("RGB").save(c)
            box = film_tween.badla_hissa(a, b)
            self.assertTrue(box[0] < .35 and box[2] > .65 and (box[2] - box[0]) * (box[3] - box[1]) < .35, box)
            self.assertIsNone(film_tween.badla_hissa(a, c))
            self.assertIsNone(film_tween.badla_hissa(a, a))


class TheWriterTellsTheStates(unittest.TestCase):
    PICTURE = {"id": "ghar-chhaata", "world": "Chhaate ki dukaan", "prompt": "A shop with a red umbrella."}

    def go(self, answers, pictures, films=FILMS):
        told = []
        with tempfile.TemporaryDirectory() as tmp:
            def ask(task, sitting):
                told.append((task, sitting))
                (Path(tmp) / "haalat.json").write_text(json.dumps(answers.pop(0)), encoding="utf-8")
                return "one", {}
            out = vm_claude_tags.haalat_kaam(ask, Path(tmp), "Baarish", films, pictures, "zero")
            self.assertFalse((Path(tmp) / "haalat.json").exists())
        return out, told

    def test_asked_once_told_what_is_wrong_and_not_asked_again_for_the_same_lines(self):
        pictures = [dict(self.PICTURE), {"id": "ghar-sadak", "world": "Sadak", "prompt": "A road."}]
        out, told = self.go([{"worlds": []}, {"worlds": [ROWS]}], pictures)
        self.assertEqual((out["worlds"], out["asked"], out["calls"], out["haalat"]), (1, 1, 2, 2))
        self.assertEqual([x[1] for x in told], ["zero", "one"])                          # in the sitting that wrote the orders
        self.assertEqual((pictures[0]["kab"]["f2"], len(pictures[0]["haalat"])), ({1: [2], 2: [2, 1]}, 3))
        again = json.loads(json.dumps(pictures))
        out, told = self.go([], again)
        self.assertEqual((out["calls"], out["asked"], told, again[0]["kab"]["f1"]), (0, 0, [], {"2": [1, 3]}))
        changed = dict(FILMS, f2=(TWO, [LINES["f2"][0], {"roman": "Phir band hota hai."}]))      # a line was written anew: asked again
        out, _ = self.go([{"worlds": [{"world": "Chhaate ki dukaan", "ek_hi": "no"}]}], again, changed)
        self.assertEqual((out["asked"], out["haalat"], "kab" in again[0]), (1, 0, False))

    def test_what_is_true_of_a_thing_in_its_state_goes_into_the_order_once(self):
        """11.10.4 b line 29: a wilted leaf's cell was drawn with its contents shrunk away from the wall, as in a strong solution."""
        plain = "The cell has gone slack: the green wall sags and folds inward."
        said = ch.sach_ke_saath(plain, "One leaf cell seen close, on plain ground.")
        self.assertIn("stay close against the wall", said)
        self.assertEqual(ch.sach_ke_saath(said, "One leaf cell seen close, on plain ground."), said)
        for hai, hukm in ((plain, "One leaf cell in a strong sugar solution."), ("The red umbrella is limp.", "A shop of umbrellas."), ("The leaf cell stands full.", "One leaf cell seen close.")):
            self.assertEqual(ch.sach_ke_saath(hai, hukm), hai)
        # a world of cells, whose own "watery solution" is no strong solution round them (an1-i, 2 January 2027: the cell was drawn with its contents gone from its wall)
        leaf = "Cutaway inside a green leaf, a few plant cells side by side; inside the central cell the clear watery cell solution fills the space."
        self.assertIn("stay close against the wall", ch.sach_ke_saath("Guard cells stay shut. The central cell has shrunk: its wall pulled inward, the watery solution only half as much.", leaf))
        slack = "The two guard cells are thinner and slack; the dark pore between them is only a thin slit."              # seen from outside: nothing to say of what is in them
        self.assertEqual(ch.sach_ke_saath(slack, leaf), slack)
        self.assertTrue(all(r["srot"] and (r.get("sach") or r.get("chhodo")) for r in ch.sach()))

    def test_a_state_that_its_picture_cannot_show_truly_is_known_by_its_words(self):
        """an1-i and an1-k, 2 January 2027: one cell of a tissue, shrunk in a picture that stays as it is, had an empty gap round it both times."""
        tissue = "Cutaway inside a green leaf, a few plant cells side by side."
        self.assertIn("neighbours", ch.na_bane("The central cell has shrunk: its wall pulled inward.", tissue))
        for hai, hukm in (("The cell has shrunk, its wall folded in.", "One leaf cell seen close, on plain ground."),          # alone it can be drawn
                          ("The guard cells lie pressed together, no slit between them.", tissue), ("The red umbrella is smaller.", "Umbrellas side by side in a shop."),
                          ("The cell has shrunk away from its wall.", tissue + " A strong sugar solution lies round them."), ("", tissue)):
            self.assertEqual(ch.na_bane(hai, hukm), "")

    def test_a_heading_in_which_nothing_painted_changes_asks_nobody(self):
        self.assertEqual(self.go([], [dict(self.PICTURE, world="Sadak")]), ({}, []))


class Painter:
    """Draws the shop, and its umbrella shut when the order is an edit; its eyes find a change weak as often as ``weak`` says."""
    def __init__(self, weak=0):
        self.weak, self.orders, self.edits = weak, [], []

    def generate_image(self, prompt, target, reference=None):
        (self.edits if reference else self.orders).append(prompt)
        shop(bool(reference)).save(target)

    def chat(self, *, model, messages, schema=None):
        said = messages[0]["content"][0]["text"]
        if said.startswith("Two pictures"):
            self.weak -= 1
            assert len(messages[0]["content"]) == 3
            return {"content": json.dumps({"change": "weak" if self.weak >= 0 else "plain", "same": True, "wrong": "", "moved": [{"name": "chhaata (was at 50, 40)", "x": 50, "y": 55}, {"name": "nobody", "x": 1, "y": 1}]})}
        return {"content": json.dumps({"kind": "photo", "places": [{"name": "chhaata", "seen": True, "ordered": True, "points": [{"x": 50, "y": 40}]}], "parts": [], "people": [], "levels": [], "flow": [], "clear": [{"x": 50, "y": 10}], "wrong": ""})}


class EachStateIsAnEditOfTheFirst(unittest.TestCase):
    def setUp(self):
        goes = mock.patch.object(beech, "ho_sakta", lambda a, b: True)          # (the picture half-way has its own tests below)
        goes.start()
        self.addCleanup(goes.stop)

    SUCHI = {"schema": cs.SCHEMA, "pictures": [{"id": "ghar-chhaata", "world": "Chhaate ki dukaan", "prompt": "A shop with a red umbrella in it.", "need": {"names": ["chhaata"], "parts": [], "kahan": {}}, "haalat": [ROWS["haalat"][0], ROWS["haalat"][2]], "kab": {"f1": {"2": [1, 2]}}}], "nahi": {}}

    def go(self, painter, source, out, suchi=None):
        source.mkdir(exist_ok=True)
        out.mkdir()
        (source / "chitra.json").write_text(json.dumps(suchi or self.SUCHI), encoding="utf-8")
        summary = {}
        vk.run(types.SimpleNamespace(from_run=str(source), course=""), painter, "m", out, summary)
        return summary["chitra"], json.loads((out / "chitra-maps.json").read_text(encoding="utf-8"))["worlds"]["Chhaate ki dukaan"]

    def test_drawn_looked_at_once_more_when_weak_and_kept_by_the_next_run(self):
        with tempfile.TemporaryDirectory() as tmp:
            run, one, two, three = (Path(tmp) / x for x in ("run", "one", "two", "three"))
            painter = Painter(weak=1)
            said, world = self.go(painter, run, one)
            self.assertEqual((len(painter.orders), len(painter.edits), said["drawn"], said["haalat"], said["baaki"]), (1, 2, 1, 2, {}))
            self.assertIn("a thin closed stick", painter.edits[0])
            self.assertIn("must be seen at a glance", painter.edits[1])
            self.assertEqual([(x["k"], x["naam"], x["at"]) for x in world["haalat"]], [(2, "band", {"chhaata": [50.0, 55.0]})])
            self.assertEqual(sorted(p.name for p in (one / "chitra").iterdir()), ["ghar-chhaata-2.jpg", "ghar-chhaata.jpg"])
            painter = Painter()
            said, world = self.go(painter, one, two)
            self.assertEqual((painter.orders, painter.edits, said["kept"], world["haalat"][0]["naam"]), ([], [], 1, "band"))
            self.assertTrue((two / "chitra" / "ghar-chhaata-2.jpg").exists())
            other = json.loads(json.dumps(self.SUCHI))
            other["pictures"][0]["haalat"][1]["hai"] = "the red umbrella lies shut on the floor of the shop"
            painter = Painter()
            said, world = self.go(painter, two, three, other)                          # told otherwise, the state alone is drawn anew
            self.assertEqual((len(painter.orders), len(painter.edits), said["kept"]), (0, 1, 1))

    def test_the_pictures_of_the_run_before_the_slips_are_found_and_only_the_states_are_drawn(self):
        with tempfile.TemporaryDirectory() as tmp:
            old, one, slips, two = (Path(tmp) / x for x in ("old", "vm-one", "vm-slips", "two"))
            before = json.loads(json.dumps(self.SUCHI))
            for k in ("haalat", "kab"):
                before["pictures"][0].pop(k)
            self.go(Painter(), old, one, before)                                        # drawn when nobody asked for states yet
            slips.mkdir()
            vm_claude_tags.pichhe_likho(slips, str(one))
            painter = Painter()
            said, world = self.go(painter, slips, two)
            self.assertEqual((painter.orders, len(painter.edits), said["kept"], world["haalat"][0]["naam"]), ([], 1, 1, "band"))
            self.assertEqual((two / "chitra" / "ghar-chhaata.jpg").read_bytes(), (one / "chitra" / "ghar-chhaata.jpg").read_bytes())

    def test_a_state_that_cannot_be_true_in_its_picture_is_neither_drawn_nor_shown(self):
        with tempfile.TemporaryDirectory() as tmp:
            run, one = Path(tmp) / "run", Path(tmp) / "one"
            suchi = json.loads(json.dumps(self.SUCHI))
            suchi["pictures"][0]["prompt"] += " Behind it a tissue of plant cells side by side."
            suchi["pictures"][0]["haalat"].append({"naam": "sikuda", "hai": "The central cell has shrunk: its wall pulled inward."})
            painter = Painter()
            said, world = self.go(painter, run, one, suchi)
            self.assertEqual((len(painter.edits), said["na_bane"], [x["k"] for x in world["haalat"]], said["baaki"]), (1, ["Chhaate ki dukaan: sikuda"], [2], {}))
        # and one that an earlier run drew is shown by nobody: the line that goes to it stays in the state before
        world["haalat"].append({"k": 3, "naam": "sikuda", "at": {}})
        suchi["pictures"][0]["kab"] = {"f1": {"1": [1, 2], "2": [2, 3]}}
        shots = [{"id": "S1", "world": "Chhaate ki dukaan", "lines": [1, 2]}]
        got = cs.film_ke(suchi, {"worlds": {"Chhaate ki dukaan": world}}, shots, {"Chhaate ki dukaan": {"names": ["chhaata"]}}, film="f1")
        self.assertNotIn("ghar-chhaata-3", json.dumps(got))
        self.assertIn("ghar-chhaata-2", json.dumps(got["flips"]))

    def test_a_state_that_never_shows_is_left_out_and_said(self):
        with tempfile.TemporaryDirectory() as tmp:
            said, world = self.go(Painter(weak=9), Path(tmp) / "run", Path(tmp) / "one")
            self.assertIn("seen at a glance", said["baaki"]["Chhaate ki dukaan: band"])
            self.assertNotIn("haalat", world)
            self.assertFalse((Path(tmp) / "one" / "chitra" / "ghar-chhaata-2.jpg").exists())


class ThePictureHalfWay(unittest.TestCase):
    """What code cannot lay from one state on the other goes by a picture half-way (11.10.4 b, line 7: a whole plant wilted in a cut, 2 January 2027)."""
    SUCHI = EachStateIsAnEditOfTheFirst.SUCHI

    def go(self, painter, source, out, goes):
        with mock.patch.object(beech, "ho_sakta", lambda a, b: goes.get((Path(a).stem, Path(b).stem), False)):
            return EachStateIsAnEditOfTheFirst.go(self, painter, source, out)

    def test_which_pairs_and_from_which_end(self):
        self.assertEqual(ch.raahen({"f1": {"7": [2, 1]}}, [2]), [(2, 1)])
        self.assertEqual(ch.raahen({"f1": {"7": [1, 3]}, "f2": {"2": [3, 2]}}, [2, 3]), [(1, 2), (2, 3)])          # the first way told
        self.assertEqual(ch.raahen({}, [3]), [(1, 3)])
        self.assertEqual(ch.raahen({"f1": {"6": [2]}}, []), [])

    def test_the_order_tells_where_it_is_going(self):
        p = {"prompt": "A wilted plant in a dry field.", "haalat": [{"naam": "dheela"}, {"naam": "tana", "hai": "The plant stands firm and upright."}]}
        self.assertIn("its way to this: The plant stands firm and upright.", ch.raah_hukm(p, 1, 2))
        self.assertIn("dheela, as it was ordered at first: A wilted plant in a dry field.", ch.raah_hukm(p, 2, 1))
        self.assertIn("half of that way and no further", ch.raah_hukm(p, 2, 1))

    def test_it_is_drawn_when_it_is_needed_judged_by_code_and_kept_by_the_next_run(self):
        a, b, half = "ghar-chhaata", "ghar-chhaata-2", "ghar-chhaata-1b2"
        with tempfile.TemporaryDirectory() as tmp:
            run, one, two = (Path(tmp) / x for x in ("run", "one", "two"))
            painter = Painter()
            said, world = self.go(painter, run, one, {(a, half): True, (half, b): True})
            self.assertEqual((len(painter.edits), said["raah_bani"], said.get("raah_nahi")), (2, 1, None))
            self.assertIn("A little later".lower(), painter.edits[1].lower())
            self.assertEqual([(r["se"], r["tak"], r["naam"]) for r in world["raah"]], [(1, 2, half)])
            self.assertTrue((one / "chitra" / f"{half}.jpg").exists())
            painter = Painter()
            said, world = self.go(painter, one, two, {})
            self.assertEqual((painter.edits, world["raah"][0]["naam"], (two / "chitra" / f"{half}.jpg").exists()), ([], half, True))

    def test_where_one_does_not_reach_the_next_is_drawn_from_it(self):
        a, b, half = "ghar-chhaata", "ghar-chhaata-2", "ghar-chhaata-1b2"
        with tempfile.TemporaryDirectory() as tmp:
            one, two = Path(tmp) / "one", Path(tmp) / "two"
            painter = Painter()
            said, world = self.go(painter, Path(tmp) / "run", one, {(a, half): True, (half, f"{half}-2"): True, (f"{half}-2", b): True})
            self.assertEqual((len(painter.edits), said["raah_bani"], said.get("raah_nahi")), (3, 2, None))
            self.assertNotIn("on that way already", painter.edits[1])
            self.assertIn("on that way already", painter.edits[2])
            self.assertEqual([(r["naam"], r["aur"]) for r in world["raah"]], [(half, [f"{half}-2"])])
            painter = Painter()                                       # the next run takes both, and a film gets them in their order, from either end
            said, world = self.go(painter, one, two, {})
            self.assertEqual((painter.edits, all((two / "chitra" / f"{x}.jpg").exists() for x in (half, f"{half}-2"))), ([], True))
        maps = {"worlds": {"Chhaate ki dukaan": {"haalat_raah": {f"{a}-1|{b}": [half, f"{half}-2"]}}}}
        self.assertEqual(ch.raah_se({"lines": {"S1|0": [f"{a}-1.png", f"{b}.png"], "S1|1": [f"{b}.png", f"{a}-1.png"]}}, maps)["lines"],
                         {"S1|0": [f"{a}-1.png", f"{half}.png", f"{half}-2.png", f"{b}.png"], "S1|1": [f"{b}.png", f"{half}-2.png", f"{half}.png", f"{a}-1.png"]})

    def test_those_that_do_not_reach_the_other_state_are_not_shown_and_no_fifth_is_asked_for(self):
        a, half = "ghar-chhaata", "ghar-chhaata-1b2"
        ways = {(a, half): True, (half, f"{half}-2"): True, (f"{half}-2", f"{half}-3"): True, (f"{half}-3", f"{half}-4"): True}
        for goes, edits, why in ((ways, 5, "4 on the way, the last not near the end"), ({}, 3, "0 on the way, the next one not near")):
            with tempfile.TemporaryDirectory() as tmp:
                painter = Painter()
                said, world = self.go(painter, Path(tmp) / "run", Path(tmp) / "one", goes)
                self.assertEqual((len(painter.edits), "raah" in world, said["raah_nahi"]), (edits, False, [f"Chhaate ki dukaan: 1 to 2: {why}"]))
                self.assertEqual("gone too far" in painter.edits[2], not goes)
                self.assertFalse((Path(tmp) / "one" / "chitra" / f"{half}.jpg").exists())

    def test_as_far_as_the_one_that_is_nearest_and_the_rest_melts(self):
        """A plant wilted by four pictures, leaf by leaf, and the crumpled one that was drawn first was still not near: all four were thrown away and it wilted in a cut (run an1-q, 2 January 2027)."""
        from PIL import Image
        with tempfile.TemporaryDirectory() as tmp:
            def grey(name, v):
                Image.new("RGB", (64, 36), (v, v, v)).save(Path(tmp) / f"{name}.png")
                return Path(tmp) / f"{name}.png"
            a, b, way = grey("a", 200), grey("b", 100), [grey("k1", 180), grey("k2", 160), grey("k3", 130), grey("k4", 150)]
            self.assertEqual(ch.kahan_tak(a, way, b), 3)                       # the third lies nearest: the fourth is not gone by
            self.assertEqual(ch.kahan_tak(a, [grey("m1", 198), grey("m2", 190)], b), 0)      # no nearer than at the beginning
            self.assertEqual(ch.kahan_tak(a, way[:1], b), 0)                   # one alone is no way
        a, half = "ghar-chhaata", "ghar-chhaata-1b2"
        ways = {(a, half): True, (half, f"{half}-2"): True, (f"{half}-2", f"{half}-3"): True, (f"{half}-3", f"{half}-4"): True}
        with tempfile.TemporaryDirectory() as tmp:
            one, two = Path(tmp) / "one", Path(tmp) / "two"
            said, world = self.go(Painter(), Path(tmp) / "run", one, ways)
            self.assertNotIn("raah", world)
            painter = Painter()                                       # the next run draws none of them anew: it looks at the four again, by the rule that it has now
            with mock.patch.object(ch, "kahan_tak", lambda *a: 3):
                said, world = self.go(painter, one, two, ways)
            self.assertEqual((painter.edits, said.get("raah_nahi"), [(r["naam"], r["aur"], r["ghul"]) for r in world["raah"]]), ([], None, [(half, [f"{half}-2", f"{half}-3"], True)]))
            self.assertEqual([(two / "chitra" / f"{half}{x}.jpg").exists() for x in ("", "-2", "-3", "-4", "-4-nahi")], [True, True, True, False, True])
            painter, three = Painter(), Path(tmp) / "three"           # and the one after that takes the way as it is
            self.assertEqual((self.go(painter, two, three, {})[1]["raah"], painter.edits), (world["raah"], []))

    def test_the_films_map_says_what_melts(self):
        maps = {"worlds": {"Khet": {"haalat_ghul": [["k-2b1-3", "k-1"]]}, "Patti": {}}}
        self.assertEqual((ch.ghulte(maps), ch.ghulte({}), ch.ghulte(None)), ({("k-1", "k-2b1-3")}, set(), set()))

    def test_where_it_goes_but_not_well_one_is_tried_and_none_is_missed(self):
        a, b, half = "ghar-chhaata", "ghar-chhaata-2", "ghar-chhaata-1b2"
        for goes, edits, got in (({(a, b): "mushkil", (a, half): True, (half, b): True}, 2, [half]), ({(a, b): "mushkil", (a, half): True, (half, b): "mushkil"}, 4, [half]), ({(a, b): "mushkil"}, 3, [])):
            with tempfile.TemporaryDirectory() as tmp:
                painter = Painter()
                said, world = self.go(painter, Path(tmp) / "run", Path(tmp) / "one", goes)
                self.assertEqual((len(painter.edits), [r["naam"] for r in world.get("raah") or []]), (edits, got))
                self.assertEqual([x.split(":")[1] for x in said.get("raah_nahi") or []], [] if got else [" 1 to 2 (it goes, but not well)"])

    def test_where_it_goes_by_itself_or_nobody_can_tell_none_is_drawn(self):
        for answer in (True, None):
            with tempfile.TemporaryDirectory() as tmp, mock.patch.object(beech, "ho_sakta", lambda a, b: answer):
                painter = Painter()
                said, world = EachStateIsAnEditOfTheFirst.go(self, painter, Path(tmp) / "run", Path(tmp) / "one")
                self.assertEqual((len(painter.edits), "raah" in world), (1, False))

    def test_the_next_run_finds_it_in_the_run_before(self):
        p = {"id": "k", "haalat": [{"naam": "a"}, {"naam": "b", "hai": "x"}, {"naam": "c", "hai": "y"}], "kab": {"f1": {"7": [2, 1]}}}
        self.assertEqual(vm_claude_tags._haalat_naam(p), ["k-2", "k-3", *(f"k-{x}{n}" for x in ("2b1", "2b3") for n in ("", "-2", "-3", "-4"))])
        self.assertEqual(vm_claude_tags._haalat_naam({"id": "k"}), [])

    def test_it_is_asked_where_opencv_is(self):
        """On the studio's machine OpenCV lies in the environment of the films' parts, and not in the one in which the pictures are ordered."""
        import subprocess
        asked = []

        def run(cmd, **kw):
            asked.append(cmd)
            return subprocess.CompletedProcess(cmd, 0, stdout="note\nfalse\n", stderr="")
        with mock.patch.object(beech, "ho_sakta", lambda a, b: None), mock.patch.object(vk.subprocess, "run", run):
            with mock.patch.object(vm_studio, "parts_python", lambda: "/venv/python"):
                self.assertIs(vk.ja_sakta("a.jpg", "b.jpg"), False)
            self.assertEqual((asked[0][0], asked[0][2:]), ("/venv/python", ["--ho-sakta", "a.jpg", "b.jpg"]))
            with mock.patch.object(vm_studio, "parts_python", lambda: None):
                self.assertIsNone(vk.ja_sakta("a.jpg", "b.jpg"))
        self.assertEqual(len(asked), 1)

    def test_the_flip_book_goes_by_it_both_ways(self):
        maps = {"worlds": {"Khet": {"picture": "k-1", "haalat_raah": {"k-2|k-1": "k-2b1"}}, "Patti": {"picture": "p-1"}}}
        flips = {"lines": {"S1|0": ["k-2.png", "k-1.png"], "S1|1": ["k-1.png"], "S2|0": ["p-1.png", "p-2.png"], "S3|0": ["k-1.png", "k-2.png", "k-3.png"]}, "par": {"S1|0": "haal"}}
        got = ch.raah_se(flips, maps)
        self.assertEqual(got["lines"], {"S1|0": ["k-2.png", "k-2b1.png", "k-1.png"], "S1|1": ["k-1.png"], "S2|0": ["p-1.png", "p-2.png"], "S3|0": ["k-1.png", "k-2b1.png", "k-2.png", "k-3.png"]})
        self.assertEqual((got["par"], ch.raah_se(got, {}), ch.raah_se({}, maps)), ({"S1|0": "haal"}, got, {}))


class WhatDoesItIsAtWorkToo(unittest.TestCase):
    """"Tyre mein hawa bina pump dabaye bhari ja rahi hai" (Navin, 2 January 2027, 09:38)."""
    HUKM = "A bicycle wheel stands against a wall. On the right stands a hand air pump, its hose reaching to the valve."

    def test_a_pumps_handle_is_up_while_the_tyre_is_flat(self):
        flat = "The tyre is flat: soft, sagging and squashed against the floor at its bottom."
        said = ch.sach_ke_saath(flat, self.HUKM)
        self.assertIn("handle is pulled right up", said)
        self.assertEqual(ch.sach_ke_saath(said, self.HUKM), said)
        self.assertEqual((ch.baar({"hai": said}, self.HUKM), ch.baar({"hai": flat}, self.HUKM), ch.baar({"hai": "The tyre is full and firm."}, self.HUKM), ch.baar({"naam": "tani"}, self.HUKM)), (3, 3, 1, 1))
        for hai, hukm in ((flat, "A bicycle wheel stands against a wall."), ("The bag is flat and empty.", "A petrol pump on a road, a bag beside it."), (flat + " The pump's handle stands up high.", self.HUKM)):
            self.assertEqual(ch.sach_ke_saath(hai, hukm), hai)

    def test_the_writer_may_say_how_many_times(self):
        want = {"Dukaan": [{"film": "f1", "n": 1}, {"film": "f1", "n": 2}]}
        row = {"world": "Dukaan", "haalat": [{"naam": "khula"}, {"naam": "band", "hai": "the iron shutter is rolled down to the ground, its chain hanging low", "baar": 4}], "kab": {"f1": {"2": ["khula", "band"]}}}
        got, bad = ch.parkho({"worlds": [row]}, want)
        self.assertEqual((bad, got["Dukaan"]["haalat"][1]["baar"], ch.baar(got["Dukaan"]["haalat"][1])), ([], 4, 4))
        for said in (1, "many", None, 0):
            row["haalat"][1]["baar"] = said
            self.assertNotIn("baar", ch.parkho({"worlds": [row]}, want)[0]["Dukaan"]["haalat"][1])
        self.assertIn('"baar"', ch.POOCHHO)

    def test_the_films_map_says_it_and_the_half_way_picture_lies_in_its_folder(self):
        suchi = {"schema": cs.SCHEMA, "pictures": [{"id": "ghar-pahiya", "world": "Pahiya", "prompt": self.HUKM, "need": {"names": ["pahiya"], "parts": [], "kahan": {}}, "kab": {"f1": {"1": [2, 1]}},
                                                    "haalat": [{"naam": "tani"}, {"naam": "pichki", "hai": "The tyre is flat and sagging at its bottom on the floor."}]}]}
        laid = {"worlds": {"Pahiya": {"picture": "ghar-pahiya", "type": "photo", "at": {"pahiya": [50, 40]}, "haalat": [{"k": 2, "naam": "pichki", "at": {}}], "raah": [{"se": 2, "tak": 1, "naam": "ghar-pahiya-2b1", "hukm": "x"}]}}}
        got = cs.film_ke(suchi, laid, [{"id": "S1", "world": "Pahiya", "lines": [1]}], {"Pahiya": {"names": ["pahiya"]}}, film="f1")
        world = got["worlds"]["Pahiya"]
        self.assertEqual((world["haalat_baar"], world["haalat_raah"], "raah" in world), ({"ghar-pahiya-2": 3}, {"ghar-pahiya-2|ghar-pahiya-1": "ghar-pahiya-2b1"}, False))
        self.assertEqual(got["pictures"][0]["raah"], ["ghar-pahiya-2b1"])
        laid["worlds"]["Pahiya"]["raah"][0]["aur"] = ["ghar-pahiya-2b1-2"]                     # and all of them where it takes more than one
        got = cs.film_ke(suchi, laid, [{"id": "S1", "world": "Pahiya", "lines": [1]}], {"Pahiya": {"names": ["pahiya"]}}, film="f1")
        both = ["ghar-pahiya-2b1", "ghar-pahiya-2b1-2"]
        self.assertEqual((got["worlds"]["Pahiya"]["haalat_raah"], got["pictures"][0]["raah"]), ({"ghar-pahiya-2|ghar-pahiya-1": both}, both))
        self.assertNotIn("haalat_ghul", got["worlds"]["Pahiya"])
        laid["worlds"]["Pahiya"]["raah"][0]["ghul"] = True                                      # ... and what melts where they do not reach the other state
        got = cs.film_ke(suchi, laid, [{"id": "S1", "world": "Pahiya", "lines": [1]}], {"Pahiya": {"names": ["pahiya"]}}, film="f1")
        self.assertEqual(got["worlds"]["Pahiya"]["haalat_ghul"], [["ghar-pahiya-2b1-2", "ghar-pahiya-1"]])


class AFilmThatGoesOn(unittest.TestCase):
    """It keeps its own pictures, and takes what its heading has had drawn since: one state anew, a picture half-way (rehearsal of 11.10.4 b, 2 January 2027: the pump's new handle was not to be seen)."""
    WORLD = {"picture": "ghar-chhaata-1", "type": "photo", "at": {"chhaata": [50, 40]}, "areas": {"chhaata": {"poly": [[1, 1], [2, 1], [2, 2]]}}, "haalat_at": {"ghar-chhaata-2": {"at": {}, "areas": {"x": {}}}}}

    def go(self, tmp, naya, maps_row):
        work = Path(tmp) / "work"
        (work / "pictures").mkdir(parents=True)
        (work / vm_claude_film.KEPT_JPEG).mkdir()
        put = lambda name, x: (work / name).write_text(json.dumps(x), encoding="utf-8")
        for k in (1, 2):
            shop(k == 2).save(work / "pictures" / f"ghar-chhaata-{k}.png")
            (work / vm_claude_film.KEPT_JPEG / f"ghar-chhaata-{k}.jpg").write_bytes(b"x")
        put("shots.json", OnTheLinesOfAFilm.SHOTS[:1]), put("needs.json", {"Chhaate ki dukaan": {"names": ["chhaata"]}}), put("chhaya.json", {"film": "f1", "duniya": []})
        put("pictures.json", {"pictures": [{"id": "ghar-chhaata", "prompt": "p", "grid": False, "haalat": [1, 2]}, {"id": "apni", "prompt": "q"}], "shots": {}})
        for name in ("maps.json", "maps-ai.json"):
            put(name, {"worlds": {"Chhaate ki dukaan": self.WORLD, "Sadak": {"picture": "apni", "at": {}}}})
        run = {"chitra.json": EachStateIsAnEditOfTheFirst.SUCHI, "chitra-maps.json": {"worlds": {"Chhaate ki dukaan": {"picture": "ghar-chhaata", "type": "photo", "at": {"chhaata": [50, 40]}, "haalat": [{"k": 2, "naam": "band", "at": {"chhaata": [50, 55]}}], **maps_row}}}}

        def read(source, name):
            data = io.BytesIO()
            naya(name).save(data, "JPEG", quality=88)
            return data.getvalue()
        with mock.patch.object(vm_studio, "maybe_json", lambda source, name: run.get(name)), mock.patch.object(vm_studio, "read_bytes", read):
            got = vm_claude_film.naye_chitra(work, "somewhere")
        load = lambda name: json.loads((work / name).read_text(encoding="utf-8"))
        return got, work, load

    def test_what_is_the_same_stays_as_it_is(self):
        with tempfile.TemporaryDirectory() as tmp:
            got, work, load = self.go(tmp, lambda name: shop(name.endswith("-2.jpg")), {})
            self.assertEqual((got, load("maps.json")["worlds"]["Chhaate ki dukaan"]), ({}, self.WORLD))
            self.assertTrue((work / vm_claude_film.KEPT_JPEG / "ghar-chhaata-2.jpg").exists())

    def test_a_state_drawn_anew_and_a_picture_half_way_come_with_what_the_map_says_of_them(self):
        def naya(name):
            image = shop(name != "chitra/ghar-chhaata.jpg")
            if name.endswith("-2.jpg"):
                ImageDraw.Draw(image).rectangle((8, 8, 30, 20), fill="black")              # as small as a pump's handle
            return image
        with tempfile.TemporaryDirectory() as tmp:
            got, work, load = self.go(tmp, naya, {"raah": [{"se": 1, "tak": 2, "naam": "ghar-chhaata-1b2", "hukm": "h"}]})
            self.assertEqual(sorted(got["naye"]), ["ghar-chhaata-1b2", "ghar-chhaata-2"])
            self.assertTrue((work / "pictures" / "ghar-chhaata-1b2.png").exists())
            self.assertEqual(sorted(p.name for p in (work / vm_claude_film.KEPT_JPEG).iterdir()), ["ghar-chhaata-1.jpg"])      # the new one is published as it is
            self.assertEqual(load("pictures.json")["pictures"][0]["raah"], ["ghar-chhaata-1b2"])
            self.assertEqual((got["jaaye"], load("flips.json")["lines"]["S1|1"]), (["S1|1"], ["ghar-chhaata-1.png", "ghar-chhaata-2.png"]))      # a line on which the film's thing only stood
            for name in ("maps.json", "maps-ai.json"):
                world = load(name)["worlds"]["Chhaate ki dukaan"]
                self.assertEqual((world["haalat_raah"], world["haalat_at"]["ghar-chhaata-2"]["at"], world["areas"]), ({"ghar-chhaata-1|ghar-chhaata-2": "ghar-chhaata-1b2"}, {"chhaata": [50.0, 55.0]}, self.WORLD["areas"]))

    def test_a_first_picture_drawn_anew_brings_its_own_map(self):
        def naya(name):
            image = shop(name.endswith("-2.jpg"))
            if name == "chitra/ghar-chhaata.jpg":
                ImageDraw.Draw(image).rectangle((0, 0, 60, 60), fill="black")
            return image
        with tempfile.TemporaryDirectory() as tmp:
            got, work, load = self.go(tmp, naya, {})
            self.assertEqual(got["naye"], ["ghar-chhaata-1"])
            self.assertNotIn("areas", load("maps.json")["worlds"]["Chhaate ki dukaan"])
            self.assertEqual(load("maps.json")["worlds"]["Sadak"]["picture"], "apni")


class WhatItWasBeforeItsFirstPicture(unittest.TestCase):
    """Of 11.10.4 b's pot the first picture showed the leaves drooped, and line 26 says that they droop: they hung from its beginning (2 January 2027). Here a wet flag on a pole."""
    LINES = {"g1": [{"roman": "Baarish mein jhanda bheeg kar latak jaata hai."}, {"roman": "Phir woh sikud bhi jaata hai."}], "g2": [{"roman": "Khula jhanda dekho."}]}
    FILMS = {"g1": (form("g1", [("Chhat", "roop badalna", "latak", "jhanda latke"), ("Chhat", "roop badalna", "sikud", "jhanda sikude")]), LINES["g1"]), "g2": (form("g2", [("Chhat", "dikhna", "jhanda", "jhanda")]), LINES["g2"])}
    HAI = [{"naam": "latka"}, {"naam": "sikuda", "hai": "the wet flag is shrunk to a thin twisted strip along its pole"}]
    TANA = {"naam": "tana", "pehle": 1, "hai": "the flag stands out dry and straight from its pole in the wind"}

    def picture(self, **more):
        return {"id": "ghar-chhat", "world": "Chhat", "prompt": "A roof, a flag hanging wet on its pole.", "haalat": json.loads(json.dumps(self.HAI)), "kab": {"g1": {"2": [1, 2]}}, **more}

    def test_it_is_number_nought_and_the_others_keep_theirs(self):
        want = ch.kaunsi(self.FILMS)
        for states in ([self.TANA, *self.HAI], [*self.HAI, self.TANA]):
            got, bad = ch.parkho({"worlds": [{"world": "Chhat", "haalat": states, "kab": {"g1": {"1": ["tana", "latka"], "2": ["latka", "sikuda"]}}}]}, want)
            self.assertEqual(bad, [])
            self.assertEqual(([s["naam"] for s in got["Chhat"]["haalat"]], got["Chhat"]["pehle"]["naam"], got["Chhat"]["kab"]), (["latka", "sikuda"], "tana", {"g1": {1: [0, 1], 2: [1, 2]}}))
        self.assertIn("words", ch.parkho({"worlds": [{"world": "Chhat", "haalat": [{"naam": "latka"}, {"naam": "tana", "pehle": 1}], "kab": {"g1": {"1": ["tana", "latka"]}}}]}, want)[1][0])
        p = self.picture(pehle={k: v for k, v in self.TANA.items() if k != "pehle"}, kab={"g1": {"1": [0, 1], "2": [1, 2]}})
        self.assertEqual([k for k, _ in ch.sab(p)], [0, 1, 2])
        self.assertEqual(ch.raahen(p["kab"], [0, 2]), [(0, 1), (1, 2)])
        self.assertIn("hanging wet", ch.raah_hukm(p, 0, 1))
        self.assertEqual(ch.flips("ghar-chhat", p["kab"], "g1", [{"id": "S1", "world": "Chhat", "lines": [1, 2]}], "Chhat", {0: {}, 2: {}}),
                         ({"S1|0": ["ghar-chhat-0.png", "ghar-chhat-1.png"], "S1|1": ["ghar-chhat-1.png", "ghar-chhat-2.png"]}, {"S1": "ghar-chhat-0"}))

    def test_the_writer_is_asked_once_more_and_what_is_drawn_stays(self):
        want = ch.kaunsi(self.FILMS)
        self.assertEqual([(x["film"], x["n"]) for x in ch.pehle_bina(want["Chhat"], self.picture())], [("g1", 1)])
        self.assertEqual(ch.pehle_bina(want["Chhat"], self.picture(kab={"g1": {"1": [2, 1]}})), [])                  # told already
        self.assertEqual(ch.pehle_bina(want["Chhat"], self.picture(haalat=[{"naam": "soya"}, self.HAI[1]])), [])      # the line speaks of no state of its first picture
        pictures = [self.picture()]
        first, _ = WriterAsk.go([{"worlds": [{"world": "Chhat", "haalat": [{"naam": "latka"}, self.HAI[1]], "kab": {"g1": {"2": ["latka", "sikuda"]}}}]}], [{k: v for k, v in self.picture().items() if k not in ("haalat", "kab")}], self.FILMS)
        pictures[0]["haalat_hukm"] = first[2][0]["haalat_hukm"]
        answer = {"worlds": [{"world": "Chhat", "haalat": [self.TANA, {"naam": "latka"}, {"naam": "sikuda", "hai": "other words for the very same thin twisted strip"}], "kab": {"g1": {"1": ["tana", "latka"], "2": ["tana", "sikuda"]}}}]}
        (out, told, got), _ = WriterAsk.go([answer], pictures, self.FILMS)
        self.assertEqual((out["phir"], out["calls"], out["haalat"]), (["Chhat"], 1, 2))
        self.assertIn("its states are drawn: latka (as its picture was ordered); sikuda: the wet flag", told[0][0])
        self.assertIn("because g1 1 tells", told[0][0])
        self.assertEqual((got[0]["haalat"], got[0]["pehle"]["naam"], {str(n): v for n, v in got[0]["kab"]["g1"].items()}), (self.HAI, "tana", {"1": [0, 1], "2": [1, 2]}))
        (out, told, _), _ = WriterAsk.go([], json.loads(json.dumps(got)), self.FILMS)
        self.assertEqual((out["calls"], told), (0, []))

    def test_a_line_after_the_first_counts_while_the_thing_stands_as_it_did(self):
        films = {"g1": (form("g1", [("Chhat", "dikhna", "chhat", "chhat"), ("Chhat", "roop badalna", "latak", "jhanda latke"), ("Chhat", "roop badalna", "latak", "phir latke")]), [{"roman": "Yeh chhat hai."}, {"roman": "Jhanda bheeg kar latak jaata hai."}, {"roman": "Woh phir latak jaata hai."}])}
        rows = ch.kaunsi(films)["Chhat"]
        self.assertEqual([x["n"] for x in ch.pehle_bina(rows, self.picture(kab={}))], [2])
        self.assertEqual(ch.pehle_bina(rows, self.picture(kab={"g1": {"1": [2]}})), [])                              # how it stands is told from the first line on
        row = {"haalat": self.HAI, "pehle": {"naam": "tana", "hai": "x"}, "kab": {"g1": {1: [0], 2: [0, 1], 3: [1, 2]}}}
        self.assertEqual(ch.jodo_pehle(self.picture(kab={}), row, [{"film": "g1", "n": 2}])["kab"], {"g1": {1: [0], 2: [0, 1]}})
        for text in ("Latke jhande ke neeche koi nahi.", "Latka jhanda dekho."):                                     # how it stands is no coming to be
            self.assertFalse(ch._hoti("latka", text))

    def test_an_answer_that_adds_nothing_is_not_asked_for_again(self):
        pictures = [self.picture(haalat_hukm="x")]
        row = {"haalat": self.HAI, "kab": {"g1": {2: [1, 2]}}}
        self.assertEqual(ch.jodo_pehle(pictures[0], row, [{"film": "g1", "n": 1}]), {})
        row = {"haalat": self.HAI, "kab": {"g1": {1: [2, 1]}}}                                                       # it comes from a state that is drawn already
        self.assertEqual({k: v for k, v in ch.jodo_pehle(pictures[0], row, [{"film": "g1", "n": 1}]).items()}, {"kab": {"g1": {1: [2, 1], "2": [1, 2]}}})

    def test_a_films_line_begins_in_it_though_its_form_only_says_where_it_goes(self):
        from bie.brain import tasveer_karo as tk
        film = {"shots": [{"id": "S1", "sentences": [{"roman": "a"}, {"roman": "b"}]}]}
        got = tk.haalatein(film, {1: [["f-1", "latak"]]}, {"lines": {"S1|0": ["f-0.png", "f-1.png"]}}, {"S1": "f-1"})
        self.assertEqual((got["lines"]["S1|0"], got["par"]["S1|0"]), (["f-0.png", "f-1.png"], "latak"))
        got = tk.haalatein(film, {1: [["f-1", "latak", 1]]}, {"lines": {"S1|0": ["f-0.png", "f-1.png"]}}, {"S1": "f-1"})      # "it stands so": no change
        self.assertEqual(got["lines"]["S1|0"], ["f-1.png"])


class WriterAsk:
    """The writer asked through the tags stage, with plain answers: ((the report, what he was told, the pictures), None)."""
    @staticmethod
    def go(answers, pictures, films):
        told, answers = [], list(answers)
        with tempfile.TemporaryDirectory() as tmp:
            def ask(task, sitting):
                told.append((task, sitting))
                (Path(tmp) / "haalat.json").write_text(json.dumps(answers.pop(0)), encoding="utf-8")
                return "one", {}
            out = vm_claude_tags.haalat_kaam(ask, Path(tmp), "Baarish", films, pictures, "zero")
        return (out, told, pictures), None


class TheFilmStageHasThem(unittest.TestCase):
    def test_the_states_lie_in_the_films_folder_with_the_lines_they_stand_on(self):
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            put = lambda name, x: (work / name).write_text(json.dumps(x), encoding="utf-8")
            put("shots.json", OnTheLinesOfAFilm.SHOTS[:1])
            put("needs.json", {"Chhaate ki dukaan": {"names": ["chhaata"]}})
            put("chhaya.json", {"film": "f1", "duniya": []})
            run = {"chitra.json": EachStateIsAnEditOfTheFirst.SUCHI, "chitra-maps.json": {"worlds": {"Chhaate ki dukaan": {"picture": "ghar-chhaata", "type": "photo", "at": {"chhaata": [50, 40]}, "haalat": [{"k": 2, "naam": "band", "at": {}}]}}}}

            def read(source, name):
                data = io.BytesIO()
                shop(name.endswith("-2.jpg")).save(data, "JPEG")
                return data.getvalue()
            with mock.patch.object(vm_studio, "maybe_json", lambda source, name: run.get(name)), mock.patch.object(vm_studio, "read_bytes", read):
                self.assertEqual(vm_claude_film.heading_pictures(work, "a-run"), {"worlds": 1, "baaki": {}, "haalat": 1})
            self.assertEqual(sorted(p.name for p in (work / "pictures").iterdir()), ["ghar-chhaata-1.png", "ghar-chhaata-2.png"])
            report = {"made": {}}
            drawn = vm_claude_film.ghar_milao(work, {"pictures": [], "shots": {}}, report)
            self.assertEqual((report["made"], drawn["shots"]), ({"ghar-chhaata": ["ghar-chhaata-1.png", "ghar-chhaata-2.png"]}, {"S1": "ghar-chhaata-1"}))
            flips = vm_claude_film.ghar_ke_flips(work, {"lines": {"S1|2": ["x.png"]}, "trust": ["a|b"]})
            self.assertEqual((flips["lines"]["S1|1"], flips["lines"]["S1|2"], flips["trust"]), (["ghar-chhaata-1.png", "ghar-chhaata-2.png"], ["x.png"], ["a|b"]))      # what the form says of a line stays
            put("q.json", {"course": "x"})
            spec = json.loads(vm_claude_film.spec_of(work, {"shots": []}, drawn, flips, python="", question_file=work / "q.json").read_text(encoding="utf-8"))
            self.assertEqual((spec["pictures"], spec["flips"]["S1|1"][1]), ({"S1": "pictures/ghar-chhaata-1.png"}, "pictures/ghar-chhaata-2.png"))


if __name__ == "__main__":
    unittest.main()
