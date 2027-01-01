"""Lab 10 starter: exceptions (waivers) with a recorded approval and an end date.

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

from datetime import date  # noqa: F401  (date.fromisoformat parses the dates)


def lint_exception(exc, today):
    # TODO: return the sorted invalid codes
    return ["?"]


def remaining(findings, exceptions, today):
    # TODO: return {"open": ..., "waived": ...}
    return {}
