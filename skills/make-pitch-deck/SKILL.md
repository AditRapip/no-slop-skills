---
name: make-pitch-deck
description: Build a pitch deck (sales pitch to a client, company/team portfolio, capability deck, or investor pitch) that reads as written by a person who understands the audience, not as AI slop. Audience brief, then a headline-only ghost deck for approval, then an HTML 16:9 build rendered to PDF, with claim sourcing, a phone-readability check, and quality gates. Use when the user says "/make-pitch-deck", "pitch deck", "bikin deck", "deck jualan", "portofolio tim", "company profile", "capability deck", "investor deck", or wants slides that persuade someone to take a next step.
---

# Make a pitch deck

A pitch deck has one job: get a specific person to take one specific next step. Everything below serves
that. Load `storytelling-standard` first (it ships in the same repo). Its writing, visual, and gate rules
apply here.

## Step 1: Audience brief (5 lines, before anything else)

Fill these from the conversation and attachments. Ask only for what is truly missing, in one message.

```
Reader:    <who exactly, role, age range, technical level>
Setting:   <opened on a phone in a face-to-face chat / projected in a meeting / emailed and read alone>
Time:      <how long they'll give it: 2 minutes? 20?>
Next step: <the ONE action we want afterwards: a site visit, a 30-min call, a trial, a term sheet>
Proof:     <what real evidence exists: numbers, client stories, screenshots, testimonials (with permission)>
```

The brief decides everything else. A deck an introducer opens on a phone for a non-technical owner
needs 10 to 14 slides, big numbers, everyday words, and no architecture diagram. Write the brief at the
top of `NOTES.md` in the deck folder.

If the deck targets a segment (e.g. "the leads our referral partners send us"), check the actual list of
those people before settling on the reader. A segment you assume without checking the list is often wrong.

## Step 2: Ghost deck (headlines only) for approval

Write the storyline as a numbered list of **claim headlines**, one per slide, plus one line of evidence
each. Show it to the user before designing anything. Changing a headline costs a minute. Changing a
designed slide costs an hour.

Rules:
- One governing thought (the sentence you'd say if you had ten seconds). Every slide supports it.
- Each headline is a claim the reader can agree or disagree with, short enough for the layout.
- Read only the headlines in order: they must tell the story alone.
- Order by the reader's pain, not by your org chart. Lead with the problem they feel most.
- Group so nothing overlaps and nothing important is missing (MECE). If a slide doesn't fit the group,
  cut it. Fewer slides is the goal.

See [references/storylines.md](references/storylines.md) for sales, portfolio, and investor skeletons.

## Step 3: Pick the visual register

Name a physical object the reader already trusts and design like it (see storytelling-standard
`references/visual.md`). Example that worked for owners of conventional businesses: a **company wall
calendar**, with a black header bar carrying the company name and phone number on every slide, white
paper, numbers at 60 px and up, **one red phrase per slide**, and tables with hairline rules instead of cards.

Record the register, the reason, and the tokens (colors, two font families, sizes) in `DESIGN.md`.

Don't offer the user a menu of five styles. Commit to one with a reason. Offer alternatives only if
they ask.

## Step 4: Build in HTML, render to PDF

Start from [templates/slides.html](templates/slides.html): 1280 × 720 slides, self-hosted fonts, one
accent, print CSS ready.

- One `<section class="slide">` per slide. Content lives in the HTML or in a small build script
  (`build.py`/`build.mjs`) that writes the HTML, never in a design tool you can't diff.
- Real material: product screenshots inside a simple browser or phone frame, real photos, real
  numbers. No stock illustration.
- Speaker notes / narration per slide in `NOTES.md` (or `NARRATION.md`), including the source of every
  number.
- Two languages: write the primary language first, then rewrite the second one. Produce one PDF per
  language.
- Render: `node "$NS/scripts/print-pdf.mjs" deck.html deck.pdf --expect "<a headline>"`, where `$NS` is
  the installed storytelling-standard folder (setup in its `references/render-pdf.md`).

## Step 5: Gates (all before handing over)

| Gate | Pass condition |
|---|---|
| Headline story | Headlines alone read as the argument; count ≤ the agreed slide count |
| Claims | Every number and named client has a source in NOTES.md. Interpretations are labelled as yours |
| Phone | `pdf-pages.py deck.pdf phone/ --phone`: headline and key number readable at 100% |
| Type floor | Body ≥ 16 px at 1280 width; nothing smaller than 14 px |
| Accent | One accent use per slide (one red phrase, one highlighted number) |
| Slop scan | 0 banned words, em dashes within budget, no eyebrow labels, no icon-card grids |
| Price | No prices unless the user asked; price is for the meeting |
| Eye test | Contact sheet of all slides viewed; crop-check any dense slide at full size |
| Fresh eyes | One independent reviewer given the audience brief + PDF, asked "would this reader take the next step? what would make them stop reading?" |

Report with numbers (see `quality-gates.md`), then hand over: PDF(s), source folder, NOTES.md, DESIGN.md.

## Revisions

- Keep every delivered version. New round = new folder or a versioned file name, never an overwrite.
- When the user tries a new framework on an existing deck (e.g. a storytelling method), build it in
  a separate folder that imports the old content, and list the decisions it raises. Don't silently
  move the change into the main deck.
- A framework governs the *argument* only. Layout and type stay with the design system, and the deck
  must not get longer because of the method.
