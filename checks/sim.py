"""The capstone scorer of lab 13: two checkpoints on a synthetic fleet. Standard library only; no network.

The student file fleet.py defines checkpoint1(state) and checkpoint2(state). Each returns a dict; the scorer
builds the expected answer from the reference solutions of labs 3 to 11 (folder solutions/), compares it per
criterion and gives up to 100 points per checkpoint. All names, versions and dates are invented.
"""

import copy
import importlib.util
import json

from .lib import ROOT, Fail

SOL = ROOT / "solutions"
W1 = {"findings": 25, "secrets": 20, "exceptions": 20, "ranked": 20, "summary": 15}
W2 = {
    "version": 15,
    "approval": 10,
    "waves": 20,
    "decision": 15,
    "rollback": 20,
    "audit": 20,
}


def _ref(folder, name):
    p = SOL / folder / name
    if not p.is_file():
        raise Fail(
            f"the scorer needs the reference file solutions/{folder}/{name}",
            "restore the solutions folder",
        )
    spec = importlib.util.spec_from_file_location("ref_" + p.stem, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _mods():
    return {
        "merge": _ref("lab-03-merge", "merge.py"),
        "secrets": _ref("lab-04-secrets", "secrets_scan.py"),
        "drift": _ref("lab-05-drift", "drift.py"),
        "triage": _ref("lab-06-triage", "triage.py"),
        "versions": _ref("lab-07-versions", "versions.py"),
        "waves": _ref("lab-08-waves", "waves.py"),
        "rollback": _ref("lab-09-rollback", "rollback.py"),
        "waivers": _ref("lab-10-waivers", "waivers.py"),
        "audit": _ref("lab-11-audit-trail", "audit_trail.py"),
    }


def expected1(state, m):
    repos = [r["repo"] for r in state["inventory"]]
    findings = {
        r: m["drift"].drift(
            m["merge"].effective(state["baseline"], state["overrides"][r]),
            state["actual"][r],
        )
        for r in repos
    }
    secrets = {r: m["secrets"].find_secrets(state["actual"][r]) for r in repos}
    rem = m["waivers"].remaining(findings, state["exceptions"], state["today"])
    open_all = {r: rem["open"].get(r, []) for r in repos}
    return {
        "findings": {r: v for r, v in findings.items() if v},
        "secrets": {r: v for r, v in secrets.items() if v},
        "open": rem["open"],
        "waived": rem["waived"],
        "ranked": [
            x["repo"] for x in m["triage"].rank_repos(rem["open"], state["inventory"])
        ],
        "summary": m["triage"].fleet_summary(open_all),
    }


def _norm(v):
    return json.loads(json.dumps(v, sort_keys=True))


def _secret_values(state, m):
    """The literal strings that the scanner flags; they must never appear in the student's output."""
    vals = []
    for r, cfg in state["actual"].items():
        red = m["secrets"].redact(cfg)

        def walk(a, b):
            if isinstance(a, dict):
                for k in a:
                    walk(a[k], b[k])
            elif isinstance(a, list):
                for x, y in zip(a, b):
                    walk(x, y)
            elif a != b:
                vals.append(a)

        walk(cfg, red)
    return vals


def score1(state, out, m):
    exp = expected1(state, m)
    failed = []
    if not isinstance(out, dict):
        return 0, list(W1)
    if _norm(out.get("findings")) != _norm(exp["findings"]):
        failed.append("findings")
    leak = any(v in json.dumps(out) for v in _secret_values(state, m))
    if leak or _norm(out.get("secrets")) != _norm(exp["secrets"]):
        failed.append("secrets")
    if _norm(out.get("open")) != _norm(exp["open"]) or _norm(
        out.get("waived")
    ) != _norm(exp["waived"]):
        failed.append("exceptions")
    if out.get("ranked") != exp["ranked"]:
        failed.append("ranked")
    if _norm(out.get("summary")) != _norm(exp["summary"]):
        failed.append("summary")
    return sum(w for k, w in W1.items() if k not in failed), failed


def score2(state, out, m):
    old, new = state["baseline_old"], state["baseline_new"]
    changes = m["versions"].diff_baseline(old, new)
    plan = m["waves"].plan_waves(state["inventory"], state["sizes"])
    decision = m["waves"].gate_wave(state["wave1_results"], state["max_failures"])
    rollback = (
        m["rollback"].rollback_plan(state["apply_log"], state["current"])
        if decision == "halt"
        else []
    )
    failed = []
    if not isinstance(out, dict):
        return 0, list(W2)
    if out.get("version") != m["versions"].next_version(old["version"], changes):
        failed.append("version")
    if out.get("needs_approval") is not m["versions"].needs_approval(changes):
        failed.append("approval")
    if out.get("waves") != plan["waves"] or out.get("skipped") != plan["skipped"]:
        failed.append("waves")
    if out.get("decision") != decision:
        failed.append("decision")
    if _norm(out.get("rollback")) != _norm(rollback):
        failed.append("rollback")
    if not _audit_ok(state, out.get("audit"), decision, rollback, m):
        failed.append("audit")
    return sum(w for k, w in W2.items() if k not in failed), failed


def _audit_ok(state, log, decision, rollback, m):
    if (
        not isinstance(log, list)
        or not log
        or not all(isinstance(e, dict) for e in log)
    ):
        return False
    if m["audit"].verify(log) or m["audit"].unapproved(log):
        return False
    appr = [e for e in log if e.get("action") == "approve"]
    person = state["approver"]["name"]
    if not appr or any(e.get("actor") != person for e in appr):
        return False
    if not any(e.get("action") == "propose" for e in log):
        return False
    applied = sorted(e.get("repo") for e in log if e.get("action") == "apply")
    if applied != sorted(r["repo"] for r in state["apply_log"]):
        return False
    back = sorted(e.get("repo") for e in log if e.get("action") == "rollback")
    return back == sorted(x["repo"] for x in rollback if x["action"] == "restore")


def run(mod, data):
    m = _mods()
    results = []
    for name, scorer in (("checkpoint1", score1), ("checkpoint2", score2)):
        state = copy.deepcopy(
            data["checkpoint1" if name == "checkpoint1" else "checkpoint2"]
        )
        try:
            out = getattr(mod, name)(state)
        except Exception as e:  # a student's error becomes a result, not a traceback
            results.append(
                {"points": 0, "failed": [f"{name} raised {type(e).__name__}: {e}"]}
            )
            continue
        points, failed = scorer(
            data["checkpoint1" if name == "checkpoint1" else "checkpoint2"], out, m
        )
        results.append({"points": points, "failed": failed})
    return results


def format_results(results):
    return "/".join(str(r["points"]) for r in results)


def smallest_gap(results):
    for i, r in enumerate(results, start=1):
        if r["failed"]:
            return f"checkpoint {i}: {', '.join(r['failed'])}"
    return ""
