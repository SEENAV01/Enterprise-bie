"""Jaal: one thing of many pieces, each knowing only its neighbours. The numbers are the book's own worked examples (Class 11
Physics 8.1, 8.2, 10.6, 10.7, 14.3, 14.4, 14.5), given to the model as what is measured and compared with what the book gets."""
import json
import random
import shutil
import subprocess
import tempfile
import time
import unittest
from copy import deepcopy
from math import erf, pi, sqrt
from pathlib import Path

from bie.brain.saancha import jaal


def model(**k):
    return dict({"schema": jaal.SCHEMA, "id": "jaanch", "kahan_se": "baayein sire se; upar ya daayein plus"}, **k)


def taar(right="bandha", **k):
    return model(**dict({"T": 0.016, "bhaar": 0.005, "hisse": [{"id": "taar", "tak": 0.72, "tanaav": 60}],
                         "sire": [{"kya": "dhakka", "kitna": 0.012, "der": 0.0024}, {"kya": right}], "nishaan": {"sunehra": 0.36},
                         "chuna": ["sire.0.kitna", "sire.0.der"]}, **k))


def hawa(gamma=1.4):
    return model(T=0.004, hisse=[{"id": "hawa", "tak": 1.0, "dabaav": 1.013e5, "gamma": gamma, "ghanatva": 1.29}],
                 sire=[{"kya": "dhakka", "kitna": 1e-5, "der": 0.0006}, {"kya": "bandha"}])


def rod(*rows, garam=300, thanda=0, T=4000):
    return model(T=T, hisse=[dict(id=i, tak=t, K=k, area=a, garmi_m3=3.5e6) for i, t, k, a in rows],
                 sire=[{"kya": "bandha", "kitna": garam}, {"kya": "bandha", "kitna": thanda}], shuru={"kitna": thanda})


def samundar(**k):
    return model(**dict({"T": 12000, "hisse": [{"id": "paani", "tak": 6e5, "g": 9.8, "gehrai": [[0, 4000], [3e5, 4000], [5e5, 50], [6e5, 50]]}],
                         "sire": [{"kya": "dhakka", "kitna": 1.0, "der": 900}, {"kya": "sokhta"}], "nishaan": {"gehra": 1.5e5, "uthla": 5.4e5}}, **k))


def ask(m, **puch):
    return jaal.nikalo(jaal.chalao(m), puch)["value"]


