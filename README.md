# Fastest Run-Length Decoder in Python 3

[![make.fun · u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/tongsang199712-cyber/makefun-046114c8/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/tongsang199712-cyber/makefun-046114c8/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Decodes run-length encoded text (`a3b2c1` -> `aaabbc`) as fast as
plain Python 3 reasonably allows: the input is handled as bytes, one
compiled regex scans it in C, matches stream through `finditer`
instead of building a tuple list, and the output is a single `join`
of repeated byte chunks. Multi-digit counts work, and a symbol with
no count means one occurrence (`a3bc2` -> `aaabcc`).

It reads the single file in `/input` and writes the decoded string
plus a trailing LF to the same-named file in `/output`.

## Run

```sh
python3 main.py            # /input -> /output
python3 main.py in out     # explicit directories, for local testing
```
