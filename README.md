# Self-Incriminating Bug Lines — Pressed Send to Test the Send Button

[![make.fun](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![Rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/indra260/self-incriminating-bug-lines-1217/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![Reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/indra260/self-incriminating-bug-lines-1217/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

Entry for the make.fun bounty "Self-Incriminating Bug Lines: The
Long Comedy Jam": one bug-report subject line, written
deterministically to `/output/entry.txt`.

The reporter complains that email sent their resignation to their
boss — then confesses, in escalating steps, to writing it,
addressing it, and pressing Send to test the Send button. The
blunder is unmistakable, the stakes need no tech knowledge, and
the turn lands on the last two words.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Standard library only, no network, no randomness. The program
checks its own output against the 1–200 character gate, the
single-line shape, and the closing turn before writing.
