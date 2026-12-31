"""Said to happen, seen to happen (bie/brain/bola_hua.py): a stage of molecules read against the voice by code, as it was read by eye on 31 December 2026. The rows are written here by hand: a gas and an acid of our own."""
import unittest

from bie.brain import bola_hua as bh

ACID, GAS, WHOLE = ({"samooh": {"COOH": [["a"]]}}, {"samooh": {}}, {"samooh": {"COOH": [["a"]], "phosphate": [["b"]]}})
SCENES = [{"anu": [GAS]}, {"anu": [ACID, ACID]}]


def row(n, *kya, tak=0, **more):
    return {"n": n, "se": 0, "chaal": [{"kya": k, "tak": tak} for k in kya], "pal": [], **more}


def jod(text, *kya, enz=None, **more):
    return bh.chup_jod({"rows": [row(1, *kya, **more)], "scenes": SCENES, "enz": enz}, [{"text": text}])


def anu(text, b=None, saath=(), pal=(), phir=()):
    return bh.chup_anu({"rows": [{"n": 1, "a": 0, "b": b, "saath": list(saath), "pal": list(pal), "phir": list(phir)}], "anu": [GAS, WHOLE]}, [{"text": text}])


class WhereMoleculesJoinAndBreak(unittest.TestCase):
    def test_what_is_told_has_to_happen(self):
        self.assertIn("nothing is seen to join", jod("Yahin gas ka carbon jud jaata hai.")[0])
        self.assertIn("nothing is seen to break", jod("Phir woh do hisson mein toot jaata hai.")[0])
        self.assertIn("not seen at work", jod("Enzyme khud nahi badalta.", enz={"naam": "Jodase"})[0])
        self.assertEqual([jod("Yahin gas ka carbon jud jaata hai.", "badlo", "jod"), jod("Phir woh toot jaata hai.", "tod"), jod("Enzyme khud nahi badalta.", "badlo", "jod", enz={"naam": "Jodase"})], [[], [], []])

    def test_what_only_stands_so_or_is_asked_or_denied_need_not(self):
        for said in ("Isme teen gas judi hain.", "Kya yahan koi judta hai?", "Tikau yaani jo turant na toote.", "Bina enzyme ke yeh nahi judta.", "Ab iska naam todo."):
            self.assertEqual(jod(said), [], said)

    def test_a_group_that_is_named_is_there_and_not_for_its_enzymes_name(self):
        self.assertIn("nothing that stands there has it", jod("Ab COOH group dekho.")[0])
        self.assertEqual((jod("Ab COOH group dekho.", "badlo", tak=1), jod("Yeh kaam RuBP carboxylase ka hai.")), ([], []))

    def test_where_each_is_from_is_shown(self):
        said = "Ek ka COOH gas se aata hai; doosre ka COOH purane carbon se banta hai."
        self.assertIn("where each COOH is from", jod(said, "badlo", tak=1)[0])
        self.assertEqual(jod(said, "badlo", tak=1, pal=[{"samooh": [["COOH ← gas", ["a"]]]}]), [])


class WhereOneMoleculeStands(unittest.TestCase):
    def test_it_changes_when_that_is_said(self):
        self.assertIn("stays as it is", anu("Doosra phosphate ATP hi jodta hai.", b=None, phir=[[0, "phosphate"]])[0])
        self.assertEqual(anu("Doosra phosphate ATP hi jodta hai.", b=1, phir=[[0, "phosphate"]]), [])
        self.assertEqual(anu("Electron milne ko reduction kehte hain."), [])                 # an electron joins nothing

    def test_a_group_is_lit_when_it_is_named(self):
        self.assertIn("it is not lit", anu("Iska phosphate teesre carbon par hai.", b=1)[0])
        self.assertEqual(anu("Iska phosphate teesre carbon par hai.", b=1, pal=[{"jalao": ["phosphate"]}]), [])


if __name__ == "__main__":
    unittest.main()
