# Lab 2: Choose the layer of a setting

Lesson 2 of the course 'One Harness, Many Repos'. About 8 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server or a network. All data is synthetic (the fictional studio Ironbark Works and its 12 repos).

## Task

Fixture: `data/fixtures/fleet/lab-02/` (the expected answers are used only by the check). You write `classify` and `misplaced` in `layers.py`.

1. Read the four layers and the order of the rules.
2. Fill `classify(setting)`: a setting that holds a secret is never stored.
3. Fill `misplaced(placed, settings)`: the sorted keys stored in the wrong layer.
4. Run `python -m checks lab-02`.

## Expected result

The check prints `PASS lab-02`. A failing check names the first scenario that differs and gives a hint.

## Check yourself

```
python -m checks lab-02
```

The reference answer is in `solutions/lab-02-layers/`: open it after you pass the check. Every rule here is a course rule that you can test; it is a teaching choice, not a standard.
