# -*- coding: utf-8 -*-
"""Build preview/contact-sheet.jpg from preview/slide-XX.png (optional; requires Pillow)."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import sys

sys.stdout.reconfigure(encoding='utf-8')
root = Path(__file__).resolve().parent.parent
prev = root / 'preview'
cols, rows, w, h, gap = 3, 5, 600, 338, 22
bg = (10, 24, 48)
sheet = Image.new('RGB', (cols * w + (cols + 1) * gap, rows * h + (rows + 1) * gap), bg)
for i in range(15):
    c, r = i % cols, i // cols
    im = Image.open(prev / f'slide-{i + 1:02d}.png').convert('RGB').resize((w, h), Image.Resampling.LANCZOS)
    x, y = gap + c * (w + gap), gap + r * (h + gap)
    sheet.paste(im, (x, y))
out = prev / 'contact-sheet.jpg'
sheet.save(out, quality=92, optimize=True, progressive=True)
print('saved', out, sheet.size, out.stat().st_size)