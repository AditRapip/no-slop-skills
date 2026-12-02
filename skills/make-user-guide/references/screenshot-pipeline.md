# Screenshot pipeline (Playwright)

One set of helpers serves both exploring and shooting. Keep them in `_internal-do-not-send/lib.mjs`.
The skeleton below is framework-agnostic; adapt the login selectors to the app.

```js
// lib.mjs
import { chromium } from 'playwright'
export const BASE = (process.argv[2] ?? 'http://localhost:4173').replace(/\/$/, '')
// refuse anything that looks like production
if (/your-prod-domain|\.supabase\.co|api\.yourapp/.test(BASE)) { console.error('local/test build only'); process.exit(9) }

export const PC = { width: 1280, height: 1000 }
export const PHONE = { width: 390, height: 844 }
export const wait = (p, ms = 400) => p.waitForTimeout(ms)

export const blocked = []   // report this list; it must be empty for a clean shoot
export async function launch() {
  const browser = await chromium.launch()
  // service workers can bypass ctx.route, so block them
  const ctx = await browser.newContext({ viewport: PC, deviceScaleFactor: 2, serviceWorkers: 'block' })
  const origin = new URL(BASE).origin
  await ctx.route('**/*', (r) => {
    const u = r.request().url()
    if (u.startsWith('data:') || u.startsWith('blob:') || new URL(u).origin === origin) return r.continue()
    blocked.push(u); return r.abort()
  })
  // WebSockets are not covered by ctx.route: close any that open to another origin
  await ctx.routeWebSocket(/.*/, (ws) => { if (new URL(ws.url()).origin.replace(/^ws/, 'http') !== origin) { blocked.push(ws.url()); ws.close() } else ws.connectToServer() })
  return { browser, ctx, page: await ctx.newPage() }
}

export async function loginAs(page, user, viewport = PC) {
  await page.setViewportSize(viewport)
  await page.goto(BASE + '/')
  await page.getByLabel('Username').fill(user)
  await page.getByLabel('Password').fill(process.env.DEMO_PASSWORD ?? 'demo')
  await page.getByRole('button', { name: 'Log in', exact: true }).click()
  await wait(page, 800)
}

const blur = (p) => p.evaluate(() => document.activeElement?.blur())
async function mark(locs, on) {
  for (const l of locs) await l.first().evaluate((e, on) => {
    e.style.outline = on ? '3px solid #c8102e' : ''; e.style.outlineOffset = on ? '2px' : ''
  }, on).catch(() => {})
}

// screenshot one element, optionally marking others inside it
export async function shot(page, out, name, target, marks = []) {
  await blur(page)
  await target.first().scrollIntoViewIfNeeded()
  for (const m of marks) if (!(await m.first().isVisible())) throw new Error(`${name}: marker target not visible`)
  await mark(marks, true); await wait(page, 200)
  await target.first().screenshot({ path: `${out}/${name}.png` })
  await mark(marks, false)
}
```

## Explore script (run before writing)

Log in as each role, save a screenshot, and print what a reader would click:

```js
const items = await page.evaluate(() => [...document.querySelectorAll('button, a, [role=tab], label')]
  .filter((e) => e.checkVisibility()).map((e) => `${e.tagName.toLowerCase()}: ${e.innerText.trim().slice(0, 60)}`))
```

Save the output next to the screenshot as `explore/<role>.txt`. Write the steps from these files, not
from memory.

## Shoot script shape

```js
const { browser, page } = await launch()
const notes = {}                       // numbers the text will quote
const errors = []; page.on('pageerror', (e) => errors.push(e.message))

await loginAs(page, 'admin'); await seedSampleData(page)

// Chapter 2: Admin
await page.goto(BASE + '/drafts')
await shot(page, OUT, 'r2-04-approve', page.locator('main'), [page.getByRole('button', { name: 'Approve' })])
notes.orderNo = await page.locator('[data-col=number]').first().innerText()

writeFileSync('notes.json', JSON.stringify(notes, null, 2))
if (errors.length) { console.error(errors); process.exit(1) }
await browser.close()
```

Wrap every shot in a try/catch that records the failure and keeps going, then print the list of failed
shots at the end. One broken selector shouldn't cost a full re-run.

## Proving the build is offline

Before shooting, grep the built bundle for production hosts and keys. You should get zero hits. Also
grep a production build for the same thing, as a positive control, so you know the grep works:

```bash
grep -rl "your-prod-host" dist-guide/ && echo "STOP: production host inside the guide build"
```
