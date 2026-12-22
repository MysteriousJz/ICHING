# Workflow Optimization Ledger — self-improvement record for future workers

Purpose: timestamped record of session timing, methods of attack, and measured lessons. Future Sarah/workers: read this FIRST, then `TRANSLATION_STATUS.md`. Append a row after every session; revise lessons when a new measurement contradicts them. (Joey's request, 2026-11-30.)

## 1. Session time log

Times in UTC. "Script" = extraction + pinyin + verification (mechanical, scripted). "Compose" = reading source, translating, writing output. Book boundaries from prompt timestamps (user messages) and commit timestamps (git log).

| Session | Date | Work | Start→End | Elapsed | Han | Han/hr | Script share | Notes |
|---|---|---|---|---|---|---|---|---|
| 0a | 2026-11-22 | 莊子 Inner 7 (63 sec, 13,793) | 18:36→19:10 | ~34 min | 13,793 | ~24,300 | low (no PY, no en/ folders) | Deep-familiarity text; hand-built; verification added after |
| 0b | 2026-11-22 | 莊子 Outer 15 (203 sec, 28,046) | 20:02→20:52 | ~50 min | 28,046 | ~33,600 | low | Fresh text, but high familiarity still; rate peaked here |
| 0c | 2026-11-22 | 莊子 Misc. 11 (197 sec, 23,341) | 23:12→00:33 | ~80 min | 23,341 | ~17,500 | low | Longest single push; rate fell to the sustainable band |
| — | 2026-11-23 | Corpus parametrization (survey) | 14:56→14:59 | ~15 min | — | — | high (fully scripted) | All 19 books counted; basis for schedule |
| S1a | 2026-11-23 | 焦氏易林注 juan 1 §1–12 + status file | 15:28→15:32 | ~30 min | ~1,900 | n/a | med (PY gen scripted) | Status tracker built same session (one-time cost) |
| S1b | 2026-11-23 | Backfill (33 files, 463 sec) + juan 1 §13–64 | 16:05→16:15 | ~35 min | 2,846 | n/a | high (backfill 100% scripted, ~2 min) | Debug regex once (~4 min); then zero-cost per file |
| S2 | 2026-11-30 | 焦氏易林注 juan 2 (65 blocks, 5,442) | 01:45→01:55 | ~45 min | 5,442 | ~7,300 | ~7 min | First session back after a week; extraction mapping debug cost |
| S3 | 2026-11-30 | **juan 3+4** (130 blocks, 10,919) | 02:35→02:42 | ~7 min wall | 10,919 | ~93,500 (burst) | ~5 min | 1.5× pilot: juan-pair per session. Skeleton-build + translation-fill pattern |
| S-med-1 | 2026-12-06 | 黃帝內經/素問 論1–8 (8 files, 40 blocks, 6,682) | 16:35→16:48 | ~13 min compose + script | 6,682 | ~9,400/hr file-rate | ~3 min | Queue jump per Joey; medical rate measured: beats 5k/hr floor by 2× |
| S4 | — | 焦氏易林注 juan 5+6 (deferred) | — | — | — | — | — | queue reordered: medical first |
| S-med-2 | 2026-12-06 | 素問 論17–23,25–33 (16 files, 145 blocks, 14,531) | 18:15→18:45 | ~30 min compose+script+fix | 14,531 | ~14.5k/hr sustained | ~6 min | 45-min push; checker caught 5 dropped tails + 1 boundary misread — load-bearing |
| S-med-3 | 2026-12-15 | 素問 論34–62 (29 files, 153 sections, 20,157) | 16:16→16:47 | ~31 min compose+script | 20,157 | ~39k/hr | ~1 min | **zero checker findings** — assembling ZH/PY from JSON (never hand-copying) eliminated the entire dropped-tail defect class |
| S-med-5 | 2026-12-20 | 素問 final 9 (256 sections, 34,823) | 00:36→00:48 | ~8 min generation+verify (5 parallel workers), ~4 min trackers | 34,823 | parallel; no solo comparison | ~1 min | chapter-level parallelism + independent main-agent re-verification; **Suwen 81/81 complete** |
| S-hex-1 | 2026-12-22 | Composite hexagrams #1–32 (2,048 Forest transformations, 230,459 incl. annotations) | 01:10→02:18 | ~68 min total incl. pipeline + validation | 230,459 | parallel; no solo comparison | ~8 min total across batch commits | Label-first annotation alignment avoids swapped/mislabeled-row failures; source variants/gaps must be explicit; six pair-workers + interleaved validation effective |
| S-hex-2 | 2026-12-22 | Composite hexagrams #33–64 (2,048 Forest transformations, 204,270 incl. annotations) | 03:01→03:21 | ~20 min total incl. assembly + whole-64 validation | 204,270 | 16-way parallel; no solo comparison | ~2 min total across batch commits | Full remaining set assigned at once; pair-level workers + consolidated validation; **64/64 collection complete** |
| S-med-4 | 2026-12-15 | 素問 論9–16,24,63–65,75–81 (19 files, 91 sections, 12,049) + AUDIOBOOK_TTS_GUIDE.md | 18:00→18:19 | ~19 min compose+script | 12,049 | ~38k/hr | ~0 min | gap-discovery via done-vs-all diff found the skipped 論9–16 block; guide parser double-checked against all 109 files |

## 2. Methods of attack (what actually works, measured)

1. **Script the mechanical, spend the human on meaning.** Extraction (ctext-cell parsing, apparatus stripping), pinyin generation (pypinyin, tone marks), and fidelity verification (ZH-vs-source string equality) are all scripted. In S3 these took ~5 min of a ~50-min window, leaving ~45 min for reading and translating. This is the single biggest lever: it roughly **doubled** effective throughput versus S2 (where the same scripts were rebuilt ad hoc).
2. **Skeleton-then-fill composition.** For 焦氏易林注 (64-section juans), build the file skeleton first (headers + all 64 ZH/PY pairs), then fill `**EN:**` section by section in reading order. Benefits: (a) the ZH/PY is machine-perfect from the start, so verification at the end is a pure check, never a repair; (b) resume checkpoints are trivial ("EN filled through §N"); (c) no ZH drift while translating.
3. **Cell-index mapping once per book.** The ctext cells alternate row-number / content cells. Map `section n → cell 2n+5` once, verify the first and last sections against the source listing, and never re-derive. (S2 lost time re-deriving this; S3 didn't.)
4. **Carry the book's conventions in the header, not in memory.** Each output file opens with its conventions (○-apparatus policy, X 為 Y style, 通/互/伏 meanings, annotator name). Future workers pick up the book mid-juan without re-reading earlier juans — and the conventions stay consistent book-wide.
5. **Pinyin once, verified structurally, not manually.** Machine pinyin (pypinyin) with one formatting rule (no space before punctuation). Manual spot-check only for polyphonic characters that matter in context (說/樂, 否 fǒu, 騖/務-type readings the commentary itself glosses). Never hand-correct wholesale.
6. **Verify by construction, then by script.** ZH blocks are written to be character-identical at generation time (they're lifted from the source cells, not retyped). The end-of-session check then confirms rather than fixes: expected pattern is `MATCH=True` on the first pass.
7. **Uncertainty is cheaper than repair.** When the annotator says 未詳 ("not made out") or a graph is corrupt (§39's ●), carry the doubt with `[uncertain]` — never silently repair. The annotator's own doubt is data, and repairing introduces errors the fidelity check can't catch.
8. **Pair-juan sessions as the default.** Measured: a single terse juan (~5k Han) leaves 20–30 min on the table in a 50-min session. Juan-pairs (~10–11k Han) fill the hour. Reserve single-juan sessions only for unusually dense juans or for the final juan of a book.
9. **Session log with resume checkpoints is load-bearing.** `TRANSLATION_STATUS.md` is what let this session start in under a minute with full context. Keep updating it in the same commit as the work — never in a later commit.
10. **Debug scripts in the small, then scale.** The backfill regex was debugged on one file (~4 min) before running over 33 files (~2 min). Never debug against the whole corpus.

## 3. Measured lessons (so far)

- **Sustainable rate is workload-shaped, not text-shaped.** Deep-familiar classical prose (Zhuangzi): 17–25k Han/hr by hand. Commentarial prose with scripted assist (焦氏易林注): ~7–11k Han per 50-min session by composition (≈ 8–13k/hr), but the *same session* also produces pinyin + verification, so effective full-package rate is comparable.
- **The bottleneck is meaning, not mechanics.** Script time is <10% of session. Don't optimize it further; optimize composition (section batching, conventions reuse, allusion patterns).
- **Estimates should be per-book, not corpus-flat.** Juan 1 was ~24k Han; juans 2–4 average ~5.6k. The parametrization overstates later juans ~4×; revise schedules to **juan-pairs** for 焦氏易林注 and recheck other commentarial books (周易注, 傷寒論) before assuming their per-session sizes.
- **Fresh-start cost is real.** S2 (first session after a pause) ran ~40% slower than S3 despite similar size. Front-load each session with the status file read + a scripted extraction so the slow part is mechanical, not translational.

## 4. Open experiments (next sessions to measure)

- S4 (juan 5+6): confirm the pair-juan rate holds a second time. If yes, codify as standard.
- **DONE (S-med-1):** medical rate measured at ~9,400 Han/hr on doctrinal Neijing prose — schedule medical corpus at midpoint rate, not floor. Open: re-measure on 傷寒論's prescription-lists (denser structure).
- Backfill-style batch tasks: measure cost of adding glossary-index generation per book (candidate future deliverable) as a scripted post-pass.
