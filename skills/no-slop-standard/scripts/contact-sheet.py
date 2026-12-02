"""Tile page/frame images into contact sheets for an eye test.

    python contact-sheet.py <folder-or-glob> <out.png> [--cols 6] [--width 300] [--per-sheet 36]

Writes out.png, or out-01.png, out-02.png ... when there are more images than --per-sheet.
Each tile is labelled with its file name, so a defect can be traced back to the page.
Needs Pillow (pip install pillow).

Page images from a PDF: python pdf-pages.py file.pdf pages/   (pypdfium2, no poppler needed)
Video frames:          ffmpeg -i video.mp4 -vf fps=1/5 frames/%04d.png
"""
import argparse
import glob
import math
import os

from PIL import Image, ImageDraw


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src')
    ap.add_argument('out')
    ap.add_argument('--cols', type=int, default=6)
    ap.add_argument('--width', type=int, default=300)
    ap.add_argument('--per-sheet', type=int, default=36)
    a = ap.parse_args()

    if os.path.isdir(a.src):
        files = sorted(f for ext in ('png', 'jpg', 'jpeg', 'webp') for f in glob.glob(os.path.join(a.src, f'*.{ext}')))
    else:
        files = sorted(glob.glob(a.src))
    if not files:
        raise SystemExit(f'no images in {a.src}')

    chunks = [files[i:i + a.per_sheet] for i in range(0, len(files), a.per_sheet)]
    base, ext = os.path.splitext(a.out)
    for n, chunk in enumerate(chunks, 1):
        thumbs = []
        for f in chunk:
            im = Image.open(f).convert('RGB')
            h = round(im.height * a.width / im.width)
            thumbs.append((os.path.basename(f), im.resize((a.width, h))))
        cell_h = max(t.height for _, t in thumbs) + 22
        rows = math.ceil(len(thumbs) / a.cols)
        sheet = Image.new('RGB', (a.cols * (a.width + 8) + 8, rows * (cell_h + 8) + 8), 'white')
        d = ImageDraw.Draw(sheet)
        for i, (name, t) in enumerate(thumbs):
            x = 8 + (i % a.cols) * (a.width + 8)
            y = 8 + (i // a.cols) * (cell_h + 8)
            sheet.paste(t, (x, y + 20))
            d.rectangle([x - 1, y + 19, x + t.width, y + 20 + t.height], outline='#999')
            d.text((x, y + 4), name[:40], fill='black')
        path = a.out if len(chunks) == 1 else f'{base}-{n:02}{ext}'
        sheet.save(path)
        print(f'{path}: {len(chunk)} images')


if __name__ == '__main__':
    main()
