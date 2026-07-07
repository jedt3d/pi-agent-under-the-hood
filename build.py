#!/usr/bin/env python3
"""Deterministic bilingual builder for the Pi Coding Agent book.
Reads originals from _src/ and translated parts from parts/, emits en/ and th/.
Fonts/CSS/JS are preserved byte-for-byte from the source; only title, topbar,
<main>, and the JS reader-UI strings are swapped.
Idempotent: safe to run repeatedly. Missing parts fall back to Thai source."""
import re, os

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC  = os.path.join(ROOT, "_src")
PARTS= os.path.join(ROOT, "parts")

FILES = sorted(f for f in os.listdir(SRC) if f.endswith(".html"))

def nn(fname):
    m = re.match(r'(\d+)', fname)
    return m.group(1) if m else "00"

TOGGLE_CSS = (
    ".topbar a.lang-toggle{border:1px solid var(--line);border-radius:6px;"
    "padding:1px 9px;color:var(--accent);font-weight:600;font-family:var(--display);}"
    ".topbar a.lang-toggle:hover{background:var(--accent-soft);text-decoration:none;}\n</style>"
)

# Thai -> English for the shared reader/comment JS. Longest first so substrings
# ("คอมเมนต์", "ตอบกลับ", "ลบ") are handled only after their longer hosts.
SCRIPT_DICT = [
    # static tooltip attributes baked into chapter <main> markup
    ("คอมเมนต์โค้ดทั้งบล็อก (หรือไฮไลต์บรรทัดเพื่อคอมเมนต์เฉพาะจุด)",
     "Comment on the whole code block (or highlight lines to comment on specific spots)"),
    ("คอมเมนต์ทั้งไดอะแกรม", "Comment on the whole diagram"),
    ("เปิดไฟล์นี้ที่บรรทัด ", "Open this file at line "),
    (" ใน VS Code", " in VS Code"),
    ("ดูคอมเมนต์ทั้งหมดในย่อหน้านี้ (แก้แล้ว ", "View all comments in this paragraph (resolved "),
    ("โหมดอ่านอย่างเดียว — รัน <code>npm run read</code> เพื่อคอมเมนต์",
     "Read-only mode — run <code>npm run read</code> to comment"),
    ("ไฮไลต์ข้อความเพื่อคอมเมนต์ · คลิกไฮไลต์เพื่อดูเฉพาะหัวข้อนั้น ✍️",
     "Highlight text to comment · click a highlight to see just that thread ✍️"),
    ("พิมพ์คอมเมนต์ของคุณ… (บันทึกอัตโนมัติ)", "Type your comment… (auto-saves)"),
    ("คอมเมนต์ทั้งย่อหน้านี้…", "Comment on this whole paragraph…"),
    ("คอมเมนต์ทั้งบล็อกนี้…", "Comment on this whole block…"),
    ("ทุกคอมเมนต์ในย่อหน้านี้", "All comments in this paragraph"),
    ("ตอบกลับในหัวข้อนี้…", "Reply in this thread…"),
    ("คอมเมนต์บล็อก “", "Comment on block “"),
    ("” นี้…", "”…"),
    ("ลบคอมเมนต์นี้?", "Delete this comment?"),
    ("เพิ่มคอมเมนต์", "Add comment"),
    ("คอมเมนต์ใหม่", "New comment"),
    ("ตอบกลับ @", "Reply to @"),
    ("ตอบนี้ยังไม่ดี", "Needs work"),
    ("ตอบนี้ดี", "Helpful"),
    ("เปิดใหม่", "Reopen"),
    ("ทำเสร็จ", "Resolve"),
    ("ไดอะแกรม: ", "Diagram: "),
    ("ไดอะแกรม", "Diagram"),
    ("โค้ด: ", "Code: "),
    ("โค้ด", "Code"),
    (" จาก ", " of "),
    (" ไฮไลต์)", " highlights)"),
    ("บล็อก: ", "Block: "),
    ("ตอบกลับ", "Reply"),
    ("แก้ไข", "Edit"),
    ("ลบ", "Delete"),
    ("บันทึก", "Save"),
    ("ปิด", "Close"),
    ("คุณ", "You"),
    ("คอมเมนต์", "Comment"),
]

MAIN_RE  = re.compile(r'<main class="wrap">.*?</main>', re.S)
TITLE_RE = re.compile(r'<title>.*?</title>', re.S)
TNAV_RE  = re.compile(r'<a class="tnav" href="index\.html">สารบัญ</a>')

def read_part(name):
    p = os.path.join(PARTS, name)
    return open(p, encoding="utf-8").read() if os.path.exists(p) else None

def build_one(fname):
    n = nn(fname)
    src = open(os.path.join(SRC, fname), encoding="utf-8").read()

    # ---- English edition ----
    en = src.replace('<html lang="th">', '<html lang="en">')
    en = en.replace("</style>", TOGGLE_CSS, 1)
    en = TNAV_RE.sub(
        '<a class="tnav" href="index.html">Contents</a>'
        f'<a class="tnav lang-toggle" href="../th/{fname}" aria-label="อ่านภาษาไทย">ไทย</a>',
        en, 1)
    t = read_part(f"{n}.en.title.txt")
    if t: en = TITLE_RE.sub(lambda _: f"<title>{t.strip()}</title>", en, 1)
    m = read_part(f"{n}.en.main.html")
    if m: en = MAIN_RE.sub(lambda _: m, en, 1)
    for th_s, en_s in SCRIPT_DICT:
        en = en.replace(th_s, en_s)
    open(os.path.join(ROOT, "en", fname), "w", encoding="utf-8").write(en)

    # ---- Thai edition (original + toggle + optional cleanup) ----
    th = src.replace("</style>", TOGGLE_CSS, 1)
    th = TNAV_RE.sub(
        '<a class="tnav" href="index.html">สารบัญ</a>'
        f'<a class="tnav lang-toggle" href="../en/{fname}" aria-label="Read in English">EN</a>',
        th, 1)
    tt = read_part(f"{n}.th.title.txt")
    if tt: th = TITLE_RE.sub(lambda _: f"<title>{tt.strip()}</title>", th, 1)
    tm = read_part(f"{n}.th.main.html")
    if tm: th = MAIN_RE.sub(lambda _: tm, th, 1)
    open(os.path.join(ROOT, "th", fname), "w", encoding="utf-8").write(th)

def build_root_index():
    html = ('<!doctype html>\n<html lang="en"><head><meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<meta http-equiv="refresh" content="0; url=en/index.html">\n'
            '<link rel="canonical" href="en/index.html">\n'
            '<title>Anatomy of the Pi Coding Agent</title>\n'
            '<style>body{font-family:system-ui,sans-serif;margin:0;display:flex;height:100vh;'
            'align-items:center;justify-content:center;background:#fff;color:#222}'
            'a{color:#1481b8;text-decoration:none}a:hover{text-decoration:underline}</style>\n'
            '</head><body>\n'
            '<p>Redirecting to the <a href="en/index.html">English edition</a> '
            '&middot; <a href="th/index.html">อ่านฉบับภาษาไทย</a></p>\n'
            '</body></html>\n')
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(html)

if __name__ == "__main__":
    for f in FILES:
        build_one(f)
    build_root_index()
    print(f"Built {len(FILES)} files into en/ and th/ + root redirect.")
