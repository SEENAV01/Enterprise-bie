"""Dhaara: the model of what changes a little at every moment. The models here are Claude's own small ones, of four subjects."""
import unittest
from math import exp, log

from bie.brain.saancha import dhaara


def row(unit, whence, srot="kitab", why="jaanch ke liye", **what):
    return dict({"unit": unit, "naap": whence.partition("|")[0], "kahan_se": whence, "srot": srot, "why": why}, **what)


def flow(unit, k, niyam, x, se, tak, gate=None):
    return {"unit": unit, "k": k, "niyam": niyam, "x": x, "se": se, "tak": tak, "darwaza": gate or [], "srot": "jaanch ka niyam"}


def chai(k_srot="derived"):
    """Tea at 90 °C in a room at 30 °C, 60 °C after 600 s: k is worked out from that."""
    level = "level|0 °C"
    return {"schema": dhaara.SCHEMA, "dt": 5, "steps": 400,
            "khaane": {"kamra": row("C", level, fix=30), "garam": row("C", level, fix=90), "baad": row("C", level, fix=60),
                       "samay": row("s", "clock|t = 0", fix=600),
                       "k": row("s^-1", "factor|0 = kabhi thandi nahi", k_srot,
                                expr=["/", ["log", ["/", ["-", "garam", "kamra"], ["-", "baad", "kamra"]]], "samay"]),
                       "chai": row("C", level, shuru="garam"), "gayi": row("C", "zero|t = 0 par kuch nahi gaya", "set", shuru=0)},
            "dhaara": {"thanda": flow("C.s^-1", "k", "antar", ["chai", "kamra"], {"chai": 1}, {"gayi": 1})},
            "bachat": [{"chai": 1, "gayi": 1}],
            "nateeja": [["all", "chai", ">=", "kamra", 1e-6], ["end", "chai", "<", "garam", 1e-6]]}


def tanki():
    """Two tanks joined by a pipe; the second is twice as wide. Levels come equal, the water in them does not."""
    out = {"schema": dhaara.SCHEMA, "dt": 0.5, "steps": 400,
           "khaane": {"a": row("L", "zero|khaali tanki", "chuna", shuru=30), "b": row("L", "zero|khaali tanki", "chuna", shuru=0),
                      "teesri": row("L", "zero|khaali tanki", "chuna", shuru=5),
                      "chaudi_a": row("L.m^-1", "factor|0 = koi chaudai nahi", "chuna", fix=10),
                      "chaudi_b": row("L.m^-1", "factor|0 = koi chaudai nahi", "chuna", fix=20),
                      "upar_a": row("m", "level|dono tankiyon ka farsh", "derived", expr=["/", "a", "chaudi_a"]),
                      "upar_b": row("m", "level|dono tankiyon ka farsh", "derived", expr=["/", "b", "chaudi_b"]),
                      "upar_c": row("m", "level|dono tankiyon ka farsh", "derived", expr=["/", "teesri", "chaudi_a"]),
                      "nali": row("L.s^-1.m^-1", "factor|0 = band nali", "chuna", fix=0.4),
                      "boond": row("L.s^-1.m^-1", "factor|0 = band nali", "chuna", fix=0.0001)},
           "dhaara": {"behna": flow("L.s^-1", "nali", "antar", ["upar_a", "upar_b"], {"a": 1}, {"b": 1}),
                      "risna": flow("L.s^-1", "boond", "antar", ["upar_b", "upar_c"], {"b": 1}, {"teesri": 1})},
           "bachat": [{"a": 1, "b": 1, "teesri": 1}],
           "nateeja": [["end", "upar_a", "~", "upar_b", 0.01], ["end", "b", ">", "a", 1]]}
    return out


def ulat_palat():
    """A turns into B and back. At rest both still go, equally fast, and there is four times as much B."""
    conc = "zero|bilkul nahi"
    return {"schema": dhaara.SCHEMA, "dt": 0.05, "steps": 800,
            "khaane": {"A": row("mol.L^-1", conc, "chuna", shuru=1), "B": row("mol.L^-1", conc, "chuna", shuru=0),
                       "aage": row("s^-1", "factor|0 = koi badlav nahi", "chuna", fix=0.4), "peeche": row("s^-1", "factor|0 = koi badlav nahi", "chuna", fix=0.1)},
            "dhaara": {"bane": flow("mol.L^-1.s^-1", "aage", "maatra", ["A"], {"A": 1}, {"B": 1}),
                       "laute": flow("mol.L^-1.s^-1", "peeche", "maatra", ["B"], {"B": 1}, {"A": 1})},
            "bachat": [{"A": 1, "B": 1}],
            "nateeja": [["end", "bane", "~", "laute", 1e-5], ["end", "bane", ">", ["*", 0, "bane"], 1e-3], ["end", "B", ">", "A", 0.1]]}


