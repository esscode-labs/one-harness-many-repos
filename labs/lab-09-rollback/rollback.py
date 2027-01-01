"""Lab 9 starter: plan a rollback from the apply log and check it afterwards.

The apply log is a list of {seq, repo, from, to} written as a rollout touched each repo (from and to are baseline
versions). `current` maps repo to the version it has now.
rollback_plan(log, current): return a list of {"repo", "action", "version"} in REVERSE order of seq (last applied
  first), one per log entry:
  restore   current[repo] equals the entry's "to": version is the entry's "from"
  skip      current[repo] already equals "from": version is "from"
  conflict  anything else (someone changed it after the rollout): version is current[repo]; never touch it
verify_rollback(before, current): before maps repo to the version it had before the rollout. Return the sorted repos
  in `before` whose current version is missing or different.
"""


def rollback_plan(log, current):
    # TODO: return the plan, last applied first
    return []


def verify_rollback(before, current):
    # TODO: return the sorted repos that are not back
    return ["?"]
