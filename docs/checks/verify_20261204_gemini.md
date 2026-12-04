# Independent Adversarial Verification of `github_repo/docs/PAPER.md` (Round 2)

Target audited: `github_repo/docs/PAPER.md` (mtime 2026-12-04 12:17:13; 165 lines).
Data audited: `github_repo/site/data/hidden_passages.json` (600 rows; note `build_hidden_passages.py` and `hidden_passages.json` were updated on disk at 2026-12-04 20:24 to reclassify row `idx=540` from `Bhagavad Gītā` to `Mahāsubhāṣita-saṃgraha (anthology)`, changing Gītā from 213 to 212 while `PAPER.md` still prints 213), `grids_*.json`, `verses_*.json`, `symbols.json`, `github_repo/data/{grids,order,verses,symbols,siribhuvalaya}.csv`, `siri-solver/release_v4/`, `siri-solver/reports/`, `siri-solver/runs/work_20261127*..20261130*`, and primary texts in `research/sources/` and `runs/work_20261128h/shared/library/`.

Scripts saved in this directory:
- `audit_corpus.py`, `audit_corpus2.py` — grids, symbols, magic squares (all 1,268 sheets), signs 61/62, lines/verses, chapter ends, textual citations.
- `audit_passages.py`, `audit_passages_deep.py`, `audit_anomalies.py`, `enrich_passage_checks.py` — full 600-passage rebuild, position/direction/contiguity/density/identity checks, build-rule drop audit, `passage_checks.csv`.
- `verify_library_sample.py` — seeded (`20261204`) stratified 50-passage verification against primary reference files (`sample_library_check.csv`).
- `audit_tables_and_stats.py`, `audit_labels_and_misattributions.py`, `audit_v4_loci_and_mdjg.py`, `audit_remaining_checks.py`, `audit_hindi_and_k.py`, `audit_deep_details.py` — tables, MDJG13 primary-print checks, K5/K5b/K5t/Tel/C8/C10–C12/Hindi-comparison checks.

---

## (a) Claim-by-claim verification table