def pump():
    """A ball that is squeezed and let go, with two valves: water goes one way only, by pressure."""
    dab = "gauge|bahar ki hawa"
    return {"schema": dhaara.SCHEMA, "dt": 0.002, "steps": 2000,
            "khaane": {"kuan": row("mL", "zero|khaali", "chuna", shuru=500), "gend": row("mL", "zero|khaali", "chuna", shuru=40),
                       "ghada": row("mL", "zero|khaali", "chuna", shuru=100),
                       "baar": row("s", "clock|t = 0", "chuna", fix=1), "der": row("s", "clock|t = 0", "chuna", fix=0.1), "dabna": row("s", "delta|dabne ka samay", "chuna", fix=0.5),
                       "narm": row("mmHg.mL^-1", "factor|bilkul dheela", "chuna", fix=0.05), "sakht": row("mmHg.mL^-1", "factor|bilkul dheela", "chuna", fix=1.5),
                       "kadak": row("mmHg.mL^-1", "factor|bilkul dheela", "derived", expr=["+", "narm", ["*", "sakht", ["pulse", "t", "baar", "der", "dabna"]]]),
                       "p_gend": row("mmHg", dab, "derived", expr=["*", "gend", "kadak"]),
                       "p_kuan": row("mmHg", dab, "derived", expr=["*", "kuan", ["/", "narm", 6]]),
                       "p_ghada": row("mmHg", dab, "derived", expr=["*", "ghada", ["/", "narm", 0.5]]),
                       "raah": row("mL.s^-1.mmHg^-1", "factor|band", "chuna", fix=8)},
            "dhaara": {"andar": flow("mL.s^-1", "raah", "antar", ["p_kuan", "p_gend"], {"kuan": 1}, {"gend": 1}, ["p_kuan", ">", "p_gend"]),
                       "bahar": flow("mL.s^-1", "raah", "antar", ["p_gend", "p_ghada"], {"gend": 1}, {"ghada": 1}, ["p_gend", ">", "p_ghada"])},
            "bachat": [{"kuan": 1, "gend": 1, "ghada": 1}],
            "nateeja": [["all", "andar", ">=", ["*", 0, "andar"], 0], ["end", "ghada", ">", "gend", 1]]}


def godown():
    """A shop's store: a fifth of what is left is sold each day. The same five laws; no subject is named in the code."""
    return {"schema": dhaara.SCHEMA, "dt": 3600, "steps": 24 * 20,
            "khaane": {"maal": row("bori", "zero|khaali godown", shuru=100), "bika": row("bori", "zero|kuch nahi bika", "set", shuru=0),
                       "raftaar": row("s^-1", "factor|0 = koi bikri nahi", fix=0.2 / 86400)},
            "dhaara": {"bikna": flow("bori.s^-1", "raftaar", "maatra", ["maal"], {"maal": 1}, {"bika": 1})},
            "bachat": [{"maal": 1, "bika": 1}], "nateeja": [["end", "bika", ">", "maal", 1]]}


