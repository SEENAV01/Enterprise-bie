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
