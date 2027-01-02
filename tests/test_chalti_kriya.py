"""Astra's twenty processes as they lie on BIE's shelf (bie/brain/chalti_kriya.py; works 45 and 45b, 2 January 2027). Outlines of no picture of his. Without node the code is read, not run, and the test says so by what it holds."""
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from bie.brain import chalti_kriya as ck  # noqa: E402

GOL = [[30, 20], [62, 24], [70, 60], [34, 72]]
CHALAO = r"""
const {KRIYA} = require(process.argv[1]), out = {}
const canvas = () => { const log = []; return [new Proxy({}, {get: (_, k) => k === 'canvas' ? {width: 640, height: 360} : (...a) => { log.push(String(k) + a.map(x => typeof x === 'number' ? x.toFixed(3) : typeof x === 'string' ? x : '-').join()); if (a.some(x => typeof x === 'number' && !isFinite(x))) log.push('NaN')
  return /Gradient|Pattern/.test(String(k)) ? {addColorStop: () => 0} : undefined }, set: (_, k, v) => { log.push(String(k) + (typeof v === 'object' ? '-' : v)); return true }}), log] }
for (const [name, q] of Object.entries(KRIYA)) {
  const p = {jagah: JSON.parse(process.argv[2]), beech: [48, 44], srot: [80, 10], tak: [48, 90], deewar: [92, 50], disha: [1, 0], pehle: 0, kitne: 1, at: 1, samay: 3, beej: 5, img: {}, imgW: 640, imgH: 360}
  const at = (t, more) => { const [c, log] = canvas(), pp = {...p, ...more}; q.bana(c, 640, 360, t, pp, q.shuru(pp)); return log.join('|') }
  out[name] = {wahi: at(2.3) === at(2.3), chale: at(2.3) !== at(3.1), pehle: at(.5) === at(.9), ruke: at(3.5, {kitne: 0}) === at(.5, {kitne: 0}), nan: at(2.3).includes('NaN')}
}
console.log(JSON.stringify(out))
"""


class TheShelf(unittest.TestCase):
    def test_every_process_of_the_code_has_its_science_and_its_source(self):
        self.assertEqual(len(ck.kosh()), 20)
        for naam, row in ck.kosh().items():
            self.assertIn(f"register('{naam}'", ck.js())
            self.assertTrue(row["niyam"].endswith(".") and row["nahi"] and row["source"].startswith("https://"), naam)
            self.assertLessEqual(set(row["kahan"]), {"chitra", "photo"})

    def test_on_a_photograph_only_what_goes_on_over_it(self):
        self.assertIn("lehar", ck.kaunsi("photo"))
        self.assertFalse({"pighalna", "ugna", "dabna", "nadi_ka_kataav"} & set(ck.kaunsi("photo")))
        self.assertLess(set(ck.kaunsi("photo")), set(ck.kaunsi("chitra")))
        self.assertIn("one drawn state to the other", ck.jaancho("ugna", {"jagah": GOL, "look": "photo"}, "photo")[0])

    def test_what_the_code_would_draw_wrongly_is_refused_in_words(self):
        self.assertEqual(ck.jaancho("dabna", {"jagah": GOL}), [])
        water = {"jagah": GOL, "beech": [40, 50], "look": "photo", "nazar": "satah", "wajah": {"kya": "zor", "hai": True}}
        self.assertEqual(ck.jaancho("lehar", water, "photo"), [])
        for naam, p, kahan, word in (("udna", {"jagah": GOL}, "chitra", "no process"), ("dabna", {"jagah": GOL[:2]}, "chitra", "outline"), ("dabna", {"jagah": [[1, 1], [2, 2], [3, 3]]}, "chitra", "holds nothing"), ("ubalna", {"jagah": GOL}, "chitra", "srot"),
                                     ("dabna", {"jagah": GOL, "kitne": 1.4}, "chitra", "0 to 1"), ("dabna", {"jagah": GOL, "samay": 0}, "chitra", "seconds"), ("lehar", {**water, "nazar": "bagal"}, "photo", "satah"), ("lehar", {**water, "look": "chitra"}, "photo", "hammer"),
                                     ("lehar", {**water, "wajah": {"kya": "jaadu"}}, "photo", "wajah"), ("dabna", {"jagah": GOL, "tak": [1, float("nan")]}, "chitra", "tak"), ("nadi_ka_kataav", {"jagah": GOL}, "chitra", "not used yet")):
            self.assertTrue(any(word in b for b in ck.jaancho(naam, p, kahan)), (naam, word, ck.jaancho(naam, p, kahan)))

    def test_a_moment_is_always_the_same_and_it_stands_when_it_is_told_to(self):
        node = shutil.which("node")
        if not node:
            self.assertNotIn("Math.random", ck.js())
            self.assertNotIn("Date.now", ck.js())
            return
        got = json.loads(subprocess.run([node, "-e", CHALAO, str(ck.GHAR.with_suffix(".js")), json.dumps(GOL)], capture_output=True, text=True, check=True, timeout=120).stdout)
        self.assertEqual(set(got), set(ck.kosh()))
        for naam, x in got.items():
            self.assertEqual(x, {"wahi": True, "chale": True, "pehle": True, "ruke": True, "nan": False}, naam)


if __name__ == "__main__":
    unittest.main()