class Dhaara(unittest.TestCase):
    sab = {"chai": chai, "tanki": tanki, "ulat_palat": ulat_palat, "pump": pump, "godown": godown}

    def test_right_models_pass(self):
        for name, make in self.sab.items():
            self.assertEqual(dhaara.jaanch(make()), [], name)

    def test_tea_cools_as_the_law_says(self):
        run = dhaara.chalao(chai())
        k = log(2) / 600
        self.assertAlmostEqual(dhaara.nikalo(run, {"kitna": "chai", "t": 600})["kitna"], 60, 6)
        self.assertAlmostEqual(dhaara.nikalo(run, {"kitna": "chai", "t": 1200})["kitna"], 45, 6)       # half of what is left, again
        self.assertAlmostEqual(dhaara.nikalo(run, {"kab": "chai", "itna": 40})["kitna"], log(6) / k, 1)
        rate = dhaara.nikalo(run, {"tezi": "chai", "t": 300})
        self.assertAlmostEqual(rate["kitna"], -k * 60 * exp(-k * 300), 6)
        self.assertEqual((rate["ikai"], rate["kahan_se"]), ("C.s^-1", "level|0 °C"))
        self.assertAlmostEqual(dhaara.nikalo(run, {"beha": "thanda", "t": [0, 600]})["kitna"], 30, 6)

    def test_equal_levels_are_not_equal_amounts_and_rest_is_not_stopping(self):
        run = dhaara.chalao(tanki())
        end = run.pal[-1][0]
        self.assertAlmostEqual(end["upar_a"], end["upar_b"], 2)
        self.assertGreater(end["b"], 1.9 * end["a"])
        end = dhaara.chalao(ulat_palat()).pal[-1][0]
        self.assertAlmostEqual(end["B"] / end["A"], 4, 4)
        self.assertGreater(end["laute"], 0.07)

    def test_a_valve_obeys_pressure_not_a_clock(self):
        run = dhaara.chalao(pump())
        turns = dhaara.nikalo(run, {"darwaza": "bahar"})["kitna"]
        self.assertEqual([state for _, state in turns[:3]], [False, True, False])
        soft = dhaara.chalao(dhaara.agar(pump(), {"khaane/sakht/fix": 0.6}))
        later = dhaara.nikalo(soft, {"darwaza": "bahar"})["kitna"]
        self.assertGreater(later[1][0], turns[1][0])                                                        # pressed more softly it opens later
        for z, _, _ in run.pal:
            self.assertFalse(z["andar"] > 0 and z["bahar"] > 0)

    def test_every_fault_code_can_make_is_caught(self):
        missed, total = [], 0
        for name, make in self.sab.items():
            for kind, who, bad in dhaara.bigaado(make()):
                total += 1
                if not dhaara.jaanch(bad):
                    missed.append((name, kind, who))
        self.assertGreater(total, 90)
        self.assertEqual(missed, [])

    def test_a_wrong_speed_needs_a_witness(self):
        said = {name: dhaara.bina_gawaah(make()) for name, make in self.sab.items()}
        self.assertEqual({name: len(rows) for name, rows in said.items()}, {"chai": 1, "tanki": 0, "ulat_palat": 0, "pump": 0, "godown": 1})      # three rest on chosen rates
        for make, seen in ((chai, {"kya": "chai", "t": 600, "kitna": 60, "srot": "jaanch: das minute par"}),
                           (godown, {"kya": "maal", "t": 5 * 86400, "kitna": 37, "srot": "jaanch: paanch din par"})):
            model = make()
            model["gawaah"] = [seen]
            self.assertEqual((dhaara.jaanch(model), dhaara.bina_gawaah(model)), ([], []))
            model["gawaah"] = [dict(seen, kitna=seen["kitna"] * 1.2)]
            self.assertIn("this model comes to", dhaara.jaanch(model)[0])
            model["gawaah"] = [dict(seen, t=-5)]
            self.assertIn("gawaah 1", dhaara.jaanch(model)[0])

    def test_a_flow_tied_to_the_wrong_vessel(self):
        bad = tanki()
        bad["dhaara"]["behna"]["tak"] = {"teesri": 1}                                        # nothing is lost, every unit is right
        self.assertIn("the difference that drives it does not feel", " ".join(dhaara.jaanch(bad)))
        bad = tanki()
        bad["dhaara"]["behna"].update(se={"b": 1}, tak={"a": 1})
        self.assertIn("turned round", " ".join(dhaara.apna_farq(bad)))
        bad = ulat_palat()
        bad["dhaara"]["bane"]["x"] = ["B"]
        self.assertIn("runs on B, but uses up A", " ".join(dhaara.jaanch(bad)))

    def test_a_measure_says_from_where(self):
        bad = chai()
        del bad["khaane"]["chai"]["kahan_se"]
        self.assertIn("from where it is measured", " ".join(dhaara.jaanch(bad)))
        model = pump()
        model["khaane"]["p_ghada"].update(naap="absolute", kahan_se="absolute|khaali jagah")
        run = dhaara.chalao(model, jaancho=False)
        with self.assertRaises(dhaara.Galat):
            dhaara.nikalo(run, {"barabar": ["p_gend", "p_ghada"]})

    def test_a_chosen_number_is_never_written(self):
        run = dhaara.chalao(chai())
        self.assertTrue(dhaara.nikalo(run, {"kitna": "chai", "t": 900})["likho"])
        chosen = chai()
        chosen["khaane"]["baad"]["srot"] = "chuna"
        run = dhaara.chalao(chosen)
        self.assertFalse(dhaara.nikalo(run, {"kitna": "chai", "t": 900})["likho"])
        self.assertTrue(dhaara.nikalo(run, {"kitna": "chai", "t": 0})["likho"])                 # the start is the book's own
        self.assertFalse(dhaara.nikalo(run, {"beha": "thanda", "t": [0, 60]})["likho"])

    def test_what_if(self):
        cold = dhaara.chalao(dhaara.agar(chai(), {"khaane/kamra/fix": 5}))
        self.assertLess(cold.pal[-1][0]["chai"], dhaara.chalao(chai()).pal[-1][0]["chai"])
        with self.assertRaises(dhaara.Galat):
            dhaara.agar(chai(), {"khaane/khidki/fix": 5})

    def test_what_cannot_run_says_why(self):
        for change, said in (({"dt": 0}, "dt"), ({"nateeja": []}, "promises nothing"), ({"bachat": []}, "in no bachat"), ({"dt": 900, "steps": 4}, "too coarse")):
            self.assertIn(said, " ".join(dhaara.jaanch(dict(chai(), **change))))
        self.assertIn("quantities", " ".join(dhaara.jaanch({**chai(), "dhaara": {"thanda": dict(chai()["dhaara"]["thanda"], niyam="hawa")}})))

    def test_the_writer_is_told_what_he_may_ask(self):
        said = dhaara.puchne_ke_tareeke(tanki())
        for word in ("upar_a (m; dono tankiyon ka farsh)", "behna (L.s^-1): a -> b", '"barabar"'):
            self.assertIn(word, said)


