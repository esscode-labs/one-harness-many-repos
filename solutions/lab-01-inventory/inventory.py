"""Lab 1: a lint for the fleet inventory (synthetic data, the fictional studio Ironbark Works).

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

import re

TIERS = ("critical", "standard", "sandbox")
NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def inventory_lint(records):
    out = set()
    seen = {}
    for r in records:
        name = str(r.get("repo", ""))
        seen[name] = seen.get(name, 0) + 1
        if not NAME.match(name):
            out.add(f"{name}:BAD_NAME")
        owner = str(r.get("owner") or "").strip().lower()
        if owner in ("", "unknown", "tbd", "none"):
            out.add(f"{name}:NO_OWNER")
        if r.get("tier") not in TIERS:
            out.add(f"{name}:BAD_TIER")
        if not r.get("harness"):
            out.add(f"{name}:NO_HARNESS")
    for name, n in seen.items():
        if n > 1:
            out.add(f"{name}:DUPLICATE")
    return sorted(out)


def coverage(records):
    by_tier = {t: 0 for t in TIERS}
    for r in records:
        if r.get("tier") in by_tier:
            by_tier[r["tier"]] += 1
    return {
        "total": len(records),
        "with_harness": sum(1 for r in records if r.get("harness")),
        "by_tier": by_tier,
    }
