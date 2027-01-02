"""What is read on the screen, in the screen's language (bie/brain/parda_bhasha.py; NIYAM TG-214; Navin, 1 January 2027). The texts are our own, of a village well."""
import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
for p in (str(ROOT), str(ROOT / "tools")):
    if p not in sys.path:
        sys.path.insert(0, p)
import vm_claude_film  # noqa: E402
import vm_claude_tags  # noqa: E402
import vm_studio  # noqa: E402
from bie.brain import parda_bhasha as pb  # noqa: E402

DATA = {"title": "Kuan", "shots": [
    {"place": "Gaon ka kuan", "title": "Gaon ka kuan", "path": ["Gaon ka kuan"], "vastu": [{"naam": "Baalti dabba", "maan": {"naam": "Baalti", "naam_w": 7.2, "neeche": "das litre", "ikai": "m"}}, {"naam": "b", "maan": {"naam": "h (m)", "neeche": "paani kitna neeche", "neeche2": "hai abhi"}}],
     "sentences": [{"text": "Kuan kitna gehra hai?", "en": "How deep is the well?", "pins": [{"t": "rassi"}], "sketch": [{"text": "gehrai = 12 m"}, {"text": "?", "kind": "text"}, {"text": "⟦gehrai⟧ = 12 m"}], "words": [{"text": "GEHRAI"}], "ask": {"q": "Kuan kitna gehra hai?"},
                    "badlo": [{"maan": {"p1": "v = ⟦0⟧ upar", "dikhe": 1}}], "board": {"add": ["Kuan kitna gehra hai?"], "drop": []}},
                   {"text": "CO₂ aur H₂O", "sketch": [{"text": "CO₂"}, {"text": "NADP⁺"}, {"text": "3.5 m/s²"}]}]},
    {"place": "Dhaara: Rassi ka safar · 2", "title": "Rassi ka safar", "sentences": [], "ghatna": {"g": {"jagah": {"kuan": {"naam": "Kuan", "roop": "a round stone well"}}, "runs": {"a": {"naam": "andar ka naam"}}, "hisse": [{"naam": "Charkhi", "boli": {"naam": "x"}}]}}}]}
KOSH = {"Gaon ka kuan": "The village well", "Baalti": "Bucket", "das litre": "ten litres", "paani kitna neeche hai abhi": "how far down the water is now", "rassi": "rope", "gehrai = 12 m": "depth = 12 m", "GEHRAI": "depth", "v = 0 upar": "v = 0 at the top", "Rassi ka safar": "The rope's way", "Kuan": "Well", "Charkhi": "Pulley"}


