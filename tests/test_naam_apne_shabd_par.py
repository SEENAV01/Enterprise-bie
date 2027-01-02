"""What one who hears nothing did not understand in a film, and what the film's code does about it (NIYAM TG-243 to TG-245; 2 January 2027). The lessons here are our own: a room with a window, a jar with yeast, a pond."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from bie.brain import chhaya_film, chhupa, pal_karo, parda_bhasha, sudhaar, tasveer_karo  # noqa: E402

JAAR = "Kaanch ka bartan"
AT = {"Khameer": [30, 50], "jaar ke andar ka ghol": [50, 30], "Dhakkan": [50, 10], "kamre ki hawa": [80, 20]}
PART = {"id": "khameer", "name": "Khameer", "box": [20, 40, 70, 60], "inside": [[25, 50], [45, 45], [65, 55]], "outside": [[35, 50], [10, 50], [80, 50]]}
KOSH = [{"naam": n, "scale": s, "rang": "gold"} for n, s in (("O₂", "anu"), ("CO₂", "anu"), ("Glucose", "anu"), ("Khameer", "koshika"), ("Dhakkan", "roz"), ("CO₂ ka meter", "abstract"))]


def duniya(**more):
    return {"worlds": {JAAR: {"picture": "jaar-1", "at": dict(AT), "parts": [dict(PART)], "haalat_naam": {"jaar-1": "khula", "jaar-2": "band"}, **more}}}


def pal(shabd, cheez, kriya, dikhe, **more):
    return {"shabd": shabd, "cheez": cheez, "kriya": kriya, "dikhe": dikhe, **more}


def likho(rows, flips=None, sirf=None):
    texts = [r[0] for r in rows]
    form = {"lines": [{"n": n, "pal": list(p), "kise": own.get("kise")} for n, (_, own, *p) in enumerate(rows, 1)]}
    tags = {"duniya": [{"naam": JAAR, "scale": "koshika"}], "lines": [{"n": n, "duniya": JAAR, "kriya": p[0]["kriya"], "shabd": p[0]["shabd"], "cheezein": [p[0]["cheez"]], **{k: v for k, v in own.items() if k != "kise"}} for n, (_, own, *p) in enumerate(rows, 1)]}
    shots = [{"id": "S1", "lines": list(range(1, len(rows) + 1))}]
    return pal_karo.likho(form, tags, texts, duniya(), KOSH, {f"S1|{k - 1}": [f"{x}.png" for x in way] for k, way in (flips or {}).items()}, shots, {JAAR: ["jaar-1", "jaar-2"]}, sirf=sirf)["lines"]


class TheLinesOfCode(unittest.TestCase):
    def test_what_is_used_up_is_seen_to_become_something_else(self):
        got = likho([("Glucose yahan tootkar CO₂ banta hai", {"hisaab": {"pehle": {"Glucose": 1}, "baad": {"CO₂": 2}}}, pal("tootkar", "Glucose", "tootna", "glucose Khameer mein toot kar CO₂ bane", tak="Khameer"))])["1"]
        self.assertEqual([(e.get("chale"), e.get("tak"), e.get("phir")) for e in got if "chale" in e], [("Glucose", "Khameer", "rahe")])
        self.assertEqual([(e["badle"], e["ban"], e["par"], e["shabd"]) for e in got if "badle" in e], [(["Glucose"], ["CO₂", "CO₂"], "Khameer", "tootkar")])

    def test_a_big_word_that_names_a_small_thing_stands_over_it_also_on_the_next_line(self):
        rows = [("Jo cheez bahar se aati hai use input kehte hain", {"kriya": "dikhna"}, pal("cheez", "Glucose", "dikhna", "glucose ke upar label: bahar ki cheez"), pal("input", "Glucose", "dikhna", "bade shabd: INPUT")),
                ("Inputs mein se ek glucose hai", {"kriya": "chamakna"}, pal("glucose", "Glucose", "chamakna", "INPUT ke neeche glucose chamke"))]
        for got in (likho(rows), likho(rows, sirf={2})):      # the line alone is asked for: what the one before left standing is known
            line = got["2"]
            bada, ginti = next(e for e in line if "bada" in e), next(e for e in line if "ginti" in e)
            self.assertEqual((bada["bada"], bada["par"]), ("INPUT", ginti["par"]))
        self.assertEqual(list(likho(rows, sirf={2})), ["2"])

    def test_little_goes_through_a_shut_way_and_a_needle_says_that_it_is_less_than_before(self):
        row = ("Dhakkan band hai toh hawa ka aana bahut kam hai", {}, pal("aana bahut kam", "O₂", "aana-jaana", "O₂ ki dhaar patli", se="kamre ki hawa", tak="Dhakkan"))
        got = likho([row], {1: ["jaar-2"]})["1"]
        self.assertEqual([(e["paimana"], e["pehle"] > .7, e["kitne"] < .3) for e in got if "paimana" in e], [("hawa ka aana", True, True)])
        self.assertFalse(any("paimana" in e for e in likho([row], {1: ["jaar-1", "jaar-2"]})["1"]))      # the door is seen to shut: before and after are both there
        self.assertFalse(any("paimana" in e for e in likho([("Hawa ka aana bahut kam hai", *row[1:])], {1: ["jaar-1"]})["1"]))

    def test_what_a_pointing_word_stands_for_is_written_on_what_it_lights(self):
        kise = {"kise": {"yahi": "jaar band karne ka kadam"}}
        got = likho([("Toh yahi kadam hawa rokta hai", kise, pal("yahi kadam", "Dhakkan", "chamakna", "dhakkan chamke"))])["1"]
        self.assertIn(("jaar band karna", "Dhakkan"), [(e.get("likho"), e.get("par")) for e in got])
        got = likho([("Jaar band hota hai, aur yahi hona tha", kise, pal("band", "Dhakkan", "khulna-band", "dhakkan band ho"), pal("yahi", "Dhakkan", "chamakna", "band dhakkan chamke"))], {1: ["jaar-1", "jaar-2"]})["1"]
        self.assertFalse(any("likho" in e for e in got))      # the line has just shown it
        both = {"kise": {"dono hisse": "dhakkan aur ghol", "isi": "woh jaar jo band hai"}}
        for word in ("dono hisse", "isi"):                # what points at things is no name of the one that it lights
            self.assertFalse(any("likho" in e for e in likho([(f"{word} alag hai", both, pal(word, "Dhakkan", "chamakna", "dhakkan chamke"))])["1"]))

    def test_a_big_word_said_before_its_thing_comes_stands_in_the_middle(self):
        got = likho([("Khameer ka kaam fermentation hai, jismein glucose lagta hai", {"kriya": "dikhna"}, pal("fermentation", "Glucose", "dikhna", "bade shabd: FERMENTATION"), pal("glucose", "Glucose", "dikhna", "glucose ke upar label: chini"))])["1"]
        self.assertFalse(next(e for e in got if "bada" in e).get("par"))

    def test_a_state_that_no_word_of_the_line_tells_is_no_event_of_it(self):
        got = likho([("Dhakkan ko jaar ka muh kehte hain", {}, pal("muh", "Dhakkan", "chamakna", "dhakkan chamke"))], {1: ["jaar-2", "jaar-1"]})["1"]
        self.assertEqual([(e["haalat"], e.get("jhat"), e["shabd"]) for e in got if "haalat" in e], [("jaar-1", 1, "Dhakkan")])
        got = likho([("Dhakkan khulta hai", {}, pal("khulta", "Dhakkan", "khulna-band", "dhakkan khule"))], {1: ["jaar-2", "jaar-1"]})["1"]
        self.assertEqual([(e["haalat"], e.get("jhat")) for e in got if "haalat" in e], [("jaar-2", None), ("jaar-1", None)])

    def test_a_meter_that_the_picture_does_not_have_moves_by_none_of_its_states(self):
        got = likho([("Jaar band karna CO₂ rok deta hai", {}, pal("rok", "CO₂ ka meter", "bharna-khaali", "andar CO₂ ka meter neeche", tak="meter ka neecha nishaan"))], {1: ["jaar-1", "jaar-2"]})["1"]
        self.assertTrue(any(e.get("paimana") == "CO₂ ka meter" for e in got))


class Names(unittest.TestCase):
    TEXTS = ["Jaar mein hawa hai", "Yeh Khameer hai", "Khameer saans leta hai", "Khameer ko glucose chahiye", "Jaar band hai", "Jaar khula hai", "Bulbule uthte hain", "Khameer badhta hai"]

    def naam(self, lines, **more):
        tags = {"lines": [{"n": n, "duniya": JAAR} for n in range(1, 9)], "vastu_kosh": KOSH}
        return pal_karo.naam_do({str(n): es for n, es in lines.items()}, tags, more.get("maps") or duniya(), self.TEXTS)

    def test_it_has_its_name_on_the_word_and_not_before_nor_on_every_line(self):
        got = self.naam({n: [{"camera": "poora"}] for n in range(1, 9)})
        self.assertEqual([n for n in range(1, 9) if any(e.get("pin") for e in got[str(n)])], [2, 8])
        self.assertEqual(got["2"][-1], {"likho": "Khameer", "par": "Khameer", "pin": 1})

    def test_the_lines_own_words_there_are_enough_and_what_everyone_knows_has_none(self):
        got = self.naam({2: [{"likho": "zinda hai", "par": "Khameer", "shabd": "hai"}], 5: [{"chamke": "Dhakkan"}]})
        self.assertFalse(any(e.get("pin") for es in got.values() for e in es))

    def test_its_pin_is_written_by_the_writer_and_goes_with_its_line(self):
        chhaya = {"schema": "bie.chhaya/1", "duniya": [{"naam": JAAR, "scale": "koshika", "jagahen": list(AT)}], "vastu_kosh": KOSH,
                  "lines": [{"n": 1, "duniya": JAAR, "kaam": ["naam"], "cheezein": ["Khameer"], "karo": [{"likho": "Khameer", "par": "Khameer", "pin": 1}]}, {"n": 2, "duniya": JAAR, "kaam": ["naam"], "cheezein": ["Khameer"], "karo": [{"chamke": "Khameer", "shabd": "saans"}]}]}
        film, _ = chhaya_film.write(chhaya, duniya(), [{"roman": "Yeh Khameer hai", "voice": "यह"}, {"roman": "Khameer saans leta hai", "voice": "यह"}])
        one, two = film["shots"][0]["sentences"]
        self.assertEqual([(p["label"], p["x"], p["passing"]) for p in one["pins"]], [("Khameer", 45, True)])
        self.assertFalse(two["pins"])


class OnThePicture(unittest.TestCase):
    def test_words_go_with_the_small_things_that_they_stand_by(self):
        text = {"id": "karo1-1", "kind": "text", "points": [[40, 60]], "text": "input"}
        row = lambda **k: {"sketch": [], "unsketch": [], "moves": [], "dher": [], **k}
        bead = {"what": "CO2", "spots": [[40, 70]], "pehle": 1, "kitne": 1}
        shots = [{"sentences": [row(sketch=[text], dher=[bead]), row(dher=[bead]), row(), row()]}]
        tasveer_karo.saath_jaaye(shots)
        self.assertEqual([[u["id"] for u in s["unsketch"]] for s in shots[0]["sentences"]], [[], [], ["karo1-1"], []])
        shots = [{"sentences": [row(sketch=[text]), row()]}]      # no small thing was there: the words are the picture's own
        tasveer_karo.saath_jaaye(shots)
        self.assertFalse(shots[0]["sentences"][1]["unsketch"])
        stays = {"what": "CO2", "points": [[80, 70], [40, 70]], "stay": True}
        shots = [{"sentences": [row(sketch=[text], moves=[stays]), row()]}]
        tasveer_karo.saath_jaaye(shots)
        self.assertFalse(shots[0]["sentences"][1]["unsketch"])

    def test_two_arrows_from_one_place_the_same_way_are_two(self):
        s = {"sketch": [{"kind": "arrow", "points": [[88, 76], [50, 44]]}]}
        way = tasveer_karo.teer_alag(s, [88, 76], [28, 28])
        self.assertEqual((len(way), way[0], way[-1]), (3, [88, 76], [28, 28]))
        mid = [(88 + 28) / 2, (76 + 28) / 2]
        self.assertGreater(abs(way[1][0] - mid[0]) + abs(way[1][1] - mid[1]), 10)
        self.assertEqual(tasveer_karo.teer_alag(s, [88, 76], [80, 20]), [[88, 76], [80, 20]])      # clearly another way
        self.assertEqual(tasveer_karo.teer_alag(s, [10, 76], [50, 44]), [[10, 76], [50, 44]])      # from another place

    def test_an_outline_of_one_of_three_is_not_the_three(self):
        one = [[21, 42], [29, 42], [29, 58], [21, 58]]
        world = {**duniya()["worlds"][JAAR], "areas": {"Khameer": {"poly": one, "box": [21, 42, 29, 58], "share": 1, "by": "grow"}}}
        got = tasveer_karo.ghera_ka(world, "Khameer")
        xs = [q[0] for q in got]
        self.assertAlmostEqual(min(xs), 20, delta=1)
        self.assertAlmostEqual(max(xs), 70, delta=1)
        whole = [[20, 40], [70, 40], [70, 60], [20, 60]]
        world["areas"]["Khameer"]["poly"] = whole
        self.assertEqual(tasveer_karo.ghera_ka(world, "Khameer"), whole)

    def test_the_ends_of_a_dial_are_english_on_an_english_screen(self):
        data = {"shots": [{"kona": [{"naam": "x", "card": "naap.meter", "maan": {"naam": "", "kam": "kam", "zyada": "zyada"}}], "vastu": [{"maan": {"kam": 10, "zyada": 40}}], "sentences": []}]}
        parda_bhasha.lagao(data, {})
        self.assertEqual([data["shots"][0]["kona"][0]["maan"][k] for k in ("kam", "zyada")], ["low", "high"])
        self.assertEqual(data["shots"][0]["vastu"][0]["maan"], {"kam": 10, "zyada": 40})


class WhatIsWrittenAnew(unittest.TestCase):
    def test_only_what_was_not_understood_and_no_maker_has_shown_as_well(self):
        dekha = {"lines": [{"n": 1, "haal": "sahi"}, {"n": 2, "haal": "ulta"}, {"n": 3, "haal": "adhoora"}, {"n": 4, "haal": "ulta"}]}
        self.assertEqual(sudhaar.na_samjhi(dekha), [2, 3, 4])                     # also what the maker had shown anew
        self.assertEqual((sudhaar.na_samjhi(dekha, {"na_samjhe": [4, 1]}), sudhaar.na_samjhi(dekha, {})), ([1, 4], [2, 3, 4]))
        self.assertEqual(sudhaar.na_samjhi({}), [])
        karo = {"lines": {str(n): [{"camera": "poora"}] for n in range(1, 5)}, "duniya": {}}
        rows = {"lines": [{"n": n, "duniya": JAAR} for n in range(1, 5)]}
        self.assertEqual(sorted(sudhaar.purani_lines(karo, rows, [2, 4])["lines"]), ["1", "3"])


class NotBeforeItsWord(unittest.TestCase):
    TEXTS = ["Jaar mein hawa hai", "Jaar band hai", "Ab Khameer saans leta hai", "Khameer badhta hai"]

    def tags(self, **more):
        return {"lines": [{"n": n, "duniya": more.get(str(n), JAAR)} for n in range(1, 5)], "vastu_kosh": KOSH}

    def test_which_things_wait_and_until_when(self):
        self.assertEqual([(x["naam"], x["line"]) for x in chhupa.kaun(self.tags(), duniya(), self.TEXTS)], [("Khameer", 3)])
        self.assertFalse(chhupa.kaun(self.tags(), duniya(), ["Yeh Khameer hai", *self.TEXTS[1:]]))      # said as the picture is first seen
        self.assertFalse(chhupa.kaun(self.tags(), duniya(), ["Jaar hai"] * 4))                            # the voice never says it: it is there from the start
        self.assertFalse(chhupa.kaun(self.tags(), duniya(at={**AT, "Bulbula": [45, 50]}), self.TEXTS))      # it holds another thing
        self.assertFalse(chhupa.kaun({**self.tags(), "vastu_kosh": [dict(v, scale="roz") for v in KOSH]}, duniya(), self.TEXTS))      # everyone knows it by sight

    def test_the_form_and_the_film_wait_with_it(self):
        hai = [{"duniya": JAAR, "naam": "Khameer", "line": 3, "picture": "jaar-1", "bina": {"jaar-1.png": "../bina/jaar-1-bina.jpg", "jaar-2.png": "../bina/jaar-2-bina.jpg"}}]
        karo = {"2": [{"chamke": "Khameer"}, {"bada": "BAND"}], "3": [{"chamke": "Khameer"}]}
        self.assertEqual(chhupa.form_mein(karo, self.tags(), hai), {"2": [{"bada": "BAND"}], "3": [{"chamke": "Khameer"}]})
        film = {"shots": [{"id": "S1", "place": JAAR, "sentences": [{"roman": t} for t in self.TEXTS]}]}
        got = chhupa.flips_mein(film, {"lines": {"S1|1": ["jaar-1.png", "jaar-2.png"], "S1|2": ["jaar-2.png"], "S1|3": ["jaar-2.png"]}}, hai, lambda sid: "jaar-1.png")
        self.assertEqual(got["lines"], {"S1|0": ["../bina/jaar-1-bina.jpg"], "S1|1": ["../bina/jaar-1-bina.jpg", "../bina/jaar-2-bina.jpg"], "S1|2": ["../bina/jaar-2-bina.jpg", "jaar-2.png"], "S1|3": ["jaar-2.png"]})
        self.assertEqual(got["par"], {"S1|2": "Khameer"})

    def test_the_ground_closes_only_where_it_can(self):
        try:
            import cv2
            import numpy as np
            from PIL import Image
        except ImportError:                              # a machine without OpenCV (the canonical gate's, where a skipped test is a failure): it says so, and no half-closed picture comes of it
            with self.assertRaises(ImportError):
                chhupa.bina(None, PART)
            return
        rng = np.random.default_rng(7)
        ground = np.clip(np.full((540, 960, 3), (120, 170, 130), np.float32) + rng.normal(0, 2, (540, 960, 1)), 0, 255).astype(np.uint8)
        with_it = ground.copy()
        for x, y in ((240, 270), (432, 243), (624, 297)):
            cv2.circle(with_it, (x, y), 40, (226, 150, 80), -1)
        got, why = chhupa.bina(with_it, PART)
        self.assertEqual(why, "")
        self.assertLess(float(np.abs(got.astype(int) - ground.astype(int)).mean()), 3)
        held = with_it.copy()
        cv2.rectangle(held, (234, 300), (246, 520), (90, 60, 40), -1)      # one stands on a stalk
        self.assertEqual(chhupa.bina(held, PART)[1], "it does not lie free")
        more = with_it.copy()
        for x in (120, 320, 700, 860):
            cv2.circle(more, (x, 460), 40, (226, 150, 80), -1)
        self.assertEqual(chhupa.bina(more, PART)[1], "more of the same stand elsewhere in the picture")
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            (work / "pictures").mkdir()
            Image.fromarray(with_it).save(work / "pictures" / "jaar-1.png")
            (work / "question.json").write_text(json.dumps({"teacher_lines": [{"roman": t} for t in self.TEXTS]}), encoding="utf-8")
            (work / "chhaya.json").write_text(json.dumps(self.tags()), encoding="utf-8")
            (work / "maps.json").write_text(json.dumps(duniya()), encoding="utf-8")
            self.assertEqual([x["naam"] for x in chhupa.banao(work)["hai"]], ["Khameer"])
            self.assertTrue((work / "bina" / "jaar-1-bina.jpg").exists())
            self.assertEqual([x["line"] for x in chhupa.padho(work)], [3])


if __name__ == "__main__":
    unittest.main()
