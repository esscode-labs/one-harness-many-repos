# One Harness, Many Repos: playground

For use with the course. Synthetic data, a fictional studio (Ironbark Works, domain `ironbark.example.test`) with a fleet of 12 repos; nothing here is a real company, repo, person, benchmark or tool.

Practice repository for the course on keeping one shared guard setup (instruction sections, hooks, permission rules, checks) consistent across many repositories: an inventory, a shared baseline with per-repo overrides, secrets kept out of the shared config, drift detection and triage, versioned and staged rollout, rollback, exceptions with a recorded approval, an audit trail and onboarding. Every lab runs **offline** with the Python standard library only: no network, no server, no key. Each lab is a small checker or calculator you write; the last lab is a capstone with two checkpoints graded by a scorer. pytest is used only for this repository's own tests.

The setting names, modes and thresholds used by the checks (for example: a locked hook can never be set weaker, an exception lasts at most 90 days, the first wave never holds a critical repo) are **course rules** so that you can test your code. They are teaching choices, not standards of any tool, and every value in the fixtures is invented. The config format is the course's own simplified shape, not the format of any product.

## Start in 3 steps

**GitHub Codespaces**
1. Click "Use this template", then "Open in a codespace".
2. Wait for the container to build (it installs pytest by itself).
3. In the terminal run `python -m checks all`. You should see 13 lines starting with FAIL: the labs are not done yet. That is the starting point.

**Local (Python 3.12 or newer)**
1. Clone the repository and open the folder.
2. `python -m venv .venv`, activate it, then `pip install -r requirements.txt`.
3. Run `python -m checks all`.

## How it works

- `labs/lab-NN-slug/`: one folder per lesson with a README (English and Spanish) and the starter file. Commands run from this root folder.
- `data/fixtures/fleet/lab-NN/`: the scenarios the checks use; the expected answers sit next to them. Lab 13 uses `sim.json` (two checkpoints).
- `solutions/`: the reference solutions. Open them only after you try. The lab 13 scorer builds its expected answers from the reference solutions of labs 3 to 11, so keep that folder in place.
- `checks/`: `python -m checks lab-03` prints PASS or FAIL with a hint. `python -m checks all` checks every lab. `--solutions` checks the reference solutions. `checks/sim.py` is the lab 13 scorer.
- `tests/`: `pytest -q` tests the repository itself: starters fail with a hint, solutions pass, the scorer gives 100 to the reference answers, shared files are byte-identical to the sibling playground `django-first-app-safely`.

## Labs

| Lab | Lesson | Folder | You write |
|---|---|---|---|
| 01 | 1 | `labs/lab-01-inventory/` | `inventory.py` |
| 02 | 2 | `labs/lab-02-layers/` | `layers.py` |
| 03 | 3 | `labs/lab-03-merge/` | `merge.py` |
| 04 | 4 | `labs/lab-04-secrets/` | `secrets_scan.py` |
| 05 | 5 | `labs/lab-05-drift/` | `drift.py` |
| 06 | 6 | `labs/lab-06-triage/` | `triage.py` |
| 07 | 7 | `labs/lab-07-versions/` | `versions.py` |
| 08 | 8 | `labs/lab-08-waves/` | `waves.py` |
| 09 | 9 | `labs/lab-09-rollback/` | `rollback.py` |
| 10 | 10 | `labs/lab-10-waivers/` | `waivers.py` |
| 11 | 11 | `labs/lab-11-audit-trail/` | `audit_trail.py` |
| 12 | 12 | `labs/lab-12-onboarding/` | `onboard.py` |
| 13 | 13 | `labs/lab-13-capstone/` | `fleet.py` |

## Honest limits

- The checks read data you give them. No lab installs a hook, edits a real settings file, touches a real repository or calls an assistant.
- Secret detection here is by key name and a small shape pattern: it finds the planted examples, not every secret in the world.
- The hash chain of lab 11 shows that entries were edited or removed in the middle; it does not prove that the last entries were not cut off, and it is not a signature.
- Versions, dates, fleets and every finding come from invented numbers; they say nothing about any real team.
