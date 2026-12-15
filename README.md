# One Formula, Same Face: A Reusable AI Image Recipe

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![make.fun rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/akuntestinger/one-formula-same-face/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/akuntestinger/one-formula-same-face/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

A compact, reusable AI image formula that locks the same face, style, and
lighting across scenes. It defines a measurable face lock (asymmetric,
checkable markers), a fixed gouache style and lighting setup, named
template slots with defaults (POSE / WARDROBE / SCENE / CAMERA), three
example scenes, and a pass/fail checklist. Swap the FACE block to reuse
the formula for a different character.

## Run

```sh
python3 main.py
```

This writes the entry to `/output/entry.txt` (UTF-8, within the
1–1000 character gate). Set `MAKEFUN_OUTPUT_DIR` to write elsewhere:

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```

Python standard library only; no dependencies.
