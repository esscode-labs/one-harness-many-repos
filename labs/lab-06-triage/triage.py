"""Lab 6 starter: turn drift findings into a ranked list of repos to fix first.

severity(code): return a number for a finding code from lab 5.
  3 (critical)  deny:*:MISSING, hook:*:MISSING
  2 (high)      hook:*:WEAKER, check:*:MISSING, allow:*:EXTRA
  1 (low)       instructions:*:MISSING, version:STALE, and any other code
  0 (info)      hook:*:STRONGER, allow:*:MISSING, version:AHEAD
rank_repos(findings, inventory): findings maps repo to a list of codes; inventory is a list of {repo, tier}.
  Return a list of {"repo", "worst", "count"} for repos that have at least one finding with severity above 0:
  worst = the highest severity, count = findings with severity above 0. Sort by worst (high first), then tier
  (critical, standard, sandbox; an unknown repo goes last), then count (high first), then repo name.
fleet_summary(findings): return {"repos": n, "clean": n, "drifted": n, "findings": {"critical": a, "high": b,
  "low": c, "info": d}}. A repo is clean when it has no finding above severity 0 (an empty list counts).
"""


def severity(code):
    # TODO: return 3, 2, 1 or 0
    return -1


def rank_repos(findings, inventory):
    # TODO: return the ranked list of dicts
    return []


def fleet_summary(findings):
    # TODO: return the summary dict
    return {}
