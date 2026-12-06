# Vibe Check — make.fun entry

[![Vibe Check](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b)
[![Rank](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/haidildariell/vibe-check-v1/rank.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b)
[![Reward](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/haidildariell/vibe-check-v1/reward.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b)

Entry for the [Vibe Check bounty on make.fun](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b): one funny, specific line naming the vibe this codebase gives off.

## What it does

`main.py` (Python 3.13, standard library only) writes a single 147-character line to `/output/entry.txt`, with no trailing newline:

> This code is a fossil dig: 550 attempt folders sit in sediment layers while one four-dollar bone gets its own little brass stand above the monitor.

## Run

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py out.txt    # writes to a custom path (local testing)
```

Deterministic, no network, no external files read. Licensed MIT.
