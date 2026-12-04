# Adversarial Re-Check — Round 4 (4 December 2026)

**Auditor:** Independent adversarial check (Gemini 4 Neon, High)  
**Target repository (read-only):** `github_repo`  
**Research provenance folders (read-only):** `siri-solver`, `research`  
**Output & working copy folder:** `siri-solver/runs/work_20261204_adv4/gemini`

---

## Executive Summary

After the round-3 revisions, the core quantitative backbone of `docs/PAPER.md`, `site/data/hidden_passages.json`, `data/hidden_passages.csv`, `data/untraced_stretches.csv`, `site/data/hidden_texts.json`, and `data/build_inputs/README.md` is largely solid and reproducible: all 601 passages rebuild byte-for-byte from `data/build_inputs/`, all 11 SHA-256 checksums match, all 17 tracked members of `site/siribhuvalaya-data.zip` match their repository files byte-for-byte, all 39 unit tests and `siritools walk 15` pass, and every script runs cleanly without mutating any tracked file.

However, this hostile audit identified **22 remaining issues** across the site, documentation, check scripts, and paper — including:
- **1 live JavaScript bug** (`site/texts.html:336` displays raw cell counts — roughly 1.7× larger — labelled as `"letters"` for all 47 untraced stretches instead of `u.n`);
- **1 live UI rendering bug** (`site/texts.html:320` renders duplicate `"Book not identified … [Book not identified]"` plus orphan verse references like `single text v. 2` on the 3 `Other` rows);
- **Multiple false/contradictory factual claims in `README.md`, `site/read.html`, `site/help.html`, `site/llms.txt`, and `siribhuvalaya/README.txt`** (e.g., `README.md:5–6` says *"every verse … with a first English draft"* despite 29 untranslated verses, claims *"33 other works"* when only 32 named sources exist and the 33rd label is `'Other'` / unidentified, and `README.md:47–49` contradicts `PAPER.md:31` on where chapters 1–8 grids come from; `site/read.html:74` calls the Jain 64-sound list *"64 sounds of Kannada"*);
- **Unstated caveats and claims on the site that go beyond `docs/PAPER.md`** (`site/texts.html:194–195` claims 7 extra languages, 1.9B sounds, 14 sound tables, 47 shapes, and 2,688 routes not in `PAPER.md` while omitting `PAPER.md`'s critical caveats on planted-error rates [5–6 % vs 15–35 %] and uncalibrated negative results; `site/date.html:52` states Gomaṭeśvara = Bāhubali flatly without Cāmuṇḍarāya [c. 981] or `PAPER.md`'s caveat that reference to the statue is not proved);
- **Fair-credit omissions** (`site/date.html` presents the p-to-h spelling and two-queens dating arguments without crediting T. V. Venkatachala Sastry; `site/layout.js:18` diminishes the 1950s editors as *"validating our output"* rather than providing the foundation; `README.md` credits Claude while omitting all earlier scholars);
- **Substantive loopholes in the check scripts** (`check_identity.py` strips `?` cells from the denominator, inflating row 480 [7 `?` cells out of 40] from 71 % to 85 % and letting `row[476]` stay above 65 % [65.1 % vs 64.7 %]; `check_positions.py` silently discards unreadable `?` cells from `want` before checking and relies on `line_cells.py`'s 1 % error tolerance; `check_cards.py` never verifies `h['verses']` against `verses_*.json` and unconditionally rewrites `hidden_texts.json`; `check_ch20_demo.py` unconditionally rewrites `ch20_lanes.json`);
- **Subtle paper/data inconsistencies** (`PAPER.md` uses 17,122 lines from `release_v4/lines` everywhere except the 1,179 page-crossing count, which comes from the 17,110-line `data/build_inputs/lines_best.json`, while `data/verses.csv` has 1,171 page-crossing records; `PAPER.md` compares the H1-rebuild decoy rate [24.5/M] to the archived 72-text rate [183/M] rather than the rebuilt 85-text rate [107.3/M]; `site/data/chapters.json` carries stale unused `hp` counts [0 for ch 1–15, 41 for ch 59] that coincidentally sum to 601).

---

## (a) Exhaustive Verification Table

### Part 1 — `docs/PAPER.md` (Every Number & Factual Claim)

| Location | Claim | Verdict | Evidence (file, line, recomputed number) |
|---|---|---|---|
| `PAPER.md:5` | Replaces version of 15 Nov 2026 (`doi:10.5281/zenodo.24250246`) | **CONFIRMED** | `siri-solver/reports/video/part2/handoff_20261129/C12_REPORT.md:150` confirms Zenodo `10.5281/zenodo.24250246` published 15 Nov 2026. |
| `PAPER.md:11,25` | 1,268 surviving grids of 27 × 27 = 729 cells, 59 chapters, 924,372 cells; 64 sounds (27 vowels, 33 consonants, 4 signs) | **CONFIRMED** | Recomputed from `data/grids.csv` & `data/symbols.csv`: 59 chapters (1–59), 1,268 sheets, 34,236 rows = 924,372 cells (`1268 × 729`); `symbols.csv` has 64 codes: 27 `vowel`, 33 `consonant`, 4 `sign`. |
| `PAPER.md:13,43` | 601 passages (~32,400 distinct cells; 33,729 listed, 32,432 distinct) in 58 of 59 chapters; kept at ≥ 60 % identity | **CONFIRMED** | Recomputed from `site/data/hidden_passages.json`: 601 rows; chapters covered = 58 of 59 (ch. 3 missing); 33,729 cell tokens listed; 32,432 distinct `(chapter, sheet, row, col)` cells; minimum `id` = 0.60 (`0.604` unrounded via `check_identity.py`). *Caveat:* 11 rows contain 19 unreadable `?` cells (row 480 has 7 `?` of 40) which `norm()` strips from the denominator; counting `?` in the denominator still keeps all 601 ≥ 0.60 (row 480 drops from 0.853 to 0.707; lowest stays 0.604). |
| `PAPER.md:13,41` | 95 from whole-book search (942 texts), 2 from language test; 7 of 95 continue a first-search Gītā passage on the same strand (3–19 shared cells, ch. 14, 21, 23, 24, 26) | **CONFIRMED** | Recomputed from `site/data/hidden_passages.json` & `data/build_inputs/k5_library_works.json`: `set='search'` = 95 (`new='2026-11-29'`), `set='table'` & `new='2026-11-30'` = 2 (ch. 27 Gītā 13.22–23, ch. 29 Gītā 14.17–18); `k5_library_works.json` has 942 entries. Exact 7 WB–FS same-strand same-verse Gītā continuations: WB[20]↔TBL[19] ch. 14 (1.38–39/1.39, 7 shared), WB[86]↔TBL[80] ch. 21 (14.10, 6 shared), WB[116]↔TBL[109] ch. 23 (15.5/15.4–5, 4 shared), WB[119]↔TBL[118] ch. 23 (3.21/3.20–21, 19 shared), WB[146]↔TBL[145] ch. 24 (4.8–9/4.9–10, 3 shared), WB[147]↔TBL[139] ch. 24 (7.7, 7 shared), WB[185]↔TBL[183] ch. 26 (17.4/17.3–4, 10 shared). Range = 3–19 of 40 cells; chapters = {14, 21, 23, 24, 26}. |
| `PAPER.md:13,49–68` | Source table (all 19 rows summing to 601) | **CONFIRMED** | Recomputed from `site/data/hidden_passages.json` (`book`) & `data/hidden_passages.csv` (`source`): Bhagavad Gītā 215; Tiloyapaṇṇattī 85; Jinasahasranāma 65; Vimal Bhakti Saṅgrah 54; Nītisāra 27; Ādipurāṇa (Jinasahasranāma) 27; Amitagati Sāmāyikapāṭha 26; Caityabhakti 22; Nirvāṇakāṇḍa 17; Samādhibhakti 13; Dhavalā edition 12; Uttarapurāṇa 4; Śāntibhakti 4; Pātrakesari-stotra 3 + Ācāryabhakti 3 (= 6); Niyamasāra 2 + Samayasāra 2 + Siddhabhakti 2 + Oṃkāra verse 2 (= 8); 13 works × 1 = 13 (exact 13 names match); Book not identified (`Other` / `Source not identified`) 3. Total = 601. |
| `PAPER.md:14,89` | All 113 passages in first letters of long verses come from Prakrit works; line ends mostly Sanskrit; 2nd letters Kannada following *Tiloyapaṇṇattī* book 4 in ch. 33–40 | **CONFIRMED** | Recomputed from `site/data/hidden_passages.json`: 113 rows have `where == 'first letter of long verse'`: Tiloyapaṇṇatti 79, Nirvāṇakāṇḍa 16, Dhavalā edition (all 12 Prakrit gāthās/hymn) 12, Niyamasāra 2, Samayasāra 2, Samaṇasuttaṃ 1, Padmasiṃha Jñānasāra v. 61 (Prakrit gāthā confirmed in `research/sources/jainqq_003104/all.txt` scan p. 185) 1. All 113 are Prakrit works. Second-letter Kannada layer documented in `siri-solver/reports/KANNADA_LAYER_EDITION.md` and `CHECK_REPORT.md:109`. |
| `PAPER.md:15,103–105` | First-search controls: shuffled 0 at 75 %, ~0.7/copy at 65 %; fair null pos 5–8 (472 strands): 0 at 75 %, ~1 at 70 %, ~1 % false/window at 65 %; 20 of 20 planted found | **CONFIRMED** | `siri-solver/release_v4/controls/h1_controls.json:1–7` (`shuffle_windows_3_copies: 2`, `shuffle_windows_per_copy: 0.67`, `fair_strands: 472`, `fair_windows: 80` on 85-text rebuild vs `59` on 72-text archived run); `siri-solver/reports/VALIDATION_20261127.md:5–6,10`; `siri-solver/reports/OVERNIGHT_20261127.md:81–82`. |
| `PAPER.md:15,105` | Decoy search: 10 works (3.06M letters) → 24.5 windows/M vs 11,834/M real subset (0.33M) vs 183/M across full 72-text library (31.1M) | **OVERCLAIM** (subtle cross-run comparison) | From `siri-solver/release_v4/controls/h1_decoy.json`: DECOY = `75 / 3,058,241 = 24.52/M`; REAL subset = `3,916 / 330,909 = 11,834.07/M` — both **CONFIRMED**. Full 72-text library = `5,700 / 31,121,400 = 183.15/M` (`runs/work_20261127b/H1/REBUILD.md:22,28`) — **CONFIRMED**, *but* comparing the H1-rebuild decoy figure (24.5/M) to the archived 72-text rate (183/M) mixes runs; the same H1-rebuild 85-text library (`5,714 / 53,266,587`) gives **107.3/M** (and 80/5,714 = 1.4 % fair-null windows). Should note the 85-text rebuild rate or keep the same run. |
| `PAPER.md:16,111–122` | Dating summary & conclusion (conditional, no direction of borrowing proved, no mention found before 1950) | **CONFIRMED** | Well-hedged throughout; supported by `C10_REPORT.md`, `C11_REPORT.md`, `C12_REPORT.md`, `runs/work_20261128f/J04_mentions/REPORT.md`, `J08_names/REPORT.md`. |
| `PAPER.md:17,126` | No running Tamil, Telugu, Marathi, Apabhraṃśa, Ardhamāgadhī text found; Tamil 46+6, Telugu 22, planted 60/60 each (5–6 % errors vs 15–35 % in real passages); Ardhamāgadhī 6, Apabhraṃśa 18 | **CONFIRMED** | `k5_library_works.json`: Tamil 46, Telugu 22, Marathi 43, Apabhraṃśa 18, Ardhamāgadhī 6; `work_20261129_k5t/out/w0.log`, `k5t2/out/works.json` (+6 works), `tel/out/w0.log` (0 hits); `FACTS_PART2_FINAL.md:61–62,548` & `CHECK_REPORT.md:148` confirm 60/60 planted at 5–6 % garbling; `VALIDATION_20261127.md:15–23`. Caveat about 15–35 % error in real passages is properly stated. |
| `PAPER.md:18,29,134` | 17,122 line records & 20,640 distinct verse labels; Hindi comparison ch. 9–14: 700/963 same, 222 partial, 33 different, 8 unmatched (ch 9: 151/36/7/0; 10: 198/33/4/5; 11: 165/42/5/3; 12: 27/38/4/0 [69]; 13: 78/28/3/0; 14: 81/45/10/0); 311 of 436 uncertain in ch. 24 | **CONFIRMED** (with caveat on 17,122 vs 17,110) | `siri-solver/release_v4/lines/chapter_*.json` has **17,122** records; `data/verses.csv` has **20,640** distinct `(chapter, verse)` rows. Direct count of `siri-solver/runs/work_20261127g/cmp_09.md`–`cmp_14.md` confirms exact breakdown summing to 700 / 222 / 33 / 8 = 963 (ch. 12 = 69). `siri-solver/reports/translation_v4/chapter_24.md` has 311 `CONF: low`, 116 `medium`, 9 `high` = 436. *Caveat:* `data/build_inputs/lines_best.json` in the repo has **17,110** lines (not 17,122), and the difference of 12 lines is never explained in `PAPER.md`. |
| `PAPER.md:27` | 9 whole-page chapters (1, 18, 19, 27, 36, 45, 50, 55, 59) form 27 × 27 magic squares summing to 9,855; 50 block chapters form 9 × 9 magic squares summing to 369 | **CONFIRMED** | Recomputed across all 1,268 sheets of `data/order.csv`: exact 9 whole-page chapters `{1, 18, 19, 27, 36, 45, 50, 55, 59}` all satisfy row/col/diagonal sum = 9,855 (after shifting 0-based page ranks to 1..729); all 50 block chapters satisfy every 9 × 9 block row/col/diagonal sum = 369 (after shifting block ranks to 1..81). |
| `PAPER.md:31` | Ch. 1–8 from printed number sheets, ch. 9–59 from NAI transcriptions; 3,669 of 924,372 cells (0.4 %) unknown; 6 cells > 64; 16 March 1956 archive note | **CONFIRMED** | Recomputed from `data/grids.csv`: exactly 3,669 `'?'` cells (`0.3969 %`) and 6 cells > 64 (`66`: 1, `67`: 1, `68`: 3, `74`: 1). Archive note cited in `siri-solver/reports/FINDINGS_STE.src.md:28,244` & `OPEN_PROBLEMS_20261128.md:45`. (*Note:* contradicts `README.md:47–49` — see Consistency.) |
| `PAPER.md:37` | Every cell sits at the stated position, no readable letter skipped; unreadable cells passed over (`scripts/check_positions.py`) | **OVERCLAIM** (minor) | `scripts/check_positions.py` passes 601/601, *but* 11 rows actually list 19 unreadable `?` cells inside `cells` (row 480 has 7 `?` of 40) rather than passing over them, and `check_positions.py:115` strips `?` from `want` without checking that those `?` cells sit at the stated position. |
| `PAPER.md:39` | First search: 514 passages; 502 exact addresses touching 367 distinct source verses (Gītā 121, Jinasahasranāma 64, Tiloyapaṇṇattī 39, Nītisāra 21, Amitagati 19, Caityabhakti 18); −7 Śrutāvatāra, −2 below 60 %, −1 anthology duplicate | **CONFIRMED** | `HIDDEN_PASSAGES_v3_loci.csv` has 514 rows (502 `resolved`, 12 `unresolved`). `siri-solver/reports/REPEATS_20261127.md:31–47` confirms 367 distinct source verses with exact counts (121, 64, 39, 21, 19, 18). Recomputed drops from `v3`: 7 Śrutāvatāra rows (ch. 47–49), 2 below 60 % (ch. 50 Kalyāṇamandira 0.5934, ch. 56 Other 0.5758), 1 ≥ 90 % cell-subset anthology duplicate → 504 + 2 language-test = 506 `table` rows. |
| `PAPER.md:41` | Whole-book search: 927,691 strands (945M sounds) vs 942 texts (587 Old Kannada, 2 Kannada, 62 Sanskrit, 46 Tamil, 43 Marathi, 22 Telugu, 18 Apabhraṃśa); recovered 399/514; 101 new groups (30 Gītā); −9 main-poem quarter-verses → 92; 3 Gītā groups in 2 chapters → 95; 0 shuffled hits; looser search 162 groups vs 13 shuffled | **CONFIRMED** | `data/build_inputs/k5_search_report.md:7–15,20` confirms 927,691 strands, 945,231,137 sounds, 942 texts, 399/514, 101 groups (30 Gītā), 0 shuffled. `k5_library_works.json` recomputed: Old Kannada 587, Kannada 2, Sanskrit 62, Tamil 46, Marathi 43, Telugu 22, Apabhraṃśa 18. Independent replay of `k5_new_passages.json` confirms exact 9 dense-dropped `P.pada.*` groups → 92, and exact 3 Gītā groups expanding to 2 chapters (`[17,21]`, `[19,23]`, `[20,24]` under `B.E1.down`/`B.E2.up`) → 95. `siri-solver/runs/work_20261129_k5b/out/more_passages.json` has 162 groups; sum of `shuf` across `ch*.json` = 13. |
| `PAPER.md:43` | 103 pairs share ≥ 1 cell; 21 pairs share ≥ half of shorter; 112 below 75 % and 17 below 65 % identity; 14 below 60 % by edit distance, lowest 48 % (`scripts/check_identity.py`) | **CONFIRMED** (with `?`-cell caveat) | Recomputed independently: 103 shared pairs, 21 ≥ half of shorter. Using `check_identity.py`'s normalization & unrounded scores: 112 < 0.75, 17 < 0.65; edit distance: 14 < 0.60, lowest `0.484848` (row 542, ch. 55, rounds to 48 % / 48.5 %). *Caveats:* (1) rounded stored `id` gives 110 < 0.75 and 15 < 0.65; (2) if `?` cells are counted in the denominator instead of stripped, `row[476]` drops from `0.6513` to `0.6471` (making 18 < 0.65). |
| `PAPER.md:47` | 9 passages first labelled only by 1918 volume checked against printed pp. 136–137 (Amitagati Dvātriṃśatikā vv. 25–31, ch. 55–57, 5 rows) & p. 138 (Vairāgya-maṇimālā begins); 2 in ch. 26 = Pātrakesari v. 43; 1 in ch. 27 = Pātrakesari v. 50; 1 in ch. 58 = Padmasiṃha Jñānasāra (v. 61) | **CONFIRMED** | Verified directly in `HIDDEN_PASSAGES_v4_loci.csv` (9 non-Nītisāra MDJG13 rows: 2 in ch. 26 v. 43, 1 in ch. 27 v. 50, 5 in ch. 55–57 vv. 25, 26, 28, 28, 31, 1 in ch. 58 v. 61) and `research/sources/jainqq_003104/all.txt` (scan lines 134 [printed p. 125, Pātrakesari v. 43], 139 [printed p. 130, Pātrakesari v. 50], 145–146 [printed pp. 136–137, Amitagati vv. 23–33 ending `इत्यमितगतिसूरविरचिता द्वात्रिंशतिका समाप्ता`], 147 [printed `१३८ श्रीचंद्रकृता अथ श्रीचंद्रकृता वैराग्यमणिमाला`], 185 [printed `१७६`, Padmasiṃha Jñānasāra v. 61]). |
| `PAPER.md:72–81` | Position table (7 grouped rows summing to 601) | **CONFIRMED** | Recomputed from `site/data/hidden_passages.json`: last letter of line 256; 2nd-to-last of line 173; first letter of long verse 113; short-line positions `12+9+6+1 = 28`; other long-verse positions `7+4+4+2+1 = 18`; half-verse positions `5+1 = 6`; first letter of line 7. Total = 601. |
| `PAPER.md:83` | Ch. 1 example: Tiloyapaṇṇattī opening 85 % over 46 letters; `ṭavihakamsiviyalāṇi…` vs `ṭavihakammaviyalāṇi…`; `ṭa` = cells `1.6.16` and `1.5.17` | **CONFIRMED** | Verified in `hidden_passages.json` row 0: `id: 0.85`, `n: 46`, `read: 'ṭavihakamsiviyalāṇi…'`, `text: 'ṭavihakammaviyalāṇi…'`, `cells: '1.6.16 1.5.17 …'`. |
| `PAPER.md:85` | Ch. 24: 413 of 436 lines carry ≥ 1 first-search letter (97 one, 256 two, 60 three); ch. 32 Gītā 12.4 across ~48 consecutive long verses | **CONFIRMED** | Recomputed from `siri-solver/runs/work_20261129_check/ch24_cover.json`: 413 covered lines of 436 (`97` one, `256` two, `60` three; `23` none). Ch. 32 Gītā 12.4 across 47–48 long verses confirmed in `CHECK_REPORT.md:81` and `docs/certification.md:25`. |
| `PAPER.md:95` | 4th-from-last of long verses: Pātrakesari vv. 43 & 50 in ch. 26–27 (3 rows) + 1 Tiloyapaṇṇattī in ch. 43; short-line: 28 passages in 11 ch. (42–59), half (14) from Vimal Bhakti Saṅgrah; half-verse: 6 | **CONFIRMED** | Recomputed from `hidden_passages.json`: 4th-from-last = 4 rows (ch. 26 × 2 Pātrakesari v. 43, ch. 27 × 1 Pātrakesari v. 50, ch. 43 × 1 Tiloyapaṇṇattī). Short-line = 28 rows in 11 chapters `{42,43,45,47,48,49,50,51,54,55,59}`, 14 from Vimal Bhakti Saṅgrah. Half-verse = 6 rows. |
| `PAPER.md:99` | Leftover stretches: 70 windows vs 22–35 (6 seeds); 63 without upward known; 2 Gītā found (13.22–23 ch. 27 at 67 %, 14.17–18 ch. 29 at 62 %); 3rd (17.3–4 ch. 29 at 57 %) not counted; C8: 112 of 14,967 vs 19 shuffled on 60 strands, 22–42 % recall; 52 regions → 47 untraced (`data/untraced_stretches.csv`) | **CONFIRMED** | `CHECK_REPORT.md:139` (70 vs 22, 23, 23, 27, 35, 35); `recount.out:1` (70 → 63); `hidden_passages.json` rows 210 (`id=0.67`) & 232 (`id=0.62`, exact `0.6180`); recomputed row 516 of `v4_loci` after `_gita_clean` = `0.5696` (57 %, dropped); `runs/work_20261129_c8/run.log:2–13` (`14,967`, `81+31=112`, `11+8=19`, `22.3%–41.5%`, ch. 22 `cidānandaghane…`); `CHECK_REPORT.md:173` (60 strands); `unknown_stretches_index.csv` (52) → `untraced_stretches.csv` (47). |
| `PAPER.md:105` | Blind checks of 100 random passages (13–23 % partial, 0 absent); rebuild regenerated 465/476 and 15,317/15,327 cells (85 vs 72 texts) | **CONFIRMED** | `siri-solver/reports/VALIDATION_20261127.md:9` (OpenAI 77 same / 23 partial / 0 no; Gemini 87 / 13 / 0); `siri-solver/release_v4/controls/rebuild_comparison.json:2,6–7,146–149` (`library_works: 85`, `old_rows: 476`, `identical_core_rows: 465`, `old_cells: 15327`, `overlap_cells: 15317`). |
| `PAPER.md:111,115–116` | Verse locators (field `n` in `site/data/verses_*.json` / `data/verses.csv` `verse`): ch. 8 v. 249; ch. 9 vv. 144–148; ch. 10 vv. 2, 75; ch. 16 v. 231; ch. 1 v. 19; ch. 3 v. 87; ch. 5 vv. 52, 53; ch. 7 v. 158 | **CONFIRMED** | Verified every single locator against `site/data/verses_*.json` using `n`: 8.249 (`amōghavarṣana rājya`), 9.144 (`vīrasēna`), 9.147 (`jinasēna`), 9.148 (`mānyakhēṭad dōre… amōghavarṣānka`), 10.2 (`vīrasēna… kumudēndu`), 10.75 (`vīrasenara śiṣya kumudēndu`), 16.231 (`vērasēnara… kumudēdu… amōghavarṣānka`), 1.19 (`gomaṭadēva`), 3.87 (`gōmaṭēśvaranayya vṛṣabha`), 5.52 (`kusumājiyara`), 5.53 (`sumanājiyaṃka`), 7.158 (`kusumāji`). |
| `PAPER.md:113` | Spelling p-/h-: 20 word pairs, 369 old and 374 new, no step at ch. 24 | **CONFIRMED** | `siri-solver/reports/video/part2/handoff_20261129/C10_REPORT.md:40–51`: 1–23 = 137 old / 149 new; 24–59 = 232 old / 225 new; total = 369 old / 374 new. |
| `PAPER.md:114` | Amitagati: 26 passages (5 in ch. 55–57 vv. 25–31); Nītisāra v. 70 not among hidden passages; ch. 23 reads *gīta-sāra* and *indra-vandita* | **CONFIRMED** | Recomputed 26 Amitagati rows (5 in ch. 55–57); `C10_REPORT.md:81–82`; `siri-solver/reports/NITISARA_FINDING_20261126.md` & `HISTORY.md:13–16`. |
| `PAPER.md:118` | Earliest notice found: 30 Nov 1951 (known only from 2007 reproduction) | **CONFIRMED** | `siri-solver/runs/work_20261128f/J04_mentions/REPORT.md:5` (*Free Press Journal*, 30 Nov 1951). |
| `PAPER.md:120` | Nasal sign (61): 18 in ch. 1–23, 21,351 in ch. 24–59; visarga (62): 5 and 2,326 | **CONFIRMED** | Independently recomputed from `data/grids.csv`: code 61 = `18` (ch. 1–23) and `21,351` (ch. 24–59); code 62 = `5` (ch. 1–23) and `2,326` (ch. 24–59). |
| `PAPER.md:138` | Among first 514: 116 exact addresses > 1 time in 273 placements; pooled concordance −0.077 (p = 0.215); 98 scoreable (0.622 vs 0.766, p = 0.881) | **CONFIRMED** | Recomputed from `HIDDEN_PASSAGES_v4_loci.csv` (502 resolved): 116 repeated exact addresses in 273 placements. Concordance and subject test confirmed in `siri-solver/reports/REPEATS_20261127.md:86` (and following section). |
| `PAPER.md:142` | 1,179 lines run across page breaks; 50/59 chapters end on last cell; other 9 have 4–229 trailing cells (4–228 readable); 8.4 % vs 5.6 %; 15/50 vs 2/9 | **CONFIRMED** (with unit mismatch caveat) | Recomputed on `data/build_inputs/lines_best.json` via `line_cells`: **1,179** of 17,110 lines cross sheet breaks (vs 1,171 of 20,640 in `data/verses.csv`, and 1,165 in `pages.txt`). Recomputed from `data/verses.csv` + `order.csv` + `grids.csv`: 50/59 end on last cell; 9 chapters `{1,2,6,14,19,25,27,29,56}` have `{108,79,229,133,18,11,4,11,28}` trailing cells (`4–229`), of which `{107,74,228,132,18,11,4,11,27}` (`4–228`) are readable. `chapter_ends.out:1` (`0.084` vs `0.056`); `ends2.out:2–3,6` (`15/50` vs `2/9`, Fisher `p = 1.0`). *Caveat:* should specify `1,179 of 17,110 lines` (and clarify why `lines_best.json` has 17,110 vs `release_v4/lines`'s 17,122). |
| `PAPER.md:144` | NAI 2348: 60 photographed grid faces; blind 23 cells `೧` match ch. 3 sh. 8 (next-best 15/23); 87 cells on 3 faces inspected | **CONFIRMED** | `runs/work_20261128f/J01_leaves/REPORT.md:5` (60 grid-bearing photographs); `J01b_transcribe/REPORT.md:9,31,49` (23/23 blind sample → ch. 3 sh. 8, next-best 15/23; 87 inspected cells across PDF pp. 43, 52, 61); `J02_workings/REPORT.md:5`; `J03_hands/REPORT.md:5`. |
| `PAPER.md:152` | Among first 514: 12 unresolved addresses, 1 Hindi commentary, 2 source excerpts absent from saved reference files | **CONFIRMED** | Recomputed from `HIDDEN_PASSAGES_v4_loci.csv`: 12 `unresolved` rows — exact 1 Hindi commentary (`adipurana_part1.html` ch. 47 v. 268) and exact 2 absent from saved editions (`Digambar_Pratikraman_Romanized_269179` ch. 51; `Triloksar_Romanized_007269` ch. 56). |
| `docs/PAPER.pdf` | PDF matches updated `docs/PAPER.md` | **CONFIRMED** | `PAPER.pdf` mtime is newer than `PAPER.md`; `pdftotext` confirms all round-3 numbers (`32,432`, `112 of the 601`, `11,834`, `136`, `4–228`, `untraced_stretches.csv`, `chapter 8, verse 249`, `chapter 43`, etc.). |

---

### Part 2 — Site Pages, JavaScript, Metadata, and Chapter Builder

| Location | Claim / Behaviour | Verdict | Evidence |
|---|---|---|---|
| `site/texts.html:336` | "No source found" cards render `${u.cells.split(' ').length}<small>letters</small>` | **BROKEN / WRONG** | `u.cells.split(' ').length` counts **grid cells (sounds)**, NOT written letters (`u.n`), disagreeing with `data/untraced_stretches.csv` column `letters` on **all 47 of 47 stretches** (e.g., `U14-E3-a` has `u.n = 174` letters, but the site displays `321 letters`; `U27-E7-a` has `u.n = 328` letters, displayed as `588 letters`). Must use `${u.n}` (or label `cells`). |
| `site/texts.html:320` | Rendering of `r.book === 'Other'` rows | **BROKEN** (UI bug) | Renders `${esc(bk(r.book))}` (`Book not identified`) + `${r.loc}` (`single text v. 2` or `v. 5` on 2 of the 3 rows!) + `<span class="noref">Book not identified</span>`, producing duplicate `"Book not identified  single text v. 2  Book not identified"` with an orphan verse locator belonging to no book. |
| `site/texts.html:194` | "We searched for running text in Tamil, Telugu, Malayalam, Marathi, Gujarati, Bengali, Odia, Hindi, Pali, Apabhraṃśa and Ardhamāgadhī, and for Tulu words. The largest search used about 1.9 billion sounds … and 14 different number-to-sound tables. Tamil and Telugu test passages planted in the grids were found. The real grids gave none." | **OVERCLAIM** | (1) Claims 7 extra languages, Tulu words, 1.9B sounds, and 14 tables that come from older `docs/certification.md:141–147` (W146/W166/W167) and are **not in `docs/PAPER.md`** (violating the rule not to claim more than the paper does); (2) omits `PAPER.md:126`'s key caveat that the Tamil/Telugu planted fragments had only 5–6 % (or 10 %) error vs 15–35 % in real hidden passages, so weaker hidden text could be missed, and omits that the negative holds only for the positions and libraries searched. |
| `site/texts.html:195` | "We drew 47 shapes from their names, 2,688 routes with their turns and mirrors, and read every page with each. None gave new text." | **OVERCLAIM** | `47 shapes / 2,688 routes` is in `siri-solver/reports/exhaustion/LEDGER.md:101–102` (W115/W116), not in `PAPER.md:128`, and omits `PAPER.md:128`'s explicit caveat that *"the significance of this negative result was not calibrated"*. |
| `site/texts.html:160` | "Take one letter from each verse of a chapter, such as the last …" | **OVERCLAIM** (minor) | Many of the 601 passages take letters from *lines* (436 of 601), long verses only, short lines only, half-verses, or *two sounds* per unit (22 of 601), not "one letter from each verse". |
| `site/texts.html:412` | Top stat tiles computed by JS | **CONFIRMED** | Recomputed from `hidden_passages.json` + `untraced_stretches.json`: **601** hidden passages, **32** sources (excluding `Other`), **58** of 59 chapters, **97** newly found (`95` search + `2` language test), **66** verse not located, **3** book not identified, **47** more stretches with no source found. Checkbox `Verse or book not named` filters exact `69` rows. |
| `site/texts.html:164–166,227–249` | Ch. 20 demonstration (`ch20_lanes.json`): vv. 288–333 across 3 pages; 4 columns | **CONFIRMED** | Verified against `verses_9_20.json` & `ch20_lanes.json`: 46 consecutive verse records (`288..333`), spanning pages `15, 16, 17` (3 pages). Matches: Tiloyapaṇṇatti 1.2 (`9 of 13`, sitting at end of v. 1.2 within table row `mahādhikāra 1 v. 2–3`), Second letters Kannada phrase (`13` shown, `vahiivarāśilekkadanukaga`), Gītā 1.21 up (`34 of 45`), Nītisāra 91 down (`35 of 45`). |
| `site/texts.html:217–224` & `hidden_texts.json` | Letter-by-letter cards: lit tiles == count shown == `data/hidden_texts.csv`; 66 attached | **CONFIRMED** | Recomputed across all 68 cards in `hidden_texts.json` vs `data/hidden_texts.csv`: 0 mismatches (`lit == identity[0] == letters_matched` and `src_count == identity[1] == letters_in_source` for all 68). All 66 attached cards (`hx`) match their parent row's book and chapter (0 mismatches); the 2 unattached (`Jinasahasranāma 127` ch. 46; `Five verses headed Śrutāvatāra 1–5` ch. 47–49) are not shown. |
| `site/read.html:74` | "The poem uses 64 sounds of Kannada, numbered 1 to 64." | **WRONG** | The 64-sound list is the **Digambara Jain 64-sound list** (`PAPER.md:25`; `C10_REPORT.md:26–27` — 27 vowels including pluta and vocalic ṛ/ṝ/ḷ/ḹ, 33 consonants, 4 signs), shared with Sanskrit/Prakrit; it lacks Old Kannada `ḻ`, `ṟ`, and consonant `ḷ`. |
| `site/read.html:78` | Key rule holds for 39 of 43 neighbouring pairs of chapters; program given only numbers of ch. 15 finds same walk and key | **CONFIRMED** | Recomputed from `data/order.csv`: 43 adjacent pairs of block chapters exist; exactly **39** follow the rule (exceptions: 9→10, 28→29, 46→47, 56→57). `python3 -m siritools walk 15` recovers `5 6 7 / 1 4 8 / 3 2 9` (`match: True`). *Minor clarity:* should say *"39 of 43 neighbouring pairs of block chapters"* (there are 58 adjacent chapter pairs in total). |
| `site/read.html:75` | Example `28 · 2` → `ಕಾ` (`kā`) | **CONFIRMED** | `symbols.csv`: 28 = `k`, 2 = `ā` (1 = `a`, 3 = pluta `ā3`). |
| `site/date.html:50,53` | Spelling (p-/h-) and Two queens (Kusumājī, Sumanājī in *Bharatēśa Vaibhava* c. 1557) presented with zero credit to T. V. Venkatachala Sastry | **OVERCLAIM** (credit omission) | Violates fair credit (`PAPER.md:111,113,116,160` explicitly credits T. V. Venkatachala Sastry for the p-to-h spelling and two-queens arguments). `date.html` names no earlier scholar at all. |
| `site/date.html:52` | "The poem praises Gomaṭadeva and names Gomaṭeśvara, son of Vṛṣabha: Bāhubali. The earliest known inscriptions that give this name to the statue of Bāhubali date from 1118." | **OVERCLAIM** | Omits two caveats stated in `PAPER.md:115`: (1) Gommaṭa was earlier a title of Cāmuṇḍarāya (c. 981), and (2) that the poem's names refer to the image/statue is likely but not proved. |
| `site/date.html:54,56` | First notice Nov 1951 (omits "known only from a 2007 reproduction"); "the poem as it survives is from the sixteenth century or after" | **OVERCLAIM** (minor) | `PAPER.md:118` notes the 1951 item is known only from a 2007 reproduction; `PAPER.md:16,122` says *"parts of it are as late as the sixteenth century or later"* and notes the evidence does not separate a 16th-century writer from a modern one. |
| `site/index.html:6–13,83–131` | Meta, JSON-LD, hero, cards, videos | **OVERCLAIM** (minor) | Mostly accurate (`"attributed to Ācārya Kumudendu"`, `"author named in the poem"`). Three minor issues: (1) JSON-LD `VideoObject.name` has `"9th-Century"` (title of published film, noted in `verify_20261204b_response.md:56`); (2) line 86 says `"Yellappa Shastri and his colleagues worked out how to read it. We used AI to read all 59 chapters into Kannada and draft an English translation"` — omits that they already decoded & printed ch. 1–33 (and an unnamed copyist wrote ch. 34–59), and that 29 verses have no English draft; (3) line 108 `"with an English draft under the verses"` (29 have none). |
| `site/layout.js:6` | Download tooltip `"zip, 3.3 MB"` | **CONFIRMED** | `site/siribhuvalaya-data.zip` = `3,275,185` bytes = `3.28 MB` decimal (rounds to `3.3 MB`; `3.12 MiB` binary). |
| `site/layout.js:5` | Active nav highlighting `.replace(/^chapter\.html$/, "chapters.html")` | **BROKEN** (minor UI) | Static chapter pages are `chapter-1.html`..`chapter-59.html`, so `/^chapter\.html$/` fails to highlight `"Read the poem"` on all 59 chapter pages. Fix regex to `/^chapter(-\d+)?\.html$/`. |
| `site/layout.js:18` | Footer: `"Their material was invaluable in validating our output."` + `"Grids from the National Archives of India"` | **OVERCLAIM / WRONG** | (1) Diminishes earlier scholars' foundational work (`PAPER.md:160`: *"Our work rests on their number table, reading paths and positional readings"*); omits S. Srikanta Sastri and T. V. Venkatachala Sastry. (2) Omits that chapters 1–8 grids come from the printed edition (`PAPER.md:31`). |
| `site/chapters.html:46,63`, `chapter.html:82`, `scripts/build_chapter_pages.py:41` | Chapter list & static pages (`chapter-1.html`..`chapter-59.html`) | **CONFIRMED** (with 29-verse defect) | `build_chapter_pages.py` reproduces all 59 `site/chapter-N.html` files byte-for-byte; `chapters.json` `lines` matches `verses_*.json` for all 59 chapters (20,640 total). *Defect:* on the 29 verses with empty `translation`, `build_chapter_pages.py:41` and `chapter.html:82` still render `<span class="tag">Rough machine translation</span><div class="mt"></div>` (empty label box). |
| `site/data/chapters.json` | Unused fields `hp`, `ht`, `hm`, `rt` | **WRONG** (stale unused data) | `hp` is `0` for ch. 1–15, `3` for ch. 16, `41` for ch. 59 (coincidentally summing to `601`), contradicting `hidden_passages.json` (which has 1 in ch. 1, 2 in ch. 2, 0 in ch. 3, …, 14 in ch. 59). Not currently displayed by any page, but published as site JSON. |
| `site/play.html:86,134–136,351` | Dictionary `114,365 words`; 200 shuffles; caveat on short stretches | **CONFIRMED** (minor wording) | `site/data/play_keys.txt` has `114,365` keys (after header); `site/data/play_words/*.txt` (58 shards) has `114,365` lines. Caveat *"On a short stretch a high score can be chance"* is in `<details>` (line 135), though line 351 still prints `"This reads as Kannada."` whenever `beat === 200` even on an 8-letter marked stretch. |
| `site/help.html:47,55,58` | 20,640 verses, 20,611 English drafts; GitHub approval workflow | **CONFIRMED** (minor line 55) | Recomputed: `20,611` of `20,640` verses have translations (`29` empty) in both `site/data/verses_*.json` and `data/siribhuvalaya.csv`. `.github/workflows/correction.yml`, `approve.yml` (`APPROVALS: 2`, `admin|maintain`), and `pages.yml` confirm automated site updates. *Minor:* line 55 says `"Each verse is shown in Kannada and in Roman letters, with rough English under it"` (29 have none). |
| `site/llms.txt:3,6,8,18` | Summary, pages, sources | **WRONG / OVERCLAIM** | (1) Line 6 `"a key per chapter"` omits that 9 chapters use a whole-page walk with no 9-block key; (2) line 8 `"read down letter positions"` omits upward readings (`106` of `601` read upward); (3) line 18 `"Manuscript grids: National Archives of India"` omits the printed edition for ch. 1–8 (`PAPER.md:31`). |

---

### Part 3 — Repository Scripts, Tests, and Check-Script Rigor Critique (Run on `repo_copy`)

| Script / Command | Execution Verdict | File Mutation | Rigor Critique (Does it truly test what it claims? Can it pass on wrong data?) |
|---|---|---|---|
| `python3 scripts/build_hidden_passages.py` | **CONFIRMED** (exit 0) | Byte-for-byte identical to `ORIG` `site/data/hidden_passages.json` (`463,253` B) | Rebuilds 601 rows (97 new, 32 named books, 58 chapters, 66 cards attached) deterministically. *Subtlety:* `_norm()` strips `?` before `_ident()`, so the 0.60 bar ignores unreadable cells in the denominator. |
| `python3 scripts/check_positions.py` | **CONFIRMED** (exit 0; 601/601 pass) | None | **Can pass on wrong data in 3 ways:** (1) Line 115 `want = [c for c in want if READABLE[c]]` **silently deletes every `?` cell from `want`** before checking — 19 `?` cells (including 7 in row 480) are never verified to lie on the strand, and arbitrary bogus `?` cells from any sheet would pass; (2) lines 24–25 treat codes > 64 (`66, 67, 68, 74`) as `READABLE=True` while `PAPER.md:31` treats them as unreadable (0 currently appear in `hidden_passages.json`); (3) for `unit == 'line'`, it trusts `data/build_inputs/lines_best.json` via `line_cells.py:41`, which allows up to **1 % mismatched aksharas** (`bad[0] <= 0.01 * n`) and folds all nasals `n/m/ṇ/ñ/ṅ → ṃ` (actual repo data has `bad == 0` across all 516,845 aksharas, so current data is clean, but corrupted `lines_best.json` could pass). |
| `python3 scripts/check_identity.py` | **CONFIRMED** (exit 0; 0 failures; `112 < 75%`, `17 < 65%`, edit `14 < 60%`, min `0.485`) | None | **Can pass on wrong data in 3 ways:** (1) `norm()` strips `?` from `read`, dropping unreadable cells from the denominator — a row with 39 `?` cells and 1 matching letter would score **100 %** and pass; on actual data this inflates row 480 (7 `?` of 40) from `70.7 %` to `85.3 %` and keeps row 476 above 65 % (`65.1 %` vs `64.7 %`); (2) never checks `r['text']` against any external reference book — doctoring `text` to equal `read` passes; (3) `difflib.SequenceMatcher` is a greedy contiguous-block heuristic (not optimal LCS) and slides only a fixed-length `len(a)` window over `b` when `len(b) > len(a)`. |
| `python3 scripts/check_cards.py` | **CONFIRMED** (exit 0; 68 cards, 3,552 letters, 0 failures, 0 changed) | None (bytes identical) | **Can pass on wrong data & mutates on run:** (1) **Never checks `h['verses']` against `site/data/verses_*.json` or `data/verses.csv`** — tampering with verse boundaries, units, or non-consecutive verse order inside `hidden_texts.json` passes as long as `rk` sits inside `[vs, ve]` and spells `p[0]` at index `k`; (2) trusts `data/hidden_texts.csv`'s `letters_matched`/`letters_in_source` as ground truth and does not verify `source_text` against an external edition; (3) line 59 unconditionally calls `P.write_text(...)`, so it is a fixer/rewriter rather than a pure read-only check script (re-laying out and overwriting files if misaligned). |
| `python3 scripts/check_ch20_demo.py` | **CONFIRMED** (exit 0; 46 records, 0 failures; `9/13`, `34/45`, `35/45`) | None (bytes identical) | **Can pass on wrong data & mutates on run:** (1) Never checks that `C['lines']` are actually consecutive records 288–333 (or that they match the cells of the `hidden_passages.json` rows — only aligns letters against `row[0]['text']`); (2) hardcodes display label `'Tiloyapaṇṇatti 1.2'` while looking up `loc == 'mahādhikāra 1 v. 2–3'`; (3) line 58 unconditionally rewrites `site/data/ch20_lanes.json`. |
| `python3 scripts/build_untraced.py` | **CONFIRMED** (exit 0; 47 stretches, 12,335 letters, 7 Kannada layer, 7 pass 2 checks) | None (bytes identical) | **Minor loopholes:** (1) line 25 `LISTED.setdefault(...)` keeps only the *first* listed passage for any shared cell, so `listed_passages_inside` can under-report a second overlapping passage; (2) line 33 compares via `line_cells.nz` (folding all nasals `n/m/ṇ/ñ/ṅ → ṃ`); (3) line 47 prints `sum(bool(r['tests']))` as `"pass two language checks"` — true on current data only because `unknown_stretches_checks.json` leaves `tests_passed` empty unless ≥ 2 checks passed, not because the script enforces `len(r['tests']) >= 2`. |
| `python3 -m unittest` | **CONFIRMED** (exit 0; 39 tests OK in 2.79 s) | None | All 39 unit tests pass cleanly. |
| `python3 -m siritools walk 15` | **CONFIRMED** (exit 0; `match: True`) | None | Recovers `start (row 0, col 4), step (-1, 1), when taken (1, 0)` (3.382 bits vs 4.154 rows) and key `5 6 7 / 1 4 8 / 3 2 9` matching stored key. |

---

### Part 4 — Consistency (`README.md`, `data/build_inputs/README.md`, `verify_20261204b_response.md`, CSVs, Zip, Repo Hygiene)

| Item | Claim / Target | Verdict | Evidence |
|---|---|---|---|
| `README.md:5` | `"every verse in letters with a first English draft"` | **WRONG** | 29 of 20,640 verses have NO English draft (`20,611` have one in `data/siribhuvalaya.csv` and `site/data/verses_*.json`). Fixed on `help.html` after round 3, missed in `README.md`. |
| `README.md:6` | `"more than 600 passages from 33 other works"` | **WRONG** | `site/data/hidden_passages.json` has **32** named sources (`build_hidden_passages.py` itself prints `32 named books`), plus `'Other'` (`Book not identified`, 3 rows) = 33 distinct keys. Counting `'Other'` as a "work" is wrong, and several of the 32 labels overlap (e.g., *Jinasahasranāma* / *Ādipurāṇa (Jinasahasranāma)*; *Vimal Bhakti Saṅgrah* anthology; *Dhavalā edition* quotes; single stock verses). |
| `README.md:4–5,61–67` | `"an independent digital reading of the whole poem, made with Claude"` — no credit to earlier scholars | **OVERCLAIM** (credit omission) | Omits Yellappa Shastri, Karlamangalam Srikantaiah, K. Ananthasubba Rao, S. Srikanta Sastri, T. V. Venkatachala Sastry, Aruhant Mehta, and the unnamed copyist of ch. 34–59; also says `"made with Claude"` while `PAPER.md:162` credits AI models from OpenAI, Anthropic, Google, and xAI. |
| `README.md:19` | `"`reference_status` marks the 69 rows that have no verse reference"` | **WRONG** (imprecise) | 66 rows have `no verse reference` and 3 have `no book identified` (2 of those 3 actually have non-empty `source_reference` strings: `single text v. 2` and `v. 5`). Say *"66 rows with no verse reference and 3 with no book identified"*. |
| `README.md:21` | `hidden_texts.csv`: 68 passages, 64 distinct verses (34 Gītā, 25 Jain, 5 headed Śrutāvatāra), 67 pass all 4 checks; `"the five Śrutāvatāra verses are weak (64 % against the noisy print)"` | **OVERCLAIM** (omits limit) | Counts check out (34 + 25 + 5 = 64; 67 of 68 ≥ 75 % and ≥ 40 letters; Śrutāvatāra = 177/275 = 64.4 %). However, omits `PAPER.md:39`'s finding that *Śrutāvatāra* is most likely the 2007 editors' own reading of this strand, not an outside work, and is excluded from the 601 passages. |
| `README.md:47–49` | `"The grids in data/grids.csv are read from these scans [NAI Acc. 507]. The printed edition of chapters 1-8, used to calibrate the reading of the numbers."` | **WRONG** (contradicts `PAPER.md:31`) | `PAPER.md:31` states: *"Chapters 1–8 come from the editors' printed number sheets; chapters 9–59 from transcriptions of papers held by the National Archives of India."* One of the two is wrong; `README.md` must match `PAPER.md`. |
| `data/build_inputs/README.md` | All 11 SHA-256 hashes + descriptions (`cell_overrides.json`, etc.) | **CONFIRMED** | All 11 files in `data/build_inputs/` match their listed SHA-256 hashes byte-for-byte; `hidden_passages.json['sources']` matches `HIDDEN_PASSAGES_v4_loci.csv` and `k5_new_passages.json`; `cell_overrides.json` holds exactly the 2 language-test rows (ch. 27 Gītā 13.22–23 and ch. 29 Gītā 14.17–18). |
| `data/hidden_passages.csv` vs `site/data/hidden_passages.json` | 601 rows, 12 columns | **CONFIRMED** | 0 field discrepancies across all 601 rows. |
| `data/untraced_stretches.csv` vs `site/data/untraced_stretches.json` | 47 rows, 14 columns | **CONFIRMED** | 0 field discrepancies across all 47 rows. |
| `site/siribhuvalaya-data.zip` | Every member equal to repo file; `README.txt` true; size vs `layout.js` | **PARTIALLY WRONG** (`README.txt` inside zip) | All 17 repository members (`PAPER.pdf`, `certification.md`, 11 files in `checks/`, `grids.csv`, `hidden_passages.csv`, `siribhuvalaya.csv`, `untraced_stretches.csv`) match their repo files **byte-for-byte**. Size `3,275,185` B = `3.28 MB` matches `layout.js`'s `3.3 MB`. **Errors inside `siribhuvalaya/README.txt`:** (1) `siribhuvalaya.csv`: implies all 20,640 rows have an English draft (29 have none); (2) `hidden_passages.csv`: says *"spelled by one letter from each line"* (some are long verses, short lines, half-verses, or two sounds) and *"69 rows have no verse reference"* (66 no verse ref + 3 no book identified); (3) `grids.csv`: omits the 6 cells with codes > 64; (4) no credit to earlier scholars (`Please credit siribhoovalaya.com` only). |
| `docs/checks/verify_20261204b_response.md` | Every `"Checked"` and `"Change"` row | **PARTIALLY FALSE** (2 rows incomplete/inconsistent) | 28 of 30 rows verified true of the current repo. **Exceptions:** (1) Line 39 (`"The home page and llms.txt now credit Yellappa Shastri, Srikantaiah and Ananthasubba Rao"`): `index.html:86` names only *"Yellappa Shastri and his colleagues"* (Srikantaiah and Ananthasubba Rao appear only in `layout.js`'s footer, which still diminishes them as *"validating our output"*); (2) Line 40 (`"Wording corrected; the help page gives 20,611"`): `README.md:5`, `help.html:55`, `chapters.html:46`, `siribhuvalaya/README.txt`, and empty translation boxes in `build_chapter_pages.py:41` / `chapter.html:82` still imply every verse has an English draft; (3) Lines 45–46 (`texts.html:194–195`): reworded, but still include claims not in `PAPER.md` and omit `PAPER.md`'s caveats; (4) Line 52 (`texts.html` grey tags): counts match (`66` + `3`), but `book === 'Other'` renders duplicate `"Book not identified"` text + orphan verse ref. |

---

## (b) Ranked List of Required Corrections (with Exact Replacement Wording)

### Priority 1 — Broken Code & Directly Wrong Numbers/Facts

1. **`site/texts.html:336` — Displays cell count (sounds) labelled as `"letters"` for all 47 untraced stretches (off by ~1.7× on every row).**
   - **Current:**
     ```html
     <div class="side"><span class="pct">${u.cells.split(' ').length}<small>letters</small></span><button class="btn open" type="button" data-un="${k}" aria-expanded="false">See it in the poem</button></div></li>`;
     ```
   - **Replace with:**
     ```html
     <div class="side"><span class="pct">${u.n}<small>letters</small></span><button class="btn open" type="button" data-un="${k}" aria-expanded="false">See it in the poem</button></div></li>`;
     ```

2. **`site/texts.html:320` — Duplicate `"Book not identified"` label plus orphan verse locator (`single text v. 2`, `v. 5`) on the 3 `book === 'Other'` rows.**
   - **Current:**
     ```html
     <p class="bk">${esc(bk(r.book))}${r.loc ? `<span class="loc">${esc(r.loc)}</span>` : ''}${r.book === 'Other' ? '<span class="noref">Book not identified</span>' : !r.loc ? '<span class="noref">Verse not located</span>' : ''}${r.new ? '<span class="newb">Newly found</span>' : ''}</p>
     ```
   - **Replace with:**
     ```html
     <p class="bk">${r.book === 'Other' ? '<span class="noref">Book not identified</span>' : `${esc(r.book)}${r.loc ? `<span class="loc">${esc(r.loc)}</span>` : '<span class="noref">Verse not located</span>'}`}${r.new ? '<span class="newb">Newly found</span>' : ''}</p>
     ```

3. **`README.md:4–6` — Claims *"every verse … with a first English draft"*, *"33 other works"* (counts `'Other'` as a work), *"made with Claude"*, and omits earlier scholars.**
   - **Current:**
     ```markdown
     This repository holds an independent digital reading of the whole poem, made with
     Claude: every grid, its reading order, every verse in letters with a first English draft, and more than 600 passages
     from 33 other works spelled by letters at fixed places in its lines (`site/data/hidden_passages.json`).
     ```
   - **Replace with:**
     ```markdown
     The reading method and the text of chapters 1–33 were established and printed by Yellappa Shastri, Karlamangalam
     Srikantaiah and K. Ananthasubba Rao, and chapters 34–59 were written out by an unnamed copyist. Building on their
     number table, reading paths and positional readings, this repository holds a digital reading of all 59 chapters
     (prepared with AI models from Anthropic, OpenAI, Google and xAI): every grid, its reading order, all 20,640 verse
     records in Kannada and Roman letters (20,611 with a rough first English draft), and 601 passages under 32 named source
     labels (plus 3 with no book identified) spelled by letters at fixed places in its lines (`site/data/hidden_passages.json`).
     ```

4. **`README.md:47–49` — Contradicts `docs/PAPER.md:31` on the source of chapters 1–8 grids.**
   - **Current:**
     ```markdown
     - National Archives of India, Abhilekh Patal, Accession 507: item NAIDLB00002349 (chapters 1-20), item NAIDLB00002350
       (chapters 21-40) and item NAIDLB00002351 (chapters 41-59). The grids in `data/grids.csv` are read from these scans.
     - The printed edition of chapters 1-8, used to calibrate the reading of the numbers.
     ```
   - **Replace with:**
     ```markdown
     - The printed edition of chapters 1–8, from which the grids of chapters 1–8 in `data/grids.csv` are taken.
     - National Archives of India, Abhilekh Patal, Accession 507: item NAIDLB00002349 (chapters 1–20), item NAIDLB00002350
       (chapters 21–40) and item NAIDLB00002351 (chapters 41–59), from which the grids of chapters 9–59 are transcribed.
     ```

5. **`site/read.html:74` — Incorrectly calls the Jain 64-sound list *"64 sounds of Kannada"*.**
   - **Current:**
     ```html
     <p>The poem uses 64 sounds of Kannada, numbered 1 to 64. A consonant followed by a vowel makes a syllable.</p>
     ```
   - **Replace with:**
     ```html
     <p>The poem uses a Digambara Jain list of 64 sounds (27 vowels, 33 consonants and 4 signs), numbered 1 to 64. A consonant followed by a vowel makes a syllable.</p>
     ```

---

### Priority 2 — Overclaims Beyond `docs/PAPER.md` & Fair-Credit Omissions

6. **`site/date.html:50–56` — Omits credit to T. V. Venkatachala Sastry, omits Cāmuṇḍarāya (c. 981) and the unproved-statue caveat for Gommaṭa, and omits the 2007-reproduction and modern-reworking caveats.**
   - **Replace lines 50–56 with:**
     ```html
     <li><span class="yr">941</span><div class="tx"><h2>The spelling</h2><p>Pampa, writing in 941, spells "new" as <i>posa</i>. Later Kannada spells it <i>hosa</i>. As T. V. Venkatachala Sastry noted in his 2007 introduction, the poem uses both kinds of spelling, from the first chapter to the last.</p></div><span class="st"><span class="pf"><img src="img/date/spelling.jpg" alt="" width="400" height="300" loading="lazy"></span></span></li>
     <li><span class="yr"><small>c.</small> 1000</span><div class="tx"><h2>The hidden books</h2><p>Twenty-six hidden passages match the <i>Sāmāyikapāṭha</i> of Amitagati, who wrote in the tenth or early eleventh century, after the king the poem names.</p></div><span class="st"><span class="pf"><img src="img/date/books.jpg" alt="" width="400" height="300" loading="lazy"></span></span></li>
     <li><span class="yr">1118</span><div class="tx"><h2>A name</h2><p>The poem uses Gomaṭadeva and Gomaṭeśvara (with Vṛṣabha). Gommaṭa was a title of Cāmuṇḍarāya around 981; the earliest dated inscriptions giving the name to Bāhubali's image date from 1118. That the poem's names refer to the image is likely, not proved.</p></div><span class="st"><span class="pf"><img src="img/date/name.jpg" alt="" width="400" height="300" loading="lazy"></span></span></li>
     <li><span class="yr"><small>c.</small> 1557</span><div class="tx"><h2>Two queens</h2><p>As Venkatachala Sastry pointed out, the poem has the names Kusumājī and Sumanājī. They are queens of Bharata in Ratnākaravarṇi's <i>Bharatēśa Vaibhava</i>, written around 1557. We did not find them in the older lives of Bharata that we searched, though not every pre-1557 Kannada life could be checked.</p></div><span class="st"><span class="pf"><img src="img/date/queens.jpg" alt="" width="400" height="300" loading="lazy"></span></span></li>
     <li><span class="yr">1951</span><div class="tx"><h2>First notice found</h2><p>We found no mention of the poem before 1950. The standard history of Kannada poets, printed between 1907 and 1929, does not list it. The earliest notice we found is a newspaper report dated 30 November 1951, known only from a 2007 reproduction.</p></div><span class="st"><span class="pf"><img src="img/date/mention.jpg" alt="" width="400" height="300" loading="lazy"></span></span></li>
     </ol>
     <p class="end">If the two names were taken from the <i>Bharatēśa Vaibhava</i>, parts of the poem as it survives are from the sixteenth century or later (the evidence does not separate a sixteenth-century writer from a modern one). Which borrowed from which is still open. <a href="index.html#film">Part 2</a> walks through it.</p>
     ```

7. **`site/texts.html:194–195` — Claims searches not in `docs/PAPER.md` and omits `PAPER.md`'s key caveats.**
   - **Current (line 194):**
     ```html
     <li><span class="verdict none">Not found</span><div><h3>Tamil, Telugu and other languages</h3><p>We searched for running text in Tamil, Telugu, Malayalam, Marathi, Gujarati, Bengali, Odia, Hindi, Pali, Apabhraṃśa and Ardhamāgadhī, and for Tulu words. The largest search used about 1.9 billion sounds of text in other languages. The searches covered every page, many routes, letter places from the start and end of each verse, and 14 different number-to-sound tables. Tamil and Telugu test passages planted in the grids were found. The real grids gave none.</p></div></li>
     ```
   - **Replace with:**
     ```html
     <li><span class="verdict none">Not found</span><div><h3>Tamil, Telugu and other languages</h3><p>Searches on the final line division for running Tamil (52 works), Telugu (22 works), Marathi (43 entries), Apabhraṃśa (18 entries) and Ardhamāgadhī (6 works) found none; earlier wider scans across additional languages and sound tables also found none. Planted Tamil and Telugu fragments with 5–6 % errors were all found (60 of 60 each), but real hidden passages carry 15–35 % errors, so weaker hidden text could be missed. These results cover only the positions searched and the libraries used.</p></div></li>
     ```
   - **Current (line 195):**
     ```html
     <li><span class="verdict none">Not found</span><div><h3>The other reading shapes</h3><p>The poem names many shapes for reading a page. Only the wheel and the nine-square reading are worked out. We drew 47 shapes from their names, 2,688 routes with their turns and mirrors, and read every page with each. None gave new text.</p></div></li>
     ```
   - **Replace with:**
     ```html
     <li><span class="verdict none">Not found</span><div><h3>The other reading shapes</h3><p>The poem names many shapes for reading a page. Only the wheel and the nine-square reading are worked out. Candidate routes (rows, columns, diagonals, spirals, rings, picture-poem patterns, and 47 named-shape candidates across 2,688 variants) gave no new readable text; the significance of this negative result was not calibrated.</p></div></li>
     ```

8. **`site/layout.js:18` — Diminishes earlier scholars (*"validating our output"*) and omits printed ch. 1–8 grids + Srikanta Sastri / Venkatachala Sastry.**
   - **Current:**
     ```js
     With thanks to Yellappa Shastri, who acquired the manuscript and spent his life on it; Karlamangalam Srikantaiah and K. Ananthasubba Rao, who worked with him and typed out its tables; Sudharthi of Hassan, who traced its hidden texts by hand; Anil Kumar Jain; Aruhant Mehta, whose public code reads its grids; and <a href="https://www.youtube.com/@kagwadspkumudendarthi" target="_blank" rel="noopener">Dr S. P. Kagwad</a>. Their material was invaluable in validating our output.</span><span>Grids from the National Archives of India (Abhilekh Patal, Acc. 507).
     ```
   - **Replace with:**
     ```js
     Our work rests on the number table, reading paths and positional readings established by Yellappa Shastri, Karlamangalam Srikantaiah and K. Ananthasubba Rao (who decoded and printed chapters 1–33), and on the unnamed copyist of chapters 34–59; with thanks also to S. Srikanta Sastri, T. V. Venkatachala Sastry, Sudharthi of Hassan, Anil Kumar Jain, Aruhant Mehta (whose public code reads the grids) and <a href="https://www.youtube.com/@kagwadspkumudendarthi" target="_blank" rel="noopener">Dr S. P. Kagwad</a>.</span><span>Chapters 1–8 grids from the printed edition; chapters 9–59 from the National Archives of India (Abhilekh Patal, Acc. 507).
     ```

9. **`site/llms.txt:6,8,18` — Three minor factual inaccuracies.**
   - **Replace lines 6, 8, 18 with:**
     - Line 6: `- [How it's read](https://siribhoovalaya.com/read.html): 64 sounds numbered 1–64; a diagonal magic-square walk inside each 9×9 square with a key per chapter (50 chapters), or across the whole 27×27 page (9 chapters).`
     - Line 8: `- [Hidden texts](https://siribhoovalaya.com/texts.html): 601 passages from 32 named sources (plus 3 unidentified), read down or up fixed letter positions of 58 chapters; full table at data/hidden_passages.json.`
     - Line 18: `- Grids: chapters 1–8 from the printed edition; chapters 9–59 from National Archives of India, Abhilekh Patal, Accession 507.`

---

### Priority 3 — Check-Script Loopholes & Paper/Data Precision

10. **`scripts/check_identity.py` & `scripts/check_positions.py` — Unreadable `?` cells stripped from denominator and from position checks.**
    - **In `scripts/check_positions.py:115–122`:** Verify that any unreadable cell listed in `want` actually sits at a pick of the strand (rather than deleting all unreadable cells from `want` before checking). Also treat codes `> 64` as unreadable (`c is not None and 1 <= c <= 64`) in line 25 to match `PAPER.md:31`.
    - **In `scripts/check_identity.py:14–29`:** Either report both with-`?` and without-`?` identity (noting row 480 drops from `0.853` to `0.707` and `row[476]` from `0.651` to `0.647`, i.e., 18 below 65 % if `?` is in the denominator) or retain `?` as a non-matching character in `len(a)` (preventing a row of `?`s from scoring 100 %).
    - **In `scripts/check_cards.py` & `scripts/check_ch20_demo.py`:** Add a `--write` flag instead of unconditionally overwriting `hidden_texts.json` and `ch20_lanes.json` on every check run; in `check_cards.py`, cross-check `h['verses']` against `site/data/verses_*.json` (`start`, `end`, `chapter`, and consecutive ordering).

11. **`docs/PAPER.md:15,105` — Clarify cross-run comparison in decoy rate (`183/M` vs `107.3/M`).**
    - **Current (line 105):**
      > `A decoy search against ten other works (about 3.06 million letters) found 24.5 windows per million letters, against 11,834 per million in a subset of the real sources (0.33 million letters) and 183 per million across the full 72-text library (31.1 million letters).`
    - **Replace with:**
      > `A decoy search against ten other works (about 3.06 million letters) found 24.5 windows per million letters, against 11,834 per million in a subset of the real sources (0.33 million letters), 183 per million in the archived 72-text library (31.1 million letters), and 107 per million in the 85-text rebuild (53.3 million letters).`

12. **`docs/PAPER.md:142` — Specify unit of `1,179` page-crossing lines (and reconcile `17,122` vs `17,110`).**
    - **Current:** `1,179 lines run across page breaks.`
    - **Replace with:** `1,179 of the 17,110 lines in the cell-aligned line division (data/build_inputs/lines_best.json; 1,171 of the 20,640 verse records) run across page breaks.` (And add a parenthetical in Section 1/2 noting that `lines_best.json` merges 12 records relative to the 17,122-line draft set.)

13. **`docs/PAPER.md:37` — Minor overstatement on unreadable cells in `cells`.**
    - **Current:** `Every cell sits at the stated position, and no readable letter of a strand is skipped inside a passage; unreadable cells are passed over (scripts/check_positions.py rebuilds every strand and checks all 601).`
    - **Replace with:** `Every readable cell sits at the stated position, and no readable letter of a strand is skipped inside a passage; unreadable cells are either passed over or retained as '?' (19 cells across 11 rows; scripts/check_positions.py rebuilds every strand and checks all 601).`

---

### Priority 4 — Consistency, Minor UI, and Repo Hygiene

14. **`README.md:19,21` & `site/siribhuvalaya-data.zip` (`siribhuvalaya/README.txt`) & `scripts/build_data_zip.py:26–28`:**
    - In `README.md:19`: replace *"69 rows that have no verse reference"* with *"66 rows with no verse reference and 3 with no book identified"*.
    - In `README.md:21`: append *"The paper excludes the five Śrutāvatāra verses from the 601 passages because that text is most likely the 2007 editors' own reading of this strand, not an outside work."*
    - In `scripts/build_data_zip.py` / `siribhuvalaya/README.txt`: update `siribhuvalaya.csv` to say *"20,611 of 20,640 rows have a first English draft"*, `hidden_passages.csv` to say *"spelled by letters at fixed positions"* and *"66 rows have no verse reference and 3 have no book identified"*, `grids.csv` to note *"6 cells hold numbers above 64 and are treated as unknown"*, and add credit to Yellappa Shastri, Karlamangalam Srikantaiah, K. Ananthasubba Rao, S. Srikanta Sastri, T. V. Venkatachala Sastry, and the National Archives of India.

15. **`site/index.html:86,108`, `site/read.html:78`, `site/chapters.html:46`, `site/help.html:55`, `site/texts.html:160`:**
    - `index.html:86`: replace *"Yellappa Shastri and his colleagues worked out how to read it. We used AI to read all 59 chapters into Kannada and draft an English translation."* with *"Yellappa Shastri, Karlamangalam Srikantaiah and K. Ananthasubba Rao worked out how to read the poem and decoded chapters 1–33; an unnamed copyist wrote out chapters 34–59. Building on their tables, we used AI to digitise all 59 chapters and draft rough English translations for 20,611 of the 20,640 verses."*
    - `read.html:78`: replace *"39 of 43 neighbouring pairs of chapters"* with *"39 of 43 neighbouring pairs of block chapters"*.
    - `texts.html:160`: replace *"Take one letter from each verse of a chapter, such as the last, and read them in order."* with *"Take a fixed letter (or pair of sounds) from each line or verse of a chapter, such as the last, and read them in order."*
    - `help.html:55` & `chapters.html:46` & `index.html:108`: qualify *"rough English under most verses (20,611 of 20,640)"*.

16. **`scripts/build_chapter_pages.py:41` & `site/chapter.html:82`:**
    - Only render `<div class="tr"><span class="tag">Rough machine translation</span>...</div>` when `v.get("translation")` is non-empty (so the 29 untranslated verses do not display a blank `"Rough machine translation"` box).

17. **`site/layout.js:5`:**
    - Change `.replace(/^chapter\.html$/, "chapters.html")` to `.replace(/^chapter(-\d+)?\.html$/, "chapters.html")` so active nav highlights on `chapter-1.html`..`chapter-59.html`.

18. **`site/data/chapters.json`:**
    - Remove or recompute the stale unused `hp`, `ht`, `hm`, `rt` fields so `chapters.json` cannot mislead downstream users (currently `hp` is `0` for ch. 1–15 and sums coincidentally to `601`).

19. **`docs/checks/verify_20261204b_response.md:39–40`:**
    - Amend once fixes #3, #8, #14–16 are applied (currently overstates the scope of the home-page credit and the `"every verse"` cleanup).

---

## (c) Commands Run & Audit Code Saved

All scripts written by this audit are preserved in `siri-solver/runs/work_20261204_adv4/gemini/`:
- `audit_paper.py` — corpus, symbol table, unknowns/`>64`, magic squares (369 and 9,855), trailing cells (4–229 / 4–228), page crossings
- `audit_paper_part2.py` — `hidden_passages.json` / `hidden_passages.csv` source & position tables, 4th-from-last, short-line, half-verse, unidentified rows
- `audit_paper_part3.py` — cell counts (33,729 / 32,432), overlap pairs (103 / 21), 7 WB–FS Gītā continuations, identity/edit distance, all 113 first-letter-of-long-verse Prakrit rows, `chapters.json` `hp` check, all 14 verse locators against `site/data/verses_*.json`
- `check_1918_and_refs.py` — verification of the 9 MDJG13 passages and printed pp. 136–137 & 138 in `research/sources/jainqq_003104/all.txt`
- `audit_provenance.py` — `HIDDEN_PASSAGES_v4_loci.csv` (517 rows, 502 resolved, 116 repeated in 273), `k5_library_works.json` (942), `k5_new_passages.json` (101), `unknown_stretches_index.csv` (52) → `untraced_stretches.csv` (47)
- `audit_research_search.py` — verse expansion, unresolved 12 rows, k5 multi-chapter groups
- `find_provenance.py`, `check_mysteries.py`, `verify_remaining_paper_claims.py` — provenance lookup in `siri-solver/` (`cmp_09.md`–`cmp_14.md`, `ch24_cover.json`, `pages.txt`, `translation_v4/chapter_24.md`, `k5b`, `k5t`/`k5t2`/`tel`, `J01_leaves`, `J01b_transcribe`, `H1/REBUILD.md`, `ends2.out`, `chapter_ends.out`, `recount.out`, `c8/run.log`, `PAPER.pdf` via `pdftotext`)
- `run_scripts_and_consistency.py` — executed all required repository scripts on `repo_copy` with full SHA-256 tree snapshots before/after each run, recomputed all 11 `data/build_inputs/README.md` SHA-256 hashes, verified CSV vs JSON equality (`hidden_passages`, `untraced_stretches`, `hidden_texts`), audited every member and `README.txt` of `site/siribhuvalaya-data.zip`
- `audit_site_complete.py` — recomputed all `texts.html` JS tiles/tags/counts, `ch20_lanes.json`, `read.html` 39-of-43 key rule, `help.html` 20,611/20,640 translations, `play.html` 114,365 dictionary words, `build_chapter_pages.py` byte-for-byte reproducibility, `.github/workflows/*`, `docs/certification.md`
- `check_last_details.py` — `line_cells.py` akshara mismatch count (0/516,845), `?` and `>64` cells inside `hidden_passages.json` (19 `?` across 11 rows) and `untraced_stretches.json` (0), `hidden_texts.csv` 64-verse breakdown, `sitemap.xml` & `robots.txt`

Exact shell commands executed:
```bash
rtk ls -la siri-solver/runs/work_20261204_adv4/gemini github_repo
rtk proxy rsync -a --exclude=.git  siri-solver/runs/work_20261204_adv4/gemini/repo_copy/
rtk proxy find github_repo -maxdepth 3 -not -path '*/.git*' | sort
rtk proxy python3 audit_paper.py
rtk proxy python3 audit_paper_part2.py
rtk proxy python3 audit_paper_part3.py
rtk proxy python3 check_1918_and_refs.py
rtk proxy python3 audit_provenance.py
rtk proxy python3 audit_research_search.py
rtk proxy python3 find_provenance.py
rtk proxy python3 check_remaining_provenance.py
rtk proxy python3 run_scripts_and_consistency.py
# (Inside run_scripts_and_consistency.py, run in repo_copy/:)
#   python3 scripts/build_hidden_passages.py
#   python3 scripts/check_positions.py
#   python3 scripts/check_identity.py
#   python3 scripts/check_cards.py
#   python3 scripts/check_ch20_demo.py
#   python3 scripts/build_untraced.py
#   python3 -m unittest
#   python3 -m siritools walk 15
rtk proxy python3 check_mysteries.py
rtk proxy python3 verify_remaining_paper_claims.py
rtk proxy python3 audit_site_complete.py
# (Inside audit_site_complete.py, run in repo_copy/:)
#   python3 scripts/build_chapter_pages.py
rtk proxy python3 check_last_details.py
```
Plus targeted inline `rtk proxy python3 -c ...` verification scripts for `jainqq_003104/all.txt` scan lines 134–185, `cmp_09.md`–`cmp_14.md` verdict summaries, `?`-cell identity impact (rows 244, 326, 376, 386, 438, 451, 476, 480, 481, 506, 596), `k5_new_passages.json` 101 → 92 → 95 replay, `v3`/`v4` dropped rows (including ch. 29 Gītā 17.3–4 = `0.5696`), exact edit-distance floats (`0.484848`), all 66 attached cards, and all 215 Gītā verse locators against `data/build_inputs/bhagavadgita_gretil.txt`.