| Paper loc | Claim | Verdict | Evidence |
|---|---|---|---|
| L5 | Replaces 15 Nov 2026 version (`doi:10.5281/zenodo.24250246`) | CONFIRMED | `C12_REPORT.md:150-152`; `reports/PAPER_v3.md` dated 15 Nov 2026. |
| L11, L25 | 1,268 surviving grids of 27×27 = 729 cells, 924,372 cells in 59 chapters | CONFIRMED | Recomputed from `grids_*.json` & `grids.csv`: 59 chs, 1,268 sheets, 34,236 rows, 924,372 cells. |
| L11, L25 | 64 sounds: 27 vowels, 33 consonants, 4 signs | CONFIRMED | `symbols.json` & `symbols.csv` identical: 27 vowel, 33 consonant, 4 sign (`audit_corpus.py`). |
| L13 | 600 passages (~34,000 grid letters) in 58 of 59 chapters | CONFIRMED | `hidden_passages.json`: 600 rows, 33,692 cells, 34,916 chars in `read`, 58 chapters (ch. 3 absent). |
| L13 | Every passage re-read from grid cells and kept at ≥ 60% identity | OVERCLAIM | `read` matches cells (600/600) and `id >= 0.60` under `_ident()`, **but** `_ident()` in `build_hidden_passages.py:77` divides by `len(t)` (source length) when `len(read) > len(text)`, inflating 178/600 rows by ≥ 5 pp; 59/600 rows have Levenshtein identity < 0.60 (9 < 0.50). |
| L13, L51 | Bhagavad Gītā: 213 passages | WRONG | `idx=540` (ch. 55, `V4[455]`) is `mahasubha.html` vv. 1188–1189 (erotic subhāṣita `āliṅgitaḥ sa tanvaṅgyā...`), not Gītā. Reclassified at 20:24 in `hidden_passages.json` (now 212 Gītā + 1 `Mahāsubhāṣita-saṃgraha`). |
| L13, L52-56 | *Tiloyapaṇṇattī* 85, *Vimal Bhakti Saṅgrah* 56, *Jinasahasranāma* 50 + 27 *Ādipurāṇa (Jinasahasranāma)*, *Nītisāra* 27 | CONFIRMED (with caveat) | Exact row counts in `hidden_passages.json`. Caveat: all 11 `Ādipurāṇa` search rows and 3/5 `Jain hymn anthology` rows are also *Jinasahasranāma*; `Vimal Bhakti Saṅgrah` includes 4 Amitagati, 7 Jinasahasranāma, etc. (`V4` `address_work`). |
| L13 | Of the 600, 93 found by whole-book search against 942 texts and 2 by language test | CONFIRMED | `hidden_passages.json`: `set='search'` (`new='2026-11-29'`) = 93; `new='2026-11-30'` = 2; `set='table'` without `new` = 505. `k5/out/works.json`: 942 texts. |
| L14 | Different positions carry different languages; second letters of long verses carry Kannada following *Tiloyapaṇṇattī* book 4 in chs. 33–40 | CONFIRMED | `hidden_passages.json` layer breakdown; `KANNADA_LAYER_EDITION.md:37-50` (with caveats stated in §4E). |
| L15, L108 | Ten unrelated decoy books gave ~480× fewer matches per letter (24.5 vs 11,822 per million in real-source library) | OVERCLAIM | `H1/REBUILD.md:28`: 24.5/M = 75 windows / 3.058M letters (10 decoys), **but** 11,822/M (rebuilt 11,834/M) = 3,916 windows / **0.331M letters of only 7 pre-selected matching texts**, NOT the 72-text (31.1M-letter) real-source library (5,700 / 31.12M = 183/M -> **7.5×**, not 480×). |
| L15, L106, L108 | First search controls: 0 shuffled at 75%; ~1% false windows at 65% on pos. 5–8; 20/20 planted; 0 K5 shuffled hits | CONFIRMED | `VALIDATION_20261127.md:5-10`; `H1/REBUILD.md:28` (80 windows on 472 fair strands vs 5,714 real = 1.4%; 59/5,700 = 1.0% in 72-text run); `k5/REPORT.md:12` (0 shuf hits). |
| L16, L64, L117 | Hidden passages from Śrīcandra's *Vairāgya-maṇimālā* (5 passages in chs. 55–57, "two at 92–93 %"; 16th Vikrama c. ≈ 1443–1543 CE) | WRONG | **Showstopper error.** All 5 rows (`idx` 536, 552, 559, 568, 569 = `V4[447,463,470,481,484]`) are **Amitagati's *Bhāvanā-dvātriṃśatikā* (*Sāmāyikapāṭha*) vv. 25, 26, 28, 31** on MDJG13 pp. 145–146 (`research/sources/jainqq_003104/all.txt` colophon p. 146: `इत्यमितगतिसूरविरचिता द्वात्रिंशतिका समाप्ता`). *Vairāgya-maṇimālā* begins on p. 147 and has **0** matches. `V4_loci.csv` `address_work` and `REPEATS_20261127.md:19` already assign all 5 to Amitagati. `build_hidden_passages.py:102-103` overwrote them from stale `DATING_DOSSIER.md`. Also "two at 92–93%" uses old V4 scores (0.73, 0.77, 0.92, 0.79, 0.93), contradicting `hidden_passages.json` (1.00, 0.97, 0.92, 0.78, 0.95). |
| L16, L116 | Old p- and new h- spellings side by side; 20 word pairs give 369 old and 374 new, no step at ch. 24 | CONFIRMED | `C10_REPORT.md:40-52` (`runs/work_20261129_c10/look.out`): ch. 1–23 = 137/149, ch. 24–59 = 232/225; total 369/374. Caveat on Sanskrit substring hits stated. |
| L16, L118 | Gommaṭa (ch. 1 line 12, ch. 3 line 22), first dated for Bāhubali's image in 1118; earlier title of Cāmuṇḍarāya (~981) | CONFIRMED (with caveat) | `release_v4/lines`: ch. 1 line 12 (v. 19) `gomaṭadēva`; ch. 3 line 22 (vv. 76–91; printed v. 86/87) `gōmaṭēśvaranayya vruṣabha`. `J08_names/REPORT.md:34` cites *Jaina Gazette* 1928 pp. 231–232 (inscriptions 73, 125 of 1118 CE) — **note** `J08_names` explicitly warns that derivation from Cāmuṇḍarāya is *disputed* and should not be stated as fact! |
| L16, L119 | Two queens Kusumājī and Sumanājī (`chapter 5, lines 52–53; chapter 7, line 42`) from *Bharatēśa Vaibhava* (~1557); absent from 8 searched works | WRONG (minor locator error) | `C11_REPORT.md:75-85`, `C12_REPORT.md:64-71`, `audit_corpus2.py`: ch. 5 lines 52–53 have Kusumājī (52) and Sumanājī (53), **but ch. 7 line 42 (vv. 155–160, v. 158) has ONLY Kusumājī, not Sumanājī**. |
| L16, L121 | No mention before 1950 found; *Karṇāṭaka Kavicarite* (1907, 1919, 1929); Rāmāyaṇa Kumudendu (~1275); newspaper item 30 Nov 1951 (2007 repro) | CONFIRMED | `J04_mentions/REPORT.md:5-15`; `J14_kumudendu/REPORT.md:5-19`; `C11_REPORT.md:49-65`. |
| L17, L129 | No running Tamil, Telugu, Marathi, Apabhraṃśa, Ardhamāgadhī found | CONFIRMED (scoped) | `k5t/out`, `k5t2/out`, `tel/out`, `VALIDATION_20261127.md:16-23`. |
| L18, L137 | Machine English draft of all 17,122 lines; chs. 9–14 compared with Delhi Hindi meanings: 700/963 same, 222 partial, 33 different, 8 unmatched (ch. 9: 151/36/7/0; 10: 198/33/4/5; 11: 165/42/5/3; 12: 27/38/4/0; 13: 78/28/3/0; 14: 81/45/10/0); ch. 12 has 69 meanings | CONFIRMED (Abstract OVERCLAIM) | `translation_v4/chapter_*.md`: 17,122 lines. `runs/work_20261127g/cmp_09..14.md`: exact match to all 6 chapter counts (sum 700/222/33/8 = 963; ch. 12 = 69). Abstract L18 omits that the **same** model graded its own draft (disclosed only at L137). |
| L19, L102 | Leftover stretches: 70 passed vs 22–35 shuffled (6 seeds), 63 remain after removing known upward text; 2 Gītā verses (13.23 ch. 27, 14.18 ch. 29) at 60% and 62% | CONFIRMED | `CHECK_REPORT.md:138-139`; `C11_REPORT.md:179-195`; `C12_REPORT.md:95-99`; `hidden_passages.json` `idx=207` (`id=0.6`, `id_lev=0.434`) & `idx=229` (`id=0.62`, `id_lev=0.424`). Note 3rd find (Gītā 17.4 ch. 29, `V4:515`) was dropped at `id=0.54 < 0.60` without mention. |
| L25 | Vīrasena's *Dhavalā* describes a Digambara 64-sound list of the same shape (27+33+4) | CONFIRMED | `J07_alphabet/REPORT.md:5,12` (*Dhavalā* vol. 9 p. 194, image p. 221). |
| L27 | 9 whole-page chapters (1, 18, 19, 27, 36, 45, 50, 55, 59) form 27×27 magic squares summing to 9,855; 50 block chapters form 9×9 magic squares summing to 369 on every page | CONFIRMED (nuance) | Recomputed on all 1,268 sheets (`audit_corpus2.py`): 224 whole-page sheets sum to 9,855 (1-based sheet rank 1..729); 1,044 block sheets × 9 blocks sum to 369 **when steps inside each block are numbered 1..81** (not chapter-wide 0-based ranks). 0 failures. |
| L29 | 17,122 line records and 20,640 distinct verse labels | CONFIRMED (caveat) | `release_v4/lines`: 17,122 lines; `verses.csv`, `siribhuvalaya.csv`, `release_v4`: 20,640 distinct `(ch, verse)`. Caveat: `lines_best.json` used by `line_cells.py` has **17,110** lines (11 chapters differ by 1–2 lines). |
| L29 | Editorial totals: 1,270 sheets, 56 chapters, 600,000 ślokas, 6,000 sūtras, 718 languages | CONFIRMED | `J11_claims/REPORT.md:11-22`. |
| L31 | Chs. 1–8 from printed sheets, 9–59 from NAI transcriptions; 0.4% unreadable marked unknown, not guessed | CONFIRMED (minor inaccuracy) | `audit_corpus.py`, `audit_corpus2.py`: 3,669 `?` + **6 out-of-range numeric codes (`66, 67, 68, 74` in chs. 49–52, 58)** = 3,675 / 924,372 = 0.3976%. Those 6 cells are not marked `?` in `grids_*.json` (though decoded to `?`). |
| L31 | Yellappa Shastri, Karlamangalam Srikantaiah, K. Ananthasubba Rao (chs. 1–33); unnamed copyist (34–59); 16 March 1956 archive note quote; Aruhant Mehta code | CONFIRMED | `HISTORY.md:45-48` (`NAIDLB00002350_p328_note.png`); `OTHER_RESEARCH.md:27-29`. |
| L35 | Ananthasubba Rao gave ch. 1 opening `aṭṭavihakammaviyala` & ch. 20+ positions; S. Srikanta Sastri named *Tiloyapaṇṇattī* and *Nītisāra* in chs. 20–33 | CONFIRMED (incomplete credit) | `J05_editors/REPORT.md:25-28`. Incomplete: Sastri's reprinted essay (2007 p. 461 / scan p. 464) **also** named *Pātrakesari-stotra*, *Ādipurāṇa*, *Sahasranāma-stotra* (*Jinasahasranāma*), *Jayadhavalā*, *Mahābandha*, and *Gītās*! Also omits Sudharthi of Hassan in §2. |
| L37 | Identity is "the share of those [grid] letters that align with the best-matching stretch of the source" | WRONG | `build_hidden_passages.py:72-77`: when `len(read) > len(text)`, divides by `len(text)` (source length), NOT `len(read)` (grid length). 178 rows inflated ≥ 5 pp; true grid-letter share has 127 rows < 0.75 (vs L43: 70) and 20 < 0.65 (vs L43: 9). |
| L37 | "Every cell sits at the stated position; twelve passages skip one to four units of their strand where the alignment needs a gap." | WRONG | Every cell sits on its strand (600/600), **but** none of the 12 skips units "where the alignment needs a gap": 10 omit 1–2 unreadable `?` cells (`audit_anomalies.py`, `recheck/POSITIONS.md`), and 2 (`idx` 207 & 229, the 2026-11-30 Gītā rows) skip **0 units** and instead drop 2 and 4 interior vowel cells (`ē`, `ō` — codes 17, 18, 23, 24) from inside akṣaras due to an extraction bug! |
| L39 | First search (65%/75%, ~72 texts) gave 514 passages; 502 exact addresses touching 367 distinct verses (Gītā 121, Jinasahasranāma 64, Tiloya 39, Nītisāra 21, Amitagati 19, Caityabhakti 18); 7 *Śrutāvatāra* dropped | CONFIRMED (with internal contradiction & arithmetic gap) | `REPEATS_20261127.md:5-47` confirms every number. **Two defects:** (1) The 367 distinct verses **include 10 *Śrutāvatāra* verses** excluded in the next sentence, and Amitagati's 19 distinct verses (`REPEATS:19`, 30 rows) **already include the 5 MDJG13 rows that §3/§6 falsely attribute to Śrīcandra**! (2) Arithmetic gap: §2 accounts for `514 - 7 = 507` + `101 - 8 = 93` + `2` = **602**, silently omitting 2 first-search rows (`V4:412`, `V4:475`) and 1 language-test row (`V4:515`) dropped at `< 0.60`. |
| L41 | Whole-book search: 927,691 strands, 945M sounds, 942 texts; "589 are Old Kannada, 551 of them short single vacanas; 62 Sanskrit, 46 Tamil, 43 Marathi, 22 Telugu, 18 Apabhraṃśa"; recovered 399/514; 101 new groups, 30 Gītā | WRONG (on 589 / 551) | `k5/REPORT.md:7-20` confirms 927,691 strands, 945,231,137 sounds, 942 texts, 399/514, 101 groups, 30 Gītā. **Error:** `k5/out/works.json` has **587** `Old Kannada` (not 589; 587 `Old Kannada` + 2 `Kannada` = 589; `k1d_kn_*` Old Kannada = 565, `< 500` chars = 526). 62 Sanskrit, 46 Tamil, 43 Marathi, 22 Telugu, 18 Apabhraṃśa confirmed (18 Apabhraṃśa includes duplicate copies/parts). |
| L41 | "Eight of the 101 turned out to be the main poem read almost letter by letter (the last two letters of quarter-verses only two or three letters long)" | WRONG | (1) `K5:4` (ch. 12 Harivaṃśapurāṇa) is **`first two letters of quarter-verse`**, not `last two`. (2) `idx=347` (ch. 38 Dhavalā, `last two letters of quarter-verse`) is the **exact same artifact** in its second half (28/33 consecutive main-poem cells) but evaded the `dens <= 0.5` filter (`0.4255`) because its first half spanned a long verse (`audit_anomalies.py`). |
| L41 | Looser search (24/32/40 sounds): 162 more groups vs 13 hits on shuffled strands | CONFIRMED | `k5b/out/more_passages.json` = 162; sum of `shuf` across `ch01..59.json` = 13. |
| L43 | "70 of the 600 passages are below 75 % identity, and 9 below 65 %." | CONFIRMED (under buggy `_ident`), WRONG (under true grid-letter share) | Matches `r['id']` in `hidden_passages.json` (70 < 0.75, 9 < 0.65). Under the paper's stated metric (share of grid letters, `_ident_div_s`): **127 < 0.75** and **20 < 0.65**. Under Levenshtein: **59 < 0.60**. |
| L47 | Dhavalā: "of the first twelve, seven match *Tiloyapaṇṇattī* verses quoted in its footnotes and five match one hymn printed in a *Dhavalā* volume." | WRONG | `V4_loci.csv`, `REPEATS_20261127.md:49`, and primary text `Shatkhandagama_Pustak_01_001395` pp. 159–160: **6** match *Tiloyapaṇṇattī* footnotes (`idx` 101, 397, 409, 472, 560, 573), **5** match the hymn (`idx` 208, 209, 386, 470, 471), and **1** (`idx=516`, ch. 54, p. 159–160 fn. 3) is an unattributed Prakrit *maṅgala* verse (`paṭhame maṃgalavayaṇe...`) immediately following *Bhagavatī* 2.5.108 ṭīkā — NOT *Tiloyapaṇṇattī*. |
| L49-71 | Section 3 "Passages by source" table (600 total) | WRONG (multiple work misattributions) | Row counts matched the pre-20:24 `hidden_passages.json` (now 212 Gītā + 1 Mahāsubhāṣita-saṃgraha), **but** contains severe misattributions: (1) 5 *Śrīcandra, Vairāgya-maṇimālā* = **Amitagati**; (2) 1 *Vādirāja, Adhyātmāṣṭaka* = **Pātrakesari-stotra v. 50**; (3) 1 *Bhagavad Gītā* (`idx=540`) = **Mahāsubhāṣitasaṅgraha vv. 1188–1189**; (4) 5 of 6 V4 *Siddhabhakti* rows = **3 Ācāryabhakti, 1 Samādhibhakti, 1 Vīrabhakti**; (5) 1 of 2 *Padmanandi-pañcaviṃśati* (`idx=46`) = generic front-matter *maṅgala* (`oṃkāraṃ bindusaṃyuktaṃ`); (6) *Madhva's Mahābhārata-tātparya-nirṇaya* (`idx=376`) = pre-existing Vaiṣṇava/*Viṣṇupurāṇa* stock verse (`smṛte sakalakalyāṇa...`), not Madhva's composition; (7) `idx=574` (*Padmasiṃha Jñānasāra*, 1029 CE) buried in *Jain hymn anthologies*; (8) all 11 *Ādipurāṇa* search rows and 3/5 *Jain hymn anthology* rows are *Jinasahasranāma*; (9) `idx=441` (*Ādipurāṇa* v. 199) is flagged in `V4` & §11 as Hindi commentary. |
| L75-84 | Section 3 "Passages by position" table (253, 173, 114, 28, 18, 7, 7 = 600) | WRONG (misleading labels for 22 K5 rows) | Exact counts of `r['where']` in `hidden_passages.json`, **but** 22 K5 rows (`9 short line`, `8 long verse`, `5 half-verse`) use K2 **`varna`** (individual cells) `E2E1`/`S1S2` — i.e., **last/first 2 sounds (≈1 letter/akṣara)**, NOT "last/first two letters" (`build_hidden_passages.py:30-36` discards `p[2]`). |
| L86 | Ch. 1 grid-cell example: *Tiloyapaṇṇattī* at **85%** identity over 46 letters; grid starts `ṭavihakamsiviyalāṇi…`; *ṭa* = 1.6.16 & 1.5.17 | WRONG (85% vs 87%) | Cells `1.6.16` (38=`ṭ`) & `1.5.17` (1=`a`), `read` (`ṭavihakamsiviyalāṇi…`), `n=46` confirmed. **Error:** `hidden_passages.json` (`idx=0`) records **`id = 0.87` (87%)**, not 85% (85% was old V4). Also omits that `idx=0` starts at long verse #3, skipping long verses #1 (`a`) and #2 (`ṭa`). |
| L88 | Ch. 24: 413 of 436 lines carry ≥ 1 first-search letter: 97 one, 256 two, 60 three | CONFIRMED | Recomputed on `V3_514` & `release_v4/lines` ch. 24 (`audit_anomalies.py`): 413/436 lines touched; by distinct layers = `{1: 97, 2: 256, 3: 60}` (by distinct passages = `{1: 97, 2: 252, 3: 64}`). |
| L88 | Ch. 32: Gītā 12.4 runs through the last letters of ~48 consecutive long verses | CONFIRMED (contradicts JSON label) | Recomputed on `verses_*.json` + `grids_*.json` (`audit_remaining_checks.py`): `long32[25..72]` single **last akṣara** spells Gītā 12.4 across **48** consecutive long verses (`sanniyaraṃyēndriyagrāmadaṃ...ratāsiḥ`). Contradicts `hidden_passages.json` (`hp[275,276]`), which mislabels the `varna.E2E1` rule as "last two letters of long verse". |
| L92 | Long verse ≥ 30 letters; ch. 17 unresolved opening-letter anomaly | CONFIRMED | `audit_passages.py` (only 15 verses across 11 chs differ between `len(h1)>=30` and `kind=='long'`); `SECTIONS.md:7`, `OVERNIGHT_20261127.md`. |
| L96 | Marked letters near 27th, variable, Digambara invocation aligned chs. 1–8 (probably through 10) | CONFIRMED | `INVOCATION_LAYER.md:1-332` (positions range 20–35). |
| L98 | Fourth-from-last of long verses gives *Pātrakesari-stotra*, *Adhyātmāṣṭaka* in chs. 26–27; short-line positions give 28 passages in 11 chs. 42–59, half *Vimal Bhakti Saṅgrah*; half-verse positions give 6 more; 5th-from-last up chs. 47–49 = *Śrutāvatāra* | WRONG (*Adhyātmāṣṭaka*; omits 1 quarter-verse) | (1) Ch. 27 (`idx=191`) is **Pātrakesari-stotra v. 50**, NOT *Adhyātmāṣṭaka*. (2) Short-line 28 in 11 chs (42–59), 14/28 *Vimal Bhakti*, 6 half-verse, 7 *Śrutāvatāra* in chs. 47–49 confirmed; omits the 1 quarter-verse row (`idx=347`) counted in §3's table. |
| L102 | Second test (C8): 112 of 14,967 unmatched windows pass ≥ 2/4 checks vs 19 shuffled, on 60 strands; ch. 22 Gītā-about-Gītā quote; ch. 36 `yaje` list; 22–42% recall | CONFIRMED | `CHECK_REPORT.md:164-176`; `C12_REPORT.md:101-118`. |
| L108 | Second program (another LLM) found 5 main works; blind checks of 100 random passages by 2 LLMs (0 absent, 13–23% partial); rebuild 465/476 exact, 15,317/15,327 cells, 85 vs 72 texts | CONFIRMED | `VALIDATION_20261127.md:8-10`; `H1/REBUILD.md:22-24`. |
| L110 | K3 models on 942 texts: cross-language AUC 0.78–1.00, real vs shuffled AUC 0.50–0.53 | UNSUPPORTED (primary file missing) | Repeated in `PAPER_v5/v6.md` and `k5/REPORT.md:24` citing `runs/work_20261128h/mirror/K3v3/out/merged.json`, which is **not on disk** (`K3_langmodels/REPORT.md:3` predates Colab run). Cannot independently recompute. |
| L114 | Poem names Vīrasena, Jinasena, Amoghavarṣa, Mānyakheṭa (`chapter 8; chapter 9, lines 144–148`) | WRONG (unit error) | **Chapter 9 has only 53 lines** in `release_v4/lines` (`audit_corpus2.py`). `144–148` are **verse labels** (`verses.csv`), corresponding to `release_v4` **lines 30–33** (`audit_tables_and_stats.py`). |
| L114 | Srikantaiah ~800 CE; Srikanta Sastri 1953 review; Venkatachala Sastry 2007 intro arguments | CONFIRMED | `DATING_DOSSIER.md:41-43`, `HISTORY.md:24-37`, `C10_REPORT.md:146-176`. |
| L117 | Amitagati I (~943) or II (993–1016); *Nītisāra* 1918 editor > 13th Vikrama c. (v. 70 Nemicandra), 1892 note Jinacandra & 1524–1565, 2007 essay 930; v. 70 not in hidden passages; ch. 23 `gīta-sāra` / `indra-vandita` | CONFIRMED (except *Vairāgya-maṇimālā* WRONG; unnamed authors) | `C10_REPORT.md:63-86`, `HISTORY.md:7-20`, `audit_remaining_checks.py` (`idx=120` ch. 23 `read` confirmed verbatim). Note: `1892 note` = A. F. Rudolf Hoernle (*IA* 21, p. 84) mentions Prabhacandra/Jinacandra in vv. 67–70; `1918 editor` = Manoharlal Shastri. |
| L123 | Signs 61 (18 in chs. 1–23 vs 21,351 in 24–59) and 62 (5 vs 2,326), grow gradually; *Hammīra* / *Turkīya lipi*; doctrinal lists in *Tiloyapaṇṇattī*; 1918 misprint avoided; Gītā variants; sāṅgatya unproved | CONFIRMED | Recomputed (`audit_corpus.py`): sign 61 = 18 / 21,351; sign 62 = 5 / 2,326. `J08_names`, `J09_doctrine`, `J10_metre`, `PRINT_1918_TEST_20261128.md`, `C10_REPORT.md:133`. |
| L129 | Tamil 46 + 6 works (*Tēvāram*, *Kamba Rāmāyaṇam*, *Nīlakēci*, *Peruṅkatai*, *Yacōtara Kāviyam*, *Vaḷaiyāpati*), Telugu 22 works, planted 60/60 each at 5–6% errors, real 15–35%; "Ardhamāgadhī was tested against one text, Apabhraṃśa against 18" | WRONG (Ardhamāgadhī = 6, not 1) | `k5t/out` (46), `k5t2/out/works.json` (6 exact titles), `tel/out/works.json` (22), `PAPER_v6.md:163` (60/60 at 5–6% — note planted script not in `k5t/tel` dirs, secondary report only). **Error:** `k5/out/works.json` has **6 Ardhamāgadhī texts** (`ayaranga`, `dasaveyaliya`, `isibhasiyaim`, `jambudvipaprajnapti`, `suyagada`, `uttarajjhaya`), NOT 1 (1 was only the earlier D10 run). |
| L131 | Reading figures: only wheel & nine-square worked out; temple figure failed; 3 Daṇḍin rules pass published examples, no 27×27 route | CONFIRMED | `SHAPES_AND_SCIENCE.md:26-32`, `K4_bandhas/REPORT.md:5-11`, `J13_paths/REPORT.md:3`. |
| L133 | 718 languages (Vīrasena & chs. 6, 9, 10); Nārāyaṇa line (ch. 34), Mahābhārata opening (ch. 36); 4 Vedas (Yajurveda only *Maitrāyaṇī Saṃhitā*), Rāmāyaṇa, *Tattvārtha Sūtra* not found; Gītā 8.13 in ch. 13 not reproduced | CONFIRMED | `audit_corpus2.py`, `CHECK_REPORT.md:146-152`, `k5/REPORT.md:18,22`, `J12_unidentified/REPORT.md:14,20,22`. |
| L137 | Delhi edition catalogued 1953, mentions Oct 1957 death of Yellappa Shastri; 311 of 436 uncertain in ch. 24 | CONFIRMED | `J05_editors/REPORT.md:5`; `reports/translation_v4/chapter_24.md`: `CONF: low` = 311, `medium` = 116, `high` = 9 (total 436). |
| L141 | First 514: 116 exact addresses repeat in 273 placements; concordance −0.077 (p=0.215); topic fit 98 scoreable: 0.622 vs 0.766 (p=0.881); no excess at ×9, ×27, ×81 | CONFIRMED | `REPEATS_20261127.md:82-99`. |
| L143 | Authorship: cannot tell; gradual drift ~ch. 25–59, no abrupt step at 24 or 33 | CONFIRMED | `AUTHORSHIP_20261127.md:5,21-41`. |
| L145 | 1,179 lines cross page breaks; 50/59 chapters end on last cell, other 9 have 4–229 cells left; 8.4% vs 5.6% broken runs in last 150 letters; 15/50 vs 2/9 in top 5% | CONFIRMED (missing ch. 50 caveat) | Recomputed (`audit_corpus.py`, `audit_corpus2.py`): `release_v4/lines` crossing page breaks = **1,179** (verses.csv = 1,171); exact fit = **50/59**; non-fit remainders = 4, 11, 11, 18, 28, 79, 108, 133, 229. `CLOSEOUT_20261130.md:25-40` confirms 15/50 vs 2/9 & `C12_REPORT.md:127` confirms 8.4% vs 5.6% — **omits** `CLOSEOUT:40`'s recommended caveat that ch. 50 ends in 350 letters of broken text (possible padding). |
| L147 | Archive papers: 60 photographed grid faces; 23 `೧` cells match ch. 3 sh. 8 (next-best 15/23); 87 cells on 3 faces inspected; 2nd file arithmetic/verse; no visible hand change at ch. 24 | CONFIRMED | `J01_leaves/REPORT.md:5`; `J01b_transcribe/REPORT.md:5-9,31`; `J03_hands/REPORT.md:5,20`. |
| L151 | Comparisons: Psalm 119, Hrabanus (~810), Rudraṭa/Vedānta Deśika knight's tour, Boccaccio *Amorosa visione*, Su Hui, *Saptasandhāna*, Qallir *VaYe'ehav Omen* | CONFIRMED (secondary web sources) | `CLOSEOUT_20261130.md:49-59`, `CHECK_REPORT.md:83-94`. Note `CLOSEOUT:51` warns Qallir's Esther acrostics may be later additions. |
| L155 | Among first 514: 12 unresolved addresses, 1 matches Hindi commentary, 2 source excerpts not found again in saved reference files; print checks only for *Nītisāra*, *Tiloyapaṇṇattī* (1941, 1956), Gītā | CONFIRMED (with caveat) | `V4_loci.csv` first 514: 12 `unresolved` (`V4[375]`=`hp[441]` Hindi commentary; `V4[418]`=`hp[489]` & `V4[475]` [dropped] absent from saved files). Caveat: `hp[441]` (Hindi commentary) and `hp[489]` (absent from saved file) are **still counted in the 600**! `C10_REPORT.md:128-138` confirms print comparisons (note `Ādipurāṇa` 2004 was also checked). |
| L161-165 | Data paths (`data/`, `site/data/hidden_passages.json`); credits | CONFIRMED (incomplete credits) | Files exist. Credits omit Sudharthi's unobtained books caveat (cannot claim priority over his Gītā work), Hoernle (1892), Manoharlal Shastri (1918), and S. Srikanta Sastri's full list of prior work identifications. |

