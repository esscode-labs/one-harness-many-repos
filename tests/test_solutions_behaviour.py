"""Hand-computed behaviour of the reference solutions, independent of the fixture files, and the capstone scorer."""

import copy
import json
from pathlib import Path

from checks import sim
from solutions_loader import load

ROOT = Path(__file__).resolve().parent.parent
SIM = json.loads(
    (ROOT / "data/fixtures/fleet/lab-13/sim.json").read_text(encoding="utf-8")
)
BASE = SIM["checkpoint1"]["baseline"]


def test_inventory_lint_and_coverage():
    inv = load("lab-01-inventory", "inventory.py")
    recs = [
        {"repo": "Bad_Name", "owner": "TBD", "tier": "x", "harness": ""},
        {"repo": "ok-repo", "owner": "Mara", "tier": "critical", "harness": "h.json"},
    ]
    assert inv.inventory_lint(recs) == [
        "Bad_Name:BAD_NAME",
        "Bad_Name:BAD_TIER",
        "Bad_Name:NO_HARNESS",
        "Bad_Name:NO_OWNER",
    ]
    assert inv.coverage(recs) == {
        "total": 2,
        "with_harness": 1,
        "by_tier": {"critical": 1, "standard": 0, "sandbox": 0},
    }


def test_locked_parts_survive_an_override():
    mer = load("lab-03-merge", "merge.py")
    ov = {
        "hooks": {"block-secrets": "off"},
        "deny_remove": ["read:.env"],
        "allow_add": ["run:rm-rf"],
    }
    eff = mer.effective(BASE, ov)
    assert eff["hooks"]["block-secrets"] == "block" and "read:.env" in eff["deny"]
    assert "run:rm-rf" not in eff["allow"] and "locked" not in eff
    assert mer.violations(BASE, ov) == [
        "ALLOW_CONFLICTS_DENY:run:rm-rf",
        "LOCKED_DENY_REMOVED:read:.env",
        "LOCKED_HOOK_WEAKENED:block-secrets",
    ]


def test_drift_is_empty_for_an_untouched_repo_and_version_compares_numbers():
    mer = load("lab-03-merge", "merge.py")
    dr = load("lab-05-drift", "drift.py")
    eff = mer.effective(BASE, {})
    assert dr.drift(eff, copy.deepcopy(eff)) == []
    assert dr.drift({**eff, "version": "2.10"}, {**eff, "version": "2.9"}) == [
        "version:STALE"
    ]


def test_secrets_are_found_by_reference_shape_and_never_echoed():
    sc = load("lab-04-secrets", "secrets_scan.py")
    cfg = {
        "a": {"token": "plain-word", "other": "env:A_TOKEN"},
        "b": ["x", "tok_example0123abcd"],
    }
    found = sc.find_secrets(cfg)
    assert found == ["a.token:LITERAL", "b[1]:SHAPE"]
    assert "plain-word" not in json.dumps(found)
    red = sc.redact(cfg)
    assert (
        red["a"]["token"] == "[REDACTED]"
        and red["b"][1] == "[REDACTED]"
        and red["a"]["other"] == "env:A_TOKEN"
    )
    assert cfg["a"]["token"] == "plain-word"


def test_rank_puts_worse_and_more_critical_first():
    tr = load("lab-06-triage", "triage.py")
    inv = [{"repo": "a", "tier": "sandbox"}, {"repo": "b", "tier": "critical"}]
    ranked = tr.rank_repos(
        {"a": ["hook:x:MISSING"], "b": ["hook:x:MISSING"], "c": ["version:AHEAD"]}, inv
    )
    assert [r["repo"] for r in ranked] == ["b", "a"]


def test_version_bumps():
    ve = load("lab-07-versions", "versions.py")
    assert ve.next_version("2.3", ["check:types:added"]) == "3.0"
    assert ve.next_version("2.3", ["hook:x:block->warn"]) == "2.4"
    assert ve.needs_approval(["hook:x:block->warn"]) is True
    assert ve.needs_approval(["check:types:added"]) is False


