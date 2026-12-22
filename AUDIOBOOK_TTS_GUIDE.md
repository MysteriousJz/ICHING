# AUDIOBOOK_TTS_GUIDE.md

**Audience:** the TTS/audio-production agent. This document explains how the translated corpus is laid out on disk, the exact machine-readable format of every translated file, how to parse out the English (and, if wanted, the pinyin or Chinese) into audiobook-ready segments, and the live status of what is translated vs. not. Read this before writing any extraction code.

---

## 1. Repository layout (what lives where)

The repo is a library of books from the Chinese Text Project (ctext.org) captures. **Translations always live in an `en/` subfolder of the book folder**, one `.en.md` file per source HTML file, with the identical base filename.

```
<repo root>/
├── 道可道/莊子/內篇/en/   ← Zhuangzi Inner Chapters (7 files)   ✅ COMPLETE
├── 道可道/莊子/外篇/en/   ← Zhuangzi Outer Chapters (15 files) ✅ COMPLETE
├── 道可道/莊子/雜篇/en/   ← Zhuangzi Miscellaneous (11 files)  ✅ COMPLETE
├── 焦氏易林注/en/         ← Jiao's Yilin commentary (4/16 juans) 🟡 partial
├── 黃帝內經/素問/en/      ← Huangdi Neijing Suwen (81/81)     ✅ COMPLETE
├── 周易/en/               ← Composite hexagram editions (12/64) 🟡 separate schema
├── TRANSLATION_STATUS.md  ← CANONICAL progress tracker (read first)
├── TRANSLATION_LOG.md     ← per-session metrics
├── CORPUS_PARAMETRIZATION.md ← full-corpus survey (per-book Han counts)
└── AUDIOBOOK_TTS_GUIDE.md ← this file
```

Everything else in the repo (plain `.html` / `.html.txt` files outside `en/` folders) is **untranslated source** — do not feed it to TTS.

## 2. File format contract (Zhuangzi, 焦氏易林注, and Suwen `.en.md` files)

**Scope exception:** the composite hexagram editions in `周易/en/` use a richer, different schema documented in `HEXAGRAM_EDITION_STATUS.md`; do not run the parser below on them. Their narration units are the DeKorne paragraphs and each Forest transformation's EN verse/annotation/reading-key blocks.

Every file covered by this section has this exact shape:

```markdown
# <English Title> (<Chinese title>) — <Book/chapter locator>
Source: <original source filename>
Status: complete | partial (<reason>) | no source text found

## Section 1

**ZH:** <original classical Chinese, one full section, verbatim from source>
**PY:** <pinyin with tone marks, one space between syllables, no space before punctuation>
**EN:** <the English translation of the same section>

## Section 2

**ZH:** …
**PY:** …
**EN:** …

## Translator's Note
…
```

Hard invariants you can rely on (verified programmatically before every commit):

1. **Every `##` section block contains exactly one `**ZH:**`, one `**PY:**`, one `**EN:**`, in that order.**
2. `**ZH:**` content is **character-identical** to the source ctext cell (whitespace-normalized). It is never paraphrased or truncated.
3. The counts of ZH/PY/EN blocks are equal within every file.
4. EN text is a single paragraph per section (may contain internal quotes and dashes, no blank lines inside the EN block).
5. The `Status:` line tells you whether the file is complete. Files marked `partial` or `no source text found` still parse the same way — only complete sections are present.

**Heading variants by book** (the triplet invariant above always holds; only the `##` line differs):

- Zhuangzi + Suwen: `## Section 1`, `## Section 2`, … (bare number).
- 焦氏易林注： `## Preface (…)` for the front matter, then `## Section 1 (乾)`, `## Section 2 (坤)`, … — a parenthetical hexagram name follows the number. Treat any `##`-level heading other than `## Translator's Note` as a section boundary.

### Parser sketch (Python)

```python
import re, pathlib

def parse_en_md(path):
    text = pathlib.Path(path).read_text(encoding='utf-8')
    header = re.match(r'# (.+?)\nSource: (.+?)\nStatus: (.+?)\n', text, re.S)
    sections = []
    # any '##' heading that is not the Translator's Note starts a section
    for m in re.finditer(
        r'## (?!Translator)(.+?)\s*\n\s*\*\*ZH:\*\*\s*(.+?)\n\*\*PY:\*\*\s*(.+?)\n\*\*EN:\*\*\s*(.+?)(?=\n\n## |\Z)',
        text, re.S):
        sections.append({
            'heading': m.group(1).strip(),   # e.g. 'Section 1' or 'Section 1 (乾)' or 'Preface (…)'
            'zh': m.group(2).strip(),
            'py': m.group(3).strip(),
            'en': ' '.join(m.group(4).split()),  # collapse any stray newlines
        })
    return {'title': header.group(1), 'source': header.group(2),
            'status': header.group(3).strip(), 'sections': sections}
```

