<p align="center"><img src="assets/icon.png" alt="An open book with a story arc rising out of it, passing a slide and a star and ending at a play button" width="160"></p>

# storytelling-skills

Claude Code skills for telling a reader a clear story with the material you hand over: pitch decks, webinar
kits, user guides, client feedback replies, and tutorial videos. A deck walks a buyer to a decision, a guide
walks a user through a task, a feedback reply walks a client from "I asked" to "I can see it's done", a video
walks a viewer through one job. The goal is a result a reviewer with good taste accepts **on the first
send**, with no rework round to strip out the AI look.

*Bahasa Indonesia ada di bawah.*

## What's inside

| Skill | Use it for | Main output |
|---|---|---|
| [`storytelling-standard`](skills/storytelling-standard/SKILL.md) | The working standard the other skills share: writing rules, visual rules, quality gates, rendering | Rules + `print-pdf.mjs` + `contact-sheet.py` |
| [`make-pitch-deck`](skills/make-pitch-deck/SKILL.md) | Sales pitch, team/company portfolio, investor deck, tender capability deck | 16:9 HTML → PDF, NOTES.md, DESIGN.md |
| [`make-webinar-material`](skills/make-webinar-material/SKILL.md) | Webinar, talk, workshop, online class | Run sheet, slides, speaker notes, demo script + fallback, invite, recap handout, follow-up |
| [`make-user-guide`](skills/make-user-guide/SKILL.md) | Guides for the people who use an app: one chapter per role, cross-role tutorial | A4 PDF with real screenshots, claim audit against the code |
| [`make-feedback-reply`](skills/make-feedback-reply/SKILL.md) | Replying to a round of client feedback, point by point | PDF: quote → status → what changed → live proof → what else it affects |
| [`make-tutorial-video`](skills/make-tutorial-video/SKILL.md) | Narrated screen-recording tutorials, per feature or end-to-end | MP4 that's safe for WhatsApp and passes 6 automated gates |

Every `make-*` skill loads `storytelling-standard` first, so install them together.

## Install

```bash
# all skills, into the current project
npx skills add AditRapip/storytelling-skills

# or by hand: copy the folders you want
git clone https://github.com/AditRapip/storytelling-skills
cp -r storytelling-skills/skills/* ~/.claude/skills/        # every project
# or: cp -r storytelling-skills/skills/* .claude/skills/   # this project only
```

Then type `/make-pitch-deck`, `/make-user-guide`, and so on in Claude Code. Or just ask ("make a user guide
for this app") and the matching skill loads.

Requirements:
- **Documents and decks:** Node 18+ with `playwright-core` installed in your working folder, plus a browser
  (`npx playwright install chromium`, or set `CHROME_PATH` to Chrome/Edge 131+). Python 3 with
  `pillow` and `pypdfium2`.
- **Videos, additionally:** ffmpeg, a native-language TTS voice, and a speech-recognition model such as
  Whisper.

## The standard, in one minute

The full version is in [`skills/storytelling-standard/SKILL.md`](skills/storytelling-standard/SKILL.md). The core:

1. **Know the reader** before the first sentence: who, on what device, for how long, and what they should do next.
2. **The requester's document is the reference.** Follow it literally. Your own ideas are labelled *suggestion*.
3. **Don't ask what's already answered.** Look in the images, spreadsheets, and earlier feedback first.
4. **Every claim matches the source of truth** (code, live system, data), not memory and not the spec.
5. **Sample data must look sane** to the reader. No losses in a happy path, no unformatted numbers.
6. **Write in the reader's language directly.** Don't translate drafts, don't use jargon, don't scatter em dashes.
7. **Design for trust, not novelty.** Pick a register the reader already trusts and drop the generic AI look.
8. **Keep data and analysis apart.** No prices in client material unless asked.
9. **Pass the gates, report in numbers:** item-by-item match, claim audit, eye test, phone test, fresh-eyes review.
10. **Never overwrite what was delivered.** New version, new date, build id in the footer.

## Where this came from

The rules were pulled out of the working notes kept over several months of client projects: an operations
app for a distribution company (feature guides, per-role guides, a cross-role tutorial, a series of
feature videos, weekly feedback replies), company portfolio decks for owners of conventional businesses,
and procurement proposals. Each rule exists because breaking it once cost a rework round. The client-specific
details were removed. What's left is the part that applies anywhere.

---

## Bahasa Indonesia

Kumpulan skill Claude Code untuk bercerita dengan jelas lewat materi yang dibaca, ditonton, atau diikuti orang lain: pitch deck,
materi webinar, panduan pengguna, balasan feedback klien, dan video tutorial. Sasarannya hasil yang
**langsung diterima** oleh reviewer yang punya selera bagus, tanpa putaran revisi hanya untuk membuang
kesan "AI slop".

**Cara pakai:** pasang dengan `npx skills add AditRapip/storytelling-skills`, lalu ketik `/make-pitch-deck`,
`/make-webinar-material`, `/make-user-guide`, `/make-feedback-reply`, atau `/make-tutorial-video`. Bisa juga
langsung minta, misalnya "buatkan panduan pengguna untuk aplikasi ini". Skill ditulis dalam bahasa Inggris
supaya bisa dipakai siapa saja, tetapi mendukung materi berbahasa Indonesia. Aturan khususnya ada di
[`writing.md`](skills/storytelling-standard/references/writing.md): tulis langsung, jangan terjemahan; angka
pakai titik ribuan, "jt", dan "miliar"; untuk suara TTS, kalimat tidak diawali kata Inggris.

**Inti standar kerjanya:**
- Kenali pembaca dulu.
- Dokumen klien adalah acuan.
- Jangan menanyakan yang jawabannya sudah ada.
- Setiap klaim dicek ke sumber aslinya.
- Data contoh harus masuk akal.
- Lolos gerbang mutu dulu, lalu lapor dengan angka.
- Versi yang sudah dikirim tidak pernah ditimpa.

## License

MIT. See [LICENSE](LICENSE).
