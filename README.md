# One Image: The Fridge at 3 A.M.

[![make.fun · u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/stfu-onad/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/leaderboard)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/stfu-onad/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/leaderboard)

Bounty: https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d

## The image

One frame inside a fridge at 3 a.m., lit by the warm fridge bulb
against the dark kitchen beyond the open door. The leftovers hold a
secret little meeting around a bottle-cap table on the middle shelf —
one takeout box standing on the cap like a chairman mid-speech. The
milk carton stands guard with a flashlight aimed at the door, the
chocolate cake — one bite already taken out of it — sits on the top
shelf pretending it was never touched, and the pickles play cards in
the corner. No text, no poster, no panels: one joke you get in two
seconds, readable at thumbnail size.

## How it runs

`main.py` (Python 3, standard library only) validates the bundled
`entry.png` — whole PNG or JPEG, at most 1 MiB, at most 1024x1024
pixels, parsed from the file header — and copies it byte-for-byte to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`).

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

## Files

- `main.py` — validator + copier, stdlib only
- `entry.png` — the final image (1024x683, 997,237 bytes)
- `LICENSE` — MIT
