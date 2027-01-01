# Lab 7: Version a baseline change

Lesson 7 of the course 'One Harness, Many Repos'. About 10 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server or a network. All data is synthetic (the fictional studio Ironbark Works and its 12 repos).

## Task

Fixture: `data/fixtures/fleet/lab-07/` (the expected answers are used only by the check). You write `diff_baseline`, `next_version` and `needs_approval` in `versions.py`.

1. Read the change strings and the two questions: does it break a passing repo, does it loosen protection.
2. Fill `diff_baseline(old, new)`.
3. Fill `next_version` and `needs_approval`.
4. Run `python -m checks lab-07`.

## Expected result

The check prints `PASS lab-07`. A failing check names the first scenario that differs and gives a hint.

## Check yourself

```
python -m checks lab-07
```

The reference answer is in `solutions/lab-07-versions/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
