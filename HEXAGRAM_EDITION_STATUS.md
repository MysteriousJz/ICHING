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
| 1–64 | ✅ **COMPLETE — 64/64 editions validated; 4,096/4,096 Forest transformations** |

**Collection complete (2026-12-22, 03:21 UTC).** No further hexagrams remain. Start from `周易/en/README.md` for structural navigation. The source gaps at #40→#48 and #46→#49 were documented and are included in the five-gap total. Do not treat the older `output/hexagram_*` files as complete composite editions: only #1–2 previously had Forest English drafts; #3–64 previously contained DeKorne material only.

## Known annotated-source gaps

The annotated commentary has no separate row for these transformations. Keep the verse and mark the gap; do not substitute another target's annotation.

| Source hexagram | Target hexagram(s) | Status |
|---|---|---|
| #22 (Mountain/Fire) | #20 (Wind/earth) | ✅ Documented in completed edition |
| #27 (Mountain/Thunder) | #47 (Lake/Water), #48 (Water/Wind) | ✅ Documented in completed edition |
| #40 (Thunder/Water) | #48 (Water/Wind) | ✅ Documented in completed edition |
| #46 (earth/Wind) | #49 (Lake/Fire) | ✅ Documented in completed edition |

Some annotated rows also carry substantially different verses from the compiled base (for example #2→10, #10→25 and →27, and #12→57 and →58). Preserve both and add the source-variant note; never silently realign them.

## Session metrics and bottlenecks — 2026-12-22 run

- **Wall clock:** 01:10:45–02:18 UTC, approximately **68 minutes**, including source analysis, pipeline construction, translation, alignment audits, validation, and commits.
- **Delivered:** **32 complete files (#1–32)**, 2,048/2,048 Forest verses and their preserved annotations, 651 Wang Bi entries, 22 Wenyan entries, and the complete Jing Fang entry for each hexagram.
- **Source volume:** 230,459 Han characters including the annotated rows (the annotation itself repeats the verse, so this is not a unique-character count).
- **English volume:** approximately 447,998 words in the newly translated commentary fields, **excluding** the preserved DeKorne base.
- **Context work:** 1,846 transformations have explicit figure/cultural explanations; every transformation has a reading key.
- **Quality flags:** 504 entry-level uncertainty notes; 17 substantial base/annotated source variants explicitly marked; three missing annotation rows explicitly documented (#22→20, #27→47, #27→48). No missing content was invented.
- **Verification:** all 32 files passed source-Chinese identity, exact structural target headings, ZH/PY/EN counts, all 64 verses/annotations per file, DeKorne Notes & Paraphrases presence, and required-terminology checks. The DeKorne converter was separately checked across all 64 sources for all five base sections and six lines.
- **Main bottleneck:** the Forest annotation volume and source defects—swapped rows, mislabeled titles, variant verses, missing rows, and damaged glyphs—not DeKorne extraction. Label-first alignment and explicit source-variant notes were necessary; naive positional matching would have produced systematic false pairings.
- **Review boundary:** source coverage and structure are mechanically verified; English received spot review plus automated completeness/terminology checks, not an independent line-by-line scholarly review. The 504 flags identify the passages needing the closest human attention.
- **Rate interpretation:** this was parallel chapter-level orchestration (up to six translation workers), so file/Han rates are **not comparable to a solo translator's Han/hour**. The first commit occurred at 01:34; later batches arrived roughly every 15–25 minutes with validation and commits interleaved.

### Final continuation wave — 03:01–03:21 UTC (~20 minutes)

The remaining **32 editions (#33–64)** were assigned across **16 pair-level workers** simultaneously. All returned within about 19 minutes; assembly and whole-collection validation completed at 03:21 UTC. This confirmed that the earlier estimate referred to the next *pair batch*, not the remaining workload.

### Final collection totals (64/64)

- **64 complete composite editions**, 4,096/4,096 Forest transformations.
- **434,729 Han including annotated rows**; approximately **859,737 English words** in the new commentary fields, excluding the preserved DeKorne base.
- **1,274 Wang Bi entries**, 22 Wenyan entries, and a complete Jing Fang entry for every hexagram.
- **3,710 transformations** with explicit figure/cultural explanations; every transformation has a reading key.
- **1,027 entry-level uncertainty notes**, **29 source variants**, and **5 documented annotation gaps**. No missing annotation was invented.
- Whole-64 validation passed after the final four files: exact source Chinese, structural target headings, entry counts, DeKorne notes, and terminology.
- Combined 2026-12-22 project time: approximately **89 minutes** across the initial 32-file run and this final 32-file continuation wave.

### Maintenance

For any future correction, edit the relevant translation JSON or output file, rerun `assemble_hexagram_editions.py`, `validate_hexagram_editions.py`, and `build_hexagram_index.py`, then update this tracker and `TRANSLATION_STATUS.md` in the same commit. No further first-pass hexagram translation remains.