---

## (b) Per-passage verification of all 600 rows & 50-passage library sample

Full 600-row machine table: [`passage_checks.csv`](file://siri-solver/runs/work_20261204_adv2/gemini/passage_checks.csv).
Seeded (`20261204`) 50-passage stratified library check: [`sample_library_check.csv`](file://siri-solver/runs/work_20261204_adv2/gemini/sample_library_check.csv).

### Summary counts across all 600 rows (`hidden_passages.json`)

| Check | Result |
|---|---|
| Total rows | **600** (507 `set=table` [505 V3 + 2 `2026-11-30`], 93 `set=search` [`2026-11-29`]) |
| `read` rebuilt from `cells` + `grids_*.json` + `symbols.json` == `r['read']` | **600 / 600 PASS** (0 mismatches) |
| `len(cells)` == `r['n']` | **600 / 600 PASS** (sum = 33,692 cells; 34,916 chars in `read`) |
| `r['id']` == `round(_ident(read, text), 2)` | **600 / 600 PASS** (0 mismatches with script formula) |
| **`_ident()` inflation ≥ 5 pp** (`id_build - id_div_s >= 0.05` when `len(read) > len(text)`) | **178 / 600 FAIL** (e.g. `idx=536` `id=1.00` vs true grid-letter share `0.723`; 127 < 0.75 vs paper's 70; 20 < 0.65 vs paper's 9) |
| **Levenshtein identity < 0.60** | **59 / 600 FAIL** (9 below 0.50; worst: `idx=496` 0.412, `idx=229` 0.424, `idx=207` 0.434, `idx=419` 0.439, `idx=413` 0.450, `idx=540` 0.455) |
| Every cell on stated `(ch, where, dir)` strand | **600 / 600 PASS** (0 off-strand, 0 non-monotonic) |
| **Contiguous slice of stated strand** | **588 / 600 PASS, 12 FAIL** (10 omit 1–2 `?` cells; 2 omit 2–4 interior `ē`/`ō` vowel cells) |
| **`r['ch']` == chapters actually present in `r['cells']`** | **594 / 600 PASS, 6 FAIL** (`idx` 35, 56, 70, 242, 262, 303 list 2 chapters while all 40 cells sit in 1) |
| **`where` accurately states akṣara vs varṇa** | **578 / 600 PASS, 22 FAIL** (22 K5 `varna` rows mislabeled `last/first two letters` when they take 2 cells ≈ 1 letter) |
| **Hard work/loc/artifact errors identified** | **19 rows** (see list below; plus 11 `Ādipurāṇa` + 3 `Jain hymn anthology` rows that are *Jinasahasranāma*) |
| **Exact duplicate cell sets / 100% subsets / ≥50% overlaps** | 0 exact duplicates; **1** 100% subset (`idx=328` ⊆ `idx=330`); **22** pairs sharing ≥50% of shorter passage & ≥10 cells |
| **Global density > 0.50** | 0 rows, **but 1 leaky artifact** (`idx=347`, global `dens=0.4255`, local 28/33 consecutive main-poem cells) |
| **Any technical or hard label failure (`any_tech_or_label_fail`)** | **57 / 600 rows** (272 / 600 if including `_ident` inflation ≥ 5 pp or `id_lev < 0.60`) |

### Full list of per-passage technical & label failures

1. **12 non-contiguous strand slices** (contradicting Paper L37 "skip one to four units... where the alignment needs a gap"):
   - **10 omitting 1–2 unreadable `?` cells (0 alignment gaps):** `idx=57` (ch. 20, omits `20.1.17.7`), `71` (ch. 21, `21.17.26.6`), `125` (ch. 24, `24.23.14.12`), `191` (ch. 27, `27.9.6.20`), `327` (ch. 36, `36.20.27.4`), `330` (ch. 36, `36.20.27.4`), `473` (ch. 50, `50.4.1.25`), `497` (ch. 52, `52.9.5.22`), `573` (ch. 58, `58.21.7.7` & `58.28.4.21`), `575` (ch. 58, `58.28.4.21`).
   - **2 omitting interior `ē`/`ō` vowel cells (0 whole units skipped — extraction bug in 2026-11-30 Gītā rows):** `idx=207` (ch. 27 Gītā 13.23, omits `27.9.10.27`=`ē` [17], `27.9.11.24`=`ē` [17]); `idx=229` (ch. 29 Gītā 14.18, omits `29.4.14.26`=`ē` [18], `29.3.2.4`=`ō` [23], `29.2.22.15`=`ō` [24], `29.2.26.19`=`ē` [17]).
2. **6 `ch` field mismatches** (2 chapters listed, cells from only 1):
   - `idx=35` (`ch=[17,21]`, cells `[21]`, Gītā), `56` (`[19,23]` vs `[23]`, Gītā), `70` (`[20,24]` vs `[24]`, Gītā), `242` (`[30,32]` vs `[30]`, Gītā), `262` (`[31,32]` vs `[32]`, Gītā), `303` (`[34,35]` vs `[34]`, Jain hymn anthology).
3. **22 K5 `varna` rows mislabeled as `last/first two letters`** (all `set=search`, taking 2 cells/varṇas ≈ 1 akṣara):
   - `idx` in `passage_checks.csv` where `varna_mislabeled=True`: ch. 26 (1 half-verse), ch. 28 (1 long verse), ch. 32 (2 long verses: `idx=275,276` Gītā 12.4), ch. 33 (2 long verses), ch. 35 (2 long verses + 1 half-verse), ch. 36 (1 long verse: `idx=333` Mahābhārata opening), ch. 42 (1 half-verse: `idx=376`), ch. 43 (1 short line), ch. 47 (1 short line), ch. 48 (1 short line), ch. 49 (1 short line), ch. 50 (2 short lines), ch. 51 (1 short line), ch. 52 (2 half-verses), ch. 59 (2 short lines).
4. **19 hard work-attribution / location / artifact failures:**
   - `idx=536, 552, 559, 568, 569` (chs. 55–57): labeled `Śrīcandra, Vairāgya-maṇimālā` -> actually **Amitagati, *Bhāvanā-dvātriṃśatikā* (*Sāmāyikapāṭha*) vv. 26, 31, 25, 28, 28** (MDJG13 pp. 145–146).
   - `idx=191` (ch. 27): labeled `Vādirāja, Adhyātmāṣṭaka` -> actually **Vidyānandi, *Pātrakesari-stotra* v. 50** (MDJG13 p. 139).
   - `idx=540` (ch. 55): counted in `PAPER.md` as `Bhagavad Gītā` (reclassified in JSON at 20:24) -> actually ***Mahāsubhāṣitasaṅgraha* vv. 1188–1189** (erotic subhāṣita, `id_lev=0.455`).
   - `idx=46` (ch. 18): labeled `Padmanandi-pañcaviṃśati` -> actually generic *maṅgala* (`oṃkāraṃ bindusaṃyuktaṃ...`) in Hindi front-matter of `padmanandi.txt`, duplicating `idx=45`.
   - `idx=376` (ch. 42): labeled `Mahābhārata-tātparya-nirṇaya` (Paper L69: "Madhva's *Mahābhārata-tātparya-nirṇaya*") -> actually pre-existing Vaiṣṇava / *Viṣṇupurāṇa* stock verse (`smṛte sakalakalyāṇabhājanaṃ...`).
   - `idx=475, 476, 518, 535, 564` (chs. 50, 54, 55, 57): labeled `Siddhabhakti` -> `V4` `address_work` shows 3 *Ācāryabhakti*, 1 *Vīrabhakti*, 1 *Samādhibhakti* (all bundled inside `siddha_full.html`).
   - `idx=574` (ch. 58): labeled generic `Jain hymn anthology` -> actually **Padmasiṃha Muni, *Jñānasāra* v. 61** (dated Vikrama 1086 = 1029 CE in v. 62, MDJG13 p. 185).
   - `idx=441` (ch. 47): `Ādipurāṇa` parva 25 v. 199 -> `V4[375]` marks `unresolved` Hindi commentary paraphrase.
   - `idx=587` (ch. 59): `Tiloyapaṇṇattī` `loc="mahādhikāra 1 v. 1"` -> actually colophon ending mahādhikāra 1 / start of mahādhikāra 2 (p. 117).
   - `idx=516` (ch. 54): `Dhavalā edition (quoted verses)` -> vol. 1 pp. 159–160 fn. 3 unattributed Prakrit *maṅgala* verse, not *Tiloyapaṇṇattī* as Paper L47 claims.
   - `idx=347` (ch. 38): `Dhavalā`, `last two letters of quarter-verse` -> local dense main-poem artifact (28/33 consecutive cells in second half) evading global `dens <= 0.5`.

### 50-passage stratified library sample (`seed=20261204`, `sample_library_check.csv`)

- **50 / 50** excerpts found in the reference library (42 exact, 6 nasal-folded core, 2 core; 45 in named book, 5 in alternate witness file).
- **Direct errors exposed by the 50-passage sample alone:**
  - `idx=540` (`Bhagavad Gītā` -> `mahasubha.html` vv. 1188–1189, erotic poetry).
  - `idx=568, 569` (`Śrīcandra, Vairāgya-maṇimālā` -> Amitagati *Dvātriṃśatikā* v. 28, MDJG13 p. 145).
  - `idx=191` (`Vādirāja, Adhyātmāṣṭaka` -> *Pātrakesari-stotra* v. 50, MDJG13 p. 139).
  - `idx=46` (`Padmanandi-pañcaviṃśati` -> generic front-matter *maṅgala* in `padmanandi.txt`).
  - `idx=516` (`Dhavalā` -> vol. 1 p. 159–160 fn. 3, not *Tiloyapaṇṇattī*).
  - `idx=587` (`Tiloyapaṇṇattī` `mahādhikāra 1 v. 1` -> colophon at end of mahādhikāra 1).
  - `idx=233, 238` (Gītā excerpts copied from heavily garbled `archive_srimadbhagavadgita_with_Commen_djvu.txt` OCR instead of GRETIL).
  - `idx=404` (`Ādipurāṇa`) & `idx=509` (`Jain hymn anthology`) -> both *Jinasahasranāma*.

### Critique of `build_hidden_passages.py` rules

1. **`_ident(s, t)` (L72–77) is mathematically broken when `len(s) > len(t)`:** divides by `len(t)` instead of `len(s)`, inflating 178 rows by ≥ 5 pp and hiding how many passages actually fall below 0.75 (127 vs 70) and 0.65 (20 vs 9). Also uses `SequenceMatcher` (LCS-like, insensitive to unmatched gaps) rather than edit distance; 59 kept rows fall below 0.60 Levenshtein identity.
2. **Stale hardcoded work relabeling (L99–111):** Ignores `V4_loci.csv`'s already-corrected `address_work` column and hardcodes wrong chapter mappings from outdated `DATING_DOSSIER.md` (creating 5 fake *Vairāgya-maṇimālā* rows and 1 fake *Adhyātmāṣṭaka* row, while burying *Padmasiṃha Jñānasāra* and leaving 5 non-*Siddhabhakti* rows under `Siddhabhakti`).
3. **`k5_where()` (L30–36) strips unit granularity (`p[2]`):** Conflates `varna` (2 cells ≈ 1 letter) with `akshara` (2 letters) on 22 rows.
4. **K5 multi-chapter `ch` retention (L64):** Stores all `x['chapters']` even after selecting cells from a single chapter (6 mismatches).
5. **Global `_dense(r) <= 0.5` filter (L91–97):** Misses `idx=347`, whose second half is 85% consecutive main-poem cells (`28/33`), because a sparse first half drags the global span density to `0.4255`. Needs a sliding-window density check (or dropping all quarter-verse rules).
6. **Silent drop of 3 rows (`< 0.60`):** Drops `V4:412` (0.59), `V4:475` (0.58), and `V4:515` (Gītā 17.4, 0.54) while retaining `V4[375]` (`idx=441`, Hindi commentary) and `V4[418]` (`idx=489`, source absent from saved file) and `idx=328` (100% cell subset of `idx=330`).

---

## (c) Ranked list of required corrections with exact replacement wording

### Rank 1 (Showstopper — destroys 15th/16th-c. hidden-text dating claim): Remove *Vairāgya-maṇimālā* everywhere; reclassify those 5 rows to Amitagati
- **Fix `build_hidden_passages.py:101-103`:** Use `V4`'s `address_work` (`Amitagati, Sāmāyikapāṭha` for chs. 55–57 -> 26 rows; `Pātrakesari-stotra` for ch. 27 -> 3 rows; `Padmasiṃha, Jñānasāra` for ch. 58 -> 1 row).
- **Abstract L16** — replace:
  > `hidden passages from works later than the ninth century (Amitagati, 10th–11th century; the *Nītisāra*; Śrīcandra's *Vairāgya-maṇimālā*)`
  with:
  > `hidden passages from works later than the ninth century (Amitagati, 10th–11th century; Padmasiṃha's *Jñānasāra*, dated 1029 CE; and the *Nītisāra*, whose date is disputed)`
- **Section 3 table L58, L64, L65, L68, L69:** Merge the 5 rows into `Amitagati, Sāmāyikapāṭha` (21 → 26), delete the `Śrīcandra, Vairāgya-maṇimālā | 5` row, move ch. 27 from `Vādirāja's Adhyātmāṣṭaka` into `Pātrakesari-stotra` (2 → 3), move ch. 58 from `Jain hymn anthologies` (5 → 4) to `Padmasiṃha's Jñānasāra (1)`.
- **Section 6 L117** — replace:
  > `Five passages in chapters 55–57, two at 92–93 %, match the *Vairāgya-maṇimālā*, which its 1918 editor assigns to Śrīcandra, a pupil of Śrutasāgara, whom he places in the sixteenth century of the Vikrama era (about 1443–1543 CE).`
  with:
  > `One passage in chapter 58 matches verse 61 of Padmasiṃha's *Jñānasāra*, whose next verse dates the work to Vikrama 1086 (1029 CE). (An earlier project report misassigned five passages in chapters 55–57 to Śrīcandra's *Vairāgya-maṇimālā* from provisional page offsets; checking the 1918 print shows all five belong to Amitagati's *Bhāvanā-dvātriṃśatikā*, pp. 145–146.)`

### Rank 2 (Critical — broken identity metric & self-contradictory counts): Fix `_ident()` in `build_hidden_passages.py` and reconcile all identity figures
- **Fix `build_hidden_passages.py:72-77`:** Always divide by `max(len(s), 1)` (or use `1 - levenshtein(s, best_window) / max(len(s), len(best_window))`), rebuild `hidden_passages.json`, and update every affected count.
- **Section 2 L37 & L43** — if keeping current `_ident` temporarily, L37 MUST NOT say "the share of those letters", and L43 MUST update to the true counts; once `_ident` is fixed to divide by `len(s)`, replace L43:
  > `70 of the 600 passages are below 75 % identity, and 9 below 65 %.`
  with:
  > `127 of the 600 passages are below 75 % grid-letter identity, and 20 below 65 % (59 fall below 60 % by edit distance).`
- **Section 3 L86** — align ch. 1 identity with `hidden_passages.json` (`85 %` once `_ident` divides by `len(s)`, since 39/46 = 0.848 ≈ 85%; otherwise `87 %` under current JSON), and add:
  > `The passage starts at the third long verse (skipping the opening *a* and *ṭa* of Ananthasubba Rao's *aṭṭa-*).`

### Rank 3 (Critical — decoy 480× denominator overclaim): Correct Abstract L15 and Section 5 L108
- **Abstract L15** — replace:
  > `ten unrelated books gave about 480 times fewer matches per letter;`
  with:
  > `ten unrelated books gave 24.5 windows per million letters, against 183 per million across the full 72-text library (and 11,822 per million in a seven-text real-source subset);`
- **Section 5 L108** — replace:
  > `A decoy search against ten other works (about 3.06 million letters) found 24.5 windows per million letters, against 11,822 per million in the real-source library.`
  with:
  > `A decoy search against ten other works (about 3.06 million letters) found 24.5 windows per million letters, against 11,822 per million in a selected seven-text real-source subset (0.33 million letters) and 183 per million across the full 72-text library (31.1 million letters).`

### Rank 4 (High — wrong work attributions in Section 3 & Section 4D): Fix Gītā 213→212, *Adhyātmāṣṭaka*, *Dhavalā* 7→6, *Madhva*, *Padmanandi*, *Siddhabhakti*
- **Abstract L13 & Section 3 L51:** Change `213` to `212` (and add `Mahāsubhāṣita-saṃgraha (1)` or drop `idx=540` since its edit-distance identity is `0.455`).
- **Section 3 L47** — replace:
  > `of the first twelve, seven match *Tiloyapaṇṇattī* verses quoted in its footnotes and five match one hymn printed in a *Dhavalā* volume.`
  with:
  > `of the first twelve, six match *Tiloyapaṇṇattī* verses quoted in its footnotes, five match one hymn printed in a *Dhavalā* volume, and one matches an unattributed Prakrit *maṅgala* verse quoted in a volume 1 footnote (pp. 159–160).`
- **Section 3 L69:** Remove `Vādirāja's Adhyātmāṣṭaka`; replace `Madhva's Mahābhārata-tātparya-nirṇaya` with `a Vaiṣṇava stock verse (*smṛte sakalakalyāṇa…*, matched in a Madhva text file)`. Note that `Siddhabhakti` (7) includes 5 rows from other bhaktis (*Ācārya-*, *Vīra-*, *Samādhi-*) in the same anthology file, and `Padmanandi-pañcaviṃśati` (2) includes 1 generic front-matter *maṅgala* (`oṃkāraṃ bindusaṃyuktaṃ`).
- **Section 4D L98** — replace:
  > `The fourth-from-last letter of long verses gives a small group from the 1918 anthology volume (*Pātrakesari-stotra*, *Adhyātmāṣṭaka*) in chapters 26–27.`
  with:
  > `The fourth-from-last letter of long verses gives three passages from the *Pātrakesari-stotra* in chapters 26–27.`
  And replace `half-verse positions give six more.` with `half-verse positions give six more, plus one quarter-verse row in chapter 38 whose second half reads consecutive main-poem cells.`

### Rank 5 (High — `varna` mislabeling, 12 non-contiguous passages, dense artifact, drop arithmetic, 6 `ch` mismatches):
- **Section 2 L37** — replace:
  > `Every cell sits at the stated position; twelve passages skip one to four units of their strand where the alignment needs a gap.`
  with:
  > `Every cell sits at the stated position; ten passages omit one or two unreadable (`?`) cells, and the two Gītā passages added from the language test omit two and four interior vowel cells (`ē`, `ō`) due to an extraction defect.`
- **Section 2 L39 & L41:** Account for the 3 rows dropped below 60% (`514 − 7 − 2 = 505`, plus `2` of `3` language-test rows, plus `101 − 8 = 93` = `600`). In L41 replace `589 are Old Kannada, 551 of them short single vacanas` with `587 are Old Kannada (over 500 of them short single vacanas)`. Replace `(the last two letters of quarter-verses only two or three letters long)` with `(the first or last two letters of short quarter-verses)`.
- **Section 3 L75–84 & `build_hidden_passages.py:30-36,64`:** Separate `varna` (two grid cells ≈ one letter) from `akshara` (two letters) for the 22 K5 `varna` rows; fix `r['ch']` on the 6 single-chapter K5 rows; drop `idx=347` (local dense main-poem artifact) and `idx=441` (Hindi commentary).

### Rank 6 (Medium — Section 6 line/verse mix-up & Section 7 Ardhamāgadhī count):
- **Section 6 L114** — replace `(chapter 8; chapter 9, lines 144–148)` with `(chapter 8, line 79 / verses 249–250; chapter 9, lines 30–33 / verses 144–148)`.
- **Section 6 L118** — replace `Gomaṭadeva (chapter 1, line 12) and Gomaṭeśvara (chapter 3, line 22)` with `Gomaṭadeva (chapter 1, line 12 / verse 19) and Gomaṭeśvara (chapter 3, line 22 / verses 76–91)`. Also add `the derivation from Cāmuṇḍarāya is disputed` (`J08_names/REPORT.md:34`).
- **Section 6 L119** — replace `Kusumājī and Sumanājī (chapter 5, lines 52–53; chapter 7, line 42)` with `Kusumājī (chapter 5, line 52; chapter 7, line 42 / verse 158) and Sumanājī (chapter 5, line 53)`.
- **Section 7 L129** — replace `Ardhamāgadhī was tested against one text, Apabhraṃśa against 18.` with `Ardhamāgadhī was tested against six texts (one in the first search, six in the whole-book search) and Apabhraṃśa against 18 entries (representing fewer distinct works because of multi-part and duplicate files).`

### Rank 7 (Low/Medium — missing caveats, K3 provenance, and credits):
- **Abstract L18:** Change `A language model graded 700 of 963 meanings as the same sense; no human has checked this.` to `The same language model that wrote the draft graded 700 of 963 meanings as the same sense; no human has checked this.`
- **Section 1 L31:** Note that 3,669 cells are marked `?` and 6 cells carry out-of-range numbers (`66–74`) decoded as `?` (0.40% combined).
- **Section 1 L27:** Clarify `the step numbers (1–81) of the walk inside each 9 × 9 block form a magic square`.
- **Section 5 L110:** Archive `K3v3/out/merged.json` in the repository or remove the unverifiable AUC numbers (`0.78–1.00`, `0.50–0.53`).
- **Section 9 L145:** Restore `CLOSEOUT_20261130.md:40`'s caveat: `Chapter 50 ends in 350 letters of broken text; its fit may be padding.`
- **Section 2 L35 & Data and credits L163:** Name **A. F. Rudolf Hoernle** (1892 *Indian Antiquary* 21, p. 84) and **Manoharlal Shastri** (1918 MDJG13 editor); credit **S. Srikanta Sastri** for also naming *Pātrakesari-stotra*, *Ādipurāṇa*, *Jinasahasranāma*, *Jayadhavalā*, and *Gītās* in chapters 20–33; and state explicitly in §2/§11 that **Sudharthi of Hassan's** books on the hidden Gītā were not obtained, so priority over his hand-recovered Gītā passages is not established.
