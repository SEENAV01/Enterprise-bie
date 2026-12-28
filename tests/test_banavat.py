"""What a thing is made of, laid on the pictures BIE made and its eye read (28 December 2026). Astra's tenth task caught none of
1,260 mistakes that were written the same in both places: data cannot prove itself, so a picture is asked."""
import copy
import itertools
import json
import unittest
from pathlib import Path

from bie.brain.saancha import banavat as bn

F = json.loads((Path(__file__).parent / "fixtures" / "banavat" / "thylakoid.json").read_text(encoding="utf-8"))   # real maps of BIE's film runs
B, WORLDS = F["banavat"], F["worlds"]
WAY = bn.disha(B, WORLDS)
DIL = {"schema": "bie.banavat/1", "cheez": "Dil", "kahan_se": "Chapter 15, Figure 15.2", "nazar": "saamne",
       "hisse": [{"naam": "Right atrium", "kaam": "Sharir ka khoon yahan aata hai."}, {"naam": "Tricuspid valve", "kaam": "Khoon ko wapas nahi jaane deta."}, {"naam": "Right ventricle", "kaam": "Phephdon ko bhejta hai."},
                 {"naam": "Left atrium", "kaam": "Phephdon ka khoon yahan aata hai."}, {"naam": "Left ventricle", "kaam": "Poore sharir ko bhejta hai."}, {"naam": "Septum", "kaam": "Dono taraf ko alag rakhta hai."}],
       "deewar": [{"hissa": "Septum", "ek": ["Right atrium", "Right ventricle"], "doosri": ["Left atrium", "Left ventricle"]}],
       "kram": [{"naam": "khoon ka raasta", "hisse": ["Right atrium", "Tricuspid valve", "Right ventricle"]}], "daayan": ["Right atrium", "Right ventricle"], "baayan": ["Left atrium", "Left ventricle"]}
AT = {"Right atrium": [35, 30], "Tricuspid valve": [37, 45], "Right ventricle": [40, 65], "Left atrium": [62, 30], "Left ventricle": [60, 65], "Septum": [50, 52]}


def palto(world, a, b):
    """The same picture with two parts' names changed over: what a wrong label is."""
    w, T = copy.deepcopy(world), bn.tasveer(world, B)
    for field in ("at", "areas"):
        put = {}
        for p, q in ((a, b), (b, a)):
            for n in T[p]["naam"]:
                got = (w.get(field) or {}).pop(n, None)
                if got is not None:
                    put.setdefault(T[q]["naam"][0], got)
        w.setdefault(field, {}).update(put)
    return w


class TheForm(unittest.TestCase):
    def test_a_form_that_can_be_read_has_nothing_to_say(self):
        self.assertEqual((bn.jaanch(B), bn.jaanch(DIL)), ([], []))

    def test_each_break_is_said_with_its_place(self):
        for change, word in ((lambda d: d["hisse"][0].update(andar="Pet"), "andar"), (lambda d: d["deewar"][0]["ek"].append("Left atrium"), "two places"), (lambda d: d["kram"][0]["hisse"].append("Pet"), "not one of the parts"),
                             (lambda d: d.pop("nazar"), "nazar"), (lambda d: d["baayan"].append("Right atrium"), "on the right and on the left"), (lambda d: d["hisse"][1].update(aur=["right atrium"]), "name of both"),
                             (lambda d: d["hisse"][1].update(kitne=0), "kitne"), (lambda d: d.pop("kahan_se"), "kahan_se"), (lambda d: d.update(rang="laal"), "no such field"), (lambda d: d.update(hisse=[]), "hisse"),
                             (lambda d: (d["hisse"][0].update(andar="Septum"), d["hisse"][5].update(andar="Right atrium")), "goes round")):
            d = copy.deepcopy(DIL)
            change(d)
            self.assertTrue(any(word in x for x in bn.jaanch(d)), (word, bn.jaanch(d)))
        for junk in (None, [], {}, {"schema": bn.SCHEMA, "hisse": "x"}, {"schema": bn.SCHEMA, "hisse": [{}], "deewar": [3]}):
            self.assertTrue(bn.jaanch(junk))


