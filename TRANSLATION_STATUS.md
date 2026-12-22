# Translation Status — Canonical Project Tracker

**Policy (canonical, applies for the length of the project):**

1. **This file is the single source of truth** for what is translated and what is not. Before any session, the worker MUST read it; after any session, the worker MUST update it in the same commit as the translations. Never begin work on any row not marked `⬜` without first checking its status here.
2. **Output location:** each book's translations live in `<book-dir>/en/`. One `.en.md` per source file, same basename.
3. **Output format (from 2026-11-23 onward):** per section — `**ZH:**` (original Chinese, verbatim), `**PY:**` (pinyin with tone marks), `**EN:**` (English translation). All completed Zhuangzi chapters have since received the PY backfill and now use the full ZH/PY/EN format.
4. **Fidelity:** every `**ZH:**` block must remain character-identical to its source `ctext` cell (verified by script before commit). Embedded modern editorial notes (e.g. `○…, 依宋元本` variant-collation notes in commentaries) are kept in ZH but omitted from EN, and the omission is recorded in the file's translator's note.
5. **No double translation:** a row marked `✅` or `🟡` is locked/completed (or in progress); pick `⬜` rows only, in schedule order unless Joey directs otherwise.
6. **Rate basis:** 18,600 Han chars/hr calibrated midpoint (3.2 min/1k), from the completed Zhuangzi.

**Session log:** every completed session appends a row to the Session Log at the bottom AND a summary entry in `TRANSLATION_LOG.md`.

**Active queue jump (2026-12-22):** Joey commissioned composite per-hexagram English editions with structural titles and special Forest of Fates treatment. These are tracked separately in `HEXAGRAM_EDITION_STATUS.md` and written to `周易/en/`; **#1–64 are COMPLETE and fully validated (4,096/4,096 Forest transformations).** This composite task is distinct from the pending S36 base-text translation and does not mark S36 complete.

---

## Completed ✅

| Book | Dir | Files | Han chars | Status | Pinyin |
|---|---|---|---|---|---|
| 莊子 Zhuangzi — Inner (7) | 道可道/莊子/內篇 | 7 | 13,793 | ✅ complete | ✅ backfilled |
| 莊子 Zhuangzi — Outer (15) | 道可道/莊子/外篇 | 15 | 28,046 | ✅ complete | ✅ backfilled |
| 莊子 Zhuangzi — Miscellaneous (11) | 道可道/莊子/雜篇 | 11 | 23,341 | ✅ complete | ✅ backfilled |
| 焦氏易林注 — 序 + juan 1 | 焦氏易林注 | 1/16 | 4,746 | ✅ complete (S1) | ✅ (native format) |
| 焦氏易林注 — juan 2 (需之) | 焦氏易林注 | 2/16 | 5,442 | ✅ complete (S2) | ✅ (native format) |
| 焦氏易林注 — juan 3 (小畜之) | 焦氏易林注 | 3/16 | 6,055 | ✅ complete (S3) | ✅ (native format) |
| 焦氏易林注 — juan 4 (屯之) | 焦氏易林注 | 4/16 | 4,864 | ✅ complete (S3) | ✅ (native format) |
| 黃帝內經/素問 — 論 1–8 (doctrinal core) | 黃帝內經/素問 | 8/81 | 6,682 | ✅ done (S-med-1) | ✅ |
| 黃帝內經/素問 — 論 17–23 (脈要精微, 平人氣象, 玉機真藏, 三部九候, 經脈別, 藏氣法時, 宣明五氣) + 25 寶命全形 | 黃帝內經/素問 | 16/81 | 8,832 | ✅ done (S-med-2) | ✅ |
| 黃帝內經/素問 — 論 26–33 (八正神明, 離合真邪, 通評虛實, 太陰陽明, 陽明脈解, 熱論, 刺熱, 評熱病) | 黃帝內經/素問 | 24/81 | 5,699 | ✅ done (S-med-2) | ✅ |
| 黃帝內經/素問 — 論 34–41 (逆調, 瘧, 刺瘧, 氣厥, 欬, 舉痛, 腹中, 刺腰痛) | 黃帝內經/素問 | 32/81 | 6,137 | ✅ done (S-med-3) | ✅ |
| 黃帝內經/素問 — 論 42–47 (風, 痺, 痿, 厥, 病能, 奇病) | 黃帝內經/素問 | 38/81 | 4,351 | ✅ done (S-med-3) | ✅ |
| 黃帝內經/素問 — 論 48–53 (大奇, 脈解, 刺要, 刺齊, 刺禁, 刺志) | 黃帝內經/素問 | 44/81 | 2,694 | ✅ done (S-med-3) | ✅ |
| 黃帝內經/素問 — 論 54–59 (鍼解, 長刺節, 皮部, 經絡, 氣穴, 氣府) | 黃帝內經/素問 | 50/81 | 3,303 | ✅ done (S-med-3) | ✅ |
| 黃帝內經/素問 — 論 60–62 (骨空, 水熱穴, 調經) | 黃帝內經/素問 | 53/81 | 3,672 | ✅ done (S-med-3) | ✅ |
| 黃帝內經/素問 — 論 9–16 backfill + 24 + 63–65 (六節藏象…標本病傳) | 黃帝內經/素問 | 65/81 | 7,862 | ✅ done (S-med-4) | ✅ |
| 黃帝內經/素問 — 論 75–81 scholastic block (著至教…解精微) | 黃帝內經/素問 | 72/81 | 4,187 | ✅ done (S-med-4) | ✅ |
| 黃帝內經/素問 — final 9: 論 66–74 運氣大論 + 72–73 遺篇 | 黃帝內經/素問 | **81/81 — BOOK COMPLETE** | 34,823 | ✅ done (S-med-5) | ✅ |

