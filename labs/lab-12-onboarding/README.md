# Lab 12: Onboard a repo in an hour

Lesson 12 of the course 'One Harness, Many Repos'. About 9 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server or a network. All data is synthetic (the fictional studio Ironbark Works and its 12 repos).

## Task

Fixture: `data/fixtures/fleet/lab-12/` (the expected answers are used only by the check). You write `onboard_gaps` and `onboard_plan` in `onboard.py`.

1. Read the seven gap codes and the fixed order of the steps.
2. Fill `onboard_gaps(state)`.
3. Fill `onboard_plan(gaps, minutes)`: order, total and whether it fits in 60 minutes.
4. Run `python -m checks lab-12`.

## Expected result

The check prints `PASS lab-12`. A failing check names the first scenario that differs and gives a hint.

## Check yourself

```
python -m checks lab-12
```

The reference answer is in `solutions/lab-12-onboarding/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