class KitaabSe(unittest.TestCase):
    def near(self, got, want, part=0.005):
        self.assertLess(abs(got - want), part * abs(want), (got, want))

    def test_a_wave_on_a_string_goes_at_the_books_speed_and_nobody_wrote_it(self):
        self.assertEqual(jaal.jaanch(taar()), [])
        self.near(ask(taar(), kya="raftaar", se=0.1, tak=0.5), 92.95)              # 14.3: 93 m/s
        self.near(ask(hawa(), kya="raftaar", se=0.2, tak=0.8), 331.5)              # 14.4, Laplace
        self.near(ask(hawa(1.0), kya="raftaar", se=0.2, tak=0.8), 280.2)           # 14.4, Newton's own, too low

    def test_a_pipe_and_a_string_have_the_books_tones_and_the_run_has_them_too(self):
        pipe = model(T=0.03, hisse=[{"id": "hawa", "tak": 0.3, "B": 330 ** 2 * 1.2, "ghanatva": 1.2}], sire=[{"kya": "khula"}] * 2, shuru={"points": [[0, 1e-5], [0.1, 0]]})
        band = jaal.agar(pipe, {"sire.1": {"kya": "bandha"}})
        self.assertEqual([round(jaal.sur(pipe, i)) for i in (1, 2, 3)], [550, 1100, 1650])       # 14.5
        self.assertEqual([round(jaal.sur(band, i)) for i in (1, 2, 3)], [275, 825, 1375])
        for m in (pipe, band):                    # the run repeats itself after one turn of its lowest tone (or its mirror after half)
            run = jaal.chalao(m)
            y, turn = run.samay_par(0.05), round(1 / jaal.sur(m) / run.dt)
            self.assertLess(max(abs(a - b) for a, b in zip(y, y[turn:])), 0.02 * max(map(abs, y)))

    def test_heat_settles_where_the_book_says(self):
        two = rod(("steel", 0.15, 50.2, 2e-4), ("copper", 0.25, 385, 1e-4))
        self.near(ask(two, kya="matra", kahan=0.15, t=4000), 44.4)                 # 10.6
        bar = rod(("iron", 0.1, 79, 0.02), ("brass", 0.2, 109, 0.02), garam=373, thanda=273)
        self.near(ask(bar, kya="matra", kahan=0.1, t=4000), 315)                   # 10.7
        self.near(ask(bar, kya="bahaav", kahan=0.05, t=4000), 916.1)
        self.near(ask(bar, kya="bahaav", kahan=0.15, t=4000), 916.1)

    def test_heat_on_its_way_is_right_too(self):
        long = rod(("chhad", 1.0, 50.0, 1e-4), garam=100, T=600)
        for x in (0.02, 0.05, 0.1):
            self.near(ask(long, kya="matra", kahan=x, t=600), 100 * (1 - erf(x / 2 / sqrt(50 / 3.5e6 * 600))), 0.02)

    def test_a_bar_under_a_load_and_two_wires_in_a_row(self):
        bar = model(T=4, hisse=[{"id": "steel", "tak": 1.0, "Y": 2e11, "area": pi * 1e-4}], bhaar_pal=[[0, 0], [2, 1e5], [4, 0]])
        self.near(ask(bar, kya="badha", t=2), 1.59e-3)                             # 8.1
        self.assertEqual(ask(bar, kya="badha", t=4), 0)
        wires = model(T=1, hisse=[{"id": "copper", "tak": 2.2, "Y": 1.1e11, "area": pi * 2.25e-6}, {"id": "steel", "tak": 3.8, "Y": 2e11, "area": pi * 2.25e-6}], bhaar_pal=[[0, 0], [1, 177]])
        self.near(ask(wires, kya="badha", t=1), 0.70e-3)                           # 8.2
        self.near(ask(wires, kya="jagah", kahan=2.2, t=1), 0.50e-3)


