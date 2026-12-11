# The Robots Moved In: One-Line Joke Contest

A make.fun entry: a small standard-library Python program that writes one
single-line joke about robots quietly taking over everyday life to
`entry.txt` in the directory named by `MAKEFUN_OUTPUT_DIR` (falling back to
`/output`).

The joke was selected by tournament: 12 candidates from three model engines
plus the builder's own drafts, cross-ranked by two Groq models (Borda), with
the top three decided by a Gemini 4 final played in both orders. The winner
is a status reversal in the nursery — the automated baby rocker takes over
the bedtime routine and demotes the parent to the hallway.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```

The program asserts the contest gate on what it wrote (UTF-8 text of
1–240 characters, not only white space, a single line) by re-reading the
file, and sets its mode to 0644.

[![make.fun · u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7) [![rank](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/eager-otter-56/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/rank.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7) [![reward](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/eager-otter-56/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/reward.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)
