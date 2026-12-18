"""The writer's claims per line (bie/brain/daave.py): approach B of the three-approach experiment."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

from bie.brain import daave, gyaan, sawaal  # noqa: E402

LINE = "Mitochondria mein ATP synthase se H⁺ intermembrane space se matrix tak aate hain."
WRONG = "Mitochondria mein ATP synthase se H⁺ matrix se intermembrane space tak aate hain."
MOVE = {"relation": "move", "thing": "protons", "frm": "intermembrane space", "to": "matrix", "agent": "ATP synthase",
        "book": "b1"}


class Daave(unittest.TestCase):
    def test_names_become_the_readers_ids(self):
        c = daave.claim(MOVE)
        self.assertEqual((c["thing"], c["frm"], c["to"], c["agent"]), ("h_plus", "ims", "matrix", "atp_synthase"))
        self.assertEqual(daave.claim(dict(MOVE, agent="plastoquinone"))["agent"], "pump")
        c = daave.claim({"relation": "compare", "quantity": "H⁺", "place": "matrix", "other": "intermembrane space",
                         "direction": "fewer"})
        self.assertEqual((c["quantity"], c["direction"]), ("h_plus", -1))
        c = daave.claim({"relation": "count", "value": "do", "counted": "membranes", "per": "mitochondrion"})
        self.assertEqual((c["value"], c["what"], c["right"]), (2.0, "mitochondrial membranes", 2))

    def test_a_true_claim_the_line_says_is_approved(self):
        self.assertEqual(daave.verdict(LINE, [MOVE]), "approve")

    def test_a_wrong_line_is_flagged_whether_the_writer_copies_it_or_quietly_corrects_it(self):
        self.assertEqual(daave.verdict(WRONG, [dict(MOVE, frm="matrix", to="intermembrane space")]), "flag")  # copied
        got = daave.outcomes(WRONG, [MOVE])                                                                # corrected
        self.assertEqual((got[0]["truth"], got[0]["faithful"]), (gyaan.SUPPORTED, False))
        self.assertEqual(daave.verdict(WRONG, [MOVE]), "flag")

    def test_the_writers_doubt_is_a_flag_and_an_unreadable_claim_stays_open(self):
        self.assertEqual(daave.verdict(LINE, [dict(MOVE, shak="kitab ulta kehti hai")]), "flag")
        self.assertEqual(daave.verdict("Plastoquinone membrane mein ghoomta hai.",
                                       [{"relation": "other", "says": "PQ membrane mein ghoomta hai"}]), "unresolved")
        self.assertEqual(daave.verdict(LINE, []), "silent")
        self.assertEqual(daave.verdict("Kuch bhi.", [dict(MOVE, frm="balti")]), "unresolved")   # not a known place

    def test_a_negated_charge_is_read_as_its_opposite_sign_by_the_judge(self):
        got = daave.outcomes("Proton par negative charge nahi hota.",
                             [{"relation": "charge", "thing": "proton", "value": "negative", "negated": True}])
        self.assertEqual(got[0]["truth"], gyaan.SUPPORTED)

    def test_the_form_is_checked_with_the_chhaya_and_stays_optional(self):
        self.assertEqual(daave.problems(None), [])
        self.assertEqual(daave.problems([{"relation": "move", "thing": "H⁺"}]), ["daava 1 (move): frm, to empty"])
        self.assertEqual(daave.problems([dict(MOVE, book="b9")], {"b1"}),
                         ["daava 1: book 'b9' is not an item this heading teaches"])
        self.assertIn("daave", [f["khana"] for f in sawaal.load()["line"]])


if __name__ == "__main__":
    unittest.main()
