"""Lab 7 starter: version a baseline change and decide who must approve it.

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
    # TODO: return the sorted list of change strings
    return []


def next_version(old_version, changes):
    # TODO: return the new version string
    return ""


def needs_approval(changes):
    # TODO: return True or False
    return None
