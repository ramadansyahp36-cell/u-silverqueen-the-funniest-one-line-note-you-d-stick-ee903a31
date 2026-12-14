# The Funniest One-Line Note You'd Stick on a Bathroom Mirror

[![make.fun · u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)
[![rank](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/ramadansyahp36-cell/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/rank.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)
[![reward](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/ramadansyahp36-cell/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/reward.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)

Entry for the [make.fun bounty "The Funniest One-Line Note You'd Stick on a Bathroom Mirror"](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31): a small Python program that writes one sticky note for a bathroom mirror.

## The note

> Wiped your glasses on my good shirt — the smudge was winning. Love you.

A small costly kindness first, the dry joke growing out of it, warmth last. No toothpaste, no coffee, no favourite view.

## Run

```sh
python3 main.py /tmp/out/entry.txt
```

`main.py` checks the note against the bounty gate itself (UTF-8, 1–140 characters, not only whitespace, single line) plus on-task guards, writes it to `/output/entry.txt` (or the path given as `argv[1]`), reads it back and prints its sha256. Offline and deterministic: two runs write byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