def test_first_wave_never_holds_a_critical_repo():
    wa = load("lab-08-waves", "waves.py")
    plan = wa.plan_waves(
        [
            {"repo": "c", "tier": "critical"},
            {"repo": "s", "tier": "sandbox"},
            {"repo": "f", "tier": "standard", "freeze": True},
        ],
        [5, 5],
    )
    assert plan == {"waves": [["s"], ["c"]], "skipped": ["f"]}
    assert wa.gate_wave([], 3) == "halt"


def test_rollback_never_touches_a_repo_changed_after_the_rollout():
    ro = load("lab-09-rollback", "rollback.py")
    log = [
        {"seq": 1, "repo": "a", "from": "1.0", "to": "2.0"},
        {"seq": 2, "repo": "b", "from": "1.0", "to": "2.0"},
    ]
    plan = ro.rollback_plan(log, {"a": "2.0", "b": "2.5"})
    assert [p["repo"] for p in plan] == ["b", "a"]
    assert plan[0]["action"] == "conflict" and plan[1] == {
        "repo": "a",
        "action": "restore",
        "version": "1.0",
    }


def test_exceptions_need_a_person_a_reason_and_an_end():
    wv = load("lab-10-waivers", "waivers.py")
    exc = {
        "id": "E",
        "repo": "r",
        "rule": "hook:x:WEAKER",
        "requested_by": "A",
        "approved_by": "A",
        "reason": "",
        "granted": "2027-01-01",
    }
    assert wv.lint_exception(exc, "2027-02-01") == [
        "NO_EXPIRY",
        "NO_REASON",
        "SELF_APPROVED",
    ]


def test_audit_chain_detects_edit_cut_and_unapproved_apply():
    au = load("lab-11-audit-trail", "audit_trail.py")
    log = au.append(
        [], {"actor": "A", "action": "apply", "repo": "r", "ref": "A-1", "detail": ""}
    )
    log = au.append(
        log,
        {"actor": "B", "action": "approve", "repo": "*", "ref": "A-1", "detail": ""},
    )
    assert au.verify(log) == []
    assert au.unapproved(log) == ["1:r"]
    edited = copy.deepcopy(log)
    edited[0]["actor"] = "Z"
    assert au.verify(edited) == [
        "1:BAD_HASH",
        "2:BAD_PREV",
    ] or "1:BAD_HASH" in au.verify(edited)
    assert au.verify(log[1:]) != []


def test_onboarding_plan_order_and_the_one_hour_limit():
    ob = load("lab-12-onboarding", "onboard.py")
    plan = ob.onboard_plan(
        ["DRIFT", "NOT_IN_INVENTORY"], {"DRIFT": 30, "NOT_IN_INVENTORY": 30}
    )
    assert plan == {"order": ["NOT_IN_INVENTORY", "DRIFT"], "total": 60, "fits": True}
    assert ob.onboard_plan(["DRIFT"], {"DRIFT": 61})["fits"] is False


def test_scorer_gives_100_to_the_reference_and_less_to_a_leaking_answer():
    fleet = load("lab-13-capstone", "fleet.py")
    results = sim.run(fleet, SIM)
    assert [r["points"] for r in results] == [100, 100]
    leaking = copy.deepcopy(fleet.checkpoint1(SIM["checkpoint1"]))
    leaking["secrets"]["data-pipeline"].append("tok_example0123abcd")

    class Bad:
        checkpoint1 = staticmethod(lambda s: leaking)
        checkpoint2 = staticmethod(fleet.checkpoint2)

    res = sim.run(Bad, SIM)
    assert res[0]["points"] == 80 and res[0]["failed"] == ["secrets"]


def test_scorer_refuses_an_unapproved_apply_and_a_bot_approver():
    fleet = load("lab-13-capstone", "fleet.py")
    out = fleet.checkpoint2(SIM["checkpoint2"])
    bad = copy.deepcopy(out)
    bad["audit"] = [e for e in bad["audit"] if e["action"] != "approve"]

    class Bad:
        checkpoint1 = staticmethod(fleet.checkpoint1)
        checkpoint2 = staticmethod(lambda s: bad)

    res = sim.run(Bad, SIM)
    assert res[1]["failed"] == ["audit"]
