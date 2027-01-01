"""Lab 8: plan a staged rollout and decide after each wave whether to go on.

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

ORDER = {"sandbox": 0, "standard": 1, "critical": 2}


def plan_waves(repos, sizes):
    skipped = sorted(r["repo"] for r in repos if r.get("freeze"))
    live = sorted(
        (r for r in repos if not r.get("freeze")),
        key=lambda r: (ORDER[r["tier"]], r["repo"]),
    )
    waves = []
    if sizes:
        first = [r for r in live if r["tier"] != "critical"][: sizes[0]]
        waves.append([r["repo"] for r in first])
        names = {r["repo"] for r in first}
        rest = [r["repo"] for r in live if r["repo"] not in names]
        for n in sizes[1:]:
            waves.append(rest[:n])
            rest = rest[n:]
        waves.append(rest)
    else:
        waves.append([r["repo"] for r in live])
    return {"waves": [w for w in waves if w], "skipped": skipped}


def gate_wave(results, max_failures):
    if not results:
        return "halt"
    failures = sum(1 for r in results if not r["ok"])
    return "halt" if failures > max_failures else "continue"


def untouched(plan, waves_done):
    return sorted(r for w in plan["waves"][waves_done:] for r in w)
