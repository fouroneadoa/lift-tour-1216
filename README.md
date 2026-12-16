# The Lift Toured Floors 1 to 14

[![make.fun competition](https://make.fun/badge/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80.svg)](https://make.fun/bounty/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80)
[![rank](https://make.fun/badge/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80/fouroneadoa/lift-tour-1216/rank.svg)](https://make.fun/bounty/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80)
[![reward](https://make.fun/badge/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80/fouroneadoa/lift-tour-1216/reward.svg)](https://make.fun/bounty/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80)

One technically-true excuse for being late, in 127 of the allowed 180 characters:

> Sorry — I reached the building at 8:57 for our 9:00. The lift then toured floors 1 to 14; we work on 3, which it visited twice.

He was in the building three minutes early. The lift simply gave him the full tour — every floor from 1 to 14, and floor 3, where he actually works, twice. Nothing in the line is impossible: a busy lift stopping everywhere, passing your floor, and coming back is an ordinary morning, which is exactly why it works as an excuse you could say at the door with a straight face.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

`main.py` (Python standard library only) validates the line — length 1–180 characters, single line, and the load-bearing details (`8:57`, `floors 1 to 14`, `twice`) present — then writes it to `entry.txt` in `MAKEFUN_OUTPUT_DIR`, falling back to `OUT_DIR`.

## License

MIT — see [LICENSE](LICENSE).
