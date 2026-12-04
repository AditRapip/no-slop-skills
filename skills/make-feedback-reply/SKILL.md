---
name: make-feedback-reply
description: Turn a round of client feedback (a document, a spreadsheet, screenshots, chat messages) into a reply document the client can check point by point - each item quoted verbatim, a status chip (done / note / question), what changed, screenshot proof from the live system, and where else the change shows up - after the fixes are live, with three-way triangulation (request ↔ reply ↔ live system). Use when the user says "/make-feedback-reply", "balasan feedback", "reply to client feedback", "tanggapan revisi", "jawaban feedback klien", "change report", "revision response", or has to answer a list of client change requests on a product or document.
---

# Make a feedback reply

A feedback reply proves to the client that they were heard, item by item, and that each claim holds when
they open the system themselves. It fails when an item is missing, when it asks something the client
already answered, or when it describes a fix that isn't live yet. Load `storytelling-standard` first.

## Step 1: Read everything before planning

- The feedback document: text **and** images **and** sample numbers (a total that rises each week, an
  account number on a receipt photo, a column order in a spreadsheet are all answers).
- The message it came with (it tells you what a title or date in the document means).
- Every earlier round of feedback and the original brief. Many "questions" were already settled.

Read the client's words **literally**. A sentence that looks like a copy-paste slip is still their
instruction. If you think it's a mistake, that goes in the conflict table. It isn't a reason to ask.

## Step 2: Plan with a conflict table

In `PLAN.md`, list every point in the client's order with its own number, then decide its status **now**,
during planning, not while writing the reply:

| # | Client's words (quote) | Earlier decisions that touch it | Status | Plan |
|---|---|---|---|---|
| 1 | "…" | Round 2 item 4 | Done | … |
| 2 | "…" | conflicts with round 1 item 7 | Note (conflict) | … |
| 3 | "…" | no answer anywhere in the attachments | Question | … |

- **Done**: the request is clear. The reply says "Done", shows the proof, and adds nothing. No "if you
  also want X, let us know". That's a question in disguise.
- **Note**: only when the request truly conflicts with an earlier decision or with another item. Quote
  both sides and say which one you followed.
- **Question**: only when the answer exists nowhere in the material. Show the list of questions to the user
  before the reply is final.
- Your own improvements go in a separate section, *Suggestions (not in your feedback)*, never mixed into
  the items.
- Scope or price implications are the user's business. Note them in one internal line; they don't appear
  in the reply.

## Step 3: Fix, deploy, verify live

The safe order is fixed:

```
fix → deploy (with the user's approval) → check the live system → shoot proof → build the reply → triangulate → hand over
```

- Proof screenshots come from the same code that is live. Numbers in captions equal the numbers in the
  screenshots.
- Checking live is **read-only** on the client's real data: don't save, don't open records in a way that
  marks them as "being reviewed".
- Shoot proof from a test space with realistic data, never by creating records in the client's space.

## Step 4: Build the reply

Use the make-user-guide stylesheet (`make-user-guide/templates/guide.css`, it includes the status chips)
and this structure:

**Cover:** title ("Reply to your feedback of [date]"), the app version it describes, three counts (Done /
Note / Question), and a short "How to read" box. Lead with the item that matters most to them.

**Per item:**

```
3   [Done]
    > client's words, quoted exactly
    What changed, in one or two sentences, using the exact labels on screen.
    [proof screenshot(s) from live, captions matching]
    Also affects: other screens/roles/reports where this change is visible (with a screenshot if useful)
```

The "Also affects" box is what makes a reply feel careful: a change to who can see cost prices also
changes the sales report, the export, and the phone view. Say so before they find out.

**End:** *Suggestions (not in your feedback)*, if any, then *Questions* (only real ones, numbered so they
can answer "Q2: yes").

## Step 5: Triangulate, then hand over

Build a three-way table and pass every row:

| Direction | Check |
|---|---|
| Request → reply | Every client item appears, in order, answered exactly (words, numbers, format) |
| Reply → live | Every claim is true on the live system now. Anything true only locally: deploy or remove the claim |
| Live → reply | Nothing the client will notice changed without being mentioned; live build id recorded |

Then run the storytelling-standard gates (eye test of every page, phone check, slop scan, no prices, no internal names).

Hand the PDF to the user with a short cover message in their voice (storytelling-standard SKILL.md, *Handing
it over*): what's inside, which item to look at first, how to try it, and one concrete question.

## Report to the user

```
Reply to feedback of [date]: 12 pages, 14 items (11 done, 2 notes, 1 question), live build abc1234
Triangulation: request→reply 14/14, reply→live 14/14 claims true on live, live→reply 0 unexplained changes
Questions for the client: 1 (Q1 …), please approve before sending
Internal: 2 items add scope beyond the agreed proposal (one line each, for you)
```
