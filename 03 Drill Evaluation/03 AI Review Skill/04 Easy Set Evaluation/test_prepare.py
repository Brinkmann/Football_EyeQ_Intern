"""Test packet integrity and separation without requesting any reviews."""
import csv
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import prepare


def read_csv(path):
    with path.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


class PacketTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.run_path = Path(tmp.name) / "run"
        prepare.prepare(self.run_path)
        self.manifest = read_csv(self.run_path / "Operator/Manifest.csv")

    def test_matched_inputs(self):
        self.assertEqual(len(self.manifest), 20)
        self.assertEqual(len({r["Report"] for r in self.manifest}), 20)
        first, second = self.manifest[:10], self.manifest[10:]
        self.assertCountEqual([r["Drill"] for r in first], [p.stem for p in prepare.DRILLS])
        prefix = prepare.PROMPT.read_bytes().rstrip() + b"\n\n"
        for a, b in zip(first, second):
            self.assertEqual(a["Drill"], b["Drill"])
            self.assertEqual([a["Condition"], b["Condition"]], prepare.CONDITIONS)
            original = (prepare.DRAFTS / (a["Drill"] + ".md")).read_bytes()
            for row, extra in [(a, b""), (b, prepare.criteria())]:
                message = (self.run_path / row["Condition"] / row["Task"]).read_bytes()
                self.assertEqual(prepare.digest(message), row["Task SHA256"])
                self.assertEqual(message, prefix + extra + b"## Submitted drill\n\n" + original)
                self.assertEqual(message.count(b"**DRILL NAME:**"), 1)
                for excluded in (b"PC-1", b"Ground Truth", b"Easy Set", b"Full/Partial", b"Publication criteria"):
                    self.assertNotIn(excluded, message)

    def test_scoring_is_separate_and_blank(self):
        scores = self.run_path / "Scoring"
        decisions = read_csv(scores / "Decisions.csv")
        matches = read_csv(scores / "Matches.csv")
        self.assertEqual(len(decisions), 20)
        self.assertFalse(any(r["Verdict"] or "Condition" in r for r in decisions))
        self.assertFalse(any(r["Match"] or r["Repair"] or "Condition" in r for r in matches))
        self.assertFalse(any((self.run_path / "Reports").iterdir()))
        for block in prepare.CONDITIONS:
            codes = {r["Report"] for r in self.manifest if r["Condition"] == block}
            counts = Counter(r["Report"] for r in matches if r["Report"] in codes)
            self.assertEqual(sorted(counts.get(c, 0) for c in codes), [0, 0, 0, 1, 1, 1, 1, 1, 2, 3])
            self.assertCountEqual([r["Target"] for r in matches if r["Report"] in codes],
                                  ["PC-102", "PC-103", "PC-104", "PC-107", "PC-108",
                                   "PC-109a", "PC-109b", "PC-110a", "PC-110b", "PC-110c"])

    def test_stop_on_drift_or_reuse(self):
        with self.assertRaises(FileExistsError):
            prepare.prepare(self.run_path)
        with patch.object(prepare, "snapshot", return_value="changed"):
            with self.assertRaises(ValueError):
                prepare.prepare(self.run_path.parent / "second")
        self.assertFalse((self.run_path.parent / "second").exists())


if __name__ == "__main__":
    unittest.main()
