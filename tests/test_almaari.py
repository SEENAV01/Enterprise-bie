"""The film cupboard, part 1 (Navin, 3 December 2026: "yeh sab ki libraries bhi jod do"; 13:03 "Haan kar do"): any
colour, clean marks, formulas drawn at build time and hand-drawn lines, each library pinned with its licence, and only
what a film uses put into its page."""
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

from bie.brain import film_almaari as A  # noqa: E402
from bie.brain import studio_film  # noqa: E402


def film(*sketches, moves=(), words=(), count=None):
    sentence = {"roman": "Ek line jo kuch kehti hai.", "voice": "एक लाइन जो कुछ कहती है।", "sketch": list(sketches),
                "moves": list(moves), "words": list(words)}
    if count:
        sentence["count"] = count
    return {"shots": [{"id": "S1", "visual": {"type": "cutaway"}, "sentences": [sentence]}]}


class Ledger(unittest.TestCase):
    def test_every_shipped_file_is_pinned_with_its_licence_and_its_bytes(self):
        names = set()
        for lib in A.LEDGER["libraries"]:
            self.assertTrue(lib["version"][0].isdigit() and lib["licence"] in ("MIT", "ISC", "Apache-2.0"), lib)
            if lib.get("sha256"):
                path = A.HERE / lib["file"]
                self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), lib["sha256"], lib["name"])
                names.add(lib["file"])
        # bie-bridge.js: the film bridge (Raasta 2a, 9 December 2026), React and KaTeX (MIT) and D3 (ISC) bundled
        self.assertEqual(names, {"rough.min.js", "icons.json", "models/face_detection_yunet_2023mar.onnx", "bie-bridge.js"})
        for text in ("LICENSE-roughjs.txt", "LICENSE-lucide.txt", "LICENSE-yunet.txt", "LICENSE-bridge.txt"):
            self.assertIn("Permission", (A.HERE / text).read_text(encoding="utf-8"))
        mathjax = next(x for x in A.LEDGER["libraries"] if x["name"] == "mathjax-full")
        self.assertEqual(mathjax["version"], A.MATHJAX)                  # the ledger and the installer agree


class Colours(unittest.TestCase):
    def test_a_colour_by_its_name_in_english_or_hinglish_or_as_hex(self):
        self.assertEqual(A.resolve("hara"), A.resolve("green"))
        self.assertEqual(A.resolve("Narangi"), "#f08a2b")
        self.assertEqual(A.resolve("#ABC"), "#aabbcc")
        self.assertEqual(A.resolve("#12ab9F"), "#12ab9f")
        self.assertIsNone(A.resolve("chamkila"))
        self.assertIsNone(A.resolve("#12ab9"))
        self.assertEqual(A.for_player("gold"), "gold")                 # the old six keep their own looks
        self.assertEqual(A.for_player("gold", keep_legacy=False), "#e8b948")
        self.assertEqual(A.for_player("gulabi"), "#ee6fae")


class Icons(unittest.TestCase):
    def test_icons_are_plain_shapes_and_hinglish_names_find_them(self):
        self.assertGreaterEqual(len(A.ICONS), 70)
        for name in A.ICONS:
            svg = A.icon_svg(name)
            self.assertTrue(svg)
            for tag in __import__("re").findall(r"<(\w+)", svg):
                self.assertIn(tag, A.ICON_TAGS)
            self.assertNotIn("on", " ".join(__import__("re").findall(r'\s(\w+)=', svg)).split())
        for alias, real in A.ICON_ALIASES.items():
            self.assertEqual(A.icon_name(alias), real)
        self.assertEqual(A.icon_name("Sahi"), "check")
        self.assertEqual(A.icon_svg("unicorn"), "")
        with self.assertRaises(ValueError):
            A._number_or_path("d", "M0 0 L1 1 <script>")


class Checks(unittest.TestCase):
    def test_a_wrong_colour_icon_formula_hand_or_size_is_named(self):
        bad = film({"kind": "arrow", "points": [[1, 1], [9, 9]], "colour": "chamkila", "id": "a", "style": "ink"},
                   {"kind": "icon", "points": [[5, 5]], "icon": "unicorn", "id": "b", "style": "ink"},
                   {"kind": "formula", "points": [[5, 5]], "id": "c", "style": "ink"},
                   {"kind": "dot", "points": [[5, 5]], "hand": True, "id": "d", "style": "ink"},
                   {"kind": "icon", "points": [[5, 5]], "icon": "sahi", "size": 80, "id": "e", "style": "ink"},
                   moves=[{"what": "H+", "points": [[1, 1], [2, 2]], "colour": "#zzz"}],
                   count={"groups": [{"n": 1, "colour": "hara"}], "then": [{"n": 1, "colour": "nope"}]})
        found = A.problems(bad)
        self.assertEqual(len(found), 7, found)
        for text in ("sketch colour 'chamkila'", "icon 'unicorn'", "a formula needs its text", "hand draws",
                     "size is 1 to 30", "move colour '#zzz'", "bead colour 'nope'"):
            self.assertTrue(any(text in f for f in found), text)
        good = film({"kind": "ring", "points": [[50, 50], [56, 50]], "colour": "hara", "hand": True, "id": "r", "style": "gold"},
                    {"kind": "icon", "points": [[20, 20]], "icon": "ghadi", "size": 6, "id": "i", "style": "ink"},
                    {"kind": "formula", "points": [[50, 30]], "text": r"\ce{2H2O -> O2 + 4H+ + 4e-}", "id": "f", "style": "ink"},
                    moves=[{"what": "H+", "points": [[1, 1], [2, 2]], "colour": "narangi"}])
        self.assertEqual(A.problems(good), [])
        self.assertEqual([p for p in studio_film.dream_problems(good) if "sketch" in p or "colour" in p], [])
        self.assertTrue(any("ring 'x'" in p for p in studio_film.dream_problems(
            film({"kind": "ring", "points": [[50, 50]], "id": "x", "style": "ink"}))))


