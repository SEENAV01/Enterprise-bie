"""The cards of the atom, of light and of arrows on a plane: what they draw is what the book's formulas give (work 7 of docs/roadmap/MISSION.md)."""
import hashlib
import json
import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from bie.brain import taiyaari, vastu  # noqa: E402


def drawn(card: str, parent=None, **maan) -> list:
    c = vastu.cards()[card]
    return vastu.draw(c, dict(vastu.defaults(c), **maan), parent)


def words(pieces: list) -> list:
    return [p["text"] for p in pieces if p["kind"] == "text"]


class Boxes(unittest.TestCase):
    def arrows(self, khaane: int, electron: int) -> list:
        """What each box holds: its arrows, +1 up and -1 down, read off the drawing."""
        heads = [p["at"] for p in drawn("anu.khaane", khaane=khaane, electron=electron) if p["kind"] == "poly"]
        out = [[] for _ in range(khaane)]
        for at in heads:
            out[int((at[0] + khaane * 2.6) // 5.2)].append(1 if at[1] < at[3] else -1)
        return out

    def test_each_box_takes_one_before_any_takes_two_and_the_second_is_the_other_way(self):
        self.assertEqual(self.arrows(3, 2), [[1], [1], []])                                 # carbon's 2p²: two boxes, one way
        self.assertEqual(self.arrows(3, 4), [[1, -1], [1], [1]])                            # oxygen's 2p⁴
        self.assertEqual(self.arrows(5, 6), [[1, -1], [1], [1], [1], [1]])                  # iron's 3d⁶
        self.assertEqual(self.arrows(1, 2), [[1, -1]])


class Energies(unittest.TestCase):
    def levels(self, **maan) -> dict:
        got = drawn("anu.star", **maan)
        return {w: p["at"][1] for p in got if p["kind"] == "text" and (w := p["text"]).startswith("n = ")}

    def test_the_levels_stand_at_their_own_energies(self):
        y = self.levels()
        zero = -17.0
        depth = {n: y[f"n = {n}"] - 0.65 - zero for n in (1, 2, 3)}
        self.assertAlmostEqual(depth[1] / depth[2], 4, places=6)
        self.assertAlmostEqual(depth[1] / depth[3], 9, places=6)
        self.assertEqual([w for w in words(drawn("anu.star")) if w.endswith("eV")], ["0 eV", "−13.6 eV", "−3.4 eV", "−1.51 eV"])
        self.assertIn("−54.4 eV", words(drawn("anu.star", z=2, z_naap=2)))                  # He⁺: four times as deep

    def test_the_light_of_a_step_is_the_books(self):
        for a, b, nm in ((3, 2, "656 nm"), (4, 2, "486 nm"), (5, 2, "434 nm"), (6, 2, "410 nm"), (2, 1, "122 nm")):
            self.assertIn(nm, words(drawn("anu.star", se=a, tak=b, teer=1, **{"lambda": 1})))

    def test_words_that_would_lie_on_each_other_are_not_written(self):
        self.assertNotIn("n = 3", self.levels(z=1, z_naap=2))                              # drawn to He⁺'s scale its third level is at its second's

    def test_bohrs_orbits_are_to_scale(self):
        ring = lambda **m: [p["at"][2] for p in drawn("anu.kaksha", **m) if p["kind"] == "circle" and not p.get("bhara")]
        h, he = ring(), ring(z=2)
        self.assertAlmostEqual(h[1] / h[0], 4)
        self.assertAlmostEqual(h[2] / h[0], 9)
        self.assertAlmostEqual(h[0] / he[0], 2)                                            # He⁺ holds its electron twice as near
        self.assertIn("211.6 pm", words(drawn("anu.kaksha")))


class Light(unittest.TestCase):
    def test_a_line_stands_at_its_wavelength_and_only_its_place_is_bright(self):
        where = lambda nm: -36 + 72 * (nm - 380) / 370
        four = {f"h{k}": 1 for k in range(1, 5)}
        dark = [p["at"] for p in drawn("prakash.patti", khula=0, **four) if p["kind"] == "rect" and p.get("bhara") and abs(p["at"][1] + 3.5) < 1e-9]
        covered = lambda nm: any(x < where(nm) < x + w for x, _, w, _ in dark)
        self.assertEqual([covered(nm) for nm in (410.2, 434.0, 486.1, 656.3)], [False] * 4)
        self.assertTrue(all(covered(nm) for nm in (390, 420, 460, 550, 600, 700, 745)))
        one = [p["at"] for p in drawn("prakash.patti", khula=0, h4=1) if p["kind"] == "rect" and p.get("bhara") and abs(p["at"][1] + 3.5) < 1e-9]
        seen = lambda nm: not any(x < where(nm) < x + w for x, _, w, _ in one)
        self.assertEqual([seen(nm) for nm in (410.2, 434.0, 486.1, 656.3)], [False, False, False, True])      # the red line alone, as hydrogen's first step gives it
        lines = [p["at"] for p in drawn("prakash.patti", khula=1, sokh=1, **four) if p["kind"] == "rect" and p.get("bhara") and abs(p["at"][2] - .56) < 1e-9]
        self.assertEqual([round(x + .28, 6) for x, *_ in lines], [round(where(nm), 6) for nm in (410.2, 434.0, 486.1, 656.3)])

    def test_the_colours_go_from_violet_to_red(self):
        from bie.brain.ghatna_kahani import rang_nm
        r, g, b = rang_nm(450)
        self.assertGreater(b, max(r, g))
        r, g, b = rang_nm(530)
        self.assertGreater(g, max(r, b))
        r, g, b = rang_nm(656)
        self.assertEqual((g, b), (0, 0))
        self.assertGreater(rang_nm(656)[0], rang_nm(749)[0])                               # dimmer where the eye sees less


class Arrows(unittest.TestCase):
    def plane(self, **maan):
        c = vastu.cards()["naap.tal"]
        return vastu.naksha(c, dict(vastu.defaults(c), **maan))

    def test_an_arrow_has_its_own_angle_and_its_parts_are_cos_and_sin(self):
        got = drawn("naap.sadish", self.plane(), lambai=5, kon=36.8699, hisse=1)
        self.assertEqual([w for w in words(got) if w[:2] in ("x:", "y:")], ["x: 4", "y: 3"])
        x1, y1, x2, y2 = next(p["at"] for p in got if p["kind"] == "line" and p.get("mota") == 0.72)
        self.assertAlmostEqual(math.degrees(math.atan2(y1 - y2, x2 - x1)), 36.8699, places=3)

    def test_head_to_tail_is_one_arrow_and_the_order_does_not_matter(self):
        tip = lambda **m: vastu.where(vastu.cards()["naap.sadish"], dict(vastu.defaults(vastu.cards()["naap.sadish"]), **m), "sira", self.plane())
        a, b = tip(x0=3, y0=0, lambai=4, kon=90), tip(x0=0, y0=4, lambai=3, kon=0)
        whole = tip(lambai=5, kon=math.degrees(math.atan2(4, 3)))
        for p in (a, b):
            self.assertAlmostEqual(p[0], whole[0], places=6)
            self.assertAlmostEqual(p[1], whole[1], places=6)
        back = tip(lambai=-5, kon=math.degrees(math.atan2(4, 3)))                          # turned round it points the other way
        mid = tip(lambai=0)
        self.assertAlmostEqual(back[0] + whole[0], 2 * mid[0], places=6)


class Clouds(unittest.TestCase):
    def test_every_cloud_is_the_real_orbital(self):
        import numpy as np
        import orbital_banao as ob
        r = np.linspace(1e-6, 90, 60001)
        step = r[1] - r[0]
        for n, l in {(n, l) for n, l, _, _ in ob.ORBITAL.values()}:
            f = ob.radial(n, l, r)
            self.assertAlmostEqual(float((f * f * r * r).sum() * step), 1, places=3, msg=f"{n},{l}")        # the electron is somewhere, once
            self.assertEqual(int((np.diff(np.sign(f[r < 40])) != 0).sum()), n - l - 1)                     # and as many nodes as the book counts
        two = ob.radial(2, 0, r)
        self.assertAlmostEqual(float(r[np.argmax(np.diff(np.sign(two)) != 0)]), 2, places=2)              # 2s: dark at 2 a₀
        one = ob.radial(1, 0, r) ** 2 * r * r
        self.assertAlmostEqual(float(r[one.argmax()]), 1, places=2)                                       # 1s: most often at Bohr's radius

    def test_a_cloud_lies_along_its_axis_and_its_two_sides_are_opposite(self):
        import orbital_banao as ob
        self.assertGreater(ob.psi("2pz", 0., 0., 3.), 0)
        self.assertLess(ob.psi("2pz", 0., 0., -3.), 0)
        self.assertAlmostEqual(float(ob.psi("2pz", 3., 2., 0.)), 0, places=12)                            # nothing in its nodal plane
        self.assertAlmostEqual(float(ob.psi("3dx2y2", 3., 3., 1.)), 0, places=12)
        self.assertGreater(ob.psi("3dz2", 0., 0., 6.) * -1 * ob.psi("3dz2", 6., 0., 0.), 0)

    def test_the_pictures_in_use_are_the_ones_on_record(self):
        folder = ROOT / "bie" / "brain" / "vastu_card" / "tasveer"
        said = json.loads((folder / "kahan_se.json").read_text(encoding="utf-8"))
        for name in [f"orbital-{n}" for n in __import__("orbital_banao").ORBITAL] + ["prakash-patti"]:
            self.assertEqual(hashlib.sha256((folder / f"{name}.webp").read_bytes()).hexdigest(), said[name]["sha256"])


class TheOffer(unittest.TestCase):
    def test_a_card_of_one_subject_is_offered_to_its_own_headings(self):
        from bie.brain import soch_karo
        plant, atom, motion = (soch_karo.card_suchi(f"Class 11 {x} (NCERT), Chapter 2") for x in ("Biology", "Chemistry", "Physics"))
        self.assertNotIn("anu.orbital", plant)
        self.assertEqual(plant, soch_karo.card_suchi())                                    # a Biology heading's message is as it was
        self.assertIn("anu.orbital", atom)
        self.assertNotIn("naap.sadish", atom)
        self.assertIn("naap.sadish", motion)
        for text in (plant, atom, motion):
            self.assertIn("naap.graph", text)


class TheReadiness(unittest.TestCase):
    def test_two_new_chapters_are_read_idea_by_idea(self):
        for chapter in ("kech102", "keph103"):
            got = taiyaari.chapter(chapter)
            self.assertEqual((got["read"], got["by"]), (True, "idea"))
            self.assertTrue(all(r["kits"] for r in got["rows"]))


if __name__ == "__main__":
    unittest.main()
