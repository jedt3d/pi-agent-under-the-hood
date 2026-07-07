# Translation guide — Pi Coding Agent book (Thai → English)

You are translating one chapter of a Thai technical book, *Anatomy of the Pi Coding Agent*,
into English. This is NOT a literal translation. Re-express each idea the way a strong English
technical author would write it from scratch — faithful in meaning, natural in English.

## Voice (from the `dart-author-voice` skill — English calibration, Parts 1–6)
Apply the skill's **English** voice, not the Thai register notes:
- Address the reader as **"you."** Never "the user," "the developer," or "one."
- **Motivation before mechanics** — keep the Thai author's habit of opening with the problem/scenario, then the mechanism.
- Calm, confident, second-person developer prose. Short paragraphs (2–4 sentences), one-line beats between dense stretches.
- **~1–2 moments of dry wit per page, maximum**, and only where the Thai already has a wry edge or a clear feature-contrast. Do NOT invent jokes the Thai doesn't have. Never sarcasm at the reader.
- **Friction-honesty**: where the Thai admits something is awkward/rough, keep that honesty in English ("yes, that's a bit awkward, and here's why").
- Preserve the author's meaning and technical claims exactly. Do not add new technical content, new cross-references, or fabricated version numbers. This is a translation, not a rewrite of the substance.
- Keep tutor touches that already exist ("notice that…", "let's look at…") natural; don't manufacture new ones on every paragraph.

Think: a sharp English engineering author explaining someone else's codebase — precise, warm, occasionally funny, never padded. If a sentence reads like machine-translated Thai, rewrite it in English from scratch.

## What to translate vs. keep verbatim
Translate ONLY human-readable Thai text nodes. Keep byte-for-byte:
- All HTML tags, attributes, `class`, `id`, `href`, `data-*`, `viewBox`, SVG paths/coords.
- All code inside `<pre>`, `<code>` listings, file paths, identifiers, keywords (they are already English).
- Code comments inside listings stay in English (they already are).
- Numbers, symbols, `.snip-path` source paths, line-number gutters.
Translate: prose in `<p>`, headings `<h1>–<h4>`, list items, `aside.mnote` margin notes, figure captions
(`.figcap`), `.note` callouts, blockquotes, table cells, and **Thai text labels inside SVG diagrams**
(the `<text>`/`<tspan>` content — translate the words, never touch coordinates or structure).

## Technical terms — keep in English (the Thai already code-switches these)
`agent`, `harness`, `provider`, `stream`, `event stream`, `content block`, `session`, `tool`,
`registry`, `factory`, `SSE`, `OAuth`, `compaction`, `context`, `sandbox`, `hook`, `extension`,
`skill`, `renderer`, `RPC`, `SDK`, `mixin`, `monorepo`, `workspace`, `snapshot`, `turn`, `loop`.
Render Thai generic verbs/nouns naturally in English (เรียก→call, ส่งคืน→return, ก้อน→chunk/block,
เปลือกบาง→thin shell/wrapper, เจาะลึก→deep dive, ด่าน→gate/checkpoint, ลายเซ็น→signature).

## Canonical titles (use these EXACTLY for cross-references between chapters)
- Book: **Anatomy of the Pi Coding Agent**
- Part 1: The Big Picture and Design Philosophy
- Part 2: The LLM Layer: pi-ai
- Part 3: The Agent Runtime: pi-agent-core
- Part 4: Tools and Security
- Part 5: The User Interface
- Part 6: Extensibility
- Part 7: Synthesis

- Ch1 What Pi Is
- Ch2 The Architecture Map
- Ch3 The Build System and Supply-Chain Hardening
- Ch4 The Model Catalog and Provider Abstraction
- Ch5 Streaming and the Unified Message Format
- Ch6 Auth and OAuth
- Ch7 One Provider, End to End
- Ch8 The Agent Loop and the Harness
- Ch9 State, Session, and Storage
- Ch10 Context Management and Compaction
- Ch11 The Tool Architecture
- Ch12 The Permission Model and Sandboxing
- Ch13 pi-tui and Differential Rendering
- Ch14 The coding-agent CLI and Its Modes
- Ch15 Inside Interactive Mode
- Ch16 The Session Manager and Persistence
- Ch17 Extensions — Hook Points and the Loader
- Ch18 Skills, Slash Commands, Keybindings
- Ch19 RPC Mode and the SDK
- Ch20 Design Patterns and Lessons
- Ch21 Closing: From Pi to Your Own Agent

When the Thai says "บทที่ 8", render "Chapter 8"; "ภาค 3" → "Part 3"; "รูปที่ 2" → "Figure 2";
"บทถัดไป" → "The next chapter" / "Up next"; "บทก่อนหน้า" → "The previous chapter".

## Common Thai phrases → English conventions
- ในบทนี้ / บทนี้จะ… → "In this chapter" / "This chapter…"
- เราจะดูว่า… → "we'll look at how…"
- นั่นคือ / กล่าวคือ → "that is" / "in other words"
- ก็คือ → "is simply"
- เบื้องหลัง → "under the hood" / "behind the scenes"
- ทีละชิ้น / ทีละก้อน → "piece by piece" / "chunk by chunk"
- ผู้เรียก → "the caller"; ผู้บริโภค → "the consumer"; ผู้ให้บริการ → "the provider"
