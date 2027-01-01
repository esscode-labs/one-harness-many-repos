"""Lab 1 starter: a lint for the fleet inventory (synthetic data, the fictional studio Ironbark Works).

A record is a dict: repo, owner, tier, baseline_version, harness. Tiers are critical, standard and sandbox.
inventory_lint(records): return a sorted list of "repo:CODE" strings.
  BAD_NAME      repo is not lowercase words joined by dashes (letters and numbers only)
  DUPLICATE     the same repo name appears more than once (report it once)
  NO_OWNER      owner is missing, empty, or one of "unknown", "tbd", "none" (any case)
  BAD_TIER      tier is not one of the three tiers
  NO_HARNESS    harness is missing or an empty string (no shared setup installed)
coverage(records): return {"total": n, "with_harness": n, "by_tier": {tier: count}} where by_tier counts only the
  valid tiers, in the order critical, standard, sandbox.
"""


def inventory_lint(records):
    # TODO: return the sorted "repo:CODE" strings
    return []


def coverage(records):
    # TODO: return the coverage dict
    return {}