class OnRealPictures(unittest.TestCase):
    def test_true_pictures_are_not_blamed(self):
        self.assertEqual(WAY, {"Thylakoid membrane": 90})                                   # the stroma is over the membrane in this film's pictures
        blamed = [(w["run"], w["picture"]) for w in WORLDS if bn.milao(B, w, WAY)["galat"]]
        self.assertGreater(len(WORLDS), 10)
        self.assertGreater(sum(bn.milao(B, w, WAY)["dekha"] for w in WORLDS), 90)
        self.assertEqual(blamed, [], "a true picture was blamed")

    def test_the_two_sides_changed_over_are_always_seen(self):
        for w in WORLDS:
            T = bn.tasveer(w, B)
            if "Stroma" in T and "Lumen" in T and w["picture"] not in ("balti", "balti-gubbara"):
                self.assertTrue(bn.milao(B, palto(w, "Stroma", "Lumen"), WAY)["galat"], w["picture"])

    def test_two_labels_changed_over_are_caught_more_often_than_not(self):
        side = {n: s for d in B["deewar"] for s in ("ek", "doosri", "aarpaar") for n in d[s]}
        hit = [bool(bn.milao(B, palto(w, a, b), WAY)["galat"]) for w in WORLDS for a, b in itertools.combinations(sorted(bn.tasveer(w, B)), 2) if side.get(a) != side.get(b)]
        self.assertGreater(len(hit), 150)
        self.assertGreater(sum(hit) / len(hit), 0.55)

    def test_a_structure_that_is_wrong_in_itself_is_told_by_the_pictures(self):
        # the plastocyanin put in the stroma, the way a writer who believes it would put it: the form alone cannot know
        for change in (lambda d: (d["deewar"][0]["doosri"].remove("PC"), d["deewar"][0]["ek"].append("PC")), lambda d: d["deewar"][0].update(ek=B["deewar"][0]["doosri"], doosri=B["deewar"][0]["ek"]),
                       lambda d: d["kram"][0].update(hisse=["PQ", "PS II", "Cytochrome b6f", "PC", "PS I", "Fd", "FNR"])):
            d = copy.deepcopy(B)
            change(d)
            self.assertEqual(bn.jaanch(d), [])
            self.assertTrue(any(bn.milao(d, w, WAY)["galat"] for w in WORLDS))

    def test_a_name_the_structure_does_not_know_is_told_and_not_judged(self):
        got = bn.milao(B, {"at": {"Stroma": [50, 10], "Robot": [50, 50]}})
        self.assertEqual((got["dekha"], got["galat"], got["naye"]), (0, [], ["Robot"]))


