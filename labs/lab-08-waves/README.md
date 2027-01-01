# Lab 8: Plan a staged rollout

Lesson 8 of the course 'One Harness, Many Repos'. About 10 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server or a network. All data is synthetic (the fictional studio Ironbark Works and its 12 repos).

## Task

Fixture: `data/fixtures/fleet/lab-08/` (the expected answers are used only by the check). You write `plan_waves`, `gate_wave` and `untouched` in `waves.py`.

1. Read the wave rules: frozen repos skipped, critical repos never in wave 1.
2. Fill `plan_waves(repos, sizes)`.
3. Fill `gate_wave` (no results means halt) and `untouched`.
4. Run `python -m checks lab-08`.

## Expected result

The check prints `PASS lab-08`. A failing check names the first scenario that differs and gives a hint.

## Check yourself

```
python -m checks lab-08
```

The reference answer is in `solutions/lab-08-waves/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
