"""One layer under every KYUN, and a second reader of every sentence of the notes (bie/brain/kyun_gehra.py). Navin, 31 December 2026: "har KYUN ka jawab mechanism ki ek aur gehri layer khole.
Answers scientifically precise hon." The form here is the tests' own: a kettle and a lid, of no book of BIE's."""
import json
import sys
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import vm_claude_tags  # noqa: E402
import vm_studio  # noqa: E402

from bie.brain import kyun_gehra as kg  # noqa: E402

TEXTS = {"h9-9": ["Ketli mein paani ubal raha hai.", "Dhakkan upar uchhalta hai.", "Dhakkan hata do to bhaap nikal jaati hai."]}
FILMS = {"h9-9": {"film": "h9-9", "baatein": [{"point": "9.9-k1", "shart": "Jab ketli band ho.", "kyun": [{"n": 2, "baat": "Bhaap dhakkan ko andar se dhakelti hai, isliye woh uthta hai."}, {"n": 3, "baat": "Dhakkan na ho to bhaap ko rokne wala koi nahi."}],
                                               "galat": [{"n": 2, "soch": "Paani dhakkan ko uthata hai.", "lagta": "Ubalte waqt paani hi hilta-uchhalta dikhta hai.", "sach": "Paani neeche hi rehta hai; upar bhaap hai."}], "notes": [{"khaana": "seedhi baat", "kya": "Band ketli mein bhaap ka pressure badhta hai."}]}]}}
BOOK = "[p1] Steam in a closed kettle pushes the lid."
ACHHA = {"q": "Ubalti ketli ka dhakkan upar kyun uchhalta hai?", "baat": "Bhaap dhakkan ko andar se dhakelti hai, isliye woh uthta hai.",
         "aur": {"q": "Bhaap dhakkan ko dhakelti kaise hai?", "a": "Bhaap ke tez molecules lagataar takra kar dhakkan ki satah par force lagate hain. Garam hone par unki speed aur ginti badhti hai, to yeh force dhakkan ke weight se zyada ho jaata hai.", "tal": "molecules ki takkar"}, "srot": "NCERT Physics 11, Kinetic Theory"}
DOOSRA = {"q": "Dhakkan hataate hi bhaap bahar kyun nikal jaati hai?", "baat": "Dhakkan na ho to bhaap ko rokne wala koi nahi.",
          "aur": {"q": "Bhaap khud bahar ki taraf hi kyun chalti hai?", "a": "Andar pressure bahar ki hawa se zyada hai. Andar se aane wali takkarein zyada hain, isliye molecules ka bahaav zyada pressure se kam pressure ki or hota hai.", "tal": "pressure ka fark"}, "srot": "kitaab"}


def cards():
    return kg.rows(FILMS, TEXTS)


