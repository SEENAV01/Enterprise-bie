"""One who hears nothing and does not know the lines looks at the film (bie/brain/mook.py). The pictures and the lines are our own."""
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

from PIL import Image, ImageDraw  # noqa: E402

import vm_claude_film  # noqa: E402
from bie.brain import mook  # noqa: E402


def tasveer(folder: Path, n: int, sec: float, ball: int, naam: str = "") -> Path:
    """A ball on a ground, ``ball`` px from the left; a white card where a name stands; the subtitle below."""
    im = Image.new("RGB", (640, 360), (40, 70, 90))
    d = ImageDraw.Draw(im)
    d.ellipse((ball, 120, ball + 60, 180), fill=(220, 90, 60))
    if naam:
        d.rectangle((300, 30, 360, 50), fill="white")
    d.rectangle((60, 310, 580, 340), fill="black")
    d.text((80, 318), f"subtitle {n}", fill="white")
    path = folder / f"{n:02d}-{sec:06.1f}.jpg"
    im.save(path, quality=92)
    return path


class ItsPictures(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def test_what_comes_for_half_a_second_is_among_them_and_a_still_line_is_not_shown_six_times(self):
        still = [tasveer(self.tmp, 1, t / 2, 50) for t in range(12)]
        self.assertEqual([f.stem for f in mook.chuno(still)], ["01-0000.0", "01-0005.5"])
        jhalak = [tasveer(self.tmp, 2, 10 + t / 2, 50, "H" if t == 5 else "") for t in range(12)]
        self.assertIn("02-0012.5", [f.stem for f in mook.chuno(jhalak)])
        chala = [tasveer(self.tmp, 3, 20 + t / 2, 20 + 45 * t) for t in range(12)]
        got = [f.stem for f in mook.chuno(chala)]
        self.assertEqual((len(got), got), (mook.ZYADA, sorted(got)))
        rest = [tasveer(self.tmp, 4, 30 + t / 2, 50 if t < 5 else 50 + 80 * (t - 4) if t < 9 else 400, "naam" if t < 5 else "") for t in range(14)]
        self.assertTrue({"04-0032.0", "04-0036.5"} <= {f.stem for f in mook.chuno(rest)})      # each state in which it rests: a card that stood over the wrong thing is one

    def test_the_sheets_bear_no_subtitle(self):
        for n in range(1, 8):
            for t in range(6):
                tasveer(self.tmp, n, n * 10 + t / 2, 30 + 60 * t)
        made = mook.patre(self.tmp, self.tmp / "mook")
        rows = 7 * -(-mook.ZYADA // mook.EK_ME)
        self.assertEqual((len(made), len(list((self.tmp / "mook").glob("*.jpg")))), (-(-rows // mook.ROWS),) * 2)
        with Image.open(made[0]) as im:
            w, h = im.size
        self.assertEqual((w, h), (640 * mook.EK_ME, (int(.8 * 360) + 20) * mook.ROWS))
        dark = Image.open(made[0]).convert("L").crop((60, 200, 580, 300)).getextrema()
        self.assertGreater(dark[0], 40)                                                       # the black band of the subtitle is nowhere on them
        self.assertEqual(mook.patre(self.tmp / "khaali", self.tmp / "x"), [])


class WhatHeIsAsked(unittest.TestCase):
    LINES = ["Gend yahan rukti hai.", "Gend daayein jaati hai.", "Aage kya hoga?"]

    def test_the_lines_are_told_only_after_he_has_looked(self):
        first = mook.dekho([Path("/x/patra-01.jpg")], 3, Path("/x"))
        self.assertIn("/x/patra-01.jpg", first)
        self.assertFalse(any(line in first for line in self.LINES))
        self.assertTrue(all(line in mook.milao(self.LINES, Path("/x")) for line in self.LINES))

    def test_what_he_writes_is_read_and_what_was_not_asked_for_is_left_out(self):
        dekha = {"1": {"dekha": "khada", "naam": {}, "sawaal": ["0.5 s: gend kahan gayi?"]}, "2": {"dekha": "gend daayein", "sawaal": "kuchh nahi"}, "9": {"dekha": "x"}, "note": "hi"}
        got = mook.parkho(dekha, {"1": {"haal": "ulta", "kab": 0.5, "kyun": "Laga ki gend gaayab hui."}, "2": {"haal": "sahi", "kyun": "-"}, "3": {"haal": "adhoora", "kab": "abhi", "kyun": " "}, "9": {"haal": "ulta", "kyun": "z"}}, 3)
        self.assertEqual([(r["n"], r["haal"], r["kab"], r["dekha"]) for r in got["lines"]], [(1, "ulta", 0.5, "khada")])
        self.assertEqual((got["sawaal"], got["bina"]), ([{"n": 1, "kya": "0.5 s: gend kahan gayi?"}], [3]))
        self.assertEqual(mook.saar(got), {"ulta": [1], "adhoora": [], "sawaal": 1, "bina": [3]})
        self.assertEqual(mook.parkho(None, [], 2)["bina"], [1, 2])

    def test_he_sits_alone_and_the_film_stands_whatever_goes_wrong(self):
        with tempfile.TemporaryDirectory() as tmp:
            work, sheets, said = Path(tmp) / "work", Path(tmp) / "sheets", []
            work.mkdir(), sheets.mkdir()
            (sheets / "patra-01.jpg").write_bytes(b"x")
            (work / "lines.md").write_text("1. raaz", encoding="utf-8")

            def baithak(name, task, sitting, folder, bahar, effort):
                said.append((name, sitting, sorted(p.name for p in folder.iterdir()), work in bahar and ROOT in bahar, effort, folder in (work, sheets)))
                (folder / ("mook-milaan.json" if sitting else "mook.json")).write_text(json.dumps({"1": {"haal": "ulta", "kyun": "k"}} if sitting else {"1": {"dekha": "d", "sawaal": ["q"]}}), encoding="utf-8")
                return "s9"
            got = vm_claude_film.mook_dekho("mook", sheets, work, self.LINES[:1], baithak)
            self.assertEqual(got, {"ulta": [1], "adhoora": [], "sawaal": 1})
            self.assertEqual([x[:2] for x in said], [("mook: dekhna", ""), ("mook: milana", "s9")])
            self.assertEqual((said[0][2:], json.loads((work / "mook.json").read_text(encoding="utf-8"))["lines"][0]["n"]), ((["patra-01.jpg"], True, "low", False), 1))
            self.assertEqual([p.name for p in Path(tmp).iterdir() if p.name.startswith("mook-")], [])      # his folder is gone

            def band(*a):
                raise SystemExit("the plan's limit")
            self.assertIn("limit", vm_claude_film.mook_dekho("mook", sheets, work, self.LINES[:1], band)["error"])
            self.assertIn("error", vm_claude_film.mook_dekho("mook", sheets, work, self.LINES[:1], lambda *a: "s"))

    def test_three_who_do_not_know_of_each_other_and_two_of_them_decide(self):
        """One film got 33 of 41 on one night and 22 on the next, each time from one viewer (11.10.4 b, 2 January 2027)."""
        say = lambda *bad: {"lines": [{"n": n, "haal": "adhoora", "kyun": f"k{n}"} for n in bad], "bina": []}
        got = mook.bahumat([say(1, 2), say(2, 3), say(2, 3, 4)], 5)
        self.assertEqual((got["samjhe"], got["na_samjhe"], got["har_ek"]), (3, [2, 3], [3, 3, 2]))
        self.assertEqual([(r["n"], r["kaun"]) for r in got["lines"]], [(1, 1), (2, 3), (3, 2), (4, 1)])
        self.assertEqual(mook.bahumat([say(1)], 5)["na_samjhe"], [1])
        self.assertEqual(mook.bahumat([say(1), say()], 5)["na_samjhe"], [])                    # one against one is no majority
        with tempfile.TemporaryDirectory() as tmp:
            work, sheets, said = Path(tmp) / "work", Path(tmp) / "sheets", []
            work.mkdir(), sheets.mkdir()
            (sheets / "patra-01.jpg").write_bytes(b"x")

            def baithak(name, task, sitting, folder, bahar, effort):
                said.append(name)
                if name.startswith("mook-3"):
                    raise SystemExit("the plan's limit")
                (folder / ("mook-milaan.json" if sitting else "mook.json")).write_text(json.dumps({"2": {"haal": "ulta", "kyun": "k"}} if sitting else {str(n): {"dekha": "d"} for n in (1, 2, 3)}), encoding="utf-8")
                return "s"
            got = vm_claude_film.teen_ki_rai(say(2), sheets, work, self.LINES, baithak)
            self.assertEqual(got, {"samjhe": 2, "kul": 3, "na_samjhe": [2], "har_ek": [2, 2]})         # one of them could not come: counted by the two that did, and seen so
            self.assertEqual(said, ["mook-2: dekhna", "mook-2: milana", "mook-3: dekhna"])
            self.assertEqual(json.loads((work / "mook-teen.json").read_text(encoding="utf-8"))["na_samjhe"], [2])


if __name__ == "__main__":
    unittest.main()
