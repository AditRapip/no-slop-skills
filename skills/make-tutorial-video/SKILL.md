---
name: make-tutorial-video
description: Produce narrated screen-recorded tutorial videos of an app (one per feature, per role, or one end-to-end scenario) that are ready to send on WhatsApp the first time - recorded from a local build with plausible data, narration in a native voice written for speech, picture synced to what is being said, and six automated gates (recording checks, script, format, silence, frozen frame, speech recognition) plus a contact-sheet eye test and a phone test. Use when the user says "/make-tutorial-video", "video tutorial", "video panduan", "screen recording tutorial", "demo video", "video per fitur", "walkthrough video", or wants a narrated product demo video.
---

# Make a tutorial video

Viewers forgive a plain video. They don't forgive a voice that mispronounces their product, a frame frozen
for fifteen seconds, a highlight pointing at the wrong button, or a file that won't play on their phone.
Every one of those has happened. Each item below exists to stop one of them. Load `storytelling-standard` first.

## Decide the cut (ask once, then commit)

- **Per feature** (3 to 6 minutes each, 3 to 8 scenes): best for training. Name files `NN Feature name.mp4`.
- **End-to-end scenario** (one realistic transaction or one working day across roles): best for showing
  the whole picture to decision makers.
- **Time-based scenario** (a day, the end of a week, the end of a month): needed when the product has
  periodic reports, payroll, or closing. Move the browser clock forward with Playwright
  (`page.clock.install()` before the first `goto`, then `page.clock.setSystemTime(...)`) instead of
  waiting. This only fakes *browser* time. If reports read the server's clock, seed dated records on the
  server side, or record against a local build that keeps its data in the browser.

## Toolchain (any equivalent works)

Playwright `recordVideo` for capture · a TTS voice that is *native* to the narration language · ffmpeg for
assembly · a speech-recognition model (e.g. Whisper) to check the narration · Pillow for contact sheets.

Set `recordVideo: { dir, size }` with `size` **equal to the viewport** (e.g. 1920 × 1080). Without it,
Playwright scales the recording down to fit 800 × 800, and text turns blurry once it's upscaled to 1080p.
The output is VP8 WebM at a variable frame rate, so re-encode with `-r 30` during assembly.

## Pipeline

```
explore screens → write script → record (named markers) → TTS per sentence → sync & assemble → 6 gates → eye test → phone test
```

### 1. Script for the ear

- Opening card: "This is the tutorial for <feature> for <role>." + one sentence on why it matters.
- Each scene: 2 to 5 sentences. The first says what we're doing, the rest explain what is visible.
- Closing card: "In short, …" 2 to 3 sentences.
- Calm, plain, short sentences. No ad language ("easy, fast, efficient", "powerful feature").
- Numbers as words in narration, digits on screen. No abbreviations with periods.
- With a non-English voice, **no sentence starts with an English loanword** (the voice switches accent).
  Keep a pronunciation map (`SO → "es o"`) that is applied to the TTS input only, after the script gate.
  The script itself keeps normal spelling. Test new terms with speech recognition before recording the
  whole script.
- Every sentence is true according to the **current code and the recording**. Code comments can be stale.
  List the behaviours you narrate and the file that proves each, at the top of the recording script.

### 2. Record from a safe build

- Record a local build that cannot reach production. Block all outbound requests in the browser context
  and grep the bundle for production hosts first.
- Use sample data a business owner finds sane: sensible quantities, dates on the right weekday (check with
  code), and no loss on a happy path. A loss can appear just because the scenario books a month of salaries
  against a few days of orders. Size the volume to the fixed costs.
- Show each feature as the role that does it in daily work, on the device that role uses (phone viewport
  for field roles).
- Plan scenes from real screens (explore script), not from guessed selectors.
- Record every number the narration mentions with a check in the recording script. If the check fails,
  the recording fails.

### 3. Sync picture to voice

A recorded clip of clicks is usually far shorter than the narration about it. Don't fill the gap by
freezing the last frame for 15 seconds.

- Put **named markers** in the recording (`mark('approve')`) right before each action and while each
  highlight box is visible.
- In the script, attach pauses to markers: "hold *before* `approve` until sentence 3 starts" or "hold
  *while* the box around `total` is visible until sentence 2". Then what is said is what is shown.
- Use a 400 ms black flash at the start and end of each scene as a sync anchor. Browser video time and
  script time drift by seconds otherwise.
- Target: narration ≈ clip + 5 to 15 s, holds spread out, no single hold > 6 s.
- Highlight with a tight rectangle, only on visible elements. Zoom into the highlighted region so numbers
  are readable on a phone, but keep enough context to show where on the screen it is (stopping at about
  2× worked). Show the key number large in a side panel.

### 4. The six gates (automate them; all must pass)

| Gate | Pass condition |
|---|---|
| Recording | All number checks pass, 0 page errors, 0 aborted outbound requests logged, every highlight visible |
| Script | No sentence starts with a loanword, no dotted abbreviations, no digits in narration (checked before the pronunciation map) |
| Format | H.264 High, yuv420p, 30 fps, AAC, 1920×1080, < 16 MB (WhatsApp-safe) |
| Silence | No silence > 2.5 s (`ffmpeg -af silencedetect=n=-40dB:d=2.5`) |
| Frozen frame | No frame held > 7 s (`ffmpeg -vf freezedetect=n=0.003:d=7`) |
| Speech | Per sentence, word error rate after normalising case, punctuation, and numbers ≤ 15%, and every key term (product name, acronyms) is recognised. A sentence above the limit is re-generated or rephrased |

`yuv444` from some encoders doesn't play on phones. Always pass `-pix_fmt yuv420p -profile:v high`. If the
file is too big, use a two-pass encode to a target bitrate. Don't drop the resolution.

### 5. Eye test and phone test

- Contact sheet of the finished video, one frame every ~5 s (storytelling-standard `scripts/contact-sheet.py`).
  Look at all of it: highlight on the right element, side panel matches the screen, no loading screens, no
  leftover dialogs, numbers on screen = numbers in narration. This is where wrong highlights get caught.
  They pass every automated gate.
- Play it in a phone viewport (390 × 844, DPR 3), portrait and landscape. Report honestly: 16:9 content is
  small in portrait. Say "watch in landscape" on the opening card.
- When replacing part of an already-approved video, compare old and new frames side by side at the same
  timestamps before reporting.

### 6. Voice choice

- Offer a sample of 30 to 50 seconds using the **real script** (full of jargon and acronyms), not an easy
  sentence.
- Don't clone a real person's voice from someone else's video. Pick a licensed native voice and adjust
  rate/pitch lightly (large pitch shifts sound inhuman).

## Report

```
12 Draft order.mp4: 4:42, 7.1 MB, 6 scenes. Gates 6/6 (0 silences > 2.5 s, longest hold 5.8 s, 31/31 sentences clean)
Eye test: 57 frames viewed, 1 highlight moved to the right button
Phone: readable in landscape; portrait small (16:9 limit)
Claims checked against code: 9 (list). Open: <anything that needs the user's decision>
```

If the same gate fails two rounds in a row for the same scene, stop and fix the cause (script too long for
the action, missing marker). More patching won't fix it.