---

## Schedule — remaining work (~928k Han chars, ~59 sessions)

Each session targets ≤ ~18.6k Han chars (< 1 hr). Within multi-juan books, sessions proceed by juan/file order unless stated. A session may end mid-juan; record the juan **and section/line checkpoint** in the Session Log so the next session resumes exactly there.

### Sessions 1–17 — 焦氏易林注 (298,625 Han, 16 juan)

| Session | Work item | Est. Han | Status |
|---|---|---|---|
| S1 | 焦氏易林注 — 序, juan 1 (through 未濟, 64 sections) | ~24.2k | ✅ complete |
| S2 | 焦氏易林注 — juan 2 | ~24k (actual 5.4k) | ✅ complete |
| S3 | 焦氏易林注 — juan 3–4 (1.5× pilot) | ~20k (actual 10.9k) | ✅ complete |
| S4 | 焦氏易林注 — juan 5–6 | ~20k | ⬜ |
| S5 | 焦氏易林注 — juan 7–8 | ~20k | ⬜ |
| S6 | 焦氏易林注 — juan 9–10 | ~20k | ⬜ |
| S7 | 焦氏易林注 — juan 11–12 | ~20k | ⬜ |
| S8 | 焦氏易林注 — juan 13–14 | ~20k | ⬜ |
| S9 | 焦氏易林注 — juan 15–16 + book verification | ~20k | ⬜ |

(Per-juan Han ~18–24k; sessions S3–S9 pair two juans ≈ 2 hrs of content each and should be split at the natural midpoint if a session runs long — log the checkpoint either way.)

### Sessions 10–14 — Medical corpus I (~125k Han)

| Session | Work item | Est. Han | Status |
|---|---|---|---|
| S10 | 黃帝內經/素問 — files 1–20 | ~22k | ✅ complete (S-med-1/2) |
| S11 | 黃帝內經/素問 — files 21–45 | ~24k | ✅ complete (S-med-2/3) |
| S12 | 黃帝內經/素問 — files 46–81 + verify | ~42k | ✅ complete (S-med-3/4/5) |
| S13 | 黃帝內經/靈樞經 — files 1–40 | ~32k | ⬜ |
| S14 | 黃帝內經/靈樞經 — files 41–81 + verify | ~33k | ⬜ |

### Sessions 15–20 — 易林補遺 + 焦氏易林 (~173k Han)

