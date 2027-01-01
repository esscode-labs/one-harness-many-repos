"""Lab 6: turn drift findings into a ranked list of repos to fix first.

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

TIER_RANK = {"critical": 0, "standard": 1, "sandbox": 2}
LABEL = {3: "critical", 2: "high", 1: "low", 0: "info"}


def severity(code):
    parts = code.split(":")
    kind, last = parts[0], parts[-1]
    if kind == "deny" and last == "MISSING":
        return 3
    if kind == "hook":
        return {"MISSING": 3, "WEAKER": 2, "STRONGER": 0}.get(last, 1)
    if kind == "check" and last == "MISSING":
        return 2
    if kind == "allow":
        return {"EXTRA": 2, "MISSING": 0}.get(last, 1)
    if kind == "version" and last == "AHEAD":
        return 0
    return 1


def rank_repos(findings, inventory):
    tier = {r["repo"]: r.get("tier") for r in inventory}
    rows = []
    for repo, codes in findings.items():
        sev = [severity(c) for c in codes]
        real = [s for s in sev if s > 0]
        if real:
            rows.append({"repo": repo, "worst": max(real), "count": len(real)})
    rows.sort(
        key=lambda r: (
            -r["worst"],
            TIER_RANK.get(tier.get(r["repo"]), 3),
            -r["count"],
            r["repo"],
        )
    )
    return rows


def fleet_summary(findings):
    counts = {"critical": 0, "high": 0, "low": 0, "info": 0}
    clean = 0
    for codes in findings.values():
        sev = [severity(c) for c in codes]
        for s in sev:
            counts[LABEL[s]] += 1
        if not any(s > 0 for s in sev):
            clean += 1
    return {
        "repos": len(findings),
        "clean": clean,
        "drifted": len(findings) - clean,
        "findings": counts,
    }
