# Anatomy of the Pi Coding Agent — Under the Hood

A static-site book that dives deep into the architecture and design of **Pi**, the open-source
coding-agent harness, pinned to source tag **v0.80.3**. Now bilingual: **English and Thai**.

21 chapters across 7 parts — the big picture / design philosophy · the LLM layer (pi-ai) ·
the agent runtime (pi-agent-core) · tools and security · the user interface (pi-tui + modes) ·
extensibility (extensions / skills / RPC) · synthesis — with pan/zoom diagrams and code
snippets that carry real line numbers.

## Languages / ภาษา

The book ships in two languages, each in its own folder:

- **English** — `en/`
- **ไทย (Thai)** — `th/`

The root `index.html` redirects to the **English** edition (`en/index.html`). Every page has a
language toggle in the top-right corner, next to **Contents / สารบัญ**, that jumps to the *same
page* in the other language (e.g. `en/05-streaming.html` ↔ `th/05-streaming.html`).

## What this is

This repo holds the **compiled output** (self-contained static HTML/CSS/JS — fonts and styles
embedded in each file) for serving via **GitHub Pages**, not the book's source. Once Pages is
enabled the site lives at:

```
https://jedt3d.github.io/pi-agent-under-the-hood/
```

## Notes

- Each page is self-contained and opens straight from the file — no external CDN required.
- The in-book commenting system only runs against a dev server; on the public site it falls back
  to **read-only** automatically.
- The English edition was translated from the Thai with a consistent authoring voice (natural
  English, not a word-for-word translation). Code, identifiers, file paths, and diagram structure
  are preserved byte-for-byte; only human-readable prose and diagram labels were translated.
- Pi is MIT-licensed software by Earendil; this book is an educational analysis.

---

## หมายเหตุ (ไทย)

หนังสือเล่มนี้มีสองภาษา — อังกฤษอยู่ในโฟลเดอร์ `en/` และไทยอยู่ในโฟลเดอร์ `th/`
ไฟล์ `index.html` ที่รากจะพาไปยังฉบับภาษาอังกฤษ ทุกหน้ามีปุ่มสลับภาษามุมขวาบนข้าง ๆ
**สารบัญ** ที่พาไปหน้าเดียวกันในอีกภาษาหนึ่ง
