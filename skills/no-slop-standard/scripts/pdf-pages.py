"""Rasterize PDF pages to PNG for the eye test and the phone check. No poppler needed.

    python pdf-pages.py <file.pdf> <out-folder> [--scale 1.5] [--phone]

--phone renders each page at the pixel width a phone shows it (390 CSS px x DPR 3 = 1170 px), so
reading the PNG at 100% tells you what a reader sees on a phone without zooming.
Needs pypdfium2 (pip install pypdfium2).
"""
import argparse
import os

import pypdfium2 as pdfium


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('pdf')
    ap.add_argument('out')
    ap.add_argument('--scale', type=float, default=1.5)
    ap.add_argument('--phone', action='store_true')
    a = ap.parse_args()

    os.makedirs(a.out, exist_ok=True)
    pdf = pdfium.PdfDocument(a.pdf)
    for i in range(len(pdf)):
        page = pdf[i]
        scale = (1170 / page.get_width()) if a.phone else a.scale
        page.render(scale=scale).to_pil().save(os.path.join(a.out, f'{i + 1:03}.png'))
    print(f'{len(pdf)} pages -> {a.out}')


if __name__ == '__main__':
    main()
