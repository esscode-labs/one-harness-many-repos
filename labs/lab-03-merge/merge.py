"""Lab 3 starter: merge a shared baseline with overrides, and list what the baseline refuses.

A config is a dict: version ("3.1"), instructions (list of section names), hooks ({id: "off"|"warn"|"block"}),
deny, allow, checks (lists of strings). The baseline may also have "locked": a list of paths:
  "hooks.<id>"   the hook may never be set weaker than the baseline value (off < warn < block)
  "deny"         entries of the baseline deny list may never be removed
  "checks.<n>"   the check may never be removed
An override is a dict with any of: hooks ({id: mode}), deny_add, deny_remove, allow_add, allow_remove, checks_add,
checks_remove, instructions_add.
effective(baseline, *overrides): apply the overrides in order to a copy of the baseline. The version stays the
  baseline version. Parts that break a lock, or an allow_add entry that is in the deny list, are skipped. Return a
  config with the same keys as the baseline (without "locked"), lists sorted and without duplicates.
violations(baseline, *overrides): return the sorted strings of what was skipped:
  "LOCKED_HOOK_WEAKENED:<id>", "LOCKED_DENY_REMOVED:<entry>", "LOCKED_CHECK_REMOVED:<name>",
  "ALLOW_CONFLICTS_DENY:<entry>".
"""

STRENGTH = {"off": 0, "warn": 1, "block": 2}


def effective(baseline, *overrides):
    # TODO: apply the overrides in order and skip what the locks refuse
    return {}


def violations(baseline, *overrides):
    # TODO: return the sorted strings of what was skipped
    return []
