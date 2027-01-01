# Lab 5: Find drift in one repo

Lesson 5 of the course 'One Harness, Many Repos'. About 10 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server or a network. All data is synthetic (the fictional studio Ironbark Works and its 12 repos).

## Task

Fixture: `data/fixtures/fleet/lab-05/` (the expected answers are used only by the check). You write `drift` in `drift.py`.

1. Read the ten finding codes in the starter.
2. Fill `drift(expected, actual)`.
3. Compare versions as numbers: 2.10 is above 2.9.
4. Run `python -m checks lab-05`.

## Expected result

The check prints `PASS lab-05`. A failing check names the first scenario that differs and gives a hint.

## Check yourself

```
python -m checks lab-05
```

The reference answer is in `solutions/lab-05-drift/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
