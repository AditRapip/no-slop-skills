# Writing rules

The reader should feel a person who understands their work wrote this. The usual cause of AI slop is
writing *about* the topic instead of *to* the reader, so most rules below put the reader's own world
back on the page.

## Start from the reader's day

- Open with something the reader recognises from their own week: the handwritten stock book, the
  end-of-month recap that takes three evenings, the branch that reports late. Give the abstract benefit
  after that, if at all.
- Use the reader's words. If they say "nota", don't write "invoice document". If they say "the sales
  team", don't write "field agents".
- When a hook phrase is required (a campaign term, a product name), use it once, then go straight to a
  concrete example.

## Sentences

- About 20 words per sentence, one idea each. Split anything with two "and"s.
- Use active voice with a named actor: "The warehouse confirms the delivery note", not "The delivery
  note is confirmed".
- Use the exact UI label, in bold, when telling someone what to press: press **Save draft**.
- Don't stack qualifiers like "very", "really", "highly", or "extremely".
- Drop throat-clearing openers: "In today's fast-paced world", "It's important to note that",
  "Let's dive in", "In conclusion".

## Words that mark text as generated (cut or replace)

English: seamless, robust, leverage, unlock, elevate, empower, revolutionize, game-changer, cutting-edge,
state-of-the-art, streamline (unless literal), synergy, holistic, delve, tapestry, journey (for a
process), solution (as a noun for "the thing we sell"), "easy, fast, and efficient", "take it to the
next level", "whether you're X or Y".

Indonesian: solusi (untuk produk), "mudah, cepat, dan efisien", canggih, mutakhir, terdepan, revolusioner,
memberdayakan, "di era digital ini", "tidak hanya ... tetapi juga" in every paragraph, "hadir untuk",
"menghadirkan", "sangat penting untuk diperhatikan", and formal coinages the reader never says out loud
(use the word they use, even if it's an English loanword such as *email*).

Run a grep for these before handing over. Zero hits is the target.

## Punctuation budget

- **Em dashes (—):** at most one per page or slide. Use a comma, colon, or full stop instead. Dashes
  scattered everywhere are one of the strongest slop signals.
- No emoji bullets. No exclamation marks in body text.
- Use sentence case in headings. Don't Title Case Every Word.

## Headlines are claims

A headline says what the reader should conclude, not what the section is about.

| Label (avoid) | Claim (use) |
|---|---|
| Our services | Three of our last five clients started with a stock book like yours |
| Problem | Month-end recap takes three evenings because every branch sends a different sheet |
| Results | Orders now reach the warehouse in 10 minutes instead of next morning |

Test: read only the headlines, in order. If that reads as a story, the structure works. Keep each
headline short enough to fit the existing layout. A longer headline doesn't justify a bigger layout.

## Numbers

- Every number has a source you can point to: a file, a screenshot, a query, or a citation. If the
  number is your interpretation of a source, write that it is your interpretation. Don't attribute it to
  the source.
- Format numbers for the reader's locale. For Indonesian: thousands separator is a dot (10.000), decimal
  is a comma (2,5), *juta* and *miliar* are written out or as "jt" ("Rp 60 jt", "Rp 230 miliar"). Don't
  use English K/M/B in Indonesian text.
- Right-align numbers in tables and use tabular figures.
- Check every date against its weekday with code, not memory.

## Two languages

Write the primary language first as the master text, then **rewrite** the second language, don't
translate it. Idioms, sentence order, and even which example you lead with may change. A deck that
"reads like a translation" fails, even when every sentence is correct.

## Spoken text (narration, speaker notes, webinar scripts)

- Write the way people talk: short sentences, one breath each.
- Write numbers as words in the script ("ten boxes", "five hundred forty thousand"). Digits are for the
  screen.
- No abbreviations with periods (e.g., etc., i.e.). TTS and humans both stumble on them.
- For TTS in a non-English language, never start a sentence with an English loanword. The voice switches
  accent mid-sentence. Rephrase: "For the sales team, ..." instead of "Sales ...".
- Keep a pronunciation map for acronyms and loanwords (SO → "es o", margin → "marjin" for an Indonesian
  voice). Apply it to the TTS input only; the script keeps the normal spelling. Test new terms before
  recording the whole script.

## Separate data from opinion

- A data document (price table, allocation, spec sheet) contains data. Your conclusion, risk notes, and
  sensitivity analysis go in the chat or cover note. Extra analysis inside a data file confuses the
  reader.
- In client-facing material, a "note" means a real conflict that needs their decision. An item that is
  simply done gets "Done" and the evidence, nothing more.
