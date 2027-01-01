"""The camera never cuts what it shows (bie/brain/film_frame.py; Navin, 10 December 2026, on job k17 beside Claude's
demo: "yeh frames se bahar view se bahar film screen ke ... thoda neat and smooth")."""
import base64
import io
import unittest

from bie.brain import film_frame as ff
from bie.brain import studio_film


def window(x, y, s):
    """The part of the picture the frame shows at a lean s about the zoom point (x, y): (x0, y0, x1, y1)."""
    ux, uy = x * (1 - 1 / s), y * (1 - 1 / s)
    return ux, uy, ux + 100 / s, uy + 100 / s


def inside_safe(box, x, y, s, safe=ff.SAFE):
    """Whether a box of the picture lies inside the safe part of the frame at that lean."""
    sx0, sy0 = (box[0] - x) * s + x, (box[1] - y) * s + y
    sx1, sy1 = (box[2] - x) * s + x, (box[3] - y) * s + y
    return sx0 >= safe[0] - 0.05 and sy0 >= safe[1] - 0.05 and sx1 <= safe[2] + 0.05 and sy1 <= safe[3] + 0.05


def picture(w, h, box, ground=(225, 225, 228), thing=(40, 120, 200)):
    from PIL import Image, ImageDraw
    im = Image.new("RGB", (w, h), ground)
    ImageDraw.Draw(im).rectangle([box[0] * w / 100, box[1] * h / 100, box[2] * w / 100, box[3] * h / 100], fill=thing)
    buf = io.BytesIO()
    im.save(buf, "PNG")
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


class FrameFit(unittest.TestCase):
    def test_a_lean_that_cuts_nothing_stays(self):
        self.assertEqual(ff.frame_fit(50, 50, 1.25, [[40, 40, 60, 60]]), (50, 50, 1.25))

    def test_the_zoom_point_moves_so_the_thing_stays_whole(self):
        # k17 L26: the ring of the first place (left) and the third (right) both on screen; asked to lean on the right
        boxes = [[5, 20, 16, 50], [70, 15, 82, 40]]
        x, y, s = ff.frame_fit(88, 13, 1.25, boxes)
        self.assertGreater(s, 1.0)
        for b in boxes:
            self.assertTrue(inside_safe(b, x, y, s), (b, x, y, s))

    def test_the_lean_shrinks_when_no_point_keeps_them_all(self):
        boxes = [[3, 20, 10, 40], [90, 20, 97, 40]]
        x, y, s = ff.frame_fit(50, 50, 1.3, boxes)
        self.assertLessEqual(s, 1.02)

    def test_the_picture_always_fills_the_frame(self):
        x, y, s = ff.frame_fit(5, 95, 1.3, [[2, 60, 20, 80]])
        x0, y0, x1, y1 = window(x, y, s)
        self.assertGreaterEqual(x0, -1e-6)
        self.assertLessEqual(x1, 100 + 1e-6)
        self.assertGreaterEqual(y0, -1e-6)
        self.assertLessEqual(y1, 100 + 1e-6)

    def test_what_the_picture_puts_under_the_subtitle_keeps_only_what_shows(self):
        # a thing reaching y 98 does not stop a lean: only its part above the subtitle's band must stay
        x, y, s = ff.frame_fit(50, 50, 1.2, [[40, 60, 60, 98]])
        self.assertGreater(s, 1.0)
        self.assertTrue(inside_safe([40, 60, 60, 86], x, y, s))


class PictureFrame(unittest.TestCase):
    WORLD = {"areas": {
        "Gubbara": {"box": [36.2, 29.7, 63.3, 76.4]},
        "Balti ka paani": {"box": [18.8, 11.9, 80.9, 95.0]},
        "stroma": {"box": [0.0, 0.0, 99.8, 25.6]},             # touches the edge: the picture's ground
    }, "parts": [{"id": "atp-sir", "box": [16, 23.5, 27.5, 41]}]}

    def test_things_are_areas_inside_the_picture_and_parts(self):
        got = ff.picture_frame(self.WORLD)
        self.assertIn([36.2, 29.7, 63.3, 76.4], got["things"])
        self.assertIn([16.0, 23.5, 27.5, 41.0], got["things"])
        self.assertNotIn([18.8, 11.9, 80.9, 95.0], got["things"])      # the space around: too big to be one thing
        self.assertEqual(got["subject"], [18.8, 11.9, 80.9, 95.0])

    def test_an_area_from_its_outline(self):
        got = ff.picture_frame({"areas": {"PS II": {"poly": [[9, 29], [24, 29], [24, 59], [9, 59]]}}})
        self.assertEqual(got["things"], [[9.0, 29.0, 24.0, 59.0]])


