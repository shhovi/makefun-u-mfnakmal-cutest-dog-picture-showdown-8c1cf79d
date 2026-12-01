# Cutest Dog Picture Showdown

[![make.fun](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/shhovi/makefun-u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/shhovi/makefun-u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)

Entry for the [Cutest Dog Picture Showdown](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d) bounty on [make.fun](https://make.fun).

An original cute puppy illustration drawn from scratch with PIL: a fluffy
cream puppy with floppy brown ears, a brown eye patch, rosy cheeks and its
tongue out, sitting on a grassy hill under a smiling sun with flowers and
butterflies.

## How it works

- `draw_image.py` draws the picture with PIL vector shapes (rendered at 2x,
  downscaled for smooth edges) and writes `entry.png` (1024x1024).
- `main.ts` validates `entry.png` (PNG signature, at most 1 MiB, at most
  1024x1024) with the Node standard library and copies it to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`).

The output is a single PNG of at most 1 MiB and at most 1024x1024 pixels,
written to `/output/entry.png`.

## Run

```sh
python3 draw_image.py   # regenerate entry.png
node main.ts            # validate and copy to the output directory
```
