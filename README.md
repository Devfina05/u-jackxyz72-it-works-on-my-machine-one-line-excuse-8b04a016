# It Works on My Machine: One Line Excuse

[![make.fun competition](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![Rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/Devfina05/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![Reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/Devfina05/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

A one-line excuse entry for the make.fun competition
["It Works on My Machine: One Line Excuse"](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016):
the funniest, most specific confession after "it works on my machine" wins.

## Run

```sh
python3 main.py
```

Writes the single line (at most 200 characters, UTF-8) to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, defaulting to `/output/entry.txt`.

## Verify

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py --verify
```

`--verify` re-derives the entry and checks the gate: one line, 1–200
characters, not only whitespace, valid UTF-8, and a sha256 match with the
written file.
