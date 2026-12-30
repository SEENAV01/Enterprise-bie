"""A slip's picture and its game on it (tools/khel_tasveer.py): drawing and pointing are plain functions here, and so are the eyes."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
for p in (str(ROOT), str(ROOT / "tools")):
    if p not in sys.path:
        sys.path.insert(0, p)
import khel_tasveer as kt  # noqa: E402

from tests.test_dhaara_parchi import PARCHI, WORLD  # noqa: E402

RASSI = json.loads((ROOT / "bie/brain/khel/jaal_namuna.json").read_text(encoding="utf-8"))
box = lambda a, b, c, d, by="sam": {"poly": [[a, b], [c, b], [c, d], [a, d]], "box": [a, b, c, d], "by": by}
SAB = {"dhaara-1": WORLD["areas"], "jaal-1": {"Haath": box(0, 46, 18, 58), "Khamba": box(90, 30, 98, 100)}}
AT = {"dhaara-1": WORLD["at"], "jaal-1": {"Haath": [8, 52], "Khamba": [94, 60]}}


class TheMap(unittest.TestCase):
    def test_a_thing_of_several_pieces_has_the_outline_round_all_of_them(self):
        asked = {}
        def areas(image, at):
            asked.update(at)
            return {n: box(x - 2, y - 5, x + 2, y + 5) for n, (x, y) in at.items() if n != "Kadi#2"}
        got = kt.duniya("dhaara-1", {"Pool": [50, 80], "Kadi": [[20, 40], [30, 40], [40, 40], [50, 42]]}, None, areas)
        self.assertEqual(sorted(asked), ["Kadi", "Kadi#1", "Kadi#2", "Kadi#3", "Pool"])
        self.assertEqual((got["at"], sorted(got["areas"])), ({"Pool": [50, 80], "Kadi": [20, 40]}, ["Kadi", "Pool"]))
        self.assertEqual((got["areas"]["Kadi"]["box"], got["areas"]["Kadi"]["mid"]), ([18.0, 35.0, 52.0, 47.0], [[20.0, 40.0], [30.0, 40.0], [40.0, 40.0], [50.0, 42.0]]))      # the third was pointed at and not cut: it stands where it was pointed at
        self.assertEqual(got["areas"]["Pool"]["box"], [48, 75, 52, 85])

    def test_a_pale_line_along_an_edge_is_cut_off(self):
        from PIL import Image, ImageDraw
        whole = Image.new("RGB", (160, 90), (60, 140, 70))
        self.assertIs(kt.bina_kinara(whole), whole)
        lined = whole.copy()
        ImageDraw.Draw(lined).line([(0, 89), (159, 89)], fill="white")
        got = kt.bina_kinara(lined)
        self.assertEqual((got.size, got.getpixel((80, 89))), ((160, 90), (60, 140, 70)))
        snow = Image.new("RGB", (160, 90), (246, 248, 250))              # a pale picture is no line
        self.assertIs(kt.bina_kinara(snow), snow)

    def test_a_plain_bar_is_cut_off_and_what_was_pointed_at_stays_on_its_thing(self):
        from PIL import ImageDraw
        whole = Image.new("RGB", (320, 180), (214, 214, 214))
        ImageDraw.Draw(whole).rectangle([0, 9, 319, 170], fill=(60, 140, 70))
        cut = kt.kinara(whole)
        self.assertTrue(cut[0] == 0 and cut[2] == 320 and 9 <= cut[1] <= 11 and 169 <= cut[3] <= 171, cut)
        self.assertEqual(kt.bina_kinara(whole).getpixel((5, 0)), (60, 140, 70))
        got = kt._kate_par({"Pool": [50, 100 * cut[1] / 180], "Kadi": [[0, 50], [100, 50]], kt.DIBBE: {"Pool": [0, 0, 100, 100]}}, cut, whole.size)
        self.assertEqual((got["Pool"], [q[0] for q in got["Kadi"]], got[kt.DIBBE]["Pool"]), ([50.0, 0.0], [0.0, 100.0], [0.0, 0.0, 100.0, 100.0]))
        thing = Image.new("RGB", (320, 180), (214, 214, 214))
        ImageDraw.Draw(thing).ellipse([120, 7, 200, 170], fill=(60, 140, 70))       # a thing on a plain ground: no bar
        self.assertEqual(kt.kinara(thing), [0, 0, 320, 180])

    def test_the_outline_of_a_row_goes_along_with_its_pieces(self):
        row = [[[x, y], [x + 6, y], [x + 6, y + 10], [x, y + 10]] for x, y in ((20, 40), (26.2, 49), (32.4, 58), (38.6, 49))]
        area = lambda poly: abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(poly, poly[1:] + poly[:1]))) / 2
        got = kt._ladi(row)
        try:
            import cv2  # noqa: F401
        except ImportError:
            self.assertEqual(got, kt._gher([q for p in row for q in p]))
            return
        self.assertLess(area(got), 0.8 * area(kt._gher([q for p in row for q in p])))
        self.assertTrue(all(kt._mein(got, x + 3, y + 5) for x, y in ((20, 40), (26.2, 49), (32.4, 58), (38.6, 49))))

    def test_a_room_goes_on_behind_a_beam_of_light(self):
        from PIL import ImageDraw
        slip = {"jagah": {"r": {"kahan": "Kiran", "hai": {"photon": 1}}, "s": {"kahan": "Stroma", "hai": {"NADP⁺": 4}}}}
        self.assertEqual(kt.kiran(slip), ["Kiran"])
        room = Image.new("RGB", (400, 225), (90, 150, 80))
        ImageDraw.Draw(room).rectangle([160, 0, 200, 120], fill=(240, 90, 90))
        ImageDraw.Draw(room).rectangle([0, 121, 399, 224], fill=(40, 120, 200))
        def eyes(image, at, dibbe=None):
            return {n: {**(box(40, 0, 50, 53) if n == "Kiran" else box(0, 0, 40, 53, "grow") if x < 40 else box(50, 0, 100, 53, "grow")), "share": 20} for n, (x, y) in at.items()}
        at = {"Kiran": [45, 20], "Stroma": [20, 20]}
        self.assertEqual(kt.duniya("d", at, room, eyes)["areas"]["Stroma"]["box"], [0, 0, 40, 53])
        self.assertEqual((got := kt.duniya("d", at, room, eyes, None, ["Kiran"]))["areas"]["Stroma"]["box"], [0, 0, 100, 53])
        self.assertEqual((got["areas"]["Stroma"]["share"], got["areas"]["Kiran"]["box"]), (40, [40, 0, 50, 53]))
        ImageDraw.Draw(room).rectangle([201, 0, 399, 120], fill=(200, 190, 90))        # another ground beyond the beam is another place
        self.assertEqual(kt.duniya("d", at, room, eyes, None, ["Kiran"])["areas"]["Stroma"]["box"], [0, 0, 40, 53])

    def test_the_boxes_go_to_the_eyes(self):
        got = []
        kt.duniya("dhaara-1", {"Pool": [50, 80], "Kadi": [[20, 40], [30, 40]]}, None, lambda image, at, dibbe=None: got.append(dibbe) or {}, {"Pool": [40, 70, 60, 90], "Kadi": [18, 38, 32, 42]})
        self.assertEqual(got, [{"Pool": [40, 70, 60, 90]}])              # a row of pieces is found piece by piece


class ThePicture(unittest.TestCase):
    def run_it(self, areas, slips=None, never=()):
        with tempfile.TemporaryDirectory() as tmp:
            run, out, orders, last = Path(tmp) / "run", Path(tmp) / "out", [], []
            run.mkdir()
            for name, slip in (slips or {"dhaara": PARCHI, "jaal": RASSI}).items():
                (run / f"khel-{name}.json").write_text(json.dumps({"khel": [{"parchi": slip}]}), encoding="utf-8")

            def draw(sid, order):
                orders.append((sid, order))
                last.append(sid)
                if sid in never:
                    return None
                path = Path(tmp) / f"{sid}.png"
                Image.new("RGB", (320, 180), (190, 180, 160)).save(path)
                return path
            got = kt.banao(run, out, draw, lambda path, names: AT[last[-1][:last[-1].index("-") + 2]], areas=lambda image, at: areas(last[-1]))
            return got, orders, {f.name: f.read_text(encoding="utf-8") for f in out.iterdir()}

    def test_every_slip_gets_its_picture_its_places_and_its_page(self):
        got, orders, files = self.run_it(lambda sid: SAB[sid])
        self.assertEqual((got["slips"], got["bane"], sorted(got["pages"])), (2, 2, ["dhaara", "jaal"]))
        self.assertEqual([len(o) for o in orders], [2, 2])                       # each ordered once
        self.assertIn('"Haath": "data:image/png', files["khel-jaal.html"])       # the hand was cut and goes with the rope
        self.assertNotIn("/*__", files["khel-dhaara.html"] + files["khel-jaal.html"])
        self.assertEqual(json.loads(files["khel-tasveer.json"])["bane"], 2)

    def test_a_picture_that_cannot_work_is_ordered_once_more_with_the_reason_and_then_given_up(self):
        near = {"Haath": box(0, 46, 18, 58), "Khamba": box(40, 30, 98, 100)}
        got, orders, files = self.run_it(lambda sid: near if sid == "jaal-1" else SAB["jaal-1"], {"jaal": RASSI})
        self.assertEqual((got["bane"], got["khel"][0]["baar"]), (1, 2))
        self.assertIn("COULD NOT BE USED: the open way between Haath and Khamba is 22", orders[1][1])
        got, orders, files = self.run_it(lambda sid: near, {"jaal": RASSI})
        self.assertEqual((got["bane"], got["pages"], len(orders)), (0, {}, 2))
        self.assertIn("needs 45", got["khel"][0]["problems"][0])
        got, _, _ = self.run_it(lambda sid: SAB["jaal-1"], {"jaal": RASSI}, never=("jaal-1", "jaal-1-2"))
        self.assertEqual(got["khel"][0]["problems"], ["no picture came"])

    def test_a_living_world_is_played_with_nothing_drawn(self):
        from bie.brain import dhaara_parchi
        from tests.test_ghatna_khel import ANAJ
        got, orders, files = self.run_it(lambda sid: {}, {"dhaara": ANAJ})
        self.assertEqual((got["bane"], got["khel"][0]["baar"], orders), (1, 0, []))
        self.assertIn("MANCH.jeeti", files["khel-dhaara.html"])
        self.assertEqual(kt.hukm("dhaara-1", dhaara_parchi, ANAJ), [])

    def test_a_world_with_no_fair_game_has_its_picture_and_no_game(self):
        from tests.test_ghatna_kahani import NAKSHA, PARCHI as DIYA
        there = {**NAKSHA["areas"], "Photocell": box(10, 30, 45, 58), "Taar": box(55, 50, 63, 60), "Ammeter": box(14, 60, 66, 75)}
        was, AT["dhaara-1"] = AT["dhaara-1"], {**NAKSHA["at"], "Taar": [59, 55], "Ammeter": [40, 67]}
        try:
            got, orders, files = self.run_it(lambda sid: there, {"dhaara": DIYA})
        finally:
            AT["dhaara-1"] = was
        self.assertEqual((got["bane"], got["pages"], got["khel"][0]["phir"], len(orders)), (1, {}, [], 1))
        self.assertIn("a choice needs three", got["khel"][0]["sirf_film"])
        self.assertIn("Photocell", files["dhaara-1.world.json"])

    def test_half_a_hand_is_never_moved(self):
        half = {"Haath": box(0, 46, 18, 58, "grow"), "Khamba": box(90, 30, 98, 100)}
        got, _, files = self.run_it(lambda sid: half, {"jaal": RASSI})
        self.assertEqual(got["bane"], 1)
        self.assertNotIn("jaal.dhakka", files["khel-jaal.html"])


class TheKinds(unittest.TestCase):
    TABLE = json.loads((ROOT / "bie/brain/khel/pehchaan_namuna.json").read_text(encoding="utf-8"))
    THEEK = {"Cheeni": [25, 25], "Namak": [75, 25], "Meetha soda": [25, 75], "Maida": [75, 75]}

    def go(self, points):
        with tempfile.TemporaryDirectory() as tmp:
            run, out, orders = Path(tmp) / "run", Path(tmp) / "out", []
            run.mkdir()
            (run / "khel-pehchaan.json").write_text(json.dumps({"khel": [{"parchi": self.TABLE}]}), encoding="utf-8")

            def draw(pid, order):
                orders.append((pid, order))
                path = Path(tmp) / f"{pid}.png"
                Image.new("RGB", (640, 360), (190, 180, 160)).save(path)
                return path
            got = kt.banao(run, out, draw, lambda path, names: points.pop(0), areas=lambda image, at: {})
            return got, orders, (out / "khel-pehchaan.html").read_text(encoding="utf-8") if (out / "khel-pehchaan.html").exists() else ""

    def test_each_kind_gets_its_quarter(self):
        got, orders, page = self.go([self.THEEK])
        self.assertEqual((got["bane"], len(orders), got["khel"][0]["phir"]), (1, 1, []))
        self.assertEqual(page.count("data:image/jpeg"), 4)

    def test_a_quarter_that_shows_another_kind_is_ordered_again_by_name(self):
        turned = dict(self.THEEK, Cheeni=[75, 25], Namak=[25, 25])
        got, orders, _ = self.go([turned, self.THEEK])
        self.assertEqual((got["bane"], len(orders)), (1, 2))
        self.assertIn("the top left quarter does not show a small heap of fine white powdered sugar", orders[1][1])
        got, orders, page = self.go([turned, {k: v for k, v in self.THEEK.items() if k != "Maida"}])
        self.assertEqual((got["bane"], got["khel"][0]["phir"], page), (0, ["pehchaan-1-1"], ""))
        self.assertIn("bottom right quarter does not show", got["khel"][0]["problems"][0])


if __name__ == "__main__":
    unittest.main()
