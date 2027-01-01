"""Lab 1: scenarios from data/fixtures/fleet/lab-01/ against the student's inventory.py."""

from .vlib import run_scenarios


def check(d):
    run_scenarios(d, "inventory.py", "lab-01")
