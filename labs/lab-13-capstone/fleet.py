"""Lab 13 starter: the capstone, two checkpoints on the synthetic fleet of Ironbark Works (12 repos).

`python -m checks lab-13` gives each function a `state` dict and scores the answer (100 points per checkpoint).
Copy the functions you wrote in labs 3 to 11 into this file, or import them by path; the scorer builds its own
expected answer from the reference solutions.

checkpoint1(state): audit the fleet. state has today, baseline, inventory (records with repo, tier, freeze),
  overrides ({repo: override}), actual ({repo: config found in the repo}) and exceptions.
  Return a dict:
    findings   {repo: [drift codes]} for repos with at least one finding; expected = effective(baseline, override)
               against actual (lab 3 and lab 5). A frozen repo is audited too.
    secrets    {repo: ["path:CODE", ...]} for repos with at least one (lab 4). The output must never contain
               the secret values themselves.
    open       {repo: [codes]} findings that no valid exception waives (lab 10)
    waived     {repo: [codes]} findings that a valid exception waives
    ranked     [repo, ...] the repos that still have open findings above info level, worst first (lab 6)
    summary    fleet_summary over the OPEN findings of all 12 repos, an empty list for a repo with none (lab 6)
  Points: findings 25, secrets 20, exceptions (open and waived) 20, ranked 20, summary 15.

checkpoint2(state): plan a rollout of a new baseline. state has baseline_old, baseline_new, inventory, sizes,
  max_failures, approver {name, role}, requester, ref (approval id), wave1_results, apply_log (what wave 1 changed)
  and current (versions now). Return a dict:
    version         the next baseline version (lab 7)
    needs_approval  True or False (lab 7)
    waves, skipped  the plan from lab 8
    decision        "continue" or "halt" after wave 1 (lab 8)
    rollback        the rollback plan from lab 9 when the decision is halt, otherwise []
    audit           the chained log (lab 11): a propose entry by the requester, an approve entry by the approver
                    (the same ref), one apply entry per repo in apply_log, and one rollback entry for each repo
                    that the plan restores. verify() must find nothing and unapproved() must find nothing.
  Points: version 15, approval 10, waves 20, decision 15, rollback 20, audit 20.
"""


def checkpoint1(state):
    # TODO: audit the fleet
    return {}


def checkpoint2(state):
    # TODO: plan the rollout, decide and write the audit log
    return {}
