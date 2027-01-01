# Lab 11: A chained audit trail

Lesson 11 of the course 'One Harness, Many Repos'. About 10 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server or a network. All data is synthetic (the fictional studio Ironbark Works and its 12 repos).

## Task

Fixture: `data/fixtures/fleet/lab-11/` (the expected answers are used only by the check). You write `append`, `verify` and `unapproved` in `audit_trail.py`.

1. Read how seq, prev and hash are built.
2. Fill `append(log, entry)`: return a new list.
3. Fill `verify(log)` and `unapproved(log)`.
4. Run `python -m checks lab-11`.

## Expected result

The check prints `PASS lab-11`. A failing check names the first scenario that differs and gives a hint.

## Check yourself

```
python -m checks lab-11
```

The reference answer is in `solutions/lab-11-audit-trail/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
