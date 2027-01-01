"""Lab 5: scenarios from data/fixtures/fleet/lab-05/ against the student's drift.py."""

from .vlib import run_scenarios


def check(d):
    run_scenarios(d, "drift.py", "lab-05")
