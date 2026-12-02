# Quality gates

Run these before saying "done", "ready to send", or "deployed". Report each gate as a number, and list what
you could *not* test.

## Gate 1: Item-by-item match against the original request

Open the original request again: the brief, the client's document (text **and** images, **and** sample
numbers), and the latest messages. Then build a table:

| # | What was asked (quote) | Where it is in the output | Exact match? |
|---|---|---|---|

- "Exact" means the same words, numbers, format, and order. The feature merely existing doesn't count.
- Nothing skipped, merged silently, or replaced by your interpretation without saying so.
- Nothing marked "needs confirmation" when the answer is in the attachments.

Show this table to the user. It's the single most valuable thing in your report.

## Gate 2: Claim audit against the source of truth

List every factual claim in the output: who can do what, which button, what happens after, every number.
Check each against the live system, the code that is deployed, or the data. Run this *before* the
general review: in the guides this standard came from, the claim audit found more defects than any
other gate. Most were rules that "sounded right."

Typical wrong claims:
- Permissions written from the spec instead of the code ("only the owner can approve")
- Behaviour described from a stale code comment
- Button labels paraphrased ("Send" vs the real **Send draft to admin**)
- A menu described as "everything" when the role sees a subset

## Gate 3: Eye test of every page or frame

Automated checks miss what the reader notices. Make a **contact sheet** (all pages or frames as
thumbnails on one or a few images) of the *final* render only. Don't mix in older rounds. Then look at
all of it:

- Text overlapping, clipped, wrapping a single word ("pcs") onto its own line
- Numbers without separators, "−0", empty tables, loading spinners caught mid-screenshot
- Markers pointing at the wrong element
- Captions that don't match the picture
- Pages that are mostly white space, or a heading stranded at the bottom of a page

## Gate 4: Phone test

Open the deliverable the way the reader will: the PDF at phone width, the video in a phone viewport
(portrait and landscape), the web page at 360 and 390 px. Is the thing being discussed readable? Report
the limits honestly ("in portrait the screen content is small; landscape is readable").

## Gate 5: Fresh-eyes review

For anything large, give it to one **independent** reviewer (a new agent with no access to your
conclusions). Hand over the brief and the output, not your opinion of it. Ask it to find defects
against the brief and against this standard. Verify every finding yourself, reject wrong ones with a
reason, fix the real ones, and check that the fix didn't break something else.

- Big client deliverable: repeat until a round comes back clean (often 2 to 3 rounds).
- Prototype or demo: one round is enough. Main flows must work and numbers must be right. Note small
  edge cases and leave them.
- Two rounds finding defects in the same area means stop and fix the root (see the SKILL.md).

## Gate 6: Triangulation (for anything that describes a live system)

Three directions must agree:

1. **Request → document:** every item the client asked for is answered in the document, exactly.
2. **Document → live system:** every claim in the document is true on the *live* system, not only on
   your local build. If it isn't live yet, deploy first or remove the claim.
3. **Live system → document:** nothing the client will see changed without being explained in the
   document. Record the live build identifier (hash, version) in the report.

The safe order: fix → deploy → check live (read-only, never write to the client's real data) → rebuild
the document → triangulate → hand over.

## Gate 7: Hygiene greps

- Banned words list from [writing.md](writing.md): 0 hits
- Em dashes: within budget
- Prices / currency / "cost" in client-facing material: 0 unless requested
- Internal names, file paths, passwords, "TODO", "lorem": 0 (passwords travel in a separate message)
- Version and date in the footer match the build

## The report

```
Done: <deliverable>, <pages/minutes>, <size>, version <build id>

Request match: 18/18 items exact (table below)
Claim audit: 42 claims checked against <source>, 3 corrected
Eye test: 47 pages viewed on contact sheet, 2 layout fixes
Phone: PDF readable at 390 px; video readable in landscape, small in portrait
Review: 1 independent round, 6 findings, 5 fixed, 1 rejected (reason)
Not tested automatically: <list>
Open decisions for you: <list, only real conflicts>
```
