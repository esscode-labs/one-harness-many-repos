"""Lab 3: scenarios from data/fixtures/fleet/lab-03/ against the student's merge.py."""

from .vlib import run_scenarios


def check(d):
    run_scenarios(d, "merge.py", "lab-03")