class Page(unittest.TestCase):
    def test_only_what_the_film_uses_goes_into_its_page(self):
        data = film({"kind": "icon", "points": [[5, 5]], "icon": "sahi", "id": "i", "style": "ink", "colour": "hara"},
                    {"kind": "formula", "points": [[5, 5]], "text": "x^2", "id": "f", "style": "ink"},
                    moves=[{"what": "H+", "points": [[1, 1]], "colour": "gulabi"}, {"what": "e-", "points": [[1, 1]], "colour": "blue"}],
                    words=[{"text": "RANG", "do": "show", "colour": "narangi"}],
                    count={"groups": [{"n": 2, "colour": "hara"}], "then": [{"n": 2, "colour": "green"}]})
        out = studio_film.with_cupboard(data, {"x^2": "<svg>x</svg>", "bad": {"error": "no"}})
        s = out["shots"][0]["sentences"][0]
        self.assertEqual(s["sketch"][0]["icon"], "check")
        self.assertEqual(s["sketch"][0]["colour"], "#3fa34d")
        self.assertEqual([m["colour"] for m in s["moves"]], ["#ee6fae", "blue"])
        self.assertEqual(s["words"][0]["colour"], "#f08a2b")
        self.assertEqual([s["count"]["groups"][0]["colour"], s["count"]["then"][0]["colour"]], ["#3fa34d", "green"])
        self.assertEqual(list(out["almaari"]["icons"]), ["check"])           # only the icon it uses
        self.assertEqual(out["almaari"]["formulas"], {"x^2": "<svg>x</svg>"})
        template = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn(A.LIB_MARK, template)
        page = studio_film.html(out, template)
        self.assertNotIn("rough.js 4.6.6", page)                              # no hand-drawn line: no rough.js
        data["shots"][0]["sentences"][0]["sketch"].append({"kind": "arrow", "points": [[1, 1], [9, 9]], "hand": True,
                                                            "id": "h", "style": "gold"})
        page = studio_film.html(studio_film.with_cupboard(data), template)
        self.assertIn("rough.js 4.6.6 (MIT)", page)
        injected = page.split("rough.js 4.6.6")[1].split("</script>")[0]
        self.assertIn("rough", injected)
        self.assertNotIn("</script", injected[:-1])


class Formulas(unittest.TestCase):
    def test_formulas_are_drawn_at_build_time_by_the_pinned_mathjax(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            self.assertEqual(A.render_formulas(["x"], "missing: no npm"), {"x": {"error": "MathJax is not installed here (missing: no npm)"}})
            calls = []

            def install(cmd, **kw):
                calls.append(cmd)
                pkg = folder / "node_modules" / "mathjax-full"
                pkg.mkdir(parents=True)
                (pkg / "package.json").write_text(json.dumps({"version": A.MATHJAX}))
                return SimpleNamespace(returncode=0)
            self.assertEqual(A.ensure_mathjax(folder, run=install), str(folder))
            self.assertIn(f"mathjax-full@{A.MATHJAX}", calls[0])
            self.assertEqual(A.ensure_mathjax(folder, run=lambda *a, **k: 1 / 0), str(folder))     # once is enough

            def node(cmd, **kw):
                texts = json.loads(kw["input"])
                self.assertEqual(cmd[1], str(A.HERE / "formula.cjs"))
                return SimpleNamespace(returncode=0, stderr="", stdout=json.dumps({
                    texts[0]: "<svg viewBox='0 0 10 10'><g/></svg>",
                    texts[1]: '<svg><g data-mml-node="merror" data-mjx-error="Missing close brace"></g></svg>'}))
            got = A.render_formulas([r"\ce{H2O}", r"\ce{bad{"], folder, run=node)
            self.assertTrue(got[r"\ce{H2O}"].startswith("<svg"))
            self.assertEqual(got[r"\ce{bad{"], {"error": "Missing close brace"})
            self.assertEqual(A.formulas(film({"kind": "formula", "text": "b"}, {"kind": "formula", "text": "a"},
                                             {"kind": "text", "text": "c"})), ["a", "b"])

    def test_the_film_stage_installs_mathjax_and_gives_it_to_the_build(self):
        import vm_claude_film
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            (work / "question.json").write_text(json.dumps({"course": "x"}))
            spec = vm_claude_film.spec_of(work, {}, {"pictures": [], "shots": {}}, {}, python="py",
                                          question_file=work / "question.json", mathjax="/opt/film-tools")
            self.assertEqual(json.loads(spec.read_text())["mathjax"], "/opt/film-tools")
            spec = vm_claude_film.spec_of(work, {}, {"pictures": [], "shots": {}}, {}, python="py",
                                          question_file=work / "question.json", mathjax="missing: npm")
            self.assertNotIn("mathjax", json.loads(spec.read_text()))
        self.assertIn("ensure_mathjax", Path(vm_claude_film.__file__).read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
