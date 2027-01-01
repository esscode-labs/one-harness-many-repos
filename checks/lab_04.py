"""Lab 4: scenarios from data/fixtures/fleet/lab-04/ against the student's secrets_scan.py."""

from .vlib import run_scenarios


def check(d):
    run_scenarios(d, "secrets_scan.py", "lab-04")
