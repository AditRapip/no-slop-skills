"""Assemble a user guide (HTML) from step definitions + screenshots, ready for print-pdf.mjs.

    python build_guide.py            -> guide.html next to this file

Content lives here as data, so a revision is a diff, not a redesign. Screenshots are read from ./shots,
numbers quoted in the text come from ./notes.json (written by the screenshot script), so the text and
the pictures can't disagree.
"""
import html
import json
import os

D = os.path.dirname(os.path.abspath(__file__))
SHOTS = os.path.join(D, 'shots')
NOTES = json.load(open(os.path.join(D, 'notes.json'), encoding='utf-8')) if os.path.exists(os.path.join(D, 'notes.json')) else {}

VERSION = 'App version 2 Dec 2026 (build abc1234)'      # must match the build you shot
FOOTER = 'User guide · version 2 Dec 2026'
LANG = 'en'                                             # 'id' for Indonesian: correct hyphenation and quotes


def img(name, caption=None, width='100%', phone=False):
    path = os.path.join(SHOTS, name + '.png')
    if not os.path.exists(path):                          # fail loudly, never ship a broken image
        raise FileNotFoundError(f'missing screenshot: {name}')
    rel = os.path.relpath(path, D).replace('\\', '/')
    cap = f'<figcaption>{html.escape(caption)}</figcaption>' if caption else ''
    if phone:
        return f'<figure class="phone"><img src="{rel}" alt="{html.escape(caption or name)}">{cap}</figure>'
    return f'<figure style="width:{width}"><img src="{rel}" alt="{html.escape(caption or name)}" style="max-height:120mm">{cap}</figure>'


def step(no, title, text, *figures, keep=None):
    """text may contain <b>exact UI label</b>; keep = list of real rules for the 'Keep in mind' box."""
    k = (f'<div class="keep"><div class="label">Keep in mind</div><ul>{"".join(f"<li>{x}</li>" for x in keep)}</ul></div>'
         if keep else '')
    head = f'<span class="no">{html.escape(no)}</span><p class="title">{html.escape(title)}</p><p class="text">{text}</p>'
    if len(figures) == 1 and 'class="phone"' in figures[0]:
        return f'<article class="step side"><div>{head}{k}</div><div class="shots">{figures[0]}</div></article>'
    shots = f'<div class="shots">{"".join(figures)}</div>' if figures else ''
    return f'<article class="step">{head}{shots}{k}</article>'


def chapter(title, role, account, device, menu, steps):
    e = html.escape
    info = (f'<div class="role"><div><span>Role</span><b>{e(role)}</b></div><div><span>Sample account</span><b>{e(account)}</b></div>'
            f'<div><span>Device</span><b>{e(device)}</b></div></div>' + (f'<p class="menu"><b>Menu:</b> {e(menu)}</p>' if menu else ''))
    return f'<section class="chapter"><h2>{html.escape(title)}</h2>{info}{"".join(steps)}</section>'


def document(title, subtitle, keynums, howto, chapters):
    css = open(os.path.join(D, 'guide.css'), encoding='utf-8').read().replace('__FOOTER__', FOOTER)
    nums = ''.join(f'<div><b>{n}</b>{html.escape(t)}</div>' for n, t in keynums)
    return (f'<!doctype html><html lang="{LANG}"><head><meta charset="utf-8"><title>{html.escape(title)}</title>'
            f'<style>{css}</style></head><body>'
            f'<section class="cover"><img class="logo" src="assets/logo.png" alt=""><div class="stripe"></div>'
            f'<h1>{html.escape(title)}</h1><p class="sub">{html.escape(subtitle)}</p>'
            f'<div class="keynums">{nums}</div><div class="howto"><h3>How to read this guide</h3>{howto}</div></section>'
            f'{"".join(chapters)}</body></html>')


# ---------------------------------------------------------------- content (replace with the real guide)
CHAPTERS = [
    chapter('Getting started', 'All roles', 'any', 'PC and phone', '', [
        step('0.1', 'Log in',
             'Open the system address, fill in <b>Username</b> and <b>Password</b>, then press <b>Log in</b>. '
             'The menu you see depends on your role.',
             img('m-login', 'The login page.', '55%')),
    ]),
    chapter('Sales', 'Sales', 'sales1', 'Phone', 'Summary, Orders, Customers', [
        step('1.1', 'Write a draft order',
             f'Press <b>New draft</b>, choose the customer, add items, then press <b>Send draft to admin</b>. '
             f'The draft gets a number such as {html.escape(NOTES.get("draftNo", "DR-0001"))}.',
             img('r1-01-draft', 'A draft order on the sales phone.', phone=True),
             keep=['Prices below the minimum are sent to the head admin for approval.']),
    ]),
]

if __name__ == '__main__':
    out = os.path.join(D, 'guide.html')
    with open(out, 'w', encoding='utf-8') as f:
        f.write(document(
            'User guide per role', VERSION,
            [('6', 'roles, one chapter each'), ('40', 'steps'), ('32', 'screenshots')],
            '<p>Find the chapter for your role. Each step starts with what to press, in <b>bold</b>, exactly as it '
            'appears on screen.</p><p>Steps marked with a phone picture are done on a phone.</p>',
            CHAPTERS))
    print('wrote', out)