class WhatIsRead(unittest.TestCase):
    def test_every_text_with_words_is_found_once_and_no_sign_or_number(self):
        got = pb.texts(DATA)
        self.assertEqual(got, list(dict.fromkeys(got)))
        self.assertLessEqual(set(KOSH), set(got))
        for no in ("CO₂", "NADP⁺", "3.5 m/s²", "?", "h (m)", "a round stone well", "andar ka naam", "Dhaara: Rassi ka safar · 2", "CO₂ aur H₂O"):      # the last is what the voice says, not what is read
            self.assertNotIn(no, got)

    def test_a_small_word_is_a_word_and_a_letter_of_an_equation_is_none(self):
        self.assertEqual([x for x in ("20 m (A se)", "t ka", "a = −g", "v₀t", "y − y₀", "PS II", "ATP", "MURJHAANA", "C₆H₁₂O₆", "x (m)") if pb.padha(x)], ["20 m (A se)", "t ka", "MURJHAANA"])

    def test_it_is_put_into_the_screens_language_and_nothing_else_is_touched(self):
        data = copy.deepcopy(DATA)
        got = pb.lagao(data, KOSH, {"Kuan kitna gehra hai?": "How deep is the well?"})
        self.assertEqual(got["bina"], [])
        one, two = data["shots"]
        self.assertEqual((one["place"], one["path"], one["vastu"][0]["maan"]["naam"], one["vastu"][0]["maan"]["naam_w"]), ("The village well", ["The village well"], "Bucket", 0))
        self.assertEqual(one["vastu"][0]["naam"], "Baalti dabba")                     # the thing is still known by its name
        self.assertEqual((one["vastu"][1]["maan"]["neeche"], one["vastu"][1]["maan"]["neeche2"]), ("how far down the", "water is now"))      # a line broken in two is broken again where it is half
        line = one["sentences"][0]
        self.assertEqual([x["text"] for x in line["sketch"]], ["depth = 12 m", "?", "gehrai = 12 m".replace("gehrai", "depth")])
        self.assertEqual((line["words"][0]["text"], line["badlo"][0]["maan"]["p1"], line["ask"]["q"], line["board"]["add"]), ("DEPTH", "v = ⟦0⟧ at the top", "How deep is the well?", ["How deep is the well?"]))
        self.assertEqual(line["text"], DATA["shots"][0]["sentences"][0]["text"])      # the voice's own line
        self.assertEqual((two["place"], two["ghatna"]["g"]["hisse"][0]["naam"], two["ghatna"]["g"]["runs"]["a"]["naam"]), ("Dhaara: The rope's way · 2", "Pulley", "andar ka naam"))

    def test_what_has_no_english_stays_and_is_named(self):
        data = copy.deepcopy(DATA)
        got = pb.lagao(data, {})
        self.assertEqual(got["badle"], 0)
        self.assertEqual(data, DATA)
        self.assertIn("rassi", got["bina"])

    def test_the_texts_of_a_form_before_there_is_a_page(self):
        karo = {"duniya": {"Naap": {"cheezein": [{"naam": "x", "card": "naap.dabba", "maan": {"naam": "Gehrai"}}]}}, "lines": {"1": [{"badlo": "x", "maan": {"neeche": "zameen se"}}, {"likho": "yahan tak"}, {"soch": "kuan sookha hai"}, {"chamke": "x"}], "2": "left"}}
        self.assertEqual(pb.form_ke([{"place": "Kuan", "sentences": [{"pins": [{"label": "rassi"}]}]}], karo, [{"jagah": {"a": {"naam": "Charkhi"}}}], ["Khet"]), ["Kuan", "rassi", "Gehrai", "Charkhi", "Khet", "yahan tak", "kuan sookha hai", "zameen se"])


