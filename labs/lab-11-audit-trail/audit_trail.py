"""Lab 11 starter: a chained audit trail for fleet changes.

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

import hashlib  # noqa: F401
import json  # noqa: F401


def append(log, entry):
    # TODO: return a new list with the chained entry added
    return []


def verify(log):
    # TODO: return the sorted "seq:CODE" strings
    return ["?"]


def unapproved(log):
    # TODO: return the sorted "seq:repo" strings
    return ["?"]
