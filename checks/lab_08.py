"""Lab 8: scenarios from data/fixtures/fleet/lab-08/ against the student's waves.py."""

from .vlib import run_scenarios


def check(d):
    run_scenarios(d, "waves.py", "lab-08")
