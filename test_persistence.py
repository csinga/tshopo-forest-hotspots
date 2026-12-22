import json
from pathlib import Path
import unittest

import persistence as model


class TestAnalysis(unittest.TestCase):
    def setUp(self):
        self.sample = json.loads(Path(__file__).with_name('example.json').read_text(encoding="utf-8"))

    def test_example(self):
        self.assertEqual(model.analyze(self.sample), json.loads(Path(__file__).with_name("result.json").read_text()))

    def test_run(self):
        r = model.analyze(self.sample)
        self.assertEqual(r[0]["current_run"],2)
        self.assertEqual(r[1]["status"],"recent")

    def test_gap(self):
        self.sample["annual_pct"]["A"][-2] = None
        self.assertEqual(model.analyze(self.sample)[0]["status"],"uncertain")


if __name__ == "__main__":
    unittest.main()
