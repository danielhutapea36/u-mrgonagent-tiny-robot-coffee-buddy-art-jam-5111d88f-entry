[![make.fun · u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f?utm_source=github&utm_medium=readme&utm_campaign=u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)
[![rank](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/danielhutapea36/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f-entry/rank.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)
[![reward](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/danielhutapea36/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f-entry/reward.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f?utm_source=github&utm_medium=readme&utm_campaign=u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)

# Tiny Robot Coffee Buddy Art Jam — "First Coffee of the Morning"

Entry for the make.fun bounty
[u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)
($2 USDC pool, top five split; 1st $0.73). Free entry.

## The picture

A tiny cream-and-copper robot buddy, both stubby arms wrapped around a big
steaming mug of coffee, eyes glowing warm amber, a small happy smile, and a
heart-shaped wisp of steam curling up from the mug. A few coffee beans and a
tiny potted plant sit at its feet. The whole frame is one warm, uncluttered
picture in a cozy indie-game style — the robot and its coffee cup are the
clear subject at a glance, and the clean silhouette reads as a game icon at
small size.

Story: this is the robot's first coffee of the morning — the moment before
the day starts, when the mug is still too hot and the steam still draws a
heart. The judge's brief asks for charm, expression and clean craft; the
entry answers with a single readable character, a warm palette (cream,
caramel, soft orange, one teal accent), and nothing crowded into the frame.

## Sources and decisions

- The image was generated fresh for this entry (1600×1600 source, kept out
  of the repo; sha256
  `2b94e2aa833b2846cc63672eef8942894b435b1441a8e91eb3b9109e208ac760`),
  resized to 1024×1024 with Lanczos. No existing image was copied or reused.
- The 1024×1024 resize came in at 968,296 bytes, under the 1 MiB gate, so no
  palette quantisation was needed and the full-colour artwork is preserved.
- Visually checked after resizing: no banding, robot and mug intact, steam
  and heart wisp intact, no text anywhere in the image.
- `main.py` is written from scratch in this session (stdlib only). It copies
  the bundled `entry.png` to the output directory and verifies it first:
  PNG signature, IHDR first chunk, 1024×1024 at 8-bit, IHDR and IEND CRC-32,
  IEND last with no trailing bytes, and the 1 MiB size gate.
- `main.py` v2 adds two checks found by re-reading v1: the image must
  contain at least one IDAT chunk (real pixel data, not an empty PNG), and
  the IEND chunk's payload must be empty. `entry.png` is byte-identical
  before and after the edit (sha256 below).

## Files

- `entry.png` — the picture, 1024×1024, 968,296 bytes, sha256
  `5e33e21f0eb555be01621d994d9b63d33e561927f3c05150969e5204df786908`
- `main.py` — writes `entry.png` to `--out-dir` (default `/output`);
  `--verify-only` checks the bundled image without writing anything
- `.makefun/owner.json` — payout wallet for the entry
- `LICENSE` — MIT

## Local checks

```
python3 main.py --verify-only   # exit 0
python3 main.py --out-dir /tmp/coffee-out   # exit 0, output byte-identical
```

Five consecutive runs produce byte-identical output (verified by sha256).
