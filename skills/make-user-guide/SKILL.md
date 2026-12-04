---
name: make-user-guide
description: Produce a user guide for a web or mobile app that staff can follow step by step - a per-role guide (one chapter per role, numbered steps, real screenshots with tight markers) and/or a cross-role tutorial that follows one real transaction end to end - rendered from HTML to a print-quality PDF, with every claim audited against the code, a version stamp, and an eye test before delivery. Use when the user says "/make-user-guide", "user guide", "panduan pengguna", "panduan penggunaan", "manual book", "SOP aplikasi", "tutorial per role", "how-to guide for staff", "handbook", or needs documentation that end users of a system will actually follow.
---

# Make a user guide

A guide is trusted when what it says happens is exactly what happens on screen. The most common failure
isn't layout. It's a rule written from memory ("only the owner can approve returns") that the code
doesn't actually enforce. So this skill puts the **claim audit** at the centre. Load `storytelling-standard` first.

## What to produce

Ask which of these the user needs (default: the first two together):

1. **Guide per role**: one chapter per role (Sales, Admin, Warehouse, Finance...). Each chapter
   opens with a small header (role · sample account · device · menu items), then numbered steps.
2. **Cross-role tutorial**: one realistic transaction followed across roles, from start to finish
   (e.g. order → approval → delivery → invoice → payment), with the same document number visible in every
   step so the reader can see it's one flow.
3. **Change history**: a chapter or appendix listing what changed per version/date, so readers of an
   earlier edition know what's new.

Every edition is a new dated file. Earlier editions are never overwritten.

## Pipeline

```
explore → outline → shoot → write → assemble → print → audit → eye test → deliver
```

### 1. Explore the real screens (before writing a word)

For each role, log in to a **local or test build** (never the client's live data) and record what that role
sees on screen: menu items, button labels, required fields, what each status looks like. A small script that
logs in as a role, takes a screenshot, and dumps visible buttons/labels saves hours of guessing selectors.
See [references/screenshot-pipeline.md](references/screenshot-pipeline.md).

Read the permission and navigation code next to it: which role sees which menu, who can do which action.
That's your source of truth for every "who can" sentence.

### 2. Outline

Per role: the jobs they do in a normal week, in the order they happen. One step = one screen = one thing
to do. Six to fifteen steps per role is typical. Add a short "Getting started" chapter for things every role
shares (login, notifications, keyboard shortcuts, phone vs desktop view).

### 3. Shoot screenshots with a script

Write one script that sets up realistic sample data, then walks each role through its steps and saves
named screenshots (`r2-04-approve-draft.png`). Rules:

- Use a build that cannot reach production (local mode, outbound requests blocked). Check this with a
  grep of the built bundle for production hosts and keys.
- Make the sample data plausible: real-looking names, sensible quantities, totals that make business sense,
  a document number that carries through the tutorial.
- Use a tight rectangle outline in the accent color on the element being discussed, only if it's fully
  visible. Blur focus before shooting. No cursor.
- Shoot the element or the main content area, not the whole browser. Use the phone viewport (390 × 844) for
  roles whose daily work happens on a phone.
- Write the numbers you'll mention in the text (totals, document numbers) to a JSON file during the shoot,
  and read them back when writing the text. Then the text can't disagree with the picture.
- **Shoot once, after the app and the outline are final.** Don't re-shoot per fix.

### 4. Write the steps

Each step:

```
2.4  Approve a draft order
     Open **Draft orders**, choose the draft, check the items and price, then press **Approve**.
     The order moves to the warehouse list and the salesperson gets a notification.
     [screenshot]  caption that matches what is in the screenshot
     Keep in mind: (only if there is a real rule, e.g. "Drafts below the minimum price need the head admin.")
```

- Start with a verb. Use the exact UI label in bold. Say what happens after.
- One "Keep in mind" box per step at most, only for rules the reader would otherwise break.
- Leave out demo-only settings and developer switches. They aren't features.
- Write in the reader's language directly (see storytelling-standard `writing.md`).

### 5. Assemble and print

Start from [templates/guide.css](templates/guide.css) and [templates/build_guide.py](templates/build_guide.py):
an A4 layout with a cover (title, version line, three key numbers, a "How to read this" box), chapter
headers per role, steps that keep text and image together, phone screenshots placed beside the text, and
the version in every footer.

Copy both into your build folder (`_internal-do-not-send/`), replace the sample content, then:

```bash
python build_guide.py                         # writes guide.html next to it
node "$NS/scripts/print-pdf.mjs" guide.html "User guide (version 2 Dec 2026).pdf" --expect "Send draft to admin"
```

`$NS` is the installed storytelling-standard folder. Its `references/render-pdf.md` covers setup.

### 6. Claim audit (an independent pass, before general review)

Give a fresh agent the guide text and the codebase (read-only). Ask it to list every factual claim (who
can, what button, what happens, every number) and mark each **true / false / can't verify** with the file and
line that proves it. Fix every false one. On the guides this skill came from, a single pass found a dozen
wrong claims in one edition. Typical errors are permissions written from the spec, a paraphrased button label, a menu described as
"all menus", and behaviour described from a stale code comment.

### 7. Eye test and phone test

Rasterize the PDF (`pdf-pages.py`), make a contact sheet (`contact-sheet.py`), and look at every page:
markers on the right element, captions match, no loading spinners, no half-empty pages, no stranded
headings. Render two pages with `--phone` and read them at 100%.

### 8. Deliver

```
User guide per role: <n> pages, <n> roles, <n> screenshots, app version <build id>
Cross-role tutorial: <n> pages, <n> steps, one order from draft to paid
Claim audit: <n> claims checked, <n> corrected (list)
Eye test: <n> pages viewed, <n> layout fixes
Not covered: <features left out and why>
```

When the app changes, check the build id first, then re-shoot and re-audit only the chapters that changed,
and publish a new dated edition with a change-history entry.

## Lessons that cost real rework

- Writing rules from the spec or from memory produced wrong claims in three review rounds in a row. Do the
  claim audit against code **first**.
- Code comments go stale. A comment can still describe a warning badge that was removed from the UI a
  week earlier. The logic decides, not the comment.
- Printing a page from a fresh browser tab without a session prints the login page.
- Marker numbering must be recounted when a target is hidden or off-screen.
- A red focus ring on an input looks exactly like a marker. Blur before every shot.
- Tables that turn into cards on mobile may be **hidden** on mobile in the app. If a page looks empty in
  a phone screenshot, that's a real app defect. Report it, don't crop around it.
