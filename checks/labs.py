"""Registry of the lab checks. Each lab has its own module checks/lab_NN.py with `def check(d)` (d = the lab folder
under labs/ or solutions/). A check raises checks.lib.Fail(message, hint) on failure. Lab 13 is the capstone
(checks/sim.py)."""

from . import (
    lab_01,
    lab_02,
    lab_03,
    lab_04,
    lab_05,
    lab_06,
    lab_07,
    lab_08,
    lab_09,
    lab_10,
    lab_11,
    lab_12,
    lab_13,
)

CHECKS = {
    "lab-01": lab_01.check,
    "lab-02": lab_02.check,
    "lab-03": lab_03.check,
    "lab-04": lab_04.check,
    "lab-05": lab_05.check,
    "lab-06": lab_06.check,
    "lab-07": lab_07.check,
    "lab-08": lab_08.check,
    "lab-09": lab_09.check,
    "lab-10": lab_10.check,
    "lab-11": lab_11.check,
    "lab-12": lab_12.check,
    "lab-13": lab_13.check,
}
