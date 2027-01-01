"""Lab 6: scenarios from data/fixtures/fleet/lab-06/ against the student's triage.py."""

from .vlib import run_scenarios


def check(d):
    run_scenarios(d, "triage.py", "lab-06")
