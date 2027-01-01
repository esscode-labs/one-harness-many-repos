# Lab 1: Lint the fleet inventory

Lesson 1 of the course 'One Harness, Many Repos'. About 9 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server or a network. All data is synthetic (the fictional studio Ironbark Works and its 12 repos).

## Task

Fixture: `data/fixtures/fleet/lab-01/` (the expected answers are used only by the check). You write `inventory_lint` and `coverage` in `inventory.py`.

1. Read the record fields and the five codes in the starter.
2. Fill `inventory_lint(records)`: sorted `repo:CODE` strings.
3. Fill `coverage(records)`: totals and a count per valid tier.
4. Run `python -m checks lab-01`.

## Expected result

The check prints `PASS lab-01`. A failing check names the first scenario that differs and gives a hint.

## Check yourself

```
python -m checks lab-01
```

The reference answer is in `solutions/lab-01-inventory/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