| Session | Work item | Est. Han | Status |
|---|---|---|---|
| S15 | 易林補遺 — file 1–2 | ~40k | ⬜ |
| S16 | 易林補遺 — file 3–5 + verify | ~58k | ⬜ |
| S17 | 焦氏易林 — files 乾–暌 (1–20) | ~24k | ⬜ |
| S18 | 焦氏易林 — files 蹇–夬 (21–42) | ~25k | ⬜ |
| S19 | 焦氏易林 — files 姤–未濟 (43–64) + verify | ~26k | ⬜ |

### Sessions 21–28 — Commentaries & ritual (~138k Han)

| Session | Work item | Est. Han | Status |
|---|---|---|---|
| S20 | 周禮 — 天官冢宰 | ~12k | ⬜ |
| S21 | 周禮 — 地官司徒 | ~12k | ⬜ |
| S22 | 周禮 — 春官宗伯 + 夏官司馬 | ~14k | ⬜ |
| S23 | 周禮 — 秋官司寇 + 冬官考工記 + verify | ~11k | ⬜ |
| S24 | 周易注 — 上經 (files 1–30) | ~22k | ⬜ |
| S25 | 周易注 — 下經 (files 31–64) + verify | ~24k | ⬜ |
| S26 | 道可道 — Dao De Jing base text | ~5k | ⬜ |
| S27 | 道可道 — 道德真經註 | ~17k | ⬜ |
| S28 | 道可道 — 河上公老子注 (canonical copy; root dir is verified duplicate — skip) | ~21k | ⬜ |

### Sessions 29–34 — Medical corpus II + 列子 (~72k Han)

| Session | Work item | Est. Han | Status |
|---|---|---|---|
| S29 | 傷寒論 — 22 files | ~31k | ⬜ |
| S30 | 金匱要略 — files 1–13 | ~15k | ⬜ |
| S31 | 金匱要略 — files 14–25 + 難經 + verify | ~29k | ⬜ |
| S32 | 道可道/列子 — 天瑞, 黃帝, 周穆王, 仲尼 | ~16k | ⬜ |
| S33 | 道可道/列子 — 湯問, 力命, 楊朱, 說符 + verify | ~15k | ⬜ |

### Sessions 34–39 — Divination & short texts (~62k Han)

| Session | Work item | Est. Han | Status |
|---|---|---|---|
| S34 | 火珠林 | ~17k | ⬜ |
| S35 | 道可道/鶡冠子 — 19 files | ~16k | ⬜ |
| S36 | 周易 (base text, 64 hexagrams) | ~13k | ⬜ |
| S37 | 京氏易傳 (64 files) | ~13k | ⬜ |
| S38 | 孝經 + 洪範 | ~3k | ⬜ |

### Backfill task (any spare session)

| Task | Status |
|---|---|
| Pinyin backfill for 莊子 (33 chapters, ZH→PY lines per section) | ✅ complete (463/463 sections) |

---

## Session Log

