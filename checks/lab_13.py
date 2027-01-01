"""Lab 13: the capstone. Two checkpoints of a synthetic fleet are scored by checks/sim.py (100 points each)."""

from . import sim
from .lib import Fail
from .vlib import fx, load_module


def check(d):
    mod = load_module(d, "fleet.py")
    for name in ("checkpoint1", "checkpoint2"):
        if not callable(getattr(mod, name, None)):
            raise Fail(f"fleet.py has no function {name}()", f"keep the starter's `def {name}(...)` and fill it in")
    results = sim.run(mod, fx("lab-13/sim.json"))
    line = sim.format_results(results)
    print(f"     checkpoint points: {line}")
    if any(r["failed"] for r in results):
        raise Fail(f"checkpoint points {line}, not 100/100", "not met: " + sim.smallest_gap(results))
