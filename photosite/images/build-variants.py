#!/usr/bin/env python3
"""Regenerate the responsive WebP/JPEG variants from images/originals/.

    pip install Pillow && python3 images/build-variants.py

For each original it emits <name>-<width>.{webp,jpg} at 800 / 1600 / 2400 px,
skipping any target wider than the original (never upscales) and always
including the original's native width as the largest variant.
"""
import os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "originals")
TARGETS = (800, 1600, 2400)

for fn in sorted(os.listdir(SRC)):
    if not fn.lower().endswith((".jpg", ".jpeg")):
        continue
    name = os.path.splitext(fn)[0]
    src = Image.open(os.path.join(SRC, fn))
    src.load()
    widths = sorted({w for w in TARGETS if w < src.width} | {min(src.width, max(TARGETS))})
    if src.width < min(TARGETS):
        widths = [src.width]
    for w in widths:
        h = round(src.height * w / src.width)
        im = src if w == src.width else src.resize((w, h), Image.LANCZOS)
        im.save(os.path.join(HERE, f"{name}-{w}.jpg"), "JPEG",
                quality=82, optimize=True, progressive=True)
        im.save(os.path.join(HERE, f"{name}-{w}.webp"), "WEBP", quality=80, method=6)
    print(f"{name}: {src.width}x{src.height} -> {widths}")