class ApneAap(unittest.TestCase):
    def test_the_wave_goes_on_and_the_bit_of_string_stays(self):
        run = jaal.chalao(taar())
        at = [max(range(len(run.x)), key=lambda j: run.u[i][j]) for i in (len(run.t) // 4, len(run.t) // 3)]
        self.assertGreater(run.x[at[1]] - run.x[at[0]], 0.1)
        self.assertAlmostEqual(jaal.nikalo(run, {"kya": "jagah", "kahan": "sunehra", "t": 0.0068})["value"], 0, delta=1e-4)
        self.assertGreater(jaal.nikalo(run, {"kya": "sabse", "kahan": "sunehra"})["value"] ** 2, 0.0119 ** 2)

    def test_nothing_ripples_behind_a_pulse(self):
        run = jaal.chalao(taar("sokhta"))
        self.assertLess(max(abs(v) for v in run.u[-1]), 1e-12)
        mid = run.u[len(run.u) // 3]
        top = max(range(len(mid)), key=lambda j: mid[j])
        self.assertGreaterEqual(min(mid), -1e-12)
        self.assertTrue(all(b >= a - 1e-12 for a, b in zip(mid[:top], mid[1:top + 1])))

    def test_a_held_end_turns_it_over_and_a_free_one_does_not(self):
        back = {end: ask(taar(end), kya="sabse", kahan="sunehra", t_se=0.0085) for end in ("bandha", "khula", "sokhta")}
        self.assertAlmostEqual(back["bandha"], -0.012, delta=1e-4)
        self.assertAlmostEqual(back["khula"], 0.012, delta=1e-4)
        self.assertAlmostEqual(back["sokhta"], 0, delta=1e-9)

    def test_where_two_strings_meet_part_goes_on_and_part_comes_back(self):
        two = model(T=0.018, hisse=[{"id": "patla", "tak": 1, "tanaav": 60, "bhaar_m": 0.006}, {"id": "mota", "tak": 2, "tanaav": 60, "bhaar_m": 0.024}],
                    sire=[{"kya": "dhakka", "kitna": 0.01, "der": 0.003}, {"kya": "sokhta"}])
        self.assertAlmostEqual(ask(two, kya="sabse", kahan=0.5, t_se=0.0105) / 0.01, -1 / 3, delta=0.01)
        self.assertAlmostEqual(ask(two, kya="sabse", kahan=1.2) / 0.01, 2 / 3, delta=0.01)
        self.assertEqual(jaal.sawaal(two, {"hisse.1.bhaar_m": 0.006}, {"kya": "sabse", "kahan": 0.5, "t_se": 0.0105})["sahi"], "kam")   # alike: nothing comes back

    def test_a_sideways_push_does_not_enter_what_has_no_sideways_hold(self):
        def earth(**far):
            return model(T=3.0, hisse=[dict({"id": "thos", "tak": 3000, "ghanatva": 2700}, **({"G": 3e10} if "G" in far else {"B": 8e10})), dict({"id": "door", "tak": 5000, "ghanatva": 1000}, **far)],
                         sire=[{"kya": "dhakka", "kitna": 0.01, "der": 0.25}, {"kya": "khula"}])
        self.assertEqual(jaal.jaanch(earth(G=0)), [])
        self.assertEqual(ask(earth(G=0), kya="sabse", kahan=3500), 0)
        self.assertGreater(abs(ask(earth(G=2e9), kya="sabse", kahan=3500)), 0.005)
        self.assertGreater(abs(ask(earth(B=2.2e9), kya="sabse", kahan=3500)), 0.005)      # pushed along, it goes in

    def test_a_ring_keeps_its_energy_for_twenty_turns(self):
        ring = taar("gol", T=0.16, sire=[{"kya": "gol"}] * 2, shuru={"points": [[0, 0], [0.1, 0.01], [0.2, 0], [0.72, 0]]}, chuna=[])
        run = jaal.chalao(ring)
        e = [jaal._urja(run, i) for i in range(0, len(run.t) - 1, 37)]
        self.assertGreater(run.t[-1] * 92.95 / 0.72, 20)
        self.assertLess((max(e) - min(e)) / max(e), 1e-9)

    def test_a_sea_wave_slows_and_rises_as_the_water_gets_shallow_and_the_water_goes_round(self):
        run = jaal.chalao(samundar())
        self.assertEqual(jaal.jaanch(samundar()), [])
        self.assertAlmostEqual(jaal.nikalo(run, {"kya": "raftaar", "se": 5e4, "tak": 2.5e5})["value"], sqrt(9.8 * 4000), delta=2)
        self.assertAlmostEqual(jaal.nikalo(run, {"kya": "raftaar", "se": 5.2e5, "tak": 5.8e5})["value"], sqrt(9.8 * 50), delta=0.5)
        high = [max(jaal.nikalo(run, {"kya": "satah", "kahan": x, "t": t})["value"] for t in run.t[::3]) for x in ("gehra", "uthla")]
        self.assertGreater(high[1] / high[0], 2.4)
        self.assertLess(high[1] / high[0], (4000 / 50) ** 0.25 * 1.02)
        way = [(jaal.nikalo(run, {"kya": "jagah", "kahan": "gehra", "t": t})["value"], jaal.nikalo(run, {"kya": "satah", "kahan": "gehra", "t": t})["value"]) for t in [900 + 5 * i for i in range(240)]]
        turn = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(way, way[1:])) / 2
        self.assertLess(turn, -0.01)                                              # clockwise, for a wave going right: forward on the crest
        self.assertLess(abs(jaal.nikalo(run, {"kya": "jagah", "kahan": "gehra", "t": 3000})["value"]), 0.08)          # back at its place, but for the little the slope sends back

    def test_a_bar_comes_back_then_keeps_some_then_parts_at_its_thin_place(self):
        curve = [[0, 0], [0.002, 3e8], [0.02, 4e8], [0.2, 5e8]]
        bar = model(T=8, hisse=[{"id": i, "tak": t, "curve": curve, "area": a} for i, t, a in (("a", 0.45, 1e-4), ("patla", 0.55, 0.9e-4), ("b", 1.0, 1e-4))],
                    bhaar_pal=[[0, 0], [1, 2e4], [2, 0], [4, 4e4], [5, 0], [8, 6e4]])
        run = jaal.chalao(bar)
        long = [jaal.nikalo(run, {"kya": "badha", "t": t})["value"] for t in (1, 2, 4, 5, 8)]
        self.assertGreater(long[0], 1e-3)
        self.assertAlmostEqual(long[1], 0, delta=1e-9)
        self.assertGreater(long[3], 0.8 * long[2] * 0.9)
        self.assertAlmostEqual(jaal.nikalo(run, {"kya": "bacha", "t": 5})["value"], long[3], delta=1e-9)
        self.assertEqual(jaal.nikalo(run, {"kya": "toota"})["hissa"], "patla")
        self.assertEqual(jaal.nikalo(run, {"kya": "zor", "kahan": 0.2, "t": 8})["value"], 0)
        self.assertLessEqual(long[3], long[4])

    def test_growth_moves_the_marks_nearest_the_growing_part_and_nobody_pulls(self):
        root = model(T=100, hisse=[{"id": i, "tak": t, "badhna": b} for i, t, b in (("purani", 0.006, 0.0002), ("lambi", 0.009, 0.006), ("sira", 0.01, 0.001))])
        run = jaal.chalao(root)
        at = [i / 1000 + jaal.nikalo(run, {"kya": "jagah", "kahan": i / 1000, "t": 100})["value"] for i in range(11)]
        gaps = [b - a for a, b in zip(at, at[1:])]
        self.assertGreater(min(gaps[6:9]), 1.7 * max(gaps[:6]))
        self.assertGreater(min(gaps[6:9]), 1.6 * gaps[9])

    def test_a_dye_spreads_and_none_is_lost(self):
        dye = model(T=600, hisse=[{"id": "paani", "tak": 0.02, "phail": 1e-8}], sire=[{"kya": "khula"}] * 2, shuru={"points": [[0, 0], [0.009, 0], [0.01, 1], [0.011, 0], [0.02, 0]]})
        self.assertEqual(jaal.jaanch(dye), [])
        self.assertLess(ask(dye, kya="matra", kahan=0.01, t=600), 0.5)
        self.assertGreater(ask(dye, kya="matra", kahan=0.006, t=600), 0.01)


class Sawaal(unittest.TestCase):
    def test_four_times_the_pull_is_twice_the_speed_and_four_times_the_weight_is_half(self):
        speed = {"kya": "raftaar", "se": 0.1, "tak": 0.3}
        for change, want, guna in (({"hisse.0.tanaav": 240}, "zyada", 2), ({"bhaar": 0.02}, "kam", 0.5), ({"sire.0.kitna": 0.018}, "wahi", 1)):
            got = jaal.sawaal(taar(), change, speed)
            self.assertEqual(got["sahi"], want)
            self.assertAlmostEqual(got["guna"], guna, delta=0.01)
        self.assertEqual(jaal.sawaal(taar(), {"sire.1": {"kya": "khula"}}, {"kya": "sabse", "kahan": "sunehra", "t_se": 0.0085})["sahi"], "ulta")

    def test_a_number_that_rests_on_a_choice_is_not_for_the_screen(self):
        self.assertTrue(jaal.likh_sakte(taar(), {"kya": "raftaar", "se": 0.1, "tak": 0.5}))
        self.assertFalse(jaal.likh_sakte(taar(), {"kya": "sabse", "kahan": "sunehra"}))


class Jaanch(unittest.TestCase):
    def test_every_missing_or_wrong_field_is_said_in_words(self):
        for spoil, word in ((lambda m: m.pop("T"), "T:"), (lambda m: m.pop("kahan_se"), "kahan_se"), (lambda m: m["hisse"][0].pop("tanaav"), "no one law"),
                            (lambda m: m["hisse"][0].update(Y=1), "no one law"), (lambda m: m["hisse"][0].update(raftaar=93), "no such field"), (lambda m: m["sire"].pop(), "two ends"),
                            (lambda m: m["sire"][0].pop("der"), "dhakka says"), (lambda m: m["sire"][1].update(kya="deewar"), "one of"), (lambda m: m.update(nishaan={"a": 9}), "nishaan"),
                            (lambda m: m["sire"][0].update(kya="bandha"), "nothing starts it"), (lambda m: m.update(chuna=["hisse.4.Y"]), "chuna"), (lambda m: m["sire"][1].update(kya="gol"), "ring")):
            bad = deepcopy(taar())
            spoil(bad)
            self.assertTrue(any(word in line for line in jaal.jaanch(bad)), (word, jaal.jaanch(bad)))
            with self.assertRaises(jaal.Galat):
                jaal.chalao(bad)

    def test_no_field_taken_away_or_turned_into_words_makes_it_crash(self):
        for whole in (taar(), hawa(), rod(("a", 0.1, 50, 1e-4)), samundar(), model(T=4, hisse=[{"id": "s", "tak": 1.0, "Y": 2e11, "area": 1e-4}], bhaar_pal=[[0, 0], [2, 1e4]])):
            def leaves(o, way=()):
                if isinstance(o, (dict, list)):
                    for k in (o if isinstance(o, dict) else range(len(o))):
                        yield way + (k,)
                        yield from leaves(o[k], way + (k,))
            for way in list(leaves(whole)):
                for put in ("gone", "ek", None, -1, []):
                    bad = deepcopy(whole)
                    here = bad
                    for k in way[:-1]:
                        here = here[k]
                    if put == "gone":
                        del here[way[-1]]
                    else:
                        here[way[-1]] = put
                    jaal.dhancha(bad)                                          # a sentence or none; never an exception
                    self.assertIsInstance(jaal.dhancha(bad), list)

    def test_a_witness_from_the_source_catches_a_measure_written_wrong(self):
        said = [{"puch": {"kya": "raftaar", "se": 0.1, "tak": 0.5}, "kitna": 93, "srot": "Example 14.3"}]
        good = taar(gawaah=said)
        self.assertEqual(jaal.jaanch(good), [])
        self.assertEqual(jaal.bina_gawaah(good), [])
        self.assertTrue(jaal.bina_gawaah(taar()))
        for path, v in (("hisse.0.tanaav", 600), ("bhaar", 0.05), ("hisse.0.tak", 7.2)):
            bad = deepcopy(good)
            here = bad if "." not in path else bad["hisse"][0]
            here[path.split(".")[-1]] = v
            self.assertTrue(jaal.jaanch(bad), path)

    def test_a_short_sea_wave_and_a_shift_too_great_are_refused(self):
        self.assertTrue(any("ten times as long" in x for x in jaal.jaanch(samundar(sire=[{"kya": "dhakka", "kitna": 1.0, "der": 100}, {"kya": "sokhta"}]))))
        self.assertTrue(any("too great" in x for x in jaal.jaanch(taar(sire=[{"kya": "dhakka", "kitna": 0.3, "der": 0.0024}, {"kya": "bandha"}]))))

    def test_names_change_nothing(self):
        m = taar()
        n = deepcopy(m)
        n["id"], n["hisse"][0]["id"], n["nishaan"] = "q1", "q2", {"q3": 0.36}
        self.assertEqual(ask(m, kya="sabse", kahan="sunehra"), ask(n, kya="sabse", kahan="q3"))

    def test_it_is_quick(self):
        t = time.time()
        jaal.chalao(taar())
        jaal.chalao(samundar())
        self.assertLess(time.time() - t, 3)


@unittest.skipUnless(shutil.which("node"), "node is not installed here")
class Browser(unittest.TestCase):
    def test_a_hundred_worlds_answer_the_same_in_the_browser(self):
        rnd = random.Random(29)
        ends = ("bandha", "khula", "sokhta")
        jobs = []
        for i in range(100):
            L, kind = rnd.uniform(0.3, 3), i % 5
            if kind == 0:
                a = L * rnd.uniform(0.3, 0.7)
                m = model(T=0.05 * L, hisse=[{"id": "a", "tak": a, "tanaav": rnd.uniform(20, 90), "bhaar_m": rnd.uniform(0.003, 0.02)}, {"id": "b", "tak": L, "tanaav": rnd.uniform(20, 90), "bhaar_m": rnd.uniform(0.003, 0.02)}],
                          sire=[{"kya": "dhakka", "kitna": rnd.uniform(-0.01, 0.01), "der": rnd.uniform(0.002, 0.006)}, {"kya": rnd.choice(ends)}])
                asks = [{"kya": "jagah", "kahan": L * 0.4, "t": 0.03 * L}, {"kya": "sabse", "kahan": L * 0.8}, {"kya": "chaal", "kahan": L * 0.3, "t": 0.02 * L}, {"kya": "khinchaav", "kahan": L * 0.3, "t": 0.02 * L}]
            elif kind == 1:
                m = taar(T=0.05, chuna=[], shuru={"points": [[0, 0], [0.2, rnd.uniform(0.002, 0.01)], [0.4, 0], [0.72, 0]]}, sire=[{"kya": rnd.choice(ends)}, {"kya": rnd.choice(ends)}] if i % 2 else [{"kya": "gol"}] * 2)
                asks = [{"kya": "jagah", "kahan": 0.5, "t": t} for t in (0.001, 0.013, 0.049)]
            elif kind == 2:
                m = rod(("a", L / 3, rnd.uniform(10, 400), 1e-4), ("b", L, rnd.uniform(10, 400), 2e-4), garam=rnd.uniform(50, 300), T=rnd.uniform(200, 9000))
                asks = [{"kya": "matra", "kahan": L / 3, "t": m["T"] * f} for f in (0.1, 1)] + [{"kya": "bahaav", "kahan": L / 5, "t": m["T"]}]
            elif kind == 3:
                m = samundar(hisse=[{"id": "paani", "tak": 6e5, "g": 9.8, "gehrai": [[0, rnd.uniform(2000, 5000)], [6e5, rnd.uniform(40, 900)]]}], T=9000)
                asks = [{"kya": "raftaar", "se": "gehra", "tak": "uthla"}, {"kya": "satah", "kahan": "gehra", "t": 1500}, {"kya": "pahunch", "kahan": "uthla"}]
            else:
                c = [[0, 0], [0.002, 3e8], [0.02, 4e8], [0.2, 5e8]]
                m = model(T=8, hisse=[{"id": "a", "tak": L / 2, "curve": c, "area": rnd.uniform(0.9, 1.1) * 1e-4}, {"id": "b", "tak": L, "curve": c, "area": 1e-4}], bhaar_pal=[[0, 0], [2, rnd.uniform(2e4, 4.4e4)], [4, 0], [8, 6e4]])
                asks = [{"kya": "badha", "t": t} for t in (1, 2, 4, 8)] + [{"kya": "bacha", "t": 4}, {"kya": "toota"}]
            run = jaal.chalao(m)
            jobs.append({"m": m, "asks": asks, "py": [jaal.nikalo(run, a)["value"] for a in asks]})
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "jobs.json").write_text(json.dumps(jobs))
            code = ("const J=require(process.argv[1]),fs=require('fs');console.log(JSON.stringify(JSON.parse(fs.readFileSync(process.argv[2])).map(j=>{const r=J.chalao(j.m);return j.asks.map(a=>J.nikalo(r,a))})))")
            js = Path(jaal.__file__).with_name("jaal.js")
            got = subprocess.run(["node", "-e", code, str(js), str(Path(tmp, "jobs.json"))], capture_output=True, text=True, timeout=120)
        self.assertEqual(got.returncode, 0, got.stderr[-600:])
        for i, (job, js) in enumerate(zip(jobs, json.loads(got.stdout))):
            top = max(map(abs, job["py"]))
            for a, want, have in zip(job["asks"], job["py"], js):
                self.assertLess(abs(want - have), 1e-6 * max(abs(want), 1e-6 * top, 1e-12), (i, a, want, have))


if __name__ == "__main__":
    unittest.main()
