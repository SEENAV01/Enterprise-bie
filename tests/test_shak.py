"""The doubts of a heading's films, written once, read by another, and ready at the film (bie/brain/shak.py, tools/vm_claude_tags.shak_kaam; NIYAM TG-225; 1 January 2027). The lesson is our own: a flour mill."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from bie.brain import shak, tutor  # noqa: E402
import vm_claude_tags as vt  # noqa: E402

LINES = ["Aao, chakki dekhte hain.", "Bhaari patthar ghoomkar anaj ko do hisson mein todta hai.", "Anaj upar ke chhed se dheere dheere girta hai.", "To aata kahan jaata hai?", "Aata kinaare se nikal kar thaile mein girta hai."]
FILMS = {"f1": {"lines": LINES, "cheezein": ["Patthar", "Anaj", "Thaila"], "ready": ["Patthar bhaari kyun hota hai?"]}}
BOOK = "Chakki ka patthar 1 minute mein 60 baar ghoomta hai."


def one(n, cheez, kism, q, a, q_en="What is it?", a_en="It is so.", srot="kitaab"):
    return {"n": n, "cheez": cheez, "kism": kism, "q": q, "a": a, "q_en": q_en, "a_en": a_en, "srot": srot}


GOOD = [one(2, "Patthar", "agar_na", "Patthar halka ho to kya hoga?", "Daana nahi tootega. Uska bojh daane ki pakad se kam hoga.", "What if the stone were light?", "The grain would not break: too little weight."),
        one(3, "anaj", "kyun", "Anaj ek saath kyun nahi daalte?", "Patthar ke neeche jagah kam hai. Zyada anaj use utha dega.", "Why not pour all the grain at once?", "There is little room under the stone."),
        one(5, "Thaila", "kahan_se", "Thaile mein aata kaise pahunchta hai?", "Ghoomta patthar aata kinaare par dhakelta hai.", "How does the flour reach the sack?", "The turning stone pushes it to the edge.")]


class WhatIsAsked(unittest.TestCase):
    def check(self, *rows, **film):
        films = {"f1": {**FILMS["f1"], **film}}
        return shak.parkho({"films": {"f1": list(rows)}}, films, BOOK, "Village Mills Machines, Chapter 1: Chakki")

    def test_a_good_list_is_taken_whole(self):
        good, bad = self.check(*GOOD)
        self.assertEqual((bad, len(good["f1"]), good["f1"][1]["cheez"]), ([], 3, "Anaj"))

    def test_the_writer_gets_the_lines_the_things_and_what_is_ready(self):
        task = shak.poochho(FILMS, "Chakki", "/w", BOOK)
        for word in ("2. Bhaari patthar", "things: Patthar, Anaj, Thaila", "ready already: Patthar bhaari kyun hota hai?", *shak.KISM):
            self.assertIn(word, task)
        self.assertFalse(shak.bolti(LINES[0]) or shak.bolti(LINES[3]))           # nobody has a doubt at "come, let us see", nor at the teacher's own question

    def test_what_is_wrong_is_said(self):
        for change, word in (({"n": 9}, "1 to 5"), ({"cheez": "Bail"}, "not in the list"), ({"kism": "wah"}, "kism is one of"), ({"q": "Patthar bhaari kyun hota hai?"}, "there already"), ({"a": "Woh 75 baar ghoomta hai.", "a_en": "It turns 75 times."}, "75 stands neither"),
                             ({"a": "Woh 60 baar ghoomta hai."}, "the same in English"), ({"a": " ".join(["bahut"] * 50)}, "at most 34"), ({"srot": "Village Mills Machines, Chapter 1"}, "srot"), ({"q": "patthar halka hai"}, "asks nothing"), ({"a": "Electron paani ko chahta hai."}, "wants nothing")):
            good, bad = self.check(dict(GOOD[0], **change), *GOOD[1:])
            self.assertTrue(any(word in b for b in bad), (change, bad))
            self.assertEqual(len(good["f1"]), 2)

    def test_a_film_with_bare_lines_or_a_thing_nobody_asks_of_is_sent_back(self):
        _, bad = self.check(GOOD[0])
        self.assertEqual(bad, ["f1: lines 3, 5 have no doubt", "f1: nothing is asked about Anaj, Thaila"])

    def test_boxes_and_boards_are_no_things_to_touch(self):
        tags = {"vastu_kosh": [{"naam": "Purani soch", "scale": "abstract"}], "lines": [{"cheezein": ["Patthar", "Purani soch", "Kaam dabba"]}, {"cheezein": ["Anaj", "Patthar"]}]}
        self.assertEqual(shak.cheezein(tags, []), ["Patthar", "Anaj"])


class TheRun(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.work, self.asked = Path(self.tmp.name), []
        (self.work / "soch.json").write_text("{}", encoding="utf-8")
        self.thought = {"f1": {"baatein": [], "gehra": {"x": {"q": "Patthar bhaari kyun hota hai?"}}}}
        self.tags = {"f1": {"lines": [{"cheezein": ["Patthar", "Anaj", "Thaila"]}]}}

    def ask(self, words, sitting, hold=()):
        self.asked.append((words, sitting, [Path(h).name for h in hold]))
        if "gehra-jaanch.json" in words:
            (self.work / "gehra-jaanch.json").write_text(json.dumps({"faisle": {"f1.s1": {"faisla": "sahi"}, "f1.s2": {"faisla": "galat", "kya": "jagah ki baat nahi"}, "f1.s3": {"faisla": "sahi"}}}), encoding="utf-8")
        else:
            rows = GOOD if sitting else [dict(GOOD[0], n=77), *GOOD[1:]]
            (self.work / "shak.json").write_text(json.dumps({"films": {"f1": rows}}), encoding="utf-8")
        return "baithak-1", {}

    def test_written_mended_read_by_another_and_only_the_true_ones_stay(self):
        said = vt.shak_kaam(self.ask, self.work, "Chakki", self.thought, self.tags, {"f1": LINES}, BOOK, "Village Mills Machines, Chapter 1: Chakki")
        self.assertEqual((said["calls"], said["likhe"], said["pakke"]), (3, 3, 2))
        self.assertIn("1 to 5", self.asked[1][0])                                     # what code found goes back to the same sitting
        self.assertEqual(self.asked[1][1], "baithak-1")
        self.assertEqual((self.asked[2][1], "shak.json" in self.asked[2][2]), ("", True))      # the reader sits down fresh and may not see the writer's file
        self.assertEqual([m["n"] for m in self.thought["f1"]["shak"]["sawaal"]], [2, 5])
        kept = json.loads((self.work / "shak.json").read_text(encoding="utf-8"))
        self.assertEqual((kept["giraye"][0]["kya"], len(kept["films"]["f1"])), ("jagah ki baat nahi", 2))
        again = vt.shak_kaam(self.ask, self.work, "Chakki", self.thought, self.tags, {"f1": LINES}, BOOK, "x")
        self.assertEqual((again["calls"], again["kept"], len(self.asked)), (0, 1, 3))      # the same lines: nothing is asked again
        self.assertEqual(vt.shak_kaam(self.ask, self.work, "Chakki", self.thought, self.tags, {"f1": [*LINES[:-1], "Aata ab bori mein girta hai seedha."]}, BOOK, "x")["films"], 1)

    def test_the_films_of_a_long_heading_are_written_and_read_at_once_each_in_its_own_folder(self):
        import re
        from unittest import mock
        self.thought["f2"], self.tags["f2"] = {"baatein": [], "gehra": {}}, self.tags["f1"]
        kahan = []

        def ask(words, sitting, hold=()):
            kahan.append([ghar := Path(re.search(r"(\S+)/(?:shak|gehra-jaanch)\.json", words)[1]), "gehra-jaanch" in words])
            if kahan[-1][1]:
                (ghar / "gehra-jaanch.json").write_text(json.dumps({"faisle": {i: {"faisla": "sahi"} for i in re.findall(r"f[12]\.s\d", words)}}), encoding="utf-8")
                self.assertTrue({"shak-1", "shak-2"} <= {Path(h).name for h in hold})      # a reader sees no writer's folder
            else:
                f = "f1" if "f1" in words.split("THE FILMS")[-1] and ghar.name == "shak-1" else "f2"
                (ghar / "shak.json").write_text(json.dumps({"films": {f: GOOD}}), encoding="utf-8")
            return "b", {}
        with mock.patch.multiple(vt, SHAK_LINES=8, GEHRA_EK_BAAR=4):
            said = vt.shak_kaam(ask, self.work, "Chakki", self.thought, self.tags, {"f1": LINES, "f2": LINES}, BOOK, "x")
        self.assertEqual((said["likhe"], said["pakke"], said["calls"]), (6, 6, 4), said)
        self.assertEqual({(g.name, r) for g, r in kahan}, {("shak-1", False), ("shak-2", False), ("shak-padh-1", True), ("shak-padh-2", True)})
        self.assertEqual([len(self.thought[f]["shak"]["sawaal"]) for f in ("f1", "f2")], [3, 3])

    def test_at_the_film_they_stand_under_their_thing_in_the_screens_language(self):
        film = {"shots": [{"sentences": [{"roman": t} for t in LINES]}], "cheezein": {"roz.patthar": {"names": ["Patthar"], "lines": [2]}, "roz.thaila": {"names": ["Thaila"], "lines": [5]}}}
        data = tutor.banao(film, {}, {n: "Chakki" for n in range(1, 6)}, [], shak=[{k: v for k, v in g.items()} for g in GOOD])
        of = {c["id"]: [next(q for q in data["sawaal"] if q["id"] == i)["q"] for i in c["sawaal"]] for c in data["cheez"]}
        self.assertEqual(of["roz.patthar"], ["What if the stone were light?"])
        self.assertEqual(of["roz.thaila"], ["How does the flour reach the sack?"])
        self.assertEqual(data["sawaal"][0]["a"], ["The grain would not break: too little weight."])


if __name__ == "__main__":
    unittest.main()
