"""Lab 9: scenarios from data/fixtures/fleet/lab-09/ against the student's rollback.py."""

from .vlib import run_scenarios


def check(d):
    run_scenarios(d, "rollback.py", "lab-09")
