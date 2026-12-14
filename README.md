# He Clocked In First

[![make.fun bounty](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![make.fun rank](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb.svg?type=rank)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![make.fun reward](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb.svg?type=reward)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)

Entry for the make.fun bounty
[The Funniest One-Line Late Excuse](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb).

## The line

> At 7:12 Pak Dedi's goat Bambang ate my office badge, chased the 7:20 bus
> for 3 stops, then headbutted the depot gate open — he clocked in first.

## How it won

`main.py` holds 32 candidate excuses. Every candidate follows the same
recipe: a named or numbered specific detail, a weird escalation, and a
closing twist of at most six words. A deterministic rubric scores
specificity, escalation verbs, vivid nouns, twist brevity, and length.
Two pairwise rounds (best seed against worst seed) cut the field
32 -> 16 -> 8, and the highest-scoring survivor is printed.

The champion scores 91 against a field median of 55.5 and a runner-up
of 75 - it is the only candidate with two clock times, a named goat,
three escalation beats, and a four-word twist that reframes the whole
excuse: the goat did not just delay the narrator, it replaced him.

## Run

```sh
python3 main.py
```

Pure Python standard library, deterministic, byte-identical across runs.
