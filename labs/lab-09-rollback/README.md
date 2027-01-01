# Lab 9: Plan and verify a rollback

Lesson 9 of the course 'One Harness, Many Repos'. About 9 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server or a network. All data is synthetic (the fictional studio Ironbark Works and its 12 repos).

## Task

Fixture: `data/fixtures/fleet/lab-09/` (the expected answers are used only by the check). You write `rollback_plan` and `verify_rollback` in `rollback.py`.

1. Read the three actions: restore, skip, conflict.
2. Fill `rollback_plan(log, current)`: last applied first.
3. Fill `verify_rollback(before, current)`.
4. Run `python -m checks lab-09`.

## Expected result

The check prints `PASS lab-09`. A failing check names the first scenario that differs and gives a hint.

## Check yourself

```
python -m checks lab-09
```

The reference answer is in `solutions/lab-09-rollback/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
