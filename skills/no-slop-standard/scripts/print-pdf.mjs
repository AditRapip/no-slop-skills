#!/usr/bin/env node
// Print a local HTML file to PDF with Chromium, then prove the file changed.
//
//   node print-pdf.mjs <input.html> <output.pdf> [--expect "phrase that must appear"]
//
// Page size comes from the HTML's CSS `@page { size: ... }` (A4 for documents, 1280px 720px for slides).
// Playwright is resolved from the folder you run this in (npm i -D playwright-core there), then from
// this script's folder. Set CHROME_PATH to use an installed Chrome/Edge instead of a Playwright browser.
import { statSync, existsSync } from 'node:fs'
import { createRequire } from 'node:module'
import { resolve } from 'node:path'
import { pathToFileURL } from 'node:url'

const [input, output, ...rest] = process.argv.slice(2)
if (!input || !output) {
  console.error('usage: node print-pdf.mjs <input.html> <output.pdf> [--expect "phrase"]')
  process.exit(2)
}
const expectIdx = rest.indexOf('--expect')
const expectPhrase = expectIdx >= 0 ? rest[expectIdx + 1] : null

let chromium
const fromCwd = createRequire(resolve(process.cwd(), 'noop.js'))
for (const name of ['playwright', 'playwright-core']) {
  if (chromium) break
  try { ({ chromium } = fromCwd(name)) } catch {}
  if (!chromium) try { ({ chromium } = await import(name)) } catch {}
}
if (!chromium) {
  console.error('Install Playwright in the folder you run this from: npm i -D playwright-core')
  process.exit(2)
}

const out = resolve(output)
const before = existsSync(out) ? statSync(out).mtimeMs : 0

const browser = await chromium.launch(process.env.CHROME_PATH ? { executablePath: process.env.CHROME_PATH } : {})
let code = 0
try {
  const page = await browser.newPage()
  await page.goto(pathToFileURL(resolve(input)).href, { waitUntil: 'networkidle' })
  await page.evaluate(() => document.fonts.ready.then(() => 1))
  const missingImages = await page.evaluate(() =>
    [...document.images].filter((i) => !i.complete || i.naturalWidth === 0).map((i) => i.getAttribute('src')))
  if (expectPhrase && !(await page.evaluate((p) => document.body.innerText.includes(p), expectPhrase))) {
    throw new Error(`"${expectPhrase}" is not in the rendered page`)
  }
  await page.pdf({ path: out, printBackground: true, preferCSSPageSize: true })
  const after = existsSync(out) ? statSync(out).mtimeMs : 0
  if (after <= before) throw new Error(`${out} was not rewritten`)
  if (missingImages.length) console.warn(`WARN: ${missingImages.length} image(s) failed to load:`, missingImages.slice(0, 10))
  console.log(`OK ${out} (${(statSync(out).size / 1024).toFixed(0)} KB)`)
} catch (e) {
  console.error(`FAIL: ${e.message.split('\n')[0]}`)
  if (/EBUSY|EPERM|EACCES|not rewritten/.test(e.message)) console.error('Is the PDF open in a viewer that locks the file? Close it and run again.')
  code = 1
} finally {
  await browser.close()
}
process.exit(code)
