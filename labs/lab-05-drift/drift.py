"""Lab 5 starter: find drift between what a repo should have and what it has.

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


def drift(expected, actual):
    # TODO: return the sorted findings
    return []
