"""Lab 2 starter: which layer does a setting belong to?

A setting is a dict: key, applies_to ("all", "language" or "one"), risk ("security" or "convenience"),
holds_secret (bool).
classify(setting): return the layer that should hold it.
  "never"     holds_secret is true: the value is not stored in any layer, only a reference to it
  "baseline"  risk is security, or it applies to all repos
  "profile"   applies to one language or stack
  "repo"      applies to one repo
  (check the rules in this order)
misplaced(placed, settings): placed maps a key to the layer where it is stored now. Return the sorted keys whose
  stored layer differs from classify(). A key in settings that is not in placed is not misplaced.
"""


def classify(setting):
    # TODO: return "never", "baseline", "profile" or "repo"
    return ""


def misplaced(placed, settings):
    # TODO: return the sorted keys stored in the wrong layer
    return []
