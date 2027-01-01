"""Lab 2: scenarios from data/fixtures/fleet/lab-02/ against the student's layers.py."""

from .vlib import run_scenarios


def check(d):
    run_scenarios(d, "layers.py", "lab-02")
