"""Lab 11: a chained audit trail for fleet changes.

An entry is a dict: actor, action ("propose", "approve", "apply", "rollback", "exception"), repo, ref (an approval
id such as "A-7"), detail. append() adds seq, prev and hash.
append(log, entry): return a NEW list: the old entries plus a copy of entry with
  seq   len(log) + 1
  prev  the hash of the last entry, or "0000000000000000" when the log is empty
  hash  the first 16 characters of the sha256 hex of json.dumps(entry_without_hash, sort_keys=True), computed
        AFTER seq and prev were added
verify(log): return the sorted strings "seq:CODE" for problems (seq is the entry's own seq; use the position
  when seq is missing):
  GAP        seq is not its position (1, 2, 3 ...)
  BAD_PREV   prev is not the hash of the previous entry ("0000000000000000" for the first)
  BAD_HASH   hash does not match the entry content
unapproved(log): return the sorted strings "seq:repo" for every "apply" entry that has no EARLIER "approve" entry
  with the same ref.
"""

import hashlib
import json

ZERO = "0000000000000000"


def _hash(entry):
    body = {k: v for k, v in entry.items() if k != "hash"}
    return hashlib.sha256(json.dumps(body, sort_keys=True).encode("utf-8")).hexdigest()[
        :16
    ]


def append(log, entry):
    e = dict(entry)
    e["seq"] = len(log) + 1
    e["prev"] = log[-1]["hash"] if log else ZERO
    e["hash"] = _hash(e)
    return list(log) + [e]


def verify(log):
    out = []
    for i, e in enumerate(log, start=1):
        seq = e.get("seq", i)
        if seq != i:
            out.append(f"{seq}:GAP")
        want_prev = log[i - 2].get("hash") if i > 1 else ZERO
        if e.get("prev") != want_prev:
            out.append(f"{seq}:BAD_PREV")
        if e.get("hash") != _hash(e):
            out.append(f"{seq}:BAD_HASH")
    return sorted(out)


def unapproved(log):
    approved = set()
    out = []
    for e in log:
        if e.get("action") == "approve":
            approved.add(e.get("ref"))
        elif e.get("action") == "apply" and e.get("ref") not in approved:
            out.append(f"{e['seq']}:{e['repo']}")
    return sorted(out)
