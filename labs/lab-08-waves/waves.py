"""Lab 8 starter: plan a staged rollout and decide after each wave whether to go on.

plan_waves(repos, sizes): repos is a list of {repo, tier, freeze (optional bool)}; sizes is a list such as [2, 4].
  Return {"waves": [[repo, ...], ...], "skipped": [...]}.
  - A repo with freeze true is never in a wave; list it in skipped (sorted).
  - The other repos are ordered by tier (sandbox, standard, critical), then by name.
  - Wave 1 takes up to sizes[0] repos but NEVER a critical one (it can be smaller than sizes[0]).
  - The next waves take the following repos in that order, sizes[1], sizes[2] and so on.
  - Repos left after the sizes run out go into one last wave. Empty waves are dropped.
gate_wave(results, max_failures): results is a list of {repo, ok}. Return "halt" when there are no results or more
  than max_failures have ok false, otherwise "continue".
untouched(plan, waves_done): return the sorted repos in the waves after the first `waves_done` waves (the repos no
  change reached).
"""


def plan_waves(repos, sizes):
    # TODO: return {"waves": [...], "skipped": [...]}
    return {}


def gate_wave(results, max_failures):
    # TODO: return "halt" or "continue"
    return ""


def untouched(plan, waves_done):
    # TODO: return the sorted repos the rollout did not reach
    return []
