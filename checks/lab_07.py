"""Lab 7: scenarios from data/fixtures/fleet/lab-07/ against the student's versions.py."""

from .vlib import run_scenarios


def check(d):
    run_scenarios(d, "versions.py", "lab-07")
