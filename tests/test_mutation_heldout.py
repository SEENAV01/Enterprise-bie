"""The frozen-checker mutation test (tools/mutation_heldout.py; Navin, 17 December 2026, 12:15): the checks are frozen
by SHA-256, the held-out mistakes are data that apply exactly once to a locked film, the originals are never touched,
and the first run's numbers are kept."""
import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

import film_mutation as fm  # noqa: E402
import mutation_heldout as mh  # noqa: E402


class HeldoutMistakes(unittest.TestCase):
    def test_every_mistake_is_whole_and_applies_exactly_once_to_a_locked_film(self):
        data = mh.load_mistakes()
        self.assertGreaterEqual(len(data["mistakes"]), 40)
        fam = {f: sum(1 for m in data["mistakes"] if m["family"] == f) for f in mh.FAMILIES}
        self.assertTrue(fam["unseen"] >= 20 and fam["seen"] >= 5 and fam["neutral"] >= 10, fam)
        unseen_kinds = {m["kind"] for m in data["mistakes"] if m["family"] == "unseen"}
        self.assertFalse(unseen_kinds & set(fm.KINDS), "an 'unseen' mistake is one of film_mutation's kinds")
        films = mh._films()
        cache = {}
        for m in data["mistakes"]:
            if m["film"] not in cache:
                kept = fm.load(films[m["film"]])
                cache[m["film"]] = (kept, fm.prepare(kept), copy.deepcopy(kept["film"]))
            kept, ctx, original = cache[m["film"]]
            film, ctx2 = mh.apply(kept, ctx, m)
            self.assertNotEqual(film, kept["film"], m["id"])
            self.assertEqual(kept["film"], original, "the original film changed")
            lines = [t["roman"] for t in ctx2["question"]["teacher_lines"]]
            self.assertTrue(any(m["replace"] in x for x in lines), f"{m['id']}: the script's line was not changed too")

    def test_a_broken_mistake_is_refused(self):
        for bad in ({"schema": "x"}, {"schema": "bie.heldout-mistakes/1", "mistakes": [{"id": "a"}]},
                    {"schema": "bie.heldout-mistakes/1", "mistakes": [dict(id="a", film="f", at="0.0", find="x",
                                                                           replace="x", family="seen", kind="k")]}):
            with self.subTest(bad=bad), self.assertRaises(mh.HeldoutError):
                path = Path(self.id().replace(".", "_") + ".json")
                try:
                    path.write_text(json.dumps(bad), encoding="utf-8")
                    mh.load_mistakes(path)
                finally:
                    path.unlink(missing_ok=True)
        kept = fm.load(mh._films()["k18-1163b"])
        with self.assertRaises(mh.HeldoutError):
            mh.apply(kept, fm.prepare(kept), dict(id="x", at="0.0", find="not in this line", replace="y"))


class FrozenChecks(unittest.TestCase):
    def test_the_checks_are_frozen_and_a_change_is_named(self):
        frozen = json.loads((mh.HERE / "FROZEN.json").read_text(encoding="utf-8"))
        self.assertEqual(sorted(frozen["checks"]), sorted(mh.CHECKS))
        now = mh.frozen_state()
        self.assertEqual(mh.check_frozen(now, {"checks": now}), [])
        moved = dict(now, **{"bie/brain/sach.py": "0" * 64})
        self.assertEqual(mh.check_frozen(moved, {"checks": now}), ["bie/brain/sach.py"])
        self.assertEqual(mh.check_frozen(now, {}), list(mh.CHECKS))      # no freeze: nothing counts as frozen

    def test_the_first_run_is_kept_with_its_numbers(self):
        rep = json.loads((mh.HERE / "report-run1.json").read_text(encoding="utf-8"))
        self.assertTrue(rep["frozen"])
        self.assertEqual(rep["families"], {"unseen": {"made": 24, "flagged": 5}, "seen": {"made": 6, "flagged": 5},
                                           "neutral": {"made": 10, "flagged": 0}})
        mistakes = mh.load_mistakes()
        self.assertEqual(rep["mistakes_sha256"], mh.run.__globals__["hashlib"].sha256(
            json.dumps(mistakes, sort_keys=True, ensure_ascii=False).encode()).hexdigest())

    def test_a_small_run_scores_a_seen_mistake_and_a_neutral_one(self):
        data = mh.load_mistakes()
        pick = [m for m in data["mistakes"] if m["id"] in ("b2-1163d-26", "b2-1163d-32")]
        rep = mh.run(dict(data, mistakes=pick), json.loads((mh.HERE / "FROZEN.json").read_text(encoding="utf-8")))
        by = {r["id"]: r["flagged"] for r in rep["rows"]}
        self.assertEqual(by, {"b2-1163d-26": True, "b2-1163d-32": False})


if __name__ == "__main__":
    unittest.main()
