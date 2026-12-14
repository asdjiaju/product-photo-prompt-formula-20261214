"""Product photo prompt formula entry (gate: entry.txt <= 780 chars)."""

import os
from pathlib import Path

CARD = """PRODUCT PHOTO FORMULA - fill brackets, one slot per retry
SLOTS [PRODUCT]+size [MATERIAL/COLOR] [SCENE] [LIGHT] [ANGLE] [BACKGROUND] [MOOD] [DETAIL]
MASTER "Product photo of [PRODUCT], [MATERIAL/COLOR], [DETAIL] sharp, on [BACKGROUND], [SCENE], [LIGHT], [ANGLE], [MOOD], photorealistic, 65% of frame, copy space top, no people"
NEGATIVE "no distorted logo, gibberish text, warped shape, melted edges, duplicates, harsh reflections, clutter, watermark"
SETTINGS 4:5 feed, 1:1 shop, 9:16 story, style low. Shape right? lock seed, vary scene/light. Blank label, art in post.
EX "Product photo of 75ml hand cream tube, matte sage plastic, silver cap sharp, wet stone, bathroom, window light, 45-degree close-up, spa mood, photorealistic, 65% frame, copy space, no people"+NEGATIVE"""


def write_entry() -> Path:
    assert len(CARD) <= 780, len(CARD)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(CARD, encoding="utf-8")
    return target


if __name__ == "__main__":
    print(write_entry(), len(CARD))