def nali(cl=100, **aur):
    """A tube and the blood beside it: Na⁺ goes across and Cl⁻ after it."""
    none = "zero|ek bhi nahi"
    out = {"schema": dhaara.SCHEMA, "dt": 1, "steps": 200,
           "khaane": {"na_nali": row("mmol", none, "chuna", why="nali ka Na⁺", shuru=100, charge=1, jagah="nali"), "na_khoon": row("mmol", none, "chuna", why="khoon ka Na⁺", shuru=40, charge=1, jagah="khoon"),
                      "cl_nali": row("mmol", none, "chuna", why="nali ka Cl⁻", shuru=cl, charge=-1, jagah="nali"), "cl_khoon": row("mmol", none, "chuna", why="khoon ka Cl⁻", shuru=40, charge=-1, jagah="khoon"),
                      "raah": row("s^-1", "factor|band", "chuna", fix=0.01)},
           "dhaara": {"na": flow("mmol.s^-1", "raah", "maatra", ["na_nali"], {"na_nali": 1}, {"na_khoon": 1}), "cl": flow("mmol.s^-1", "raah", "maatra", ["cl_nali"], {"cl_nali": 1}, {"cl_khoon": 1})},
           "bachat": [{"na_nali": 1, "na_khoon": 1}, {"cl_nali": 1, "cl_khoon": 1}], "nateeja": [["end", "na_khoon", ">", "na_nali", 1]]}
    return dict(out, **aur)


class AsMuchPlusAsMinus(unittest.TestCase):
    def test_a_place_begins_with_both(self):
        self.assertEqual(dhaara.jaanch(nali()), [])
        self.assertIn("nali begins with +40", " ".join(dhaara.jaanch(nali(cl=60))))             # kept all along, and wrong all along
        self.assertEqual(dhaara.jaanch(nali(cl=60, charge_farq={"nali": "yahan jhilli par charge hai"})), [])
        self.assertIn("is not charged", " ".join(dhaara.jaanch(nali(charge_farq={"nali": "kyun nahi"}))))

    def test_an_ion_without_its_charge_is_asked_for_it(self):
        model = nali()
        for name in ("cl_nali", "cl_khoon"):
            del model["khaane"][name]["charge"]
        self.assertIn("it is of Cl⁻, an ion", " ".join(dhaara.jaanch(model)))
        for text, ion in (("andar ka Ca²⁺", True), ("SO₄²⁻ ghola", True), ("chai ka tapman", False), ("DNA − RNA", False)):
            self.assertEqual(bool(dhaara.ION.search(text)), ion, text)


if __name__ == "__main__":
    unittest.main()
