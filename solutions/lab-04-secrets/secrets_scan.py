"""Lab 4: keep secrets out of the shared config. Only references to secrets may appear in it.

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

import copy
import re

HINTS = ("token", "secret", "password", "apikey", "api_key")
SHAPE = re.compile(r"tok_[a-z0-9]{10,}|-----BEGIN")


def _walk(node, path, found):
    if isinstance(node, dict):
        for k, v in node.items():
            p = f"{path}.{k}" if path else str(k)
            if isinstance(v, str):
                if k.lower().endswith(HINTS) and v and not v.startswith("env:"):
                    found.append((p, "LITERAL"))
                elif SHAPE.search(v):
                    found.append((p, "SHAPE"))
            else:
                _walk(v, p, found)
    elif isinstance(node, list):
        for i, v in enumerate(node):
            p = f"{path}[{i}]"
            if isinstance(v, str):
                if SHAPE.search(v):
                    found.append((p, "SHAPE"))
            else:
                _walk(v, p, found)


def find_secrets(config):
    found = []
    _walk(config, "", found)
    return sorted(f"{p}:{c}" for p, c in found)


def redact(config):
    out = copy.deepcopy(config)
    for item in find_secrets(config):
        path = item.rsplit(":", 1)[0]
        node = out
        parts = re.findall(r"[^.\[\]]+|\[\d+\]", path)
        for part in parts[:-1]:
            node = node[int(part[1:-1])] if part.startswith("[") else node[part]
        last = parts[-1]
        if last.startswith("["):
            node[int(last[1:-1])] = "[REDACTED]"
        else:
            node[last] = "[REDACTED]"
    return out
