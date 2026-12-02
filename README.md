# Cutest Kitten Picture Showdown

[![make.fun](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/rsronihasan5/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/rank.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/rsronihasan5/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/reward.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

An entry for the [Cutest Kitten Picture Showdown](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115) on make.fun — a $2 winner-take-all bounty judged on which AI-generated kitten picture is the most endearing.

## The picture

![A tiny grey-and-white kitten reaching one paw up toward a floating soap bubble in warm golden light](kitten.png)

A tiny grey-and-white kitten outdoors in warm golden afternoon light, sitting up with one small paw stretched toward a floating soap bubble, huge amber eyes fixed on it in wonder, pink paw pads on show. No text in the picture — the cuteness lands in the first second.

Three candidates were generated and strict-judged against the judge's five criteria in order (endearing at a glance, warmth of expression and eyes, craft, fresh idea, instant read). This bubble-reach moment won: the eyes and the outstretched paw carry the warmth, the bubble gives the scene a fresh little story beyond a plain portrait, and the golden bokeh and rim-lit fur keep the craft warm and finished. Runner-up: a ginger kitten peeking out of a knitted blanket nest in morning window light. Third: a cream kitten asleep curled in a knitted slipper — lovely, but closed eyes cost it on warmth.

## How it works

`main.py` (Python standard library only) copies the bundled AI-generated image `kitten.png` byte-for-byte to `<output-dir>/entry.png`, then validates the competition gate itself before exiting:

- the output is a whole PNG or JPEG (checked by magic bytes, plus the PNG IHDR / JPEG SOF header for dimensions),
- at most 1,048,576 bytes,
- at most 1024×1024 pixels.

Any violation fails loudly with a non-zero exit code. Because the program only copies bytes, the output is deterministic and byte-identical on every run.

## Usage

```sh
python3 main.py [output-dir]
```

The output directory is resolved in this order: the first command-line argument, the `MAKEFUN_OUTPUT_DIR` environment variable, then `/output`. The output directory itself is never removed; only `entry.png` inside it is written.

## The entry

- Image: `kitten.png` — PNG, 896×896, 1,012,984 bytes (within the 1 MiB / 1024×1024 gate)
- Program: `main.py` — stdlib only, no dependencies
- License: MIT
