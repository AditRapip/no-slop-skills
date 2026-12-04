---
name: storytelling-standard
description: The shared storytelling standard behind every make-* skill in this repo. How to tell a reader a clear story with client-facing material (decks, guides, webinar kits, feedback replies, tutorial videos) that a person with good taste accepts on the first try - audience first, the requester's words as the reference, claims checked against the source of truth, anti-slop writing and visual rules, and quality gates before saying "done". Load it before producing any document, deck, or video meant for someone other than the user, or when the user says "make it tell a story", "storytelling", "no AI slop", "jangan AI slop", "make it human", "bikin lebih manusiawi", "polish this", or "is this ready to send?".
---

# Storytelling standard

Every make-* skill tells someone a story: a deck walks a buyer to a decision, a guide walks a user through a task, a
feedback reply walks a client from "I asked" to "I can see it's done", a video walks a viewer through one job.
This standard is what keeps that story clear and believable. It is a working standard, not a style preference. It came out of months of client work where every
defect the reviewer found by themselves cost a full rework round and some of their trust. The bar is
simple: **the first version you hand over is ready to send.** The reviewer is not your QA.

Read this file once per task. The `references/` files hold the detail; open them when the step needs it.

| Reference | Open it when |
|---|---|
| [references/writing.md](references/writing.md) | Writing any sentence a reader will see |
| [references/visual.md](references/visual.md) | Choosing layout, type, color, or reviewing a render |
| [references/quality-gates.md](references/quality-gates.md) | Before you say "done", "ready", or "sent" |
| [references/render-pdf.md](references/render-pdf.md) | Turning HTML into PDF, contact sheets, phone checks |

## The ten rules

1. **Know the reader before the first sentence.** Who reads it, on what device, for how long, and what
   they should do afterwards. "A business owner, 45, non-technical, opening it on a phone during a
   face-to-face chat, has two minutes" produces a different document than "an engineer reading at a desk."
   Write that one line down at the top of your plan.

2. **The requester's document is the reference.** Follow its words, numbers, and order literally,
   even when a sentence looks like a copy-paste slip. Anything you add on your own is marked
   *(suggestion, not in the brief)* and collected as a decision for the user, never blended in.
   Before interpreting a title or date, check the message it came with.

3. **Don't ask what is already answered.** Before writing "needs confirmation", search the attachments:
   images, screenshots, spreadsheets, sample numbers, earlier feedback. If the answer is there, do it.
   Questions in disguise ("if you also want X, just let me know") count as questions. Use them only for
   real conflicts.

4. **Every claim matches the source of truth, not your memory of it.** Rules, button labels, numbers
   and behaviour come from the live system, the code, or the data, checked now. Specs and code comments go
   stale. A claim that's true only on your local build isn't true yet.

5. **Sample data must look sane to the reader.** A "happy path" demo that shows a loss, a negative
   stock, a date on the wrong weekday, or "28070" without a thousands separator tells the reader the whole
   thing is careless. Check the totals the way the business owner would.

6. **Write in the reader's language directly.** Never translate a draft from another language. Use the
   reader's everyday words, not your field's jargon. See [writing.md](references/writing.md).

7. **Design for trust, not for novelty.** Pick a visual register that the reader already trusts (an
   established firm, a printed manual, a wall calendar), and drop the generic AI look. See
   [visual.md](references/visual.md).

8. **Keep data documents and analysis apart.** A table of numbers stays a table of numbers. Your
   commentary goes in the chat or the cover message. Prices and scope negotiation stay out of client
   material unless the user explicitly puts them in.

9. **Pass the gates, then report in numbers.** Item-by-item match against the original request, claim
   audit, eye test of every page or frame, phone test, fresh-eyes review (one round for drafts and demos;
   repeated until a round comes back clean for large client deliverables). Report "21/21 pages clean,
   0 touch targets under 44 px, 2 items not testable automatically: ...", never just "checked."
   See [quality-gates.md](references/quality-gates.md).

10. **Never overwrite what was delivered.** New version = new dated folder. Put the version (date, build
    hash) in the footer. Build scripts live in a folder named so nobody sends it by accident
    (`_internal-do-not-send/`).

## How to work fast without dropping the bar

The gates stay. Speed comes from running them well:

- **Batch, then shoot once.** Collect every fix first, then re-render or re-screenshot once. Don't re-shoot
  after every single fix.
- **Run things in parallel.** Start the independent review as soon as the core content exists, while you
  prepare screenshots and render. Run phone and desktop checks at the same time.
- **One harness.** The scripts that test a flow and the scripts that take screenshots share the same
  helpers (login per role, selectors, wait-until-idle). You debug a selector once.
- **Give an ETA with stages up front**, and report progress as a percentage before anyone has to ask.
- **Stop the patch loop.** If two review rounds in a row find defects in the *same area*, stop patching.
  Report the root cause, the options to fix it at the root, and a time box. Usually the design is
  fragile, and patching one bug at a time won't fix that.
- **Match effort to purpose.** A prototype or demo exists to lock scope and gather feedback. Fix what
  breaks a main flow or shows a wrong number. Log rare edge cases for the production team. Don't spend a
  night on them.

## Handing it over

The cover message is short, sounds like the sender, and ends with one concrete question:

```
Hi <name>, here is the <thing> we promised after <context>. Inside:
- <attachment 1, one line>
- <attachment 2, one line>

If time is short, start with <the one that matters>. (<practical tip: link, how to log in; send any password in a separate message>)

One question: <specific question that moves the work forward>? Happy to answer here, or we can talk
for 30 minutes this week. Thank you.
```

Don't mention internal files, attachments you aren't sending, or how hard the work was.