class TheWritersList(unittest.TestCase):
    def test_numbers_length_and_what_was_forgotten(self):
        got, bad = pb.parkho({"gehrai = 12 m": "depth = 12 m", "das litre": "ten litres.", "2 kuan": "3 wells", "rassi": "the long rope that is let down into the well"}, ["gehrai = 12 m", "das litre", "2 kuan", "rassi", "charkhi"])
        self.assertEqual(got, {"gehrai = 12 m": "depth = 12 m", "das litre": "ten litres"})
        self.assertEqual([x.split(":")[0] for x in bad], ["'2 kuan'", "'rassi'", "'charkhi'"])

    def film(self, answers, heading=None):
        told, data = [], {"shots": [{"place": "Kuan", "sentences": [{"text": "Rassi kitni lambi hai?", "en": "How long is the rope?", "ask": {"q": "Rassi kitni lambi hai?"}, "pins": [{"t": "rassi </b>"}]}], "ghatna": {"film": {"shabd": [[0, 2, "pehli baalti"]], "naye_naam": {"k": "Charkhi"}}}}]}
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            with mock.patch.object(vm_studio, "maybe_json", lambda source, name: heading if name == "shabd.json" else None):
                vm_claude_film.parda_ghar(work, "a-run")
            kosh = json.loads((work / vm_claude_film.PARDA).read_text(encoding="utf-8"))
            page = "<script>const F=" + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + ";const NS=1;</script>"
            html, said = pb.page_par(page, kosh)                                       # the build does it so with the list its heading was given
            (work / "film.html").write_text(html, encoding="utf-8")

            def baithak(name, task, sitting, effort=""):
                told.append((name, task, sitting))
                (work / "parda.json").write_text(json.dumps(answers.pop(0)), encoding="utf-8")
                return "s1"
            out = vm_claude_film.parda(work, {"heading": {"title": "Kuan"}}, {"page": str(work / "film.html"), "parda": said}, baithak)
            html = (work / "film.html").read_text(encoding="utf-8")
            self.assertTrue(html.startswith("<script>const F={") and html.endswith(";const NS=1;</script>") and html.count("</") == 1)
            return out, json.JSONDecoder().raw_decode(html[len("<script>const F="):])[0]["shots"][0], told

    LIST = {"Kuan": "Well", "rassi </b>": "rope </b>", "pehli baalti": "first bucket", "Charkhi": "Pulley"}

    def test_a_film_takes_its_headings_list_and_asks_nobody(self):
        out, shot, told = self.film([], {"parda": self.LIST})
        self.assertEqual((out["asked"], out["calls"], told), (0, 0, []))
        self.assertEqual((shot["place"], shot["sentences"][0]["pins"][0]["t"], shot["sentences"][0]["ask"]["q"]), ("Well", "rope </b>", "How long is the rope?"))
        self.assertEqual(shot["ghatna"]["film"], {"shabd": [[0, 2, "first bucket"]], "naye_naam": {"k": "Pulley"}})

    def test_what_the_list_lacks_is_asked_once_and_put_into_the_page_as_it_stands(self):
        out, shot, told = self.film([{"rassi </b>": ""}, {"rassi </b>": "rope </b>"}], {"parda": {k: v for k, v in self.LIST.items() if k != "rassi </b>"}})
        self.assertEqual((out["asked"], out["calls"], [x[2] for x in told], shot["sentences"][0]["pins"][0]["t"]), (1, 2, ["", "s1"], "rope </b>"))
        self.assertIn("- rassi", told[0][1])
        self.assertNotIn("- Kuan\n", told[0][1])

    def test_a_writer_who_cannot_come_stops_no_film(self):
        out, shot, _ = self.film([], {"parda": {"Kuan": "Well"}})
        self.assertIn("IndexError", out["error"])
        self.assertEqual((shot["place"], out["bina"]), ("Well", ["pehli baalti", "Charkhi", "rassi </b>"]))

    def test_the_heading_is_asked_once_for_all_its_films(self):
        tags = {f: {"film": f, "duniya": [{"naam": "Gaon ka kuan", "scale": "roz", "jagahen": ["paani"]}], "vastu_kosh": [], "lines": [{"n": 1, "duniya": "Gaon ka kuan", "kriya": "chamakna", "cheezein": ["Rassi"], "shabd": "rassi", "dekhna": "rassi chamke", "kaam": ["samjhaana"]}]} for f in ("f1", "f2")}
        questions = [{"id": f, "teacher_lines": [{"roman": "Yeh rassi hai."}]} for f in tags]
        told = []
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            (work / "shabd.json").write_text(json.dumps({"schema": "s", "bolo": {"a": "b"}}), encoding="utf-8")

            def ask(task, sitting):
                told.append(task)
                (work / "parda.json").write_text(json.dumps({x[2:]: "English" for x in task.splitlines() if x.startswith("- ")}), encoding="utf-8")
                return "s", {}
            out = vm_claude_tags.parda_kaam(ask, work, "Kuan", questions, tags, {"f1": {"karo": {"lines": {"1": [{"likho": "upar ka sira"}]}}}}, {"parda": {"Gaon ka kuan": "The village well"}})
            shabd = json.loads((work / "shabd.json").read_text(encoding="utf-8"))
            self.assertFalse((work / "parda.json").exists())
        self.assertEqual((out["calls"], len(told), shabd["bolo"]), (1, 1, {"a": "b"}))
        self.assertIn("- upar ka sira", told[0])
        self.assertNotIn("- Gaon ka kuan\n", told[0])                                 # told by an earlier run
        self.assertEqual(shabd["parda"]["Gaon ka kuan"], "The village well")
        self.assertEqual(shabd["parda"]["upar ka sira"], "English")



class ALinkOfAChain(unittest.TestCase):
    def test_its_arrow_is_no_part_of_its_words(self):
        data = {"shots": [{"sentences": [{"sketch": [{"text": "", "tukde": ["baarish kam ", "→ raasta sookha"]}]}]}]}
        self.assertEqual(pb.lagao(data, {"baarish kam": "less rain", "raasta sookha": "dry road"}), {"badle": 2, "bina": []})
        self.assertEqual(data["shots"][0]["sentences"][0]["sketch"][0]["tukde"], ["less rain ", "→ dry road"])


if __name__ == "__main__":
    unittest.main()
