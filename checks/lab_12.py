"""Lab 12: scenarios from data/fixtures/fleet/lab-12/ against the student's onboard.py."""

from .vlib import run_scenarios


def check(d):
    run_scenarios(d, "onboard.py", "lab-12")
