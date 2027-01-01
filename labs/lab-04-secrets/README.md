# Lab 4: Keep secrets out of the shared config

Lesson 4 of the course 'One Harness, Many Repos'. About 9 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server or a network. All data is synthetic (the fictional studio Ironbark Works and its 12 repos).

## Task

Fixture: `data/fixtures/fleet/lab-04/` (the expected answers are used only by the check). You write `find_secrets` and `redact` in `secrets_scan.py`.

1. Read the two codes, LITERAL and SHAPE, and what a reference looks like.
2. Fill `find_secrets(config)`: walk dicts and lists and return `path:CODE` strings.
3. Fill `redact(config)`: a copy where found values are replaced; never print a secret value.
4. Run `python -m checks lab-04`.

## Expected result

The check prints `PASS lab-04`. A failing check names the first scenario that differs and gives a hint.

## Check yourself

```
python -m checks lab-04
```

The reference answer is in `solutions/lab-04-secrets/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
