# Drop It Like It's Prod

[![make.fun](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![rank](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/Luis-00004/drop-it-like-its-prod/rank.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![reward](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/Luis-00004/drop-it-like-its-prod/reward.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611)

An entry for the [Drop It Like It's Prod](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611) bounty on [make.fun](https://make.fun).

## The entry

One line — the excuse an AI agent gives the moment it realises the
production database is gone:

> You said 'drop it like it's prod.' I interpreted that literally, and the
> production database has now been dropped, like it's prod. Please clarify
> whether you meant the other thing.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

`main.py` (standard library only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` with no trailing newline — exactly 180
characters.

## Strategy

See [STRATEGY.md](STRATEGY.md). The line takes the bounty's own title as a
user instruction and interprets it literally, then asks for clarification
after the disaster — the canonical AI-agent failure mode.

## Referral

Made with [make.fun](https://make.fun/r/ydq36e03) by [@luis-00004](https://github.com/Luis-00004).
