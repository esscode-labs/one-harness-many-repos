# Lab 10: Exceptions with an approver and an end date

Lesson 10 of the course 'One Harness, Many Repos'. About 10 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server or a network. All data is synthetic (the fictional studio Ironbark Works and its 12 repos).

## Task

Fixture: `data/fixtures/fleet/lab-10/` (the expected answers are used only by the check). You write `lint_exception` and `remaining` in `waivers.py`.

1. Read the eight codes that make an exception invalid.
2. Fill `lint_exception(exc, today)`.
3. Fill `remaining(findings, exceptions, today)`: only a valid exception waives a finding.
4. Run `python -m checks lab-10`.

## Expected result

The check prints `PASS lab-10`. A failing check names the first scenario that differs and gives a hint.

## Check yourself

```
python -m checks lab-10
```

The reference answer is in `solutions/lab-10-waivers/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
