# Composite Hexagram Editions — Status and Continuation Guide

**Purpose:** Joey's 2026-12-22 commission for complete, many-angle English editions of the 64 hexagrams, using only repository documents for the texts themselves.

## Canonical format

- Output: `周易/en/hexagram_NN.en.md`, in King Wen sequence.
- Structural title: `#N (Top/Bottom)`; for example, `#1 (Sky/Sky)` and `#3 (Water/Thunder)`.
- Transformation title: `#N → #M (source Top/Bottom → target Top/Bottom)`.
- Trigram labels: **Sky, earth, Thunder, Wind, Water, Fire, Mountain, Lake**. Do not substitute romanized trigram names.
- Terminology: **yin = night; yang = day; Heaven = Sky; Earth = earth**.
- DeKorne's comparative translations and **NOTES & PARAPHRASES** are retained as the English base, with only the requested terminology and formatting changes.
- Every file also contains: canonical Chinese + pinyin; Wenyan where present; Jing Fang; every Wang Bi entry; and **all 64 Forest of Fates verses with their full annotations**.
- Every Forest transformation has a **Reading key** classifying the actual image evidence and domains, plus **Figures and terms** explaining offices, historical figures, rituals, fauna/flora, and cultural references for an American reader. Genuine textual problems receive an explicit uncertainty note.

## Source map

`hexagram_file_mapping.json` maps each number to the four Chinese source collections: 周易, 京氏易傳, 周易注, and 焦氏易林. The compiled per-hexagram Chinese HTML is `hexagram_NN_*.html`; DeKorne's existing English print editions are in `output/`.

## Pipeline (scripts/)

1. `build_hexagram_translation_data.py` creates source-aligned JSON packets with verbatim Chinese and generated pinyin.
2. Translation JSON supplies English for Wenyan, Jing Fang, Wang Bi, and all Forest entries.
3. `assemble_hexagram_editions.py` combines those translations with the source and DeKorne base.
4. `validate_hexagram_editions.py` checks all 64 verses and annotations, source identity, entry counts, required notes, and terminology. No edition is committed without passing.

## Progress

| King Wen numbers | Status |
|---|---|
| 1–12 | ✅ Complete and validated (768/768 Forest transformations) |
| 13–14 | ✅ Complete and validated |
| 15–18 | 🟡 In progress (2026-12-22 session) |
| 19–24 | ✅ Complete and validated |
| 25–32 | 🟡 In progress (2026-12-22 session) |
| 33–64 | ⬜ Pending |

**Resume point:** complete and commit #15–18 and #25–32, then continue with #33–36 in King Wen order. Do not treat the older `output/hexagram_*` files as complete composite editions: only #1–2 previously had Forest English drafts; #3–64 previously contained DeKorne material only.

## Known annotated-source gaps

The annotated commentary has no separate row for these transformations. Keep the verse and mark the gap; do not substitute another target's annotation.

| Source hexagram | Target hexagram(s) |
|---|---|
| #22 (Mountain/Fire) | #20 (Wind/earth) |
| #27 (Mountain/Thunder) | #47 (Lake/Water), #48 (Water/Wind) |
| #40 (Thunder/Water) | #48 (Water/Wind) |
| #46 (earth/Wind) | #49 (Lake/Fire) |

Some annotated rows also carry substantially different verses from the compiled base (for example #2→10, #10→25 and →27, and #12→57 and →58). Preserve both and add the source-variant note; never silently realign them.

## Session metrics and bottlenecks

To be completed at the end of the 2026-12-22 run with wall-clock time, file/section counts, verification results, and practical lessons for the remaining files.
