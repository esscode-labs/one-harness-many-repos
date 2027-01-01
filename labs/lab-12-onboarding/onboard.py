"""Lab 12 starter: onboard a repo into the fleet in an hour.

A repo state is a dict: inventory (a record or null), harness (a config or null), baseline_version (the current
baseline, e.g. "3.1"), secrets_found (a list), drift (a list), audit_entries (a number).
onboard_gaps(state): return the sorted list of gap codes:
  NOT_IN_INVENTORY   inventory is null
  NO_OWNER           the inventory record has no owner (empty or missing); skip this when NOT_IN_INVENTORY
  NO_HARNESS         harness is null
  STALE_VERSION      harness exists and its version is lower than baseline_version (compare as numbers)
  SECRETS_FOUND      secrets_found is not empty
  DRIFT              drift is not empty
  NO_AUDIT_ENTRY     audit_entries is 0
onboard_plan(gaps, minutes): STEPS is the fixed order below. Return {"order": [...], "total": n, "fits": bool}:
  the gaps in STEPS order, the sum of minutes[gap] (unknown gaps count 15), and fits = total is at most 60.
"""

STEPS = [
    "NOT_IN_INVENTORY",
    "NO_OWNER",
    "SECRETS_FOUND",
    "NO_HARNESS",
    "STALE_VERSION",
    "DRIFT",
    "NO_AUDIT_ENTRY",
]


def onboard_gaps(state):
    # TODO: return the sorted gap codes
    return ["?"]


def onboard_plan(gaps, minutes):
    # TODO: return {"order": ..., "total": ..., "fits": ...}
    return {}
