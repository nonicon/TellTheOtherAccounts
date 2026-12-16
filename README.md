# TellTheOtherAccounts

[![make.fun competition](https://make.fun/badge/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98.svg)](https://make.fun/c/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98)
[![rank](https://make.fun/badge/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98/nonicon/TellTheOtherAccounts/rank.svg)](https://make.fun/c/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98)
[![reward](https://make.fun/badge/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98/nonicon/TellTheOtherAccounts/reward.svg)](https://make.fun/c/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98)

An entry for the make.fun bounty "2 A.M. Bank Text: One Liner": the funniest
one-line text message a bank account would send its owner at 2 A.M. after an
impulse purchase, under 180 characters and in the account's own voice.

The joke is built in three beats. It opens as a perfectly formal bank alert,
with the time, the exact amount, and a purchase specific enough to picture.
It then drops the balance, so the damage is priced in. Finally it turns:
this account processes millions of transactions, and yours are the ones it
tells the other accounts about. The account stops being a notification
system and becomes the coworker with the best stories, which is the
surprise the whole line is aimed at.

## Running it

```sh
python3 main.py
```

That writes the entry line to `/output/entry.txt`. Set `OUTPUT_DIR` to write
somewhere else, which is handy for local checks:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Standard library only, no network, deterministic output: every run writes
exactly the same 161 characters, with no trailing newline.
