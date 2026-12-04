---
name: make-webinar-material
description: Build a complete webinar or talk kit that sounds like a person, not a template - run sheet with minute timings, slides made for a shared screen, spoken-style speaker notes, a demo script with a fallback recording, audience interaction plan, invitation and reminder copy, a recap handout, and the follow-up message. Use when the user says "/make-webinar-material", "webinar", "materi webinar", "bahan presentasi", "talk", "workshop", "sharing session", "kelas online", "training session", or needs to present live (online or on stage) to an audience.
---

# Make webinar material

A webinar is a spoken event with slides, not slides with a voice-over. The audience listens and glances at
the screen. Build everything around what the speaker says. Load `storytelling-standard` first.

## Step 1: Event brief

```
Audience:     <who, what they already know, what they struggle with this week>
Promise:      <what they can DO after the session, one sentence, testable>
Format:       <online (platform) / on stage / hybrid>, <45 / 60 / 90> minutes incl. Q&A
Speaker(s):   <who speaks which part>
Demo:         <live product demo? which flow? on what data?>
After:        <the one next step for attendees: try X, book a call, join the group>
```

If the promise isn't testable ("understand AI better"), rewrite it until it is ("write a prompt that
returns a usable stock recap from their own sales sheet").

## Step 2: Run sheet first, slides second

Write `RUNSHEET.md` before any slide: minute-by-minute, who speaks, what is on screen, what the audience
does. A good default for 60 minutes:

| Min | Block | On screen | Audience does |
|---|---|---|---|
| 0–3 | Wait for joiners, housekeeping (recording, Q&A in chat) | Title slide + agenda | Types where they're from in chat |
| 3–8 | Hook: one concrete story from the audience's week | 1–2 slides, a photo or real screenshot | Poll: "which of these happened to you this month?" |
| 8–10 | Promise + agenda (max 3 parts) | 1 slide | — |
| 10–40 | Three parts, ~10 min each, each ending with a check question | ~1 slide per 1–2 min | A question or poll every 8–10 min |
| 40–48 | Live demo of the promise | The product, not slides | Watches it done on realistic data |
| 48–52 | Recap: the three things to remember + the next step | 1 slide | — |
| 52–60 | Q&A (seed 3 questions in case it's quiet) | Q&A slide with the next step visible | Asks |

For 45 minutes, cut to two parts. For 90 minutes, add a hands-on exercise after part two and a break.

## Step 3: Speaker notes in spoken style

`SPEAKER-NOTES.md`, one section per slide, written to be **said**:

- Short sentences, one breath each. Read it aloud once: anything you stumble on gets rewritten.
- Numbers as words where the speaker reads them; digits on the slide.
- Mark the transition sentence into each part ("So that's where the time goes. Now, where does it come
  back?").
- Give each section a time budget. Time yourself reading one section aloud to get your own words per
  minute (calm presenting is often 110 to 140). At 120 words per minute, a 10-minute part is about 1,200
  words.
- Add a pronunciation note for acronyms and product names if someone else will present.

## Step 4: Slides for a shared screen

Start from the make-pitch-deck template (`make-pitch-deck/templates/slides.html`) but adjust for a
screen share:

- Shared screens are often viewed at 720p or in a small window, so double the type floors from
  storytelling-standard: body ≥ 32 px at 1280 width, captions ≥ 28 px, headline ≥ 56 px.
- One idea per slide. Few words. The speaker says the sentence and the slide shows the evidence (number,
  screenshot, short quote).
- Keep the progress cue quiet: a small "Part 2 of 3" in the footer, not big decorative numbers.
- Put the next step (link/QR, contact) on the Q&A slide, so it's on screen for the last ten minutes.

## Step 5: Demo script with a fallback

`DEMO.md`: the exact clicks, the exact data, and what to say at each step. Rules:

- Use realistic sample data that a business owner would find sane. No negative totals, no "test123".
- Run the demo once on the same machine, browser, and account that will be used live.
- Record that dry run (screen + voice) as a **fallback video**. If the live demo breaks, play it and keep
  going without apologising for two minutes.
- Close unrelated tabs and notifications, and log in before the session starts.

## Step 6: Around the event

- **Invitation copy** (`INVITE.md`): headline = the promise; three bullets on what they'll be able to do;
  date, time with time zone, duration, link; who it's for and who it's not for.
- **Reminders:** one the day before, one 1 hour before, one at start ("we're live"). Each is 2–3 lines.
- **Recap handout** (`RECAP.html` → PDF, A4, 1–2 pages): the three things to remember, the steps or
  prompt templates shown, links, and the next step. People should be able to use it without watching
  the recording.
- **Follow-up message:** recording link, handout, one concrete next step, one question that invites a
  reply. Use the short cover-message pattern from storytelling-standard.

## Step 7: Gates

| Gate | Pass condition |
|---|---|
| Promise | Testable, and the demo shows exactly that being done |
| Timing | Notes word count per block fits its minutes at speaking pace; total ≤ slot minus Q&A |
| Readability | Every slide screenshot at 1280 × 720 scaled to 640 px wide is still readable |
| Demo | Dry run done on the real setup; fallback video exists and plays |
| Links | Every link/QR in slides, invite, handout opens the right page |
| Slop scan | 0 banned words in slides, invite, handout; spoken notes read aloud once |
| Fresh eyes | One reviewer given the brief + slides + notes: "where would you get bored or lost?" |

Deliver as one folder: `RUNSHEET.md`, `slides.html` + `slides.pdf`, `SPEAKER-NOTES.md`, `DEMO.md` +
fallback video, `INVITE.md`, `RECAP.pdf`, `FOLLOW-UP.md`.
