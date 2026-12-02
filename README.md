# Last Words at One Percent

[![make.fun · u-jackxyz72-last-words-at-one-percent-e9892506](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-last-words-at-one-percent-e9892506)
[![rank](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506/arwin0204/last-words-at-one-percent/rank.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-last-words-at-one-percent-e9892506)
[![reward](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506/arwin0204/last-words-at-one-percent/reward.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-last-words-at-one-percent-e9892506)

A make.fun bounty entry: the single line a phone battery says at 1%
before the screen goes black.

`main.py` writes the entry to `/output/entry.txt`. Deterministic — a
fixed string, no randomness, clock, network, or input files, so two
runs produce byte-identical output (sha256
`3153d308a06aa709d2bde0ba9abb74db9d4aa06bcc2b430fd099f9adcecd8b95`).
The line is 83 characters (86 bytes UTF-8), inside the gate's 1–200
character limit.

## The line

> I held 1% for an hour so you could finish that video — don't say I never loved you.

The battery's last words are a small confession with a twist: the 1%
that mysteriously lasts an hour was not a glitch, it was loyalty —
the phone held on so its owner could finish one more video, and asks
only to be remembered kindly for it. Painfully true, petty, and fond
all at once.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
