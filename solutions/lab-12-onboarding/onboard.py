"""Lab 12: onboard a repo into the fleet in an hour.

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


def _ver(v):
    a, b = str(v).split(".")
    return int(a), int(b)


def onboard_gaps(state):
    out = []
    inv = state.get("inventory")
    if inv is None:
        out.append("NOT_IN_INVENTORY")
    elif not str(inv.get("owner") or "").strip():
        out.append("NO_OWNER")
    h = state.get("harness")
    if h is None:
        out.append("NO_HARNESS")
    elif _ver(h["version"]) < _ver(state["baseline_version"]):
        out.append("STALE_VERSION")
    if state.get("secrets_found"):
        out.append("SECRETS_FOUND")
    if state.get("drift"):
        out.append("DRIFT")
    if not state.get("audit_entries"):
        out.append("NO_AUDIT_ENTRY")
    return sorted(out)


def onboard_plan(gaps, minutes):
    order = [s for s in STEPS if s in gaps]
    total = sum(minutes.get(g, 15) for g in order)
    return {"order": order, "total": total, "fits": total <= 60}