class ContentBox(unittest.TestCase):
    def test_a_bucket_on_a_plain_ground(self):
        got = ff.content_box(picture(320, 180, [12, 2, 88, 98]))
        self.assertTrue(abs(got["box"][0] - 12) < 2 and abs(got["box"][2] - 88) < 2, got)
        self.assertGreater(got["plain"], 0.6)
        self.assertEqual(ff.subject_of({"content": got}), got["box"])

    def test_a_subject_from_side_to_side_is_let_go(self):
        got = ff.content_box(picture(320, 180, [0, 24, 100, 98]))
        self.assertIsNone(ff.subject_of({"content": got}))

    def test_no_plain_ground_no_subject(self):
        self.assertIsNone(ff.subject_of({"content": {"box": [10, 10, 90, 90], "plain": 0.3}}))

    def test_an_unreadable_picture_is_none(self):
        self.assertIsNone(ff.content_box("data:image/png;base64,AAAA"))
        self.assertIsNone(ff.content_box("pictures/x.png"))


class Room(unittest.TestCase):
    def test_a_thing_that_fills_its_picture_has_no_room(self):
        self.assertEqual(ff.short_room(ff.content_box(picture(320, 180, [12, 2, 88, 98]))), ["top", "bottom"])
        self.assertEqual(ff.short_room(ff.content_box(picture(320, 180, [20, 12, 80, 80]))), [])
        self.assertEqual(ff.short_room(ff.content_box(picture(320, 180, [0, 24, 100, 98]))), [])   # a membrane's cut
        self.assertEqual(ff.short_room(None), [])

    def test_the_pictures_report_names_them(self):
        import sys
        import tempfile
        from pathlib import Path
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
        import vm_claude_film
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            for name, box in (("balti.png", [12, 2, 88, 98]), ("cell.png", [20, 12, 80, 80])):
                uri = picture(320, 180, box)
                (tmp / name).write_bytes(base64.b64decode(uri.split(",", 1)[1]))
            got = vm_claude_film.room({"balti": ["balti.png"], "cell": ["cell.png"], "gone": ["missing.png"]}, tmp)
        self.assertEqual(got, {"balti.png": ["top", "bottom"]})


class KeepInFrame(unittest.TestCase):
    def shot(self, **kw):
        base = {"id": "S1", "img": "", "parts": [], "sentences": []}
        base.update(kw)
        return base

    def test_a_whole_subject_that_cannot_lean_gets_the_light(self):
        # k17 L4-L7: the bucket fills the picture top to bottom; the lean 1.25 cut its rim
        shot = self.shot(img=picture(320, 180, [12, 2, 88, 98]),
                         sentences=[{"zoom": {"x": 55, "y": 53, "scale": 1.25}, "pins": [{"t": "Gubbara", "x": 50, "y": 50}]}])
        ff.keep_in_frame(shot, 1.3)
        z = shot["sentences"][0]["zoom"]
        self.assertEqual((z["scale"], z.get("light")), (1.0, 1))
        self.assertEqual((z["x"], z["y"]), (55, 53))              # the light points where the lean would have gone
        self.assertIn("content", shot["frame"])

    def test_marks_of_earlier_lines_stay_in_view_until_taken_off(self):
        ring1 = {"id": "r1", "kind": "ring", "points": [[12, 35], [16.5, 35]]}
        shot = self.shot(sentences=[
            {"zoom": {"x": 50, "y": 50, "scale": 1.0}, "sketch": [ring1]},
            {"zoom": {"x": 75, "y": 25, "scale": 1.0}, "track": [{"at": 0, "x": 88, "y": 13, "scale": 1.25}]},
            {"zoom": {"x": 75, "y": 25, "scale": 1.0}, "unsketch": [{"id": "r1"}],
             "track": [{"at": 0, "x": 88, "y": 13, "scale": 1.25}]}])
        ff.keep_in_frame(shot, 1.3)
        held = shot["sentences"][1]["track"][0]
        box = ff.mark_box(ring1)
        self.assertTrue(held.get("light") or inside_safe(box, held["x"], held["y"], held["scale"]), held)
        free = shot["sentences"][2]["track"][0]
        self.assertEqual((free["x"], free["y"], free["scale"]), (88, 13, 1.25))

    def test_a_crowd_that_mills_does_not_hold_the_camera(self):
        t = {"moves": [{"what": "H+", "loop": True, "points": [[90, 70], [92, 72]]},
                       {"what": "e-", "points": [[20, 40], [30, 40]]}]}
        boxes = ff.line_things(t, [])
        self.assertEqual(len(boxes), 2)
        self.assertTrue(all(b[2] < 40 for b in boxes))

    def test_what_is_counted_in_a_corner_is_not_cut_by_a_lean(self):
        # 11.10.4 b, line 6 (1 January 2027): the camera leaned to the plant, and of three drops in the free corner the last stood half outside
        t = {"text": "x", "zoom": {"x": 50, "y": 44, "scale": 1.25}, "dher": [{"what": "drop", "size": 1.1, "kitne": 3, "spots": [[81.7, 20.0], [86.0, 20.0], [90.3, 20.0]]}]}
        ff.keep_in_frame({"sentences": [t]}, 1.3)
        z = t["zoom"]
        self.assertTrue(z.get("light") or inside_safe([88, 16, 92.4, 24], z["x"], z["y"], z["scale"]), z)

    def test_a_point_at_the_edge_is_a_way_in(self):
        self.assertIsNone(ff.near([22.5, 2.0]))
        self.assertIsNotNone(ff.near([22.5, 40.0]))

    def test_a_big_molecule_of_a_meeting_is_kept_whole(self):
        t = {"reacts": [{"at": [60, 30], "inputs": [{"what": "H+", "from": [50, 40]}],
                         "outputs": [{"what": "NADPH", "to": [86, 14]}]}]}
        boxes = ff.line_things(t, [])
        self.assertTrue(any(b[2] - b[0] >= 20 for b in boxes))

    def test_a_big_molecule_left_resting_holds_the_later_lines(self):
        # job b1, 11.6.3d: NADP+ brought in on L7 stood at x 86 until L10; the later leans cut it
        shot = self.shot(sentences=[
            {"zoom": {"x": 50, "y": 50, "scale": 1.0}, "moves": [{"what": "NADP+", "points": [[84, 41], [86, 34]]}]},
            {"zoom": {"x": 50, "y": 50, "scale": 1.0}, "track": [{"at": 0.15, "x": 40, "y": 14, "scale": 1.15}]},
            {"zoom": {"x": 50, "y": 50, "scale": 1.0}, "reacts": [{"at": [60, 30], "inputs": [{"what": "NADP+", "from": [86, 34]}],
                                                                "outputs": []}],
             "track": [{"at": 0.15, "x": 40, "y": 14, "scale": 1.15}]}])
        ff.keep_in_frame(shot, 1.3)
        held = shot["sentences"][1]["track"][0]
        self.assertTrue(held.get("light") or inside_safe([75, 21, 97, 47], held["x"], held["y"], held["scale"]), held)
        self.assertEqual(ff.resting_after(shot["sentences"][2], {"NADP+": [75, 21, 97, 47]}), {})   # the meeting took it

    def test_no_lean_asked_is_left_alone(self):
        shot = self.shot(sentences=[{"zoom": {"x": 50, "y": 50, "scale": 1.0}}])
        ff.keep_in_frame(shot, 1.3)
        self.assertEqual(shot["sentences"][0]["zoom"], {"x": 50, "y": 50, "scale": 1.0})