| # | Date (UTC) | Worker | Work completed | Checkpoint for resume | Han | Uncertain |
|---|---|---|---|---|---|---|
| 0a | 2026-11-22 | Sarah | 莊子 Inner 7 (complete) | — | 13,793 | 20 |
| 0b | 2026-11-22 | Sarah | 莊子 Outer 15 (complete) | — | 28,046 | 8 |
| 0c | 2026-11-23 | Sarah | 莊子 Misc. 11 (complete) — book done | — | 23,341 | 11 |
| 1 (half) | 2026-11-23 | Sarah | 焦氏易林注: 序 + juan 1 sections 1–12 (乾–姤) | **resume juan 1 §13 同人** | ~1.9k | 1 |
| 1 (backfill) | 2026-11-23 | Sarah | Pinyin backfill: all 33 莊子 chapters (463 sections ZH→PY) — uniform ZH/PY/EN everywhere | — | 65,180 (already counted) | 0 |
| 1 (second half) | 2026-11-23 | Sarah | 焦氏易林注: juan 1 sections 13–64 (同人–未濟) — **juan 1 complete** | next: S2, juan 2 | ~2.9k | 2 |
| 2 | 2026-11-30 | Sarah | 焦氏易林注: juan 2 complete (需之 cycle, 64 sections + header) — 65/65 ZH verified identical | next: S3, juan 3 | 5,442 | 2 |
| 3 | 2026-11-30 | Sarah | 焦氏易林注: **juan 3 + juan 4 complete** (小畜之, 屯之 cycles) — 1.5× pilot; 130/130 ZH verified identical; ~5 min verify+commit overhead | next: S4, juan 5–6 | 10,919 | 0 |
| S-med-1 | 2026-12-06 | Sarah | **QUEUE JUMP per Joey:** 黃帝內經/素問 opening run (論 1–8) complete — 8 files, 40/40 ZH verified identical. Medical rate measured: ~7 min/file → faster than conservative estimate | next: 素問 論 9–16 (脈要精微論 etc.) | 6,682 | 1 |
| S-med-2 | 2026-12-06 | Sarah | **45-min push:** 素問 論 17–23, 25 (8 files, 8,832 han) + 論 26–33 (8 files, 5,699 han) = **16 more discourses**, 145/145 ZH verified identical (3 dropped-tail patches caught+fixed by checker). Running total 素問: **24/81**. | next: 素問 論 34–40 (刺論, 瘧論, 氣厥論, 欬論, 舉痛論, 腹中論, 刺腰痛) | 14,531 | 2 |
| S-med-4 | 2026-12-15 | Sarah | 素問 論 9–16 backfill, 24, 63–65, 75–81 = **19 discourses** (12,049 han, 91 sections, all verified zero-repair). Suwen now **72/81** — only the 運氣 block (7 大論) + 2 遺篇 remain. Also delivered **AUDIOBOOK_TTS_GUIDE.md** (parser contract + translated-vs-not snapshot) for the TTS agent; guide parser validated against all 109 en/ files (1,097 sections). | next: the 運氣 seven 大論 (天元紀, 五運行, 六微旨, 氣交變, 五常政, 六元正紀, 至真要 — dense, ~30k han, expect ~2 sessions) + 刺法論/本病論 | 12,049 | 4 |
| S-med-5 | 2026-12-20 | Sarah + 5 parallel workers | **素問 COMPLETE 81/81:** final nine discourses (論 66–74 + 遺篇), 34,823 han, 256 sections. Whole-book verification: 81 files / 630 sections / 88,217 han, zero ZH mismatches, no empty EN. 39 inline `[uncertain]` flags documented. | next: **S13 靈樞經** (81 chapters / 64,889 han), begin in textual order | 34,823 | 39 |
| S-hex-1 | 2026-12-22 | Sarah + parallel hex workers | **Composite hexagram editions #1–32 complete:** structural titles, DeKorne base/notes, canonical ZH/PY, Jing Fang, 651 Wang Bi entries, and **2,048/2,048 Forest transformations** with full annotations and reading/figure keys. 32/32 validation passed; 504 uncertainty notes; 17 source variants; 3 source gaps documented. ~68 min. | next: **#33–36**, then #37–40 (gap at #40→#48), #41–44, #45–48 (gap at #46→#49), continuing to #64 | 230,459 (incl. annotations) | 504 |
| S-hex-2 | 2026-12-22 | Sarah + 16 pair-workers | **COMPOSITE HEXAGRAM COLLECTION COMPLETE 64/64:** final 32 editions (#33–64) in ~20 min; full-64 validation passed: **4,096/4,096 Forest transformations**, 1,274 Wang Bi entries, 434,729 Han incl. annotations, ~859,737 new English words, 3,710 figure/cultural explanations. Total uncertainty 1,027; source variants 29; annotation gaps 5. | **No hexagrams remain.** Next first-pass queue: S13 靈樞經, or Joey's direction | 204,270 (incl. annotations) | 523 |
| S-med-3 | 2026-12-15 | Sarah | **~50-min push (as much as possible):** 素問 論 34–62 = **29 discourses in one session** (逆調論…調經論), 153/153 sections ZH-verified identical, zero repairs needed this time (assemble-from-JSON method → no hand-copied ZH). Running total 素問: **53/81** (~65%). Rate this session: ~20.2k han in ~31 min ≈ **39k han/hr** (small-dialogue chapters are much faster than the doctrinal core). | next: 素問 論 63–65+ (繆刺論, 四時刺逆從論, 標本病傳論, then 天元紀大論 and the 運氣 block) | 20,157 | 3 |
