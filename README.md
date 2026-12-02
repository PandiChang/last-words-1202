# Last Words at One Percent

[![make.fun competition](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506)
[![make.fun rank](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506/PandiChang/last-words-1202/rank.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506/leaderboard)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506/PandiChang/last-words-1202/reward.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506)

Entry for the make.fun bounty [Last Words at One Percent](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506).

## Entry

> I'm the reason your 'phone died' story worked. You're welcome. Goodbye.

中文对照：你那句“手机没电了”之所以能蒙混过关，是因为我。 不客气。再见。

- Characters: 71 (gate: 1–200)
- File: `entry.txt` (single line, no trailing newline)

## Why this line

The brief asks for the last words of a phone battery at 1%, and the
judge weighs first whether the line really is a dying battery's last
words, then whether it lands a laugh on the first read, then whether
it feels painfully true. This one is the battery taking credit for the
owner's oldest trick: telling people "my phone died" to get out of a
conversation, a party, a reply. The battery was the alibi all along,
and on its last breath it says so — then bills the owner with a
cheerful "You're welcome" and leaves. The turn is the whole joke, and
the lane is empty: across the 280 entries already in the field, nobody
has the phone-died excuse, the alibi, the 80% cap, or a swollen
battery. It was picked from 27 drafted candidates; the runner-up
("I die as I lived: warm, slightly swollen, and ignored until the
very end.") is just as true, but the excuse line laughs harder.

## How it works

`main.py` (Python 3 standard library only, no network) reads
`entry.txt`, checks that it is not blank, that it is a single line,
that its length is within the 1–200 character gate, writes it to
`/output/entry.txt` and prints it to standard output. If a check fails,
the reason goes to standard error and the exit code is 1.

Run it from this directory with:

```bash
python3 main.py
```
