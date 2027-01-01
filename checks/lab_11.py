"""Lab 11: scenarios from data/fixtures/fleet/lab-11/ against the student's audit_trail.py."""

from .vlib import run_scenarios


def check(d):
    run_scenarios(d, "audit_trail.py", "lab-11")
