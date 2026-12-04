# Rendering: HTML → PDF, contact sheets, phone checks

Every make-* skill in this repo uses one rendering pipeline: write HTML + CSS, print to PDF with
Chromium, then look at the result. HTML gives full control over type and layout, and it diffs cleanly.
Unlike a slide tool export, you can rebuild it with one command after every change.

The scripts live in this skill's `scripts/` folder. Below, `$NS` stands for that skill's folder, e.g.
`~/.claude/skills/storytelling-standard` or `.claude/skills/storytelling-standard`.

## Setup (once per project folder)

```bash
npm i -D playwright-core           # run in the folder you print from; the script resolves it from there
npx playwright install chromium    # or set CHROME_PATH to an installed Chrome/Edge
pip install pillow pypdfium2
```

Page margin boxes (`@page { @bottom-left { ... } }`, used for footers) need Chromium 131 or newer.

## Print to PDF

```bash
node "$NS/scripts/print-pdf.mjs" guide.html guide.pdf --expect "a phrase you just edited"
```

Page size comes from the CSS: `@page { size: A4 }` for documents, `@page { size: 1280px 720px; margin: 0 }`
for 16:9 slides (one `.slide` per page with `break-after: page`). The script checks that the phrase is in
the rendered page, and fails loudly if the PDF wasn't rewritten.

Chrome CLI alternative (no Node):

```bash
chrome --headless --disable-gpu --no-pdf-header-footer \
  --user-data-dir=/tmp/chrome-pdf --print-to-pdf=out.pdf in.html
```

Pitfalls that have broken real deliveries:

- **The PDF didn't change.** If the target PDF is open in a viewer that locks files (common on Windows),
  Chrome can't overwrite it. With stderr silenced, nothing tells you. Close the viewer first. After
  printing, check that the modified time changed, and check that a phrase you just edited appears in the
  PDF text (`pypdf`). A matching page count proves nothing.
- **Fonts fall back.** Self-host the font files and wait for `document.fonts.ready` before printing.
- **Backgrounds vanish.** Use `printBackground: true` and `print-color-adjust: exact` in the CSS.
- **Page breaks split figures.** Put `break-inside: avoid` on step blocks and figures, and
  `break-after: avoid` on headings.
- **Printing a page behind a login** from a fresh browser context prints the login page. Render from
  local HTML, or reuse the logged-in context.
- **The version belongs in the footer:** `@page { @bottom-left { content: "Guide · version 2 Dec 2026" } }`.

## Page images and contact sheet

```bash
python "$NS/scripts/pdf-pages.py" guide.pdf pages/                  # every page as PNG
python "$NS/scripts/contact-sheet.py" pages/ sheet.png --cols 6     # tiles them for one look
```

Look at every sheet. For video, extract a frame every five seconds with `ffmpeg -i v.mp4 -vf fps=1/5 frames/%04d.png`,
then build the sheet from those frames.

## Phone check

- PDF: `python "$NS/scripts/pdf-pages.py" guide.pdf phone/ --phone` renders each page at the pixel width a
  phone screen shows (390 CSS px at DPR 3). Open two or three pages at 100%. Check that the headline and
  the key number are readable without zooming.
- Video: play it in a 390 × 844 viewport, in portrait and in landscape.
- Web page: take screenshots at 360 and 390 px, and check `document.documentElement.scrollWidth <= innerWidth`.
