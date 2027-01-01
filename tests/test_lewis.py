"""A molecule's electrons placed by rule (bie/brain/saancha/lewis.py) and built before the learner (bie/brain/lewis_film.py)."""
import unittest

from bie.brain import lewis_film, soch_karo, vastu
from bie.brain.saancha import lewis


def forms(sutra: str = "", **more) -> tuple:
    got = lewis.ek(sutra, **more)
    return got["kul"], [(r["bandh"], r["akele"], r["charge"]) for r in got["roop"]], lewis.jaanch(got)


class Counted(unittest.TestCase):
    def test_the_books_own_molecules(self):
        for sutra, kul, bonds, akele, charge in (("O2", 12, [2], [4, 4], [0, 0]), ("N2", 10, [3], [2, 2], [0, 0]), ("CO", 10, [3], [2, 2], [-1, 1]), ("CO2", 16, [2, 2], [0, 4, 4], [0, 0, 0]), ("NH3", 8, [1, 1, 1], [2, 0, 0, 0], [0] * 4),
                                                  ("NH4+", 8, [1] * 4, [0] * 5, [1, 0, 0, 0, 0]), ("BF3", 24, [1, 1, 1], [0, 6, 6, 6], [0] * 4), ("NF3", 26, [1, 1, 1], [2, 6, 6, 6], [0] * 4), ("PCl5", 40, [1] * 5, [0] + [6] * 5, [0] * 6),
                                                  ("SF6", 48, [1] * 6, [0] + [6] * 6, [0] * 7), ("H2O", 8, [1, 1], [4, 0, 0], [0, 0, 0])):
            self.assertEqual(forms(sutra), (kul, [(bonds, akele, charge)], []), sutra)

    def test_every_canonical_form_and_no_other(self):
        for sutra, kul, n in (("O3", 18, 2), ("NO2-", 18, 2), ("CO3^2-", 24, 3), ("CO₃²⁻", 24, 3), ("NO₃⁻", 24, 3)):
            got = forms(sutra)
            self.assertEqual((got[0], len(got[1]), got[2]), (kul, n, []), sutra)
        self.assertEqual(sorted(tuple(c) for _, _, c in forms("O3")[1]), [(1, -1, 0), (1, 0, -1)])      # ozone: + on the middle one, − on one end

    def test_an_odd_electron_stays_single(self):
        self.assertEqual(forms("NO"), (11, [([2], [3, 4], [0, 0])], []))
        self.assertEqual(forms("NO2")[1][0][1][0], 1)

    def test_a_skeleton_for_what_has_no_single_middle(self):
        ethene = lewis.ek(atom=["C", "C", "H", "H", "H", "H"], jude=[[0, 1], [0, 2], [0, 3], [1, 4], [1, 5]])
        self.assertEqual(ethene["roop"][0]["bandh"], [2, 1, 1, 1, 1])
        sulphuric = dict(atom=["S", "O", "O", "O", "O", "H", "H"], jude=[[0, 1], [0, 2], [0, 3], [0, 4], [3, 5], [4, 6]])
        self.assertEqual(lewis.ek(**sulphuric, phaila=True)["roop"][0]["bandh"], [2, 2, 1, 1, 1, 1])      # as the book draws it
        self.assertEqual(lewis.ek(**sulphuric)["roop"][0]["bandh"], [1] * 6)
        self.assertRaises(lewis.Galat, lewis.ek, "C2H4")
        self.assertRaises(lewis.Galat, lewis.ek, "Qq2")

    def test_the_shape_is_told_by_the_pairs_round_the_middle(self):
        shape = lambda s: [lewis.aakaar(lewis.ek(s), s)[k] for k in ("naam", "kon")]
        for sutra, naam, kon in (("CH4", "tetrahedral", 109.5), ("NH3", "trigonal pyramidal", 107.0), ("H2O", "bent", 104.5), ("BF3", "trigonal planar", 120.0), ("BeCl2", "linear", 180.0), ("PCl5", "trigonal bipyramidal", 90.0), ("SF6", "octahedral", 90.0),
                                 ("SF4", "see-saw", 90.0), ("ClF3", "T-shaped", 90.0), ("XeF4", "square planar", 90.0), ("XeF2", "linear", 180.0)):
            self.assertEqual(shape(sutra), [naam, kon], sutra)

    def test_a_count_that_is_wrong_is_seen(self):
        got = lewis.ek("CO2")
        got["roop"][0]["akele"][1] = 6
        self.assertIn("18 electrons are drawn and there are 16", lewis.jaanch(got)[0])