class ByCode(unittest.TestCase):
    def test_every_sentence_of_the_notes_is_a_card(self):
        self.assertEqual([(r["id"], r["kism"], bool(r["line"])) for r in cards()], [("h9-9.k1.k1", "kyun", True), ("h9-9.k1.k2", "kyun", True), ("h9-9.k1.g1", "galat", True), ("h9-9.k1.n1", "notes", False)])

    def test_a_layer_that_is_one_is_taken(self):
        good, bad = kg.parkho({"kyun": {"h9-9.k1.k1": ACHHA, "h9-9.k1.k2": DOOSRA}}, cards(), BOOK)
        self.assertEqual((sorted(good), bad), (["h9-9.k1.k1", "h9-9.k1.k2"], []))

    def test_a_question_that_only_lacks_its_mark_is_a_question(self):
        e = deepcopy(ACHHA)
        e["q"], e["aur"]["q"] = "Dhakkan ko kaun uthata hai.", "Bhaap kisse takrati hai"
        good, bad = kg.parkho({"kyun": {"h9-9.k1.k1": e, "h9-9.k1.k2": DOOSRA}}, cards(), BOOK)
        self.assertEqual((bad, good["h9-9.k1.k1"]["q"], good["h9-9.k1.k1"]["aur"]["q"]), ([], "Dhakkan ko kaun uthata hai?", "Bhaap kisse takrati hai?"))
        self.assertEqual([kg._sawaal(x) for x in ("", "Dhakkan uthta hai.", "Kyun?", "Kitne takkar… ")], ["", "Dhakkan uthta hai.", "Kyun?", "Kitne takkar?"])

    def test_the_learners_own_book_is_no_source_for_what_it_does_not_say(self):
        course = "NEET + Class 9 Physics (NCERT), Chapter 9: Ketli aur Bhaap"
        apni = "NCERT Class 9 Physics, Ch 9 Ketli aur Bhaap"
        self.assertEqual([kg.apni_kitaab(x, course) for x in (apni, "kitaab", "kitaab, 9.7 Ketli aur Bhaap NCERT Class 9 Physics", "NCERT Physics 11, Kinetic Theory", "", None)], [True, False, False, False, False, False])
        self.assertFalse(kg.apni_kitaab(apni, ""))
        both = {"kyun": {"h9-9.k1.k1": {**ACHHA, "srot": apni}, "h9-9.k1.k2": DOOSRA}}
        good, bad = kg.parkho(both, cards(), BOOK, course)
        self.assertEqual((sorted(good), len(bad), "own book" in bad[0]), (["h9-9.k1.k2"], 1, True))
        keep = kg.rakho(cards(), {"h9-9.k1.k1": {**ACHHA, "srot": apni}}, {"h9-9.k1.k1": {"faisla": "sahi"}}, {})
        self.assertEqual([kg.abhi(cards(), keep, c)["h9-9.k1.k1"]["srot"] for c in (course, "")], ["", apni])      # an old one keeps its layer, not its false source
        self.assertIn("source: NCERT Physics 11, Kinetic Theory", kg.jaanch_poochho(cards(), {"h9-9.k1.k1": ACHHA}, "9.9", "w", BOOK))

    def test_what_code_can_see_is_sent_back(self):
        def spoil(**k):
            e = deepcopy(ACHHA)
            for key, v in k.items():
                (e["aur"] if key in ("q2", "a") else e)[{"q2": "q"}.get(key, key)] = v
            return e
        for e, says in ((spoil(a="Bhaap dhakkan ko andar se dhakelti hai, isliye dhakkan uthta hai aur upar uchhalta hai."), "says the first answer again"), (spoil(q2="Ubalti ketli ka dhakkan upar kyun uchhalta hai?"), "first question again"),
                        (spoil(q="Dhakkan uchhalta hai."), "a question"), (spoil(a=" ".join(["molecule"] * 60)), "60 words"), (spoil(a=""), "nothing is written"), (spoil(srot=""), "srot"),
                        (spoil(srot="kitaab", a=ACHHA["aur"]["a"] + " Force 47 N hai."), "47 stands neither"), (spoil(a="Bhaap ke molecules bahar nikalna chahte hain, kyunki andar garmi, bheed aur takkar bahut zyada hai."), "wants nothing"),
                        (spoil(a="Zyada negative redox potential wala molecule electron ko zor se kheenchta hai, aur wahi force satah par lagta hai."), "other end of the scale")):
            _, bad = kg.parkho({"kyun": {"h9-9.k1.k1": e, "h9-9.k1.k2": DOOSRA}}, cards(), BOOK)
            self.assertTrue(any(says in b for b in bad), (says, bad))

    def test_it_is_laid_only_on_the_sentence_it_was_made_for(self):
        keep = kg.rakho(cards(), {"h9-9.k1.k1": ACHHA, "h9-9.k1.g1": {"sach": "Paani neeche hi rehta hai; dhakkan ke neeche bhaap hai."}}, {}, {})
        got = kg.lagao(FILMS["h9-9"]["baatein"], keep, "h9-9")[0]
        self.assertEqual((got["kyun"][0]["aur"]["q"], got["kyun"][0]["q"], "aur" in got["kyun"][1], got["galat"][0]["sach"]), (ACHHA["aur"]["q"], ACHHA["q"], False, "Paani neeche hi rehta hai; dhakkan ke neeche bhaap hai."))
        other = deepcopy(FILMS["h9-9"]["baatein"])
        other[0]["kyun"][0]["baat"] = "Dhakkan halka hai."
        self.assertNotIn("aur", kg.lagao(other, keep, "h9-9")[0]["kyun"][0])
        self.assertEqual(kg.lagao(other, None, "h9-9"), other)

    def test_a_deeper_answer_on_which_two_differ_stays_out(self):
        keep = kg.rakho(cards(), {"h9-9.k1.k1": ACHHA}, {"h9-9.k1.k1": {"faisla": "galat"}}, {"h9-9.k1.k1": {}})
        self.assertNotIn("aur", keep["h9-9.k1.k1"])
        self.assertEqual(kg.abhi(cards(), keep), {})                     # and it is asked again another day