class InTheStages(unittest.TestCase):
    MEM = {"naam": "Thylakoid", "scale": "anu", "misaal_ka_mel": "", "jagahen": ["stroma (upar)", "thylakoid membrane", "lumen (neeche)", "PS II: paani wala hissa"]}
    PATTA = {"naam": "Patte ka kata tukda", "scale": "sharir", "misaal_ka_mel": "", "jagahen": ["upar ki parat", "beech ke cell", "andar ki hawa wali jagah", "neeche ki parat"]}

    def test_the_shelf_can_be_read_and_knows_a_place_by_its_name_with_or_without_brackets(self):
        self.assertEqual([p for b in bn.ghar() for p in bn.jaanch(b)], [])
        self.assertEqual([b["cheez"] for b in bn.jaante(bn.ghar(), self.MEM["jagahen"])], ["Thylakoid membrane"])
        self.assertEqual(bn.jaante(bn.ghar(), ["Stroma", "Graph"]), [])

    def test_a_writer_answers_what_is_made_of_what_or_why_nothing_is(self):
        self.assertIn("banavat", bn.heading_problems(None, [])[0])
        self.assertIn("nahi", bn.heading_problems({"banavat": []}, [])[0])
        self.assertEqual(bn.heading_problems({"banavat": [], "nahi": "sadak ki baat hai"}, [{"naam": "Sadak", "scale": "roz", "jagahen": ["a", "b", "c", "deewar", "andar"]}]), [])
        self.assertEqual(bn.heading_problems({"banavat": [], "nahi": "x"}, [self.MEM]), [])                          # the shelf speaks of it
        said = bn.heading_problems({"banavat": [], "nahi": "x"}, [self.PATTA])
        self.assertEqual(len(said), 1)
        self.assertIn("Patte ka kata tukda", said[0])
        leaf = {"schema": bn.SCHEMA, "cheez": "Patta", "kahan_se": "Chapter 6, Figure 6.8", "hisse": [{"naam": "Upper epidermis", "aur": ["upar ki parat"]}, {"naam": "Mesophyll", "aur": ["beech ke cell"]}, {"naam": "Lower epidermis", "aur": ["neeche ki parat"]}],
                "kram": [{"naam": "upar se neeche", "hisse": ["Upper epidermis", "Mesophyll", "Lower epidermis"]}]}
        self.assertEqual(bn.heading_problems({"banavat": [leaf]}, [self.PATTA]), [])
        self.assertIn("no structure", bn.heading_problems({"banavat": [{k: v for k, v in leaf.items() if k != "kram"}]}, [])[0])
        self.assertIn("holds this one already", bn.heading_problems({"banavat": [B]}, [])[0])
        self.assertEqual([b["cheez"] for b in bn.mere({"banavat": [leaf, {"junk": 1}]}, [self.PATTA, self.MEM])], ["Patta", "Thylakoid membrane"])
        self.assertEqual(bn.mere(None, [dict(self.MEM, misaal_ka_mel="membrane = deewar")]), [])                      # an example's world asks for none

    def test_a_films_pictures_are_held_to_it_and_a_doubt_says_where_to_look(self):
        maps = {"worlds": {f"{i} {w['picture']}": w for i, w in enumerate(WORLDS)}}
        got = bn.film(maps, bn.ghar())
        self.assertGreater(got["dekha"], 90)
        self.assertEqual(got["shak"], [], "a true picture was doubted")
        name, w = next((n, w) for n, w in maps["worlds"].items() if {"Stroma", "Lumen"} <= set(bn.tasveer(w, B)))
        maps["worlds"][name] = palto(w, "Stroma", "Lumen")
        doubt = bn.film(maps, bn.ghar())["shak"]
        self.assertEqual([d["duniya"] for d in doubt], [name])
        self.assertIn(w["picture"], bn.kahiye(doubt[0]))
        self.assertEqual(bn.film(maps, bn.ghar(), [name])["shak"], [])                                             # an example's world is left alone
        for junk in (None, {}, {"worlds": {"x": 3, "y": {"at": {"Stroma": [], "Lumen": "a", "PQ": [1]}}}}):
            self.assertEqual(bn.film(junk, bn.ghar())["shak"], [])

    def test_a_skin_seen_near_holds_nothing(self):
        # 28 December 2026: a close look at a mitochondrion's edge shows a strip of the outer membrane, and the matrix is not inside the strip
        near = {"at": {"Bahari membrane": [50, 12], "Intermembrane space": [50, 25], "Andar wali membrane": [50, 40], "Matrix": [50, 75]},
                "areas": {"Bahari membrane": {"box": [2, 8, 98, 16]}}}
        self.assertEqual(bn.film({"worlds": {"paas se": near}}, bn.ghar())["shak"], [])

    def test_the_structure_in_words(self):
        self.assertIn("Septum is a wall: on one side Right atrium, Right ventricle", bn.bolo(DIL))
        self.assertIn("seen from the front: Right atrium, Right ventricle on the left of the picture", bn.bolo(DIL))


class RightAndLeft(unittest.TestCase):
    def test_a_hearts_right_is_on_the_readers_left(self):
        self.assertEqual(bn.milao(DIL, {"at": AT})["galat"], [])
        flipped = {n: [100 - x, y] for n, (x, y) in AT.items()}
        said = bn.milao(DIL, {"at": flipped})["galat"]
        self.assertEqual({g["rishta"] for g in said}, {"daayan-baayan"})                    # a heart turned over is a wrong heart
        self.assertEqual(bn.milao({**DIL, "nazar": "peeche"}, {"at": flipped})["galat"], [])
        self.assertIn("right", said[0]["kya"])

    def test_the_valve_out_of_its_way_is_named_first(self):
        got = bn.milao(DIL, {"at": {**AT, "Tricuspid valve": [40, 90]}})["galat"]
        self.assertIn("Tricuspid valve", bn.shak(got)[:2])


class Questions(unittest.TestCase):
    def test_they_come_from_the_data_with_a_reason_for_each_wrong_answer(self):
        got = bn.sawaal(DIL)
        nxt = next(q for q in got if q["tarah"] == "agla" and q["poocho"] == "Right atrium")
        self.assertEqual((nxt["jawab"], nxt["galat"]), (["Tricuspid valve"], {"Right ventricle": "yeh aur aage hai"}))
        with_it = next(q for q in got if q["tarah"] == "saath" and q["poocho"] == "Left atrium")
        self.assertEqual((with_it["jawab"], sorted(with_it["galat"])), (["Left ventricle"], ["Right atrium", "Right ventricle"]))
        self.assertEqual({q["poocho"] for q in bn.sawaal(DIL, dikhe=["Septum"])}, {"Septum"})


if __name__ == "__main__":
    unittest.main()