## 3. TTS segmentation recommendations

- **Narration unit = one section's EN string.** Section lengths range ~50–1,500 English words; most are 100–400 words — good TTS chunk size. Do not split mid-section; do not merge sections (chapter numbering would drift).
- **Chapter intro:** synthesize from the H1 title line (`# English (Chinese) — locator`). Suggested spoken form: *"Suwen, discourse 63: The Criss-Cross Needling."*
- **Skip for pure-English audio:** the `Source:` line, `**ZH:**`, `**PY:**` blocks, and the Translator's Note (or optionally read the note as a colophon track).
- **Bilingual/study audio:** read EN first, then PY (pinyin is tone-marked — configure your TTS for pinyin or strip tone marks), optionally then ZH if a Chinese voice model is available.
- **Speaker cues:** the medical dialogues quote speakers in-line: `The Yellow Emperor asked:` / `Qibo answered:` / `The Emperor said:`. A multi-voice production can regex-split on `^(The Yellow Emperor|The Emperor|Qibo|Leigong) (asked|said|answered):` inside an EN block. In the Zhuangzi narrative chapters, speaker cues are freer — treat those as single-voice narration.
- **Chinese terms kept in-line** look like `nüe (瘧)` or `the Wind Palace (風府)` — the parenthetical graph is for print; strip `（[^）]*）`/`\([^)]*[\u4e00-\u9fff][^)]*\)` for TTS so the voice doesn't hit untranslatable characters.
- **Romanized words to pre-seed in your TTS lexicon** (frequent): Dao ("dow"), qi ("chee"), yin, yang, Qibo ("chee-baw"), Leigong ("lay-gong"), nüe ("nwe-eh"), dan, jue, bi, wei, chan/zhen/li/divine stems jia-yi-bing-ding-wu-ji-geng-xin-ren-gui (pronounced as written, roughly: "jyah ee bing ding woo jee gung shin run gway").

## 4. What is translated vs. not (as of 2026-12-20, branch `copilot/zhuangzi-inner-chapters-translation`, PR #3)

### ✅ Fully translated books (safe to produce end-to-end)

| Book | Path | Files | Sections | Source Han |
|---|---|---|---|---|
| 莊子 Zhuangzi — Inner Chapters | `道可道/莊子/內篇/en/` | 7 | 63 | 13,793 |
| 莊子 Zhuangzi — Outer Chapters | `道可道/莊子/外篇/en/` | 15 | 203 | 28,046 |
| 莊子 Zhuangzi — Miscellaneous | `道可道/莊子/雜篇/en/` | 11 | 197 | 23,341 |
| 黃帝內經/素問 Suwen | `黃帝內經/素問/en/` | **81 — COMPLETE** | **630** | **88,217** |

### 🟡 Partially translated

| Book | Path | Done | Remaining | Notes |
|---|---|---|---|---|
| 焦氏易林注 | `焦氏易林注/en/` | 4/16 juans （卷一–卷四） | juans 5–16 | Each juan = 序 + 64 verse sections |
| 周易 composite editions | `周易/en/` | **12/64 hexagrams** | 52 files | Separate richer schema; see `HEXAGRAM_EDITION_STATUS.md` and `周易/en/README.md` |

### ❌ Not yet translated (do not attempt TTS — source only)

靈樞經 (81 chapters), 傷寒論， 金匱要略， 難經， and all other books in the corpus (~800k Han remaining). See `CORPUS_PARAMETRIZATION.md` for the full survey and `TRANSLATION_STATUS.md` for the canonical live tracker — **the tracker is the single source of truth; check it at production time, not this snapshot.**

## 5. Quality/edge notes for the producer

- `[uncertain: …]` flags appear inside a few EN strings where the classical text is genuinely ambiguous — keep or strip at your discretion (a regex `\[uncertain: [^\]]*\]` removes them).
- Translator's Notes list per-file glossary decisions and textual problems; useful for a "translator's commentary" bonus track, not for main narration.
- The relaxed parser above was validated against **all** current `en/` folders (118 files, 1,353 sections) on 2026-12-20 — every file parses with zero failures.
- Character encoding is UTF-8 everywhere. Pinyin uses Unicode combining tone marks precomposed (ā á ǎ à etc.).

*Guide version 3 — updated 2026-12-22 by the translation agent (Sarah). Update the §4 snapshot from TRANSLATION_STATUS.md as books complete; composite hexagram schema is tracked separately.*
