# Lab 13: Capstone: audit the fleet and roll out a change

Lesson 13 of the course 'One Harness, Many Repos'. About 16 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server or a network. All data is synthetic (the fictional studio Ironbark Works and its 12 repos).

## Task

Fixture: `data/fixtures/fleet/lab-13/` (the expected answers are used only by the check). You write `checkpoint1` and `checkpoint2` in `fleet.py`.

1. Read the state and the result of both checkpoints in the starter.
2. Checkpoint 1: audit the 12 repos (findings, secrets, exceptions, ranking, summary).
3. Checkpoint 2: plan the rollout of the new baseline, decide after wave 1, plan the rollback and write the audit log.
4. Run `python -m checks lab-13`. The goal is `100/100`.
5. Run `python -m checks lab-13`.

## Expected result

The check prints `PASS lab-13`. A failing check names the first scenario that differs and gives a hint.

## Check yourself

```
python -m checks lab-13
```

The reference answer is in `solutions/lab-13-capstone/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
