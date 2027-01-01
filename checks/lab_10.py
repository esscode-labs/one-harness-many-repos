"""Lab 10: scenarios from data/fixtures/fleet/lab-10/ against the student's waivers.py."""

from .vlib import run_scenarios


def check(d):
    run_scenarios(d, "waivers.py", "lab-10")
