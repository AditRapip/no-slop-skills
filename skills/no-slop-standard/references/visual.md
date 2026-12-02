# Visual rules

## Pick a register the reader already trusts

Before choosing colors, name a physical object your reader would trust, and design like it:

| Reader | Register that works | Register that fails |
|---|---|---|
| Owners of established conventional businesses, 35+ | Company wall calendar, printed price list, bank statement, annual report | Startup landing page, giant display type, trendy indie themes, neon on dark |
| Operations staff following steps | Printed equipment manual: numbered steps, real screenshots, a small margin note | Marketing brochure with illustrations |
| Engineers / technical buyers | Technical datasheet: tables, diagrams, precise labels | Stock photos of people pointing at screens |
| Investors | Clean memo: one claim per page, the chart that proves it | Template deck with icon grids |

Write the chosen register and the reason in one sentence in a `DESIGN.md` next to the source, along with
the tokens (colors, fonts, sizes). The next revision then stays consistent.

## The generic AI look (avoid all of these)

- Navy + gold, or purple-to-blue gradients, as the "premium" default
- A grid of identical rounded cards with soft drop shadows, each with an icon on top
- Blurred gradient blobs or glassmorphism in the background
- Small uppercase "eyebrow" labels above every heading (`OUR APPROACH`, `WHY US`)
- Big step numbers (01, 02, 03) used as decoration
- Emoji as bullets, icons next to every line
- Everything centered
- Three-column "feature" rows that say nothing specific
- Stock illustrations of people, rockets, light bulbs

If a layout could be any company's deck after swapping the logo, it's slop.

## What to do instead

- **One accent color per page/slide**, used for the one thing that matters. A strong pattern: black
  type on white paper, big numbers, and exactly **one red phrase per slide**.
- **Rules (lines), not cards.** A table with hairline rules reads as more serious than a card grid.
- **Real material beats illustration.** A screenshot of the actual screen, a photo of the actual
  warehouse, a real document with sensitive parts blurred.
- **Two type families at most.** One for display, one for text, both self-hosted (bundle the WOFF2
  files). Don't rely on fonts installed on the machine. Prefer families built for legibility
  (e.g. Atkinson Hyperlegible, Fira Sans, Source Sans 3, Inter for UI) and a firm display face
  (e.g. Archivo, Barlow Condensed, Libre Franklin).
- **Type floors.** On-screen body text ≥ 16 px at a 1280-wide slide (≥ 24 px at 1920), never below
  14 px for captions. In print, body ≥ 9.5 pt and captions ≥ 8 pt. On a projector or shared webinar
  screen, double those.
- **Line length** 45 to 75 characters, line height 1.4 to 1.6.
- **Spacing** on a 4/8 scale (4, 8, 12, 16, 24, 32, 48, 64). Keep gaps consistent.
- **Contrast** WCAG AA: body text ≥ 4.5:1, large text ≥ 3:1. Color is never the only signal. Add a word
  or a shape.
- **Status colors carry meaning, not decoration.** Green = done, amber = needs attention, red = blocked or
  waiting for an answer. Use the same mapping everywhere in the document, and keep these colors for status
  only. They don't count against the one-accent rule.

## Screenshots and markers

- Mark the element being discussed with a tight rectangle outline (2 to 3 px, the accent color), not
  ellipses or arrows that cover text.
- Only mark elements that are fully visible. Nothing off-screen, nothing behind a dialog.
- Remove input focus before shooting (`document.activeElement.blur()`). A focus ring looks like a marker.
- No mouse cursor in still screenshots. Keep the cursor for video only.
- Captions must match the picture: the account name, the number, and the label shown.
- Phone screenshots sit beside the text (text left, phone right), not alone on a half-empty page.

## Mobile is a first-class reader

Most client material is opened on a phone, often on WhatsApp. For every deliverable:

- PDFs: render a page at 390 px wide and check whether the headline and key number are readable without
  zooming.
- Videos: test in a phone viewport, portrait and landscape. If the content is 16:9, say in the opening card
  that it is best watched in landscape, and enlarge the key number in a side panel.
- Web pages: check at 360 and 390 px with no horizontal scroll, no overlapping text, and touch targets
  ≥ 44 × 44 px.
