# Lab 3: Merge a baseline with overrides

Lesson 3 of the course 'One Harness, Many Repos'. About 10 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server or a network. All data is synthetic (the fictional studio Ironbark Works and its 12 repos).

## Task

Fixture: `data/fixtures/fleet/lab-03/` (the expected answers are used only by the check). You write `effective` and `violations` in `merge.py`.

1. Read how the three locks work (`hooks.<id>`, `deny`, `checks.<name>`).
2. Fill `effective(baseline, *overrides)`: apply the overrides in order and skip what a lock refuses.
3. Fill `violations(...)`: the sorted strings of what was skipped.
4. Run `python -m checks lab-03`.

## Expected result

The check prints `PASS lab-03`. A failing check names the first scenario that differs and gives a hint.

## Check yourself

```
python -m checks lab-03
```

The reference answer is in `solutions/lab-03-merge/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
