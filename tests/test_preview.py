"""Run from the repository root with python -m unittest discover -s tests."""
import contextlib
import io
import json
from pathlib import Path
import runpy
import unittest

ROOT = Path(__file__).resolve().parents[1]
plan = runpy.run_path(str(ROOT / "skills/screenmint-capture/scripts/plan.py"))["plan"]


class PreviewTest(unittest.TestCase):
    def test_requests_match_the_gallery(self):
        samples = json.loads((ROOT / "recipes.json").read_text(encoding="utf-8"))
        demo = plan(["--demo"])
        self.assertFalse(demo["executed"])
        self.assertEqual(demo["freshCredits"], 6)
        self.assertEqual(demo["lowestMonthlyPlan"]["creditsLeft"], 94)
        groups = demo["requests"] + plan(["--smooth", "1x12"])["requests"]
        self.assertEqual(len(groups), 5)
        for item in groups:
            self.assertEqual(item["exampleBody"], samples[item["format"]])
            self.assertEqual(item["method"], "POST")
            self.assertTrue(item["url"].startswith("https://api.screenmint.dev/v1/"))

    def test_mixed_workload(self):
        quote = plan("--screenshots 300 --pdfs 12 --cards 6 --video 8x5 --smooth 2x12".split())
        self.assertEqual(quote["freshCredits"], 354)
        self.assertEqual(quote["lowestMonthlyPlan"],
                         {"name": "Starter", "monthlyUsd": 10, "creditsLeft": 1646})
        # Round up for each clip, including repeated groups.
        self.assertEqual(plan("--video 2x3 --video 1x1".split())["freshCredits"], 5)

    def test_plan_thresholds_and_duration(self):
        for args, expected in [("--video 33x5", "Free"), ("--video 34x5", "Starter"),
                               ("--video 1x6", "Starter"), ("--smooth 1x1", "Starter"),
                               ("--video 1x30", "Starter"), ("--video 1x31", "Pro"),
                               ("--cards 2000", "Starter"), ("--pdfs 2001", "Pro"),
                               ("--screenshots 20000", "Pro")]:
            with self.subTest(args=args):
                self.assertEqual(plan(args.split())["lowestMonthlyPlan"]["name"], expected)
        self.assertTrue(plan(["--video", "1x31"])["requests"][0]["exampleBody"]["async"])
        self.assertIsNone(plan(["--pdfs", "20001"])["lowestMonthlyPlan"])

    def test_reject_invalid_inputs(self):
        for args in ("", "--demo --cards 5", "--video 1x61", "--video 0x2", "--smooth 1x0",
                     "--pdfs -1", "--cards 0", "--screenshots 1000001", "--video 5", "--send"):
            with self.subTest(args=args), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as failure:
                    plan(args.split())
                self.assertEqual(failure.exception.code, 2)
