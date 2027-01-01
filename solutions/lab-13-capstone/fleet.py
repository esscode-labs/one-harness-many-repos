"""Lab 13 reference solution: reuses the reference solutions of labs 3 to 11 (loaded by path)."""

import importlib.util
from pathlib import Path

_HERE = Path(__file__).resolve().parent.parent


def _load(folder, name):
    p = _HERE / folder / name
    spec = importlib.util.spec_from_file_location("sol_" + p.stem, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


merge = _load("lab-03-merge", "merge.py")
secrets_scan = _load("lab-04-secrets", "secrets_scan.py")
drift = _load("lab-05-drift", "drift.py")
triage = _load("lab-06-triage", "triage.py")
versions = _load("lab-07-versions", "versions.py")
waves = _load("lab-08-waves", "waves.py")
rollback = _load("lab-09-rollback", "rollback.py")
waivers = _load("lab-10-waivers", "waivers.py")
audit = _load("lab-11-audit-trail", "audit_trail.py")


def checkpoint1(state):
    repos = [r["repo"] for r in state["inventory"]]
    findings = {
        r: drift.drift(
            merge.effective(state["baseline"], state["overrides"][r]),
            state["actual"][r],
        )
        for r in repos
    }
    secrets = {r: secrets_scan.find_secrets(state["actual"][r]) for r in repos}
    rem = waivers.remaining(findings, state["exceptions"], state["today"])
    return {
        "findings": {r: v for r, v in findings.items() if v},
        "secrets": {r: v for r, v in secrets.items() if v},
        "open": rem["open"],
        "waived": rem["waived"],
        "ranked": [
            x["repo"] for x in triage.rank_repos(rem["open"], state["inventory"])
        ],
        "summary": triage.fleet_summary({r: rem["open"].get(r, []) for r in repos}),
    }


def checkpoint2(state):
    old, new = state["baseline_old"], state["baseline_new"]
    changes = versions.diff_baseline(old, new)
    plan = waves.plan_waves(state["inventory"], state["sizes"])
    decision = waves.gate_wave(state["wave1_results"], state["max_failures"])
    back = (
        rollback.rollback_plan(state["apply_log"], state["current"])
        if decision == "halt"
        else []
    )
    ref = state["ref"]
    log = []
    log = audit.append(
        log,
        {
            "actor": state["requester"],
            "action": "propose",
            "repo": "*",
            "ref": ref,
            "detail": "baseline change",
        },
    )
    log = audit.append(
        log,
        {
            "actor": state["approver"]["name"],
            "action": "approve",
            "repo": "*",
            "ref": ref,
            "detail": state["approver"]["role"],
        },
    )
    for e in state["apply_log"]:
        log = audit.append(
            log,
            {
                "actor": state["requester"],
                "action": "apply",
                "repo": e["repo"],
                "ref": ref,
                "detail": f"{e['from']}->{e['to']}",
            },
        )
    for x in back:
        if x["action"] == "restore":
            log = audit.append(
                log,
                {
                    "actor": state["requester"],
                    "action": "rollback",
                    "repo": x["repo"],
                    "ref": ref,
                    "detail": x["version"],
                },
            )
    return {
        "version": versions.next_version(old["version"], changes),
        "needs_approval": versions.needs_approval(changes),
        "waves": plan["waves"],
        "skipped": plan["skipped"],
        "decision": decision,
        "rollback": back,
        "audit": log,
    }
