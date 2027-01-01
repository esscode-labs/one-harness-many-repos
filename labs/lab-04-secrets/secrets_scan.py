"""Lab 4 starter: keep secrets out of the shared config. Only references to secrets may appear in it.

A config is nested dicts and lists of strings, numbers and booleans. A reference looks like "env:NAME".
find_secrets(config): walk the config and return the sorted strings "path:CODE" where path joins dict keys with "."
  and list positions as "[0]" (example "hooks.notify.token", "checks[1]").
  LITERAL   the key ends with token, secret, password, apikey or api_key (any case), the value is a non-empty
            string and it does not start with "env:"
  SHAPE     the string matches tok_ followed by 10 or more lowercase letters or numbers, or contains
            "-----BEGIN" (and was not already reported as LITERAL)
redact(config): return a deep copy where every value found by find_secrets is replaced by "[REDACTED]".
Findings never contain the value itself.
"""


def find_secrets(config):
    # TODO: walk the config and return the sorted "path:CODE" strings
    return []


def redact(config):
    # TODO: return a copy with the found values replaced
    return {}
