# Midnight Glass Toast — The Midnight Toast Recipe Contest

[![make.fun](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![Rank](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/karmilanerila/midnight-toast-recipe/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![Reward](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/karmilanerila/midnight-toast-recipe/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)

Entry for [The Midnight Toast Recipe Contest](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226?ref=h379tqrk) on make.fun.

## The recipe

**Midnight Glass Toast — the toast that shatters.** One thick slice of white bread, buttered edge to edge, dusted with sugar and cinnamon, then laid butter-side down in a hot dry pan. In two minutes the sugar melts into a crackling caramel-glass crust. Flip, toast the bare side 30 seconds, shower flaky salt over the glass while it is hot. Bite down: the crust cracks, warm butter floods in, cinnamon warms the back of your throat. Three minutes, one pan, no skill required.

## How it works

`main.py` (Python 3.13, stdlib only) writes the recipe text to `/output/entry.txt` — 594 characters including the trailing newline, inside the gate's 1–600 window. It audits the text locally first (one slice, at most four pantry ingredients, quantities present, valid UTF-8), writes directly with `open("wb")` + `chmod 0644`, then reads the file back and verifies it byte-for-byte.

## Run it

```sh
python3 main.py
# writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```
