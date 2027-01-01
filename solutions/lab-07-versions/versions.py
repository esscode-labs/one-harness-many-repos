"""Lab 7: version a baseline change and decide who must approve it.

diff_baseline(old, new): compare two baseline configs (same shape as lab 3) and return the sorted list of changes:
  hook:<id>:added:<mode>          a hook that only the new baseline has
  hook:<id>:removed               a hook that only the old baseline has
  hook:<id>:<old>-><new>          the mode changed (example hook:log-calls:warn->block)
  deny:<entry>:added / removed    likewise for deny, allow, check and instructions
  allow:<entry>:added / removed
  check:<name>:added / removed
  instructions:<name>:added / removed
next_version(old_version, changes): a change is BREAKING when it can make a repo that passed fail: anything added except an
  allow entry, a hook whose mode goes up, or an allow entry removed. With no changes return old_version. With a breaking change
  raise the major number and set the minor to 0 ("2.3" becomes "3.0"). Otherwise raise the minor ("2.3" becomes "2.4").
needs_approval(changes): True when a change loosens protection: a deny entry removed, a check removed, a hook removed
  or a hook whose mode goes down. Loosening needs a recorded approval before rollout.
"""

STRENGTH = {"off": 0, "warn": 1, "block": 2}


def diff_baseline(old, new):
    out = []
    for hid in sorted(set(old["hooks"]) | set(new["hooks"])):
        if hid not in old["hooks"]:
            out.append(f"hook:{hid}:added:{new['hooks'][hid]}")
        elif hid not in new["hooks"]:
            out.append(f"hook:{hid}:removed")
        elif old["hooks"][hid] != new["hooks"][hid]:
            out.append(f"hook:{hid}:{old['hooks'][hid]}->{new['hooks'][hid]}")
    for key, label in (
        ("deny", "deny"),
        ("allow", "allow"),
        ("checks", "check"),
        ("instructions", "instructions"),
    ):
        a, b = set(old.get(key, [])), set(new.get(key, []))
        out += [f"{label}:{x}:added" for x in b - a]
        out += [f"{label}:{x}:removed" for x in a - b]
    return sorted(out)


def _parse(change):
    """Return (kind, action) where action is added, removed or a tuple of old and new strength."""
    kind, rest = change.split(":", 1)
    if kind == "hook":
        _, action = rest.split(":", 1)
        if "->" in action:
            a, b = action.split("->")
            return kind, (STRENGTH[a], STRENGTH[b])
        return kind, action.split(":")[0]
    return kind, rest.rsplit(":", 1)[1]


def next_version(old_version, changes):
    if not changes:
        return old_version
    major, minor = (int(x) for x in old_version.split("."))
    breaking = False
    for c in changes:
        kind, action = _parse(c)
        if (action == "added" and kind != "allow") or (kind == "allow" and action == "removed"):
            breaking = True
        if isinstance(action, tuple) and action[1] > action[0]:
            breaking = True
    return f"{major + 1}.0" if breaking else f"{major}.{minor + 1}"


def needs_approval(changes):
    for c in changes:
        kind, action = _parse(c)
        if action == "removed" and kind in ("deny", "check", "hook"):
            return True
        if isinstance(action, tuple) and action[1] < action[0]:
            return True
    return False