LINES = [("valence electron gino",), ("ek-ek jodi ka bandh",), ("octet poora",), ("double bond",), ("formal charge",), ("doosra roop",), ("asli molecule",)]


def rows(steps=LINES, cheez="NO₂⁻") -> list:
    return [{"n": n, "pal": [{"shabd": "x", "cheez": cheez, "kriya": "dikhna", "tak": t} for t in step]} for n, step in enumerate(steps, 1)]


class BuiltOnTheScreen(unittest.TestCase):
    SPEC = {"molecule": "NO2-", "kosh": "NO₂⁻"}

    def chalao(self, spec: dict, steps=LINES) -> list:
        got = lewis_film.ek_duniya(spec, rows(steps, spec["kosh"]))
        self.assertEqual(got["baaki"], {})
        world, out = vastu.things(got["vastu"]), []
        for n in sorted(got["n"], key=int):
            for e in got["n"][n]:
                if e.get("badlo"):
                    vastu.change(world, e["badlo"], e["maan"])
            self.assertEqual((vastu.outside(world), vastu.crowded(world)), ([], []), n)
            out.append({k: dict(x["maan"]) for k, x in world.items()})
        return out

    def test_no_electron_is_lost_or_made_on_any_line(self):
        for spec in (self.SPEC, {"molecule": "CO3^2-", "kosh": "CO₃²⁻"}, {"molecule": "O3", "kosh": "O₃"}):
            kul = lewis.ek(spec["molecule"])["kul"]
            for n, now in enumerate(self.chalao(spec), 1):
                there = sum(m.get("akele", 0) for m in now.values()) + 2 * sum(m.get("kram", 0) for m in now.values()) + now[lewis_film.GINTI]["maan"]
                self.assertAlmostEqual(there, kul, places=3, msg=f"{spec['molecule']}, line {n}")

    def test_the_pair_that_becomes_a_bond_is_shown_going_there(self):
        entries = lewis_film.ek_duniya(self.SPEC, rows())["n"]["4"]
        arrow = next(e["teer"] for e in entries if "teer" in e)
        self.assertEqual(arrow, ["O 2: jodi3", "bandh 2: beech"])

    def test_the_other_form_is_the_other_side_and_the_real_one_is_between(self):
        seen = self.chalao(self.SPEC)
        kram = lambda now: [now[f"bandh {n}"]["kram"] for n in (1, 2)]
        self.assertEqual([kram(x) for x in seen[3:]], [[1, 2], [1, 2], [2, 1], [1.5, 1.5]])
        self.assertEqual([seen[4][a]["charge"] for a in ("N", "O 1", "O 2")], [0, -1, 0])

    def test_a_line_lights_the_atom_it_names(self):
        laid = lewis_film.padho(self.SPEC)
        self.assertEqual([lewis_film.kaun(x, laid) for x in ("N", "pehla O", "doosra O", "dono O", "O 2", "NO₂⁻")], [["N"], ["O 1"], ["O 2"], ["O 1", "O 2"], ["O 2"], ["N", "O 1", "O 2"]])

    def test_the_form_holds_it_and_code_writes_the_lines(self):
        soch = {"lewis": {"Anu": self.SPEC}, "lines": rows()}
        tags = {"duniya": [{"naam": "Anu", "scale": "abstract"}], "lines": [{"n": r["n"], "duniya": "Anu"} for r in soch["lines"]]}
        self.assertEqual((soch_karo.apne_problems(soch, tags), soch_karo.saamaan_problems(soch, tags, None)), ([], []))
        got = soch_karo.likho(soch, tags, ["x"] * 7)
        self.assertEqual((got["bane"], got["baaki"]), (list(range(1, 8)), {}))
        bad = soch_karo.apne_problems(dict(soch, lewis={"Anu": {"molecule": "C2H6", "kosh": "x"}}), tags)
        self.assertIn("give atom and jude", bad[0])


if __name__ == "__main__":
    unittest.main()