class InTheStage(unittest.TestCase):
    def _play(self, replies, films=None):
        """The step with its writer and its reader played: each reply is the file that one asking writes."""
        asked, films = [], films or deepcopy(FILMS)
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            (work / "soch-h9-9.json").write_text("{}", encoding="utf-8")

            def ask(words, sitting, hold=()):
                name, data = replies[len(asked)]
                asked.append((words, sitting, [Path(p).name for p in hold]))
                (work / name).write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
                return sitting or f"s{len(asked)}", {}
            said = vm_claude_tags.gehra_kaam(ask, work, "9.9 Ketli", films, TEXTS, BOOK, ["- (why, depth 2, outside) Why? -> Molecules."])
            kept = json.loads((work / "gehra.json").read_text(encoding="utf-8")) if (work / "gehra.json").exists() else None
        return said, asked, films, kept

    def test_written_read_by_another_mended_and_read_again(self):
        thin = deepcopy(ACHHA)
        thin["aur"]["a"] = "Bhaap andar se dhakelti hai."
        sahi, first = {"faisla": "sahi"}, {"kyun": {"h9-9.k1.k1": thin, "h9-9.k1.k2": DOOSRA}}
        said, asked, films, kept = self._play([
            ("gehra.json", first), ("gehra.json", {"kyun": {"h9-9.k1.k1": ACHHA, "h9-9.k1.k2": DOOSRA}}),
            ("gehra-jaanch.json", {"faisle": {"h9-9.k1.k1": sahi, "h9-9.k1.k2": {"faisla": "galat", "kya": "The flow is not all of it.", "theek": ""}, "h9-9.k1.g1": sahi, "h9-9.k1.n1": {"faisla": "kachcha", "kya": "Only while it is heated.", "theek": "Band ketli garam hoti rahe to bhaap ka pressure badhta hai."}}}),
            ("gehra-sudhaar.json", {"sudhaar": {"h9-9.k1.k2": {"baat": "Dhakkan hata, to andar ki bhaap ko rokne wali deewar hat gayi."}, "h9-9.k1.n1": {"kya": "Band ketli garam hoti rahe to bhaap ka pressure badhta hai."}}}),
            ("gehra-jaanch.json", {"faisle": {"h9-9.k1.k2": {"faisla": "kachcha", "kya": "Still short."}, "h9-9.k1.n1": sahi}}),
            ("gehra-sudhaar.json", {"sudhaar": {"h9-9.k1.k2": {"jawab": "It is enough: Kinetic Theory."}}}), ("gehra-jaanch.json", {"faisle": {"h9-9.k1.k2": {"faisla": "kachcha", "kya": "Still short."}}}),
            ("gehra-dastakhat.json", {"likha": {"h9-9.k1.k2": {"baat": "Dhakkan hata, to bhaap par ulta dabaav lagane wali satah nahi rahi."}}}), ("gehra-jaanch.json", {"faisle": {"h9-9.k1.k2": {"faisla": "kachcha", "kya": "Not yet."}}})])
        self.assertEqual((said["calls"], said["kyun"], said["gehre"], said["badle"], said["pehli_nazar"]), (9, 2, 1, 2, {"sahi": 2, "kachcha": 1, "galat": 1}))
        self.assertEqual([v["id"] for v in said["vivaad"]], ["h9-9.k1.k2"])
        self.assertIn("says the first answer again", asked[1][0])
        self.assertEqual([s for _, s, _ in asked], ["", "s1", "", "s1", "", "s1", "", "", ""])      # the reader sits down fresh each time; the writer goes on
        self.assertEqual([bool(h) for *_, h in asked], [False, False, True, False, True, False, True, True, True])
        self.assertIn("Still short.", asked[5][0])                                 # what he found in the mended sentence is heard too
        self.assertNotIn("h9-9.k1.n1", asked[5][0])
        self.assertEqual(kept["vivaad_likha"]["h9-9.k1.k2"]["aur"], DOOSRA["aur"])      # the layer that stays off the page is kept beside it
        self.assertIn("soch-h9-9.json", asked[2][2])                               # and may not open what the writer thought
        self.assertNotIn("Why? -> Molecules", asked[2][0])
        got = kg.lagao(films["h9-9"]["baatein"], films["h9-9"]["gehra"], "h9-9")[0]
        self.assertEqual([bool(x.get("aur")) for x in got["kyun"]], [True, False])
        self.assertEqual(got["notes"][0]["kya"], "Band ketli garam hoti rahe to bhaap ka pressure badhta hai.")
        self.assertEqual(set(kept["pehli_nazar"]), {"h9-9.k1.k2", "h9-9.k1.n1"})
        # another day only what was not settled is asked
        again, asked2, _, _ = self._play([("gehra.json", {"kyun": {"h9-9.k1.k2": DOOSRA}}), ("gehra-jaanch.json", {"faisle": {"h9-9.k1.k2": sahi}})], films)
        self.assertEqual((again["kept"], again["calls"], again["gehre"]), (3, 2, 2))

    def test_the_readers_second_word_is_answered_and_the_layer_comes(self):
        # job bi8-b, 31 December 2026: the writer mended a KYUN of 11.6, the reader found one more thing in it, and the layer fell out unanswered
        sahi, mana = {"faisla": "sahi"}, lambda w: {"faisla": "kachcha", "kya": w}
        said, asked, films, kept = self._play([
            ("gehra.json", {"kyun": {"h9-9.k1.k1": ACHHA, "h9-9.k1.k2": DOOSRA}}), ("gehra-jaanch.json", {"faisle": {"h9-9.k1.k1": sahi, "h9-9.k1.k2": mana("One."), "h9-9.k1.g1": sahi, "h9-9.k1.n1": sahi}}),
            ("gehra-sudhaar.json", {"sudhaar": {"h9-9.k1.k2": {"baat": "Dhakkan hata, to rokne wali deewar hat gayi."}}}), ("gehra-jaanch.json", {"faisle": {"h9-9.k1.k2": mana("Two.")}}),
            ("gehra-sudhaar.json", {"sudhaar": {"h9-9.k1.k2": {"baat": "Dhakkan hata, to bhaap ko rokne wali satah hat gayi."}}}), ("gehra-jaanch.json", {"faisle": {"h9-9.k1.k2": sahi}})])
        self.assertEqual((said["gehre"], said["vivaad"], said["giraye"], "vivaad_likha" in kept), (2, [], 0, False))
        self.assertIn("rokne wali deewar hat gayi", asked[4][0])                     # he sees his own last words, not the first ones
        self.assertEqual(films["h9-9"]["gehra"]["h9-9.k1.k2"]["baat"], "Dhakkan hata, to bhaap ko rokne wali satah hat gayi.")

    def test_what_two_still_differ_on_a_third_signs_and_a_fourth_reads(self):
        # jobs bi9-b and bi9-c, 31 December 2026: the reader's exact sentence was in his "theek", and the layer was thrown away with it
        sahi, mana = {"faisla": "sahi"}, lambda w: {"faisla": "kachcha", "kya": w, "theek": "force ka ek hissa"}
        a = {**DOOSRA["aur"], "a": "Andar pressure bahar ki hawa se zyada hai. Zyada pressure ki taraf se zyada molecules nikalte hain, bahar se kam aate hain; farak hi bahaav hai."}
        rakhta = ("gehra-sudhaar.json", {"sudhaar": {"h9-9.k1.k2": {"jawab": "It is as the book says."}}})
        said, asked, films, kept = self._play([
            ("gehra.json", {"kyun": {"h9-9.k1.k1": ACHHA, "h9-9.k1.k2": DOOSRA}}), ("gehra-jaanch.json", {"faisle": {"h9-9.k1.k1": sahi, "h9-9.k1.k2": mana("One."), "h9-9.k1.g1": sahi, "h9-9.k1.n1": sahi}}),
            rakhta, ("gehra-jaanch.json", {"faisle": {"h9-9.k1.k2": mana("Two.")}}), rakhta, ("gehra-jaanch.json", {"faisle": {"h9-9.k1.k2": mana("Two.")}}),
            ("gehra-dastakhat.json", {"likha": {"h9-9.k1.k2": {"aur": a}}}), ("gehra-jaanch.json", {"faisle": {"h9-9.k1.k2": sahi}})])
        self.assertEqual((said["gehre"], said["vivaad"]), (2, []))
        self.assertIn("THE TEACHER (kachcha): Two. | force ka ek hissa", asked[6][0])
        self.assertIn("THE WRITER: It is as the book says.", asked[6][0])
        self.assertEqual(films["h9-9"]["gehra"]["h9-9.k1.k2"]["aur"], a)
        self.assertEqual(said["dastakhat"]["h9-9.k1.k2"]["ab"], "sahi")
        self.assertEqual(["gehra-dastakhat.json" in h for *_, h in asked[-2:]], [False, True])      # the last reader does not see who wrote it

    def test_a_reader_who_would_only_name_another_source_does_not_take_the_layer_away(self):
        """Job bi10-a, 1 January 2027: "Jawab aur gehra jawab dono sahi hain ... par source": the main KYUN of 11.6 part c lost its layer for the third time, over the name of a book."""
        sahi, thik = {"faisla": "sahi"}, "Halliday, Resnick and Walker, chapter: Kinetic Theory of Gases"
        for word in ({"faisla": "kachcha", "kya": "Both answers are right, but the text below does not say it.", "theek": f"source: {thik}"}, {"faisla": "sahi", "srot": thik}):
            said, asked, films, _ = self._play([("gehra.json", {"kyun": {"h9-9.k1.k1": ACHHA, "h9-9.k1.k2": DOOSRA}}), ("gehra-jaanch.json", {"faisle": {"h9-9.k1.k1": word, "h9-9.k1.k2": sahi, "h9-9.k1.g1": sahi, "h9-9.k1.n1": sahi}})])
            got = films["h9-9"]["gehra"]["h9-9.k1.k1"]
            self.assertEqual((said["gehre"], said["vivaad"], len(asked)), (2, [], 2))
            self.assertEqual((got["aur"], got["srot"], got["faisla"]), (ACHHA["aur"], thik, "sahi"))
        self.assertIn('"srot" names the standard book and chapter that does', asked[1][0])
        got, bad = kg.jaanch_parkho({"faisle": {"h9-9.k1.k1": {"faisla": "kachcha", "kya": "x", "theek": "Bhaap ka ek hissa; source: Halliday"}}}, cards()[:1])
        self.assertEqual((got["h9-9.k1.k1"]["faisla"], bad), ("kachcha", []))                                        # he would change a statement too: that is no matter of the source alone
        galat = kg.jaanch_parkho({"faisle": {"h9-9.k1.k1": {"faisla": "galat", "kya": "x", "theek": "source: Halliday"}}}, cards()[:1])[0]
        self.assertEqual(galat["h9-9.k1.k1"]["faisla"], "galat")
        course = "NEET + Class 9 Physics (NCERT), Chapter 9: Ketli aur Bhaap"
        self.assertEqual(kg.srot_lagao({"a": dict(ACHHA)}, {"a": {"faisla": "sahi", "srot": "NCERT Class 9 Physics, Ch 9 Ketli aur Bhaap"}}, course)["a"]["srot"], ACHHA["srot"])

    def test_a_wrong_thought_gets_what_makes_it_look_true(self):
        """Navin's chat with Meta AI, 1 January 2027: a wrong thought is half a truth; the tutor grants that half first."""
        films, sahi = deepcopy(FILMS), {"faisla": "sahi"}
        del films["h9-9"]["baatein"][0]["galat"][0]["lagta"]
        both = {"h9-9.k1.k1": ACHHA, "h9-9.k1.k2": DOOSRA}
        achha = "Ubalte waqt aankh ko hilta-uchhalta paani hi dikhta hai, bhaap nahi."
        said, asked, films, kept = self._play([
            ("gehra.json", {"kyun": both, "galat": {"h9-9.k1.g1": {"lagta": "Paani neeche rehta hai, upar bhaap hai."}}}), ("gehra.json", {"kyun": both, "galat": {"h9-9.k1.g1": {"lagta": achha}}}),
            ("gehra-jaanch.json", {"faisle": {i: sahi for i in ("h9-9.k1.k1", "h9-9.k1.k2", "h9-9.k1.g1", "h9-9.k1.n1")}})], films)
        self.assertIn("THE WRONG THOUGHTS (1):", asked[0][0])
        self.assertIn("gives the answer away", asked[1][0])                                  # that is the work of its "sach"
        self.assertIn(f"lagta: {achha}", asked[2][0])                                         # and the reader judges it too
        self.assertEqual(films["h9-9"]["gehra"]["h9-9.k1.g1"]["lagta"], achha)
        self.assertEqual(kg.lagao(films["h9-9"]["baatein"], films["h9-9"]["gehra"], "h9-9")[0]["galat"][0]["lagta"], achha)
        # what an older run held true of it is read again, once, for this line; with it, it is kept
        old = {"h9-9.k1.g1": {"pehle": "Paani neeche hi rehta hai; upar bhaap hai.", "faisla": "sahi"}}
        mine = kg.rows(films, TEXTS)
        self.assertEqual((kg.abhi(mine, old), list(kg.abhi(mine, {"h9-9.k1.g1": {**old["h9-9.k1.g1"], "lagta": achha}}))), ({}, ["h9-9.k1.g1"]))

    def test_with_nothing_to_say_it_of_it_is_not_asked(self):
        words = kg.poochho(cards(), "9.9 Ketli", "/w", BOOK)
        self.assertNotIn("WRONG THOUGHTS", words)
        self.assertNotIn("lagta", words)

    def test_what_code_lets_through_to_nobody_is_kept_with_why(self):
        chup = {**deepcopy(ACHHA), "q": "Dhakkan uchhalta hai."}
        said, asked, _, kept = self._play([("gehra.json", {"kyun": {"h9-9.k1.k1": chup, "h9-9.k1.k2": DOOSRA}})] * 3 + [("gehra-jaanch.json", {"faisle": {i: {"faisla": "sahi"} for i in ("h9-9.k1.k2", "h9-9.k1.g1", "h9-9.k1.n1")}})])
        self.assertEqual((said["calls"], said["gehre"], said["giraye"]), (4, 1, 1))
        self.assertEqual((kept["giraye"]["h9-9.k1.k1"]["likha"]["q"], "asks nothing" in kept["giraye"]["h9-9.k1.k1"]["kyun"][0]), ("Dhakkan uchhalta hai.", True))

    def test_a_line_said_in_two_costs_only_itself(self):
        old = ["Ek baat.", "Doosri baat, do tarah se.", "Teesri baat.", "Chauthi baat."]
        new = ["Ek baat.", "Doosri baat yahan yeh.", "Wahan ulti.", "Teesri baat!", "Chauthi baat."]
        self.assertEqual(vm_claude_tags.naye_ank(old, new), ({1: 1, 3: 4, 4: 5}, {2: 2}))
        self.assertEqual(vm_claude_tags.naye_ank(old, old[:1] + old[2:]), ({1: 1, 3: 2, 4: 3}, {2: 2}))      # a line taken out: what hung on it hangs on the next
        tags = {"lines": [{"n": n, "kriya": str(n)} for n in range(1, 5)]}
        thought = {"film": "h1", "lines": [{"n": n, "pal": [n]} for n in range(1, 5)], "baatein": [{"point": "k1", "kyun": [{"n": 4, "baat": "x"}], "galat": [{"n": 2, "soch": "y"}], "notes": [{"kya": "z"}]}]}
        t, s = vm_claude_tags.sarkao(tags, thought, old, new)
        self.assertEqual([(r["n"], r["kriya"]) for r in t["lines"]], [(1, "1"), (4, "3"), (5, "4")])
        self.assertEqual([(r["n"], r["pal"]) for r in s["lines"]], [(1, [1]), (4, [3]), (5, [4])])
        self.assertEqual((s["baatein"][0]["kyun"][0]["n"], s["baatein"][0]["galat"][0]["n"], s["baatein"][0]["notes"]), (5, 2, [{"kya": "z"}]))
        # and the slip of its world stands, with the wrong thought it names under its new number
        import vm_claude_parchi as stage
        lines = [f"Line {i} apni baat kehti hai." for i in range(10)]
        naye = lines[:2] + ["Line 2 ab yeh kehti hai.", "Aur yeh bhi."] + lines[3:]
        form = lambda n: {"h1": {"baatein": [{"point": "k1", "shart": "", "kyun": [], "galat": [{"n": n, "soch": "a", "sach": "b"}], "khel": {}}]}}
        slips = {"bane": ["k1"], "khel": [{"point": "k1", "galat": [{"n": 7, "band": "Kal"}], "hisse": 1}]}
        self.assertEqual(stage.rakhe(slips, form(7), {"h1": lines}, form(8), {"h1": naye}), {"k1": {"point": "k1", "galat": [{"n": 8, "band": "Kal"}], "hisse": 1}})
        self.assertEqual(stage.rakhe(slips, form(7), {"h1": lines}, form(8), {"h1": ["Kuch aur."] * 11}), {})

    def test_a_run_that_made_one_thing_anew_is_read_with_the_one_before_it(self):
        with tempfile.TemporaryDirectory() as tmp:
            old, new = Path(tmp, "vm-old"), Path(tmp, "vm-new")
            old.mkdir(), new.mkdir()
            (old / "shabd.json").write_text('{"a": 1}'), (old / "soch.json").write_text('{"b": 1}')
            (new / "soch.json").write_text('{"b": 2}'), (new / vm_studio.PICHHE).write_text(json.dumps({"run": "vm-old"}))
            self.assertEqual((vm_studio.read_json(str(new), "shabd.json"), vm_studio.read_json(str(new), "soch.json"), vm_studio.maybe_json(str(new), "nahi.json")), ({"a": 1}, {"b": 2}, None))
            (old / vm_studio.PICHHE).write_text(json.dumps({"run": "../../etc"}))
            self.assertEqual(vm_studio.pichhe(str(old)), "")               # only a run that lies beside it

    def test_it_is_read_through_as_many_runs_as_there_are(self):
        """Job bi10-d (1 January 2027): the film's world lay four runs back, and three were looked at."""
        with tempfile.TemporaryDirectory() as tmp:
            for i in range(7):
                Path(tmp, f"vm-{i}").mkdir()
                if i:
                    Path(tmp, f"vm-{i}", vm_studio.PICHHE).write_text(json.dumps({"run": f"vm-{i - 1}"}))
            Path(tmp, "vm-0", "khel-dhaara.json").write_text('{"here": 1}')
            self.assertEqual(vm_studio.read_json(str(Path(tmp, "vm-6")), "khel-dhaara.json"), {"here": 1})


if __name__ == "__main__":
    unittest.main()
