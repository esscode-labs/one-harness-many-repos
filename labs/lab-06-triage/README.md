# Lab 6: Rank the drifted repos

Lesson 6 of the course 'One Harness, Many Repos'. About 10 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server or a network. All data is synthetic (the fictional studio Ironbark Works and its 12 repos).

## Task

Fixture: `data/fixtures/fleet/lab-06/` (the expected answers are used only by the check). You write `severity`, `rank_repos` and `fleet_summary` in `triage.py`.

1. Read the four severity levels and the sort order.
2. Fill `severity(code)`.
3. Fill `rank_repos` and `fleet_summary`.
4. Run `python -m checks lab-06`.

## Expected result

The check prints `PASS lab-06`. A failing check names the first scenario that differs and gives a hint.

## Check yourself

```
python -m checks lab-06
```

The reference answer is in `solutions/lab-06-triage/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
