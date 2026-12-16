"""Check the zero-token swarm plan helper with synthetic inputs."""

import json
import subprocess
import sys
import unittest
from pathlib import Path

CLI = Path(__file__).resolve().parents[1] / "scripts/swarm_plan.py"


def run_plan(*args):
    return subprocess.run(
        [sys.executable, str(CLI), *args],
        capture_output=True,
        text=True,
        check=False,
    )


class SwarmPlan(unittest.TestCase):
    def test_zerg_baseline_and_cap(self):
        result = run_plan("zerg", "--baseline", "3", "--cap", "8", "--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        plan = json.loads(result.stdout)
        self.assertEqual(plan["target_workers"], 30)
        self.assertEqual(plan["admitted_workers"], 30)
        self.assertEqual(plan["first_wave_active"], 8)
        self.assertEqual(plan["queued_after_cap"], 22)
        self.assertEqual(plan["estimated_waves"], 4)
        self.assertEqual(plan["labels"], ["throttled"])
        self.assertEqual(plan["shortfall"], 0)

    def test_superzerg_budget_shortfall(self):
        result = run_plan(
            "superzerg", "--groups", "4", "--roles", "3",
            "--cap", "8", "--max-starts", "10", "--json",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        plan = json.loads(result.stdout)
        self.assertEqual(plan["target_workers"], 12)
        self.assertEqual(plan["admitted_workers"], 10)
        self.assertEqual(plan["shortfall"], 2)
        self.assertEqual(plan["first_wave_active"], 8)
        self.assertEqual(plan["queued_after_cap"], 2)
        self.assertEqual(plan["estimated_waves"], 2)
        self.assertEqual(plan["labels"], ["throttled", "incomplete"])

    def test_unknown_cap_is_honest(self):
        result = run_plan("swarm", "--roles", "3", "--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        plan = json.loads(result.stdout)
        self.assertEqual(plan["target_workers"], 3)
        self.assertIsNone(plan["active_cap"])
        self.assertIsNone(plan["first_wave_active"])
        self.assertIsNone(plan["estimated_waves"])
        self.assertEqual(plan["labels"], ["unknown"])
        self.assertIn("ramp to 6", plan["ramp_fallback"])

    def test_zero_budget_is_blocked(self):
        result = run_plan("zerg", "--baseline", "2", "--max-starts", "0", "--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        plan = json.loads(result.stdout)
        self.assertEqual(plan["target_workers"], 20)
        self.assertEqual(plan["admitted_workers"], 0)
        self.assertEqual(plan["shortfall"], 20)
        self.assertIn("incomplete", plan["labels"])

    def test_text_output_is_compact(self):
        result = run_plan("zerg", "--baseline", "2", "--cap", "3")
        self.assertEqual(result.returncode, 0, result.stderr)
        line = result.stdout.strip()
        self.assertIn("target 20", line)
        self.assertIn("active cap 3", line)
        self.assertIn("waves 7", line)
        self.assertIn("throttled", line)

    def test_invalid_plans(self):
        cases = [
            ("zerg", "--baseline", "1"),
            ("zerg", "--groups", "0"),
            ("zerg", "--cap", "0"),
            ("zerg", "--max-starts", "-1"),
        ]
        for args in cases:
            with self.subTest(args=args):
                self.assertEqual(run_plan(*args).returncode, 2)


if __name__ == "__main__":
    unittest.main()
