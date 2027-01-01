"""Lab 10: exceptions (waivers) with a recorded approval and an end date.

An exception is a dict: id, repo, rule (a finding code such as "hook:log-calls:WEAKER"), requested_by, approved_by,
reason, granted, expires (dates as "YYYY-MM-DD"). `today` is also "YYYY-MM-DD".
lint_exception(exc, today): return the sorted codes that make the exception invalid:
  NO_APPROVER     approved_by is missing or empty
  NOT_A_PERSON    approved_by is "assistant", "bot" or "auto" (any case)
  SELF_APPROVED   approved_by equals requested_by
  NO_REASON       reason is missing or empty
  NO_EXPIRY       expires is missing or empty
  TOO_LONG        expires is more than 90 days after granted
  EXPIRED         expires is before today (an exception that ends today is still valid)
  NEVER_WAIVABLE  the rule starts with "deny:" or is about the hook "block-secrets"
remaining(findings, exceptions, today): findings maps repo to a list of codes. An exception waives a finding only
  when its repo and rule match and lint_exception returns no codes. Return {"open": {repo: [codes]},
  "waived": {repo: [codes]}} with sorted lists; a repo with an empty list is left out of both.
"""

from datetime import date

BOTS = {"assistant", "bot", "auto"}


def lint_exception(exc, today):
    out = set()
    who = str(exc.get("approved_by") or "").strip()
    if not who:
        out.add("NO_APPROVER")
    elif who.lower() in BOTS:
        out.add("NOT_A_PERSON")
    if who and who == exc.get("requested_by"):
        out.add("SELF_APPROVED")
    if not str(exc.get("reason") or "").strip():
        out.add("NO_REASON")
    exp = exc.get("expires")
    if not exp:
        out.add("NO_EXPIRY")
    else:
        end = date.fromisoformat(exp)
        if end < date.fromisoformat(today):
            out.add("EXPIRED")
        if exc.get("granted") and (end - date.fromisoformat(exc["granted"])).days > 90:
            out.add("TOO_LONG")
    rule = str(exc.get("rule", ""))
    if rule.startswith("deny:") or rule.startswith("hook:block-secrets:"):
        out.add("NEVER_WAIVABLE")
    return sorted(out)


def remaining(findings, exceptions, today):
    valid = {(e["repo"], e["rule"]) for e in exceptions if not lint_exception(e, today)}
    open_, waived = {}, {}
    for repo, codes in findings.items():
        for c in codes:
            (waived if (repo, c) in valid else open_).setdefault(repo, []).append(c)
    return {
        "open": {r: sorted(v) for r, v in sorted(open_.items())},
        "waived": {r: sorted(v) for r, v in sorted(waived.items())},
    }