class FromTheForm(unittest.TestCase):
    def test_each_shot_of_the_form_carries_what_its_picture_keeps(self):
        import gzip
        import json
        from pathlib import Path
        from bie.brain import chhaya_film
        root = Path(__file__).resolve().parents[1]
        with gzip.open(root / "tests" / "fixtures" / "imtihaan" / "k13.json.gz", "rt", encoding="utf-8") as f:
            d = json.load(f)
        maps = chhaya_film.clean_part_ids(d["maps"])
        film, _ = chhaya_film.write(chhaya_film.close_ups(d["chhaya"], maps), maps, d["lines"], flips=d["flips"],
                                    states=d["states"])
        frames = {sh["id"]: sh.get("frame") for sh in film["shots"]}
        bucket = frames["S3"]                                    # Balti mein gubbara
        balloon = [36, 30, 64, 77]                                          # the balloon is a thing to keep whole
        self.assertTrue(any(all(abs(a - b) < 2.5 for a, b in zip(box, balloon)) for box in bucket["things"]), bucket)
        self.assertTrue(bucket["subject"])
        cut = [[round(float(v), 1) for v in p["box"]]
               for p in maps["worlds"]["Thylakoid aur mitochondria, saath-saath"].get("parts") or [] if p.get("box")]
        self.assertTrue(cut and all(box in frames["S1"]["things"] for box in cut))   # its cut parts (the CF1 heads)
        page = studio_film.player_data(film, images={}, audio={}, chapter="", question={"question": "", "id": ""})
        self.assertEqual(page["shots"][2].get("frame", {}).get("things"), bucket["things"])


class InThePlayerData(unittest.TestCase):
    def test_finish_for_player_holds_the_camera(self):
        data = {"shots": [{"id": "S1", "img": picture(320, 180, [12, 2, 88, 98]), "parts": [],
                           "sentences": [{"text": "Ek balti.", "dur": 3, "zoom": {"x": 55, "y": 53, "scale": 1.25}}]}]}
        out = studio_film.finish_for_player(data)
        z = out["shots"][0]["sentences"][0]["zoom"]
        self.assertEqual(z["scale"], 1.0)
        self.assertEqual(z.get("light"), 1)

    def test_the_player_lights_without_a_lean(self):
        from pathlib import Path
        page = (Path(studio_film.__file__).parent / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn("lit:s>1.04||light?1:0", page)
        self.assertIn("!!zm.light", page)
        self.assertIn("!!c.light", page)
        self.assertIn("function pathClear()", page)
        self.assertIn("EDGE_GAP", page)


if __name__ == "__main__":
    unittest.main()
