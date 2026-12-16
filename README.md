# You Are HR

[![make.fun](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)
[![rank](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/rangga-jakti/bathroom-mirror-one-line/rank.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/leaderboard)
[![reward](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/rangga-jakti/bathroom-mirror-one-line/reward.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)

One bathroom-mirror note, written by a small Python program. The
mirror catches you rehearsing an argument for the fourteenth time,
escalates it like an official warning, and turns in the last three
words: the authority being notified is you.

> WARNING: This mirror has seen you rehearse that argument 14
> times. HR has been notified. You are HR.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (override the folder with
`MAKEFUN_OUTPUT_DIR`). Before writing, the program validates the
brief: a single line of at most 140 characters that keeps the
rehearsal scene, the count of 14, and the turn at the very end.
