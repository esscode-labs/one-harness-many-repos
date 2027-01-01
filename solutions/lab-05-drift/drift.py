"""Lab 5: find drift between what a repo should have and what it has.

`expected` and `actual` are configs of the same shape (version "3.1", instructions, hooks, deny, allow, checks;
a missing key counts as empty). drift(expected, actual) returns the sorted list of findings:
  hook:<id>:MISSING        the hook is in expected and not in actual
  hook:<id>:WEAKER         actual mode is weaker than expected (off < warn < block)
  hook:<id>:STRONGER       actual mode is stronger than expected
  deny:<entry>:MISSING     a deny entry is not in actual
  allow:<entry>:EXTRA      an allow entry in actual that expected does not have
  allow:<entry>:MISSING    an allow entry of expected that actual does not have
  check:<name>:MISSING     a check is not in actual
  instructions:<name>:MISSING   a required section is not in actual
  version:STALE            actual version is lower than expected (compare the numbers, so 3.10 is above 3.9)
  version:AHEAD            actual version is higher than expected
A hook that is only in actual is not drift. Equal configs give an empty list.
"""

STRENGTH = {"off": 0, "warn": 1, "block": 2}


def _ver(v):
    major, minor = str(v).split(".")
    return (int(major), int(minor))


def drift(expected, actual):
    out = []
    ah = actual.get("hooks", {})
    for hid, mode in expected.get("hooks", {}).items():
        if hid not in ah:
            out.append(f"hook:{hid}:MISSING")
        elif STRENGTH[ah[hid]] < STRENGTH[mode]:
            out.append(f"hook:{hid}:WEAKER")
        elif STRENGTH[ah[hid]] > STRENGTH[mode]:
            out.append(f"hook:{hid}:STRONGER")
    for d in set(expected.get("deny", [])) - set(actual.get("deny", [])):
        out.append(f"deny:{d}:MISSING")
    for a in set(actual.get("allow", [])) - set(expected.get("allow", [])):
        out.append(f"allow:{a}:EXTRA")
    for a in set(expected.get("allow", [])) - set(actual.get("allow", [])):
        out.append(f"allow:{a}:MISSING")
    for c in set(expected.get("checks", [])) - set(actual.get("checks", [])):
        out.append(f"check:{c}:MISSING")
    for s in set(expected.get("instructions", [])) - set(
        actual.get("instructions", [])
    ):
        out.append(f"instructions:{s}:MISSING")
    if "version" in expected and "version" in actual:
        ve, va = _ver(expected["version"]), _ver(actual["version"])
        if va < ve:
            out.append("version:STALE")
        elif va > ve:
            out.append("version:AHEAD")
    return sorted(out)
