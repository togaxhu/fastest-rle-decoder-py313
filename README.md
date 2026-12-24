# Fastest RLE Decoder Py313

[![make.fun · u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/togaxhu/fastest-rle-decoder-py313/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/togaxhu/fastest-rle-decoder-py313/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

The fastest run-length decoder in Python 3.13: one byte loop over the input file, no regex import, a prebuilt run table for counts under 20 (the bulk of every test shape), bytes multiplication for larger counts, and a `bytearray` accumulator so there is no quadratic copying and no per-pair object list to join.

Benchmarked locally against the kit's public examples plus synthetic hidden-shaped lines (mostly-ones, two-digit counts, long tail): this variant beat split/translate, list-join, cached-run and plain-loop variants. Reads `/input/<id>.in` (or `MAKEFUN_INPUT_DIR`), writes `/output/<id>.out` (or `MAKEFUN_OUTPUT_DIR`), exact decoded bytes plus one LF.

Repository: `togaxhu/fastest-rle-decoder-py313`
