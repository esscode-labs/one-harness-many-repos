"""Lab 3: merge a shared baseline with overrides, and list what the baseline refuses.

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

import copy

STRENGTH = {"off": 0, "warn": 1, "block": 2}


def _apply(base, cfg, ov, out):
    locked = set(base.get("locked", []))
    for hid, mode in ov.get("hooks", {}).items():
        if f"hooks.{hid}" in locked and STRENGTH[mode] < STRENGTH[base["hooks"][hid]]:
            out.append(f"LOCKED_HOOK_WEAKENED:{hid}")
        else:
            cfg["hooks"][hid] = mode
    cfg["deny"] = sorted(set(cfg["deny"]) | set(ov.get("deny_add", [])))
    for d in ov.get("deny_remove", []):
        if "deny" in locked and d in base["deny"]:
            out.append(f"LOCKED_DENY_REMOVED:{d}")
        else:
            cfg["deny"] = [x for x in cfg["deny"] if x != d]
    for a in ov.get("allow_add", []):
        if a in cfg["deny"]:
            out.append(f"ALLOW_CONFLICTS_DENY:{a}")
        else:
            cfg["allow"] = sorted(set(cfg["allow"]) | {a})
    cfg["allow"] = sorted(set(cfg["allow"]) - set(ov.get("allow_remove", [])))
    cfg["checks"] = sorted(set(cfg["checks"]) | set(ov.get("checks_add", [])))
    for c in ov.get("checks_remove", []):
        if f"checks.{c}" in locked:
            out.append(f"LOCKED_CHECK_REMOVED:{c}")
        else:
            cfg["checks"] = [x for x in cfg["checks"] if x != c]
    cfg["instructions"] = sorted(
        set(cfg["instructions"]) | set(ov.get("instructions_add", []))
    )


def _run(baseline, overrides):
    cfg = copy.deepcopy({k: v for k, v in baseline.items() if k != "locked"})
    for k in ("deny", "allow", "checks", "instructions"):
        cfg[k] = sorted(set(cfg[k]))
    out = []
    for ov in overrides:
        _apply(baseline, cfg, ov, out)
    cfg["hooks"] = dict(sorted(cfg["hooks"].items()))
    return cfg, sorted(set(out))


def effective(baseline, *overrides):
    return _run(baseline, overrides)[0]


def violations(baseline, *overrides):
    return _run(baseline, overrides)[1]
