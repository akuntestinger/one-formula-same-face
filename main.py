#!/usr/bin/env python3
"""Write the reusable AI image formula entry to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = """FACE June Okafor,58: deep-brown matte skin, crow's-feet, square jaw, almond amber eyes gap=1 eye, thick straight brows, flat nose, full lower lip, tooth gap, 3mm mole her-left cheek, black chin bob, grey front-left streak, widow's peak.
STYLE+LIGHT matte gouache dry-brush, paper grain; palette only #F2E3C6 #C96F2E #315C4D #7A2E2E +FACE tones; 3200K key camera-left 45°, soft shadows right, cool rim right, low contrast; no photoreal/gloss/neon.
TEMPLATE paste [FACE]+[STYLE+LIGHT] verbatim {POSE=3/4,eyes to camera}{WARDROBE=mustard coat}{SCENE=cream backdrop}{CAMERA=waist-up,50mm}; neg younger,slim jaw,wrong mole,extra fingers,text. New character: swap FACE.
SCENES (locks fixed): 1 holding oranges,mustard coat,dawn market. 2 fixing radio,green apron,workshop. 3 laughing,umbrella,rust raincoat,bus stop. Mole/gap/streak in all.
CHECK pass=all else reroll: mole her-left; eye gap/shape; tooth gap; widow's peak; age 55-60; key left,shadows right; no palette creep; grain,no gloss; 5 fingers.
"""


def main() -> None:
    # Gate guard: the sealed scorer accepts 1-1000 characters of UTF-8.
    assert 1 <= len(ENTRY) <= 1000
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8")
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
