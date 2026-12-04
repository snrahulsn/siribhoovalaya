# Adversarial Re-Check — Round 5 (4 December 2026)

**Auditor:** Independent adversarial check (Gemini 4 Neon, High)  
**Repository audited (read-only):** `the repository`  
**Research folders consulted (read-only):** `siri-solver`, `research`  
**Output folder:** `siri-solver/runs/work_20261204_adv5/gemini`  
**Method:** Independent Python recomputation against raw data files, byte-for-byte script/zip/page reproducibility runs on an isolated copy (`repo_copy`, deleted after testing), hostile mutation tests against the check scripts, `pdftotext` inspection of `docs/PAPER.pdf`, and a full line-by-line read of every site page, `README.md`, `llms.txt`, `layout.js`, `siribhuvalaya/README.txt`, and `changes_since_last_check.diff`. No network access and no contact with anyone.

## Executive Summary

Most round-4 fixes were implemented accurately: all 9 repository build/check/test scripts pass on a clean copy without mutating tracked files, `scripts/build_hidden_passages.py` reproduces `site/data/hidden_passages.json` byte-for-byte (`463,233` bytes), `scripts/build_chapter_pages.py` reproduces all 59 `chapter-N.html` files with `"No English draft yet"` on the exact 29 empty-translation verses, `scripts/build_data_zip.py` reproduces all 21 members of `site/siribhuvalaya-data.zip` matching every tracked repository file byte-for-byte, `docs/PAPER.pdf` was rebuilt with the new text, `site/data/chapters.json` has no stale unused fields, and `python3 -m unittest` passes (`39/39`).

However, this hostile re-check found **9 remaining defects / open issues** introduced or missed during the round-4 fixes:

1. **BROKEN (`scripts/check_positions.py:115–126`):** `passes()` does **not** test what its docstring (`:16–18`) and `verify_20261204c_response.md:21` claim. It never checks whether the strand is a line strand (`unit == 'line'`), so a bogus non-pick `?` cell inserted into a **non-line strand** still passes (verified by mutation test B2: exit 0, `601 of 601`). Worse, at index `0` or `-1` of any row, `near` has length 2, and any two distinct ranks trivially satisfy `near == sorted(near) or near == sorted(near, reverse=True)` regardless of direction—so prepending a far-end `?` cell (rank `6476` before rank `198` on a `down` row, B3) or an out-of-place `>64` cell at index `0` (B5) **still passes (`601 of 601`, exit 0)**. *(The underlying 601 rows in the data are clean: all 17 non-line `?` cells are genuine strand picks, and both line-strand `?` cells sit immediately adjacent to their neighbours in reading order.)*
2. **WRONG (`docs/PAPER.md:126`, `docs/PAPER.pdf`, `docs/checks/verify_20261204c_response.md:15`):** `PAPER.md:126` cites `docs/certification.md` as listing *"word lists that included Tulu"*, and `verify_20261204c_response.md:15` states that *"the wider language searches and the 47 drawn shapes"* are *"Listed in `docs/certification.md`"*. Neither Tulu word lists nor `47 drawn shapes` / `2,688 variants` / `seven of nine trials` appear in `docs/certification.md` (they exist only in the unarchived `siri-solver/reports/exhaustion/LEDGER.md:101–102,111`, W115/W116/W125).
3. **WRONG (`site/index.html:6,9,12,13`, `site/llms.txt:3`):** Although Part 2 of the film is not public yet and its home-page player is marked `"coming soon"`, four metadata strings on `site/index.html` (`meta description`, `og:description`, `twitter:description`, and JSON-LD `CreativeWork`/`VideoObject` descriptions) still advertise **`"both videos"`**, `site/index.html:114` still reads **`"Watch the videos"`**, and `site/llms.txt:3` still says **`"and two videos"`** (as well as **`"read down the chapters"`**, omitting upward passages).
4. **WRONG (`site/siribhuvalaya-data.zip` → `siribhuvalaya/README.txt`, `scripts/build_data_zip.py:28`, `verify_20261204c_response.md:30`):** `verify_20261204c_response.md:30` claims `"the counts 601, 598 and 3"` are in the zip, but `siribhuvalaya/README.txt` omits `598` and contradicts itself: *"601 passages ... matched to other books ... 66 rows have no verse reference and 3 have no book identified."*
5. **STILL OPEN / OVERCLAIM (`site/texts.html:194–195`):** Line 194 still omits the paper's scope caveat (*"in the libraries and positions we searched"*), and line 195 says *"None gave new text"* where `PAPER.md:128` / W116 tested *"new Kannada words"* and notes the negative result was not calibrated.
6. **STILL OPEN (secondary check-script loopholes in `scripts/check_cards.py` and `scripts/check_ch20_demo.py`):** Basic mark/cell/verse mutations now fail (exit 1 without `--write`), but `check_cards.py` still passes if a non-picked letter in `units` is replaced with `"GARBAGE"` (C4), if `rk` is swapped to a different rank inside the same verse spelling the same letter (C5), or if `h['verses']` is reversed on a `down` card (C6); `check_ch20_demo.py` still passes if `l['ok'][1]` (column 1, Kannada) is corrupted to `true` (D3) and does not assert that `C['lines']` equals `288..333`.
7. **STILL OPEN / MINOR (`site/play.html:6,9,12`):** SEO meta descriptions still say *"see whether it reads as Kannada or as chance"* after the visible verdict was fixed.
8. **STILL OPEN / MINOR (`site/chapters.html:6,9,12,15`, `site/chapter.html:6,8,11,14`, `scripts/build_chapter_pages.py:49–50`):** Page `<title>` still calls the text `"English translation"` rather than `"English draft"`, and generated `chapter-N.html` SEO `<meta description>` tags embed the unchecked machine chapter summaries without a caveat.
9. **UNSUPPORTED OFFLINE (`site/index.html:13` JSON-LD `VideoObject` & `Dataset.creator`):** `uploadDate=2026-10-28T00:00:00+05:30`, `duration=PT16M58S`, and `creator=The Indophile` rest on the author's online check (`verify_20261204c_response.md:47`) and cannot be verified offline.

---

## (a) Exhaustive Verification Table

### Part 1 — Every Row of `docs/checks/verify_20261204c_response.md`

| Item | Verdict | Evidence (file, line, recomputed number) |
|---|---|---|
| Response opening (`:5`): builder byte-identical; 601 positions; 112/17 < 75%/65%; 14 < 60% edit; 103/21 overlaps; 33,729 / 32,432 cells | **CONFIRMED** | Recomputed on `repo_copy`: `build_hidden_passages.py` matches `github_repo/site/data/hidden_passages.json` (`463,233` B); `check_positions.py` `601/601`; `check_identity.py` `112`, `17`, edit `14` (min `0.485`), `103` pairs, `21` ≥ half, `33,729` listed, `32,432` distinct. |
| Response Paper row 1 (`:11`): whole-book search rule stated as run | **CONFIRMED** | `data/build_inputs/k5_search_report.md:10` (`exact 8-sound seed; 40-sound window; edit distance <= 10 (identity >= 0.75); >= 18 distinct bigrams; seeds with > 600 occurrences skipped`). Reflected accurately in `docs/PAPER.md:41` and `docs/PAPER.pdf`. |
| Response Paper row 2 (`:12`): two line inventories distinguished (`17,122` vs `17,110`) | **CONFIRMED** | Independently counted `siri-solver/reports/clean_text/chapter_*.json` (`59` files = `17,122`), `siri-solver/release_v4/lines/chapter_*.json` (`59` files = `17,122`), and `github_repo/data/build_inputs/lines_best.json` (`59` chapters = `17,110`). Distinguished in `docs/PAPER.md:29,142` and `docs/PAPER.pdf`. |
| Response Paper row 3 (`:13`): `19` unreadable cells in `11` passages; counted as non-matching → ≥ 60%, `113` < 75%, `18` < 65% | **CONFIRMED** *(with method note)* | Independently verified `19` `?` cells (and `0` cells `>64`) across `11` rows (`245, 327, 377, 387, 439, 452, 477, 481, 482, 507, 597`; row `481` has `7`, row `507` has `3`, other `9` have `1` each). Using `check_identity.py:41`'s formula `i * len(norm(read)) / (len(norm(read)) + q)`: lowest = `0.6039`, `<75%` = `113` (row `481` drops `0.8529 → 0.7073`), `<65%` = `18` (row `477` drops `0.6513 → 0.6471`), `<60%` = `0`. Stated in `docs/PAPER.md:37` and printed by `check_identity.py:55`. *(Note: keeping `'?'` inside `norm(read)` during the `SequenceMatcher` sliding window expands the window on `text` for row `481` from `34` to `41` chars and matches `32/41 = 0.7805`, yielding `112` < 75%, `18` < 65%, `0` < 60%. `check_identity.py`'s formula is the more conservative fixed-window denominator.)* |
| Response Paper row 4 (`:14`): decoy run `85` texts, `53.3M` letters, `5,714` windows = `107`/M alongside `183`/M and `24.5`/M | **CONFIRMED** | `siri-solver/runs/work_20261127b/H1/REBUILD.md:22,28`: `85` texts, `53,266,587` letters (`53.3M`), `5,714` windows → `5714 / 53266587 × 1e6 = 107.2717` (`107`/M); archived `72` texts: `5700 / 31121400 × 1e6 = 183.1537` (`183`/M); decoys: `75 / 3058241 × 1e6 = 24.5239` (`24.5`/M). Both `107` and `183` appear in `docs/PAPER.md:15,105` and `docs/PAPER.pdf`. |
| Response Paper row 5 (`:15`): wider language searches & 47 drawn shapes *"Listed in `docs/certification.md`"* and added to §7 with limits | **WRONG** | `docs/PAPER.md:126,128` adds them with limits, **but `docs/certification.md` does NOT list Tulu word lists and does NOT mention `47` drawn shapes, `2,688` variants, or `seven of nine` planted trials** (`certification.md:141–149` lists 11 languages without Tulu, `1.9B` sounds, `14` tables, and `W115–W121, W150: nothing new`). Tulu word lists come from W125 (`siri-solver/reports/exhaustion/LEDGER.md:111`) and `47` shapes / `2,688` variants / `7/9` planted trials come from W115/W116 (`LEDGER.md:101–102`), which are outside `github_repo`. |
| Response Scripts row 1 (`:21`): `check_positions.py` requires unreadable cell to be a pick of its strand, or on a line strand lie between neighbours; `>64` unreadable; `601/601` pass | **BROKEN** | `check_positions.py:26` treats `>64` as unreadable (`6` corpus cells: `66:1, 67:1, 68:3, 74:1`) and `601/601` pass. **However, `passes()` (`:115–126`) fails its own specification in two ways:** (1) it never checks `unit == 'line'`, so a bogus non-pick `?` cell inserted into a **non-line strand** passes (test B2: `3.4.19` in row `3`, exit `0`); (2) at index `0` or `-1`, `len(near) == 2`, which is always sorted or reverse-sorted regardless of direction, so prepending a far-end `?` cell (rank `6476` before rank `198` on ch. 1 `down` row `1`, test B3) or an out-of-place `>64` cell at index `0` (test B5) **passes (exit `0`)**. *(Real data verified clean: `17/17` non-line `?` cells are in `at`; both line `?` cells — row `245` rank `20246` before `20247`, row `477` rank `6122` before `6123` — sit adjacent to their neighbours.)* |
| Response Scripts row 2 (`:22`): `check_cards.py` & `check_ch20_demo.py` write nothing without `--write` and fail if files differ | **CONFIRMED** | Clean runs changed `0` files; flipping one match mark without `--write` caused both scripts to exit `1` without writing (`mutation_tests.py` C1, D1). |
| Response Scripts row 3 (`:23`): `check_cards.py` checks verse records against `site/data/verses_*.json` in reading order | **CONFIRMED** *(loopholes remain)* | `check_cards.py:29,35–38` checks `VREC.get((ch, vs)) == ve` and monotonicity/uniqueness (test C3 fails). Remaining loopholes: does not verify `units` against the grid (test C4 `"GARBAGE"` passes), does not verify `rk` is at index `ui` (test C5 wrong occurrence of `'b'` at `[2842]` vs `[2855]` passes), and does not check `down` vs `up` direction (test C6 reversing `h['verses']` on a `down` card passes). |
| Response Scripts row 4 (`:24`): `check_ch20_demo.py` checks rule, direction, and cells against table row | **CONFIRMED** *(minor loopholes remain)* | `check_ch20_demo.py:50–68` checks `(where, dir, lane['dir'])`, verifies `≥80%` cell membership (`13/13`, `40/45`, `42/45`), and lights `ok` only inside row cells (`9/13`, `34/45`, `34/45`). Minor loopholes: `l['ok'][1]` (Kannada column) is unchecked (test D3 passes); `C['lines']` is not asserted to equal `288..333`; line `18` does not filter `>64` (ch. 20 has none). |
| Response Site row 1 (`:30`): `"About 600"` in running text; counts `601`, `598`, `3` in README, `llms.txt`, and zip | **WRONG** | `index.html`, `texts.html` use `"about 600"`; `README.md:7` and `llms.txt:8` give `601`, `598`, `3`. **False for the zip:** `siribhuvalaya/README.txt` (`scripts/build_data_zip.py:28`) omits `598` and says `"601 passages ... matched to other books ... 66 rows have no verse reference and 3 have no book identified"`. |
| Response Site row 2 (`:31`): `Other` rows show one grey tag and carry no verse reference | **CONFIRMED** | `build_hidden_passages.py:212` clears `loc` for `book == 'Other'`; verified `0/3` non-empty `loc` in `hidden_passages.json` and `hidden_passages.csv`; `texts.html:320` renders one `<span class="noref">Book not identified</span>`. |
| Response Site row 3 (`:32`): untraced stretch shows number of letters (`u.n`) | **CONFIRMED** | `site/texts.html:336` now uses `${u.n}<small>letters</small>`. |
| Response Site row 4 (`:33`): home page & footer credits | **CONFIRMED** | `site/index.html:86` names Yellappa Shastri, Karlamangalam Srikantaiah, K. Ananthasubba Rao (and ch. 1–33). `site/layout.js:18` says work rests on theirs and the unnamed copyist of ch. 34–59, thanks S. Srikanta Sastri and T. V. Venkatachala Sastry, and distinguishes ch. 1–8 printed vs ch. 9–59 NAI grids. |
| Response Site row 5 (`:34`): structured data author removed, language Kannada | **CONFIRMED** | `site/index.html:13` JSON-LD `CreativeWork`: no `author` property; `"inLanguage": "kn"`. |
| Response Site row 6 (`:35`): `"a Jain list of 64 sounds: 27 vowels, 33 consonants and 4 signs"` | **CONFIRMED** | `site/read.html:74`. Recomputed `site/data/symbols.json` and `data/symbols.csv`: `64` codes = `27` vowel, `33` consonant, `4` sign. |
| Response Site row 7 (`:36`): `"of the 43 neighbouring pairs of chapters that are read in blocks"` | **CONFIRMED** | `site/read.html:78`. Recomputed from `site/data/grids_*.json`: `50` block chapters, `9` whole-page chapters (`1, 18, 19, 27, 36, 45, 50, 55, 59`), `43` adjacent block-chapter pairs, `39` follow key rule (exceptions: `9→10, 28→29, 46→47, 56→57`). |
| Response Site row 8 (`:37`): `date.html` credits, Gommaṭa/Cāmuṇḍarāya/not proved, 2007 reprint, heading | **CONFIRMED** | `site/date.html:6,9,12,47,50,52,53,54,56` verified against `docs/PAPER.md:111–122`: heading says `"names a ninth-century king"`, spelling & two queens credit T. V. Venkatachala Sastry, Gommaṭa states Cāmuṇḍarāya c. 981 and `"not proved"`, notice states `30 November 1951` known only from `2007 reprint`, conclusion bounds to `"parts of the poem as it survives"`. |
| Response Site row 9 (`:38`): languages & shapes limits on site (`texts.html:194–195`) | **OVERCLAIM** *(partially fixed)* | Added weaker-text caveat (`:194`) and `"seven of nine trials"` (`:195`), matching `LEDGER.md:102` (`7/9`). Still omits `"in the libraries and positions searched"` (`:194`) and says `"None gave new text"` (`:195`) where `PAPER.md:128` specifies `"new Kannada words"` and notes the negative result was uncalibrated. |
| Response Site row 10 (`:39`): `29` empty English verses show `"No English draft yet"`; pages say almost every verse | **CONFIRMED** | Recomputed `29` empty `translation` fields out of `20,640` (`20,611` non-empty; ch. `19:12, 20:11, 26:1, 29:4, 56:1`) in both `verses_*.json` and `siribhuvalaya.csv`. `chapter.html:86`, `build_chapter_pages.py:39–40`, and all `59` built `chapter-N.html` show `"No English draft yet"` on the exact `29` verses (`0` mismatches). `index.html:108`, `chapters.html:46`, `help.html:55`, `llms.txt:7`, `README.md:6,20`, zip `README.txt` updated. |
| Response Site row 11 (`:40`): chapter summaries marked machine-made and unchecked | **CONFIRMED** *(SEO meta minor)* | Added on `site/chapters.html:46,49`, `site/chapter.html:52`, and all `59` `chapter-N.html` (`build_chapter_pages.py:62`). SEO `<meta description>` on `chapter-N.html` still embeds the summary without the caveat. |
| Response Site row 12 (`:41`): play page verdict changed to `"This scores above all 200 shuffles."` | **CONFIRMED** *(SEO meta minor)* | `site/play.html:124` (`of sounds in words`), `:351` (`This scores above all 200 shuffles.` / `This does not stand out from the shuffles.`). Stale SEO meta at `play.html:6,9,12` still says `"reads as Kannada or as chance"`. |
| Response Site row 13 (`:42`): active menu on `chapter-N.html` | **CONFIRMED** | `site/layout.js:5`: `.replace(/^chapter(-\d+)?\.html$/, "chapters.html")`. |
| Response Site row 14 (`:43`): `site/data/chapters.json` unused stale fields removed | **CONFIRMED** | Inspected all `59` entries of `site/data/chapters.json`: keys are solely `['c', 'lines', 's']` (`hp`, `ht`, `hm`, `rt` removed). |
| Response Site row 15 (`:44`): `README.md` `66` & `3`, ch. 1–8 printed sheets, Śrutāvatāra exclusion | **CONFIRMED** | `README.md:21,23,49–51` match `PAPER.md` and data (`66` `no verse reference`, `3` `no book identified`, `532` `verse given`). |
| Response Site row 16 (`:45`): zip `README.txt` counts, credits, grid sources | **WRONG** *(in part)* | Credits, grid sources, `6` cells `>64`, `29` empty English, and `66`/`3` counts were added, **but** `siribhuvalaya/README.txt` still states `"601 passages ... matched to other books"` (missing `598`). |
| Response Site row 17 (`:46`): Part 2 of film marked `"coming soon"` on home page | **WRONG** *(incomplete)* | Home-page player (`index.html:124–128`), hero CTA (`:89`), `date.html:56`, and `llms.txt:11` mark Part 2 coming soon / not public yet. **Missed:** `index.html:6,9,12,13` still advertise **`"both videos"`**, `index.html:114` still reads **`"Watch the videos"`**, and `llms.txt:3` still says **`"and two videos"`**. |
| Response Site row 18 (`:47`): YouTube video `16 min 58 s`, `28 October 2026` IST | **UNSUPPORTED** | Kept in `site/index.html:13` (`PT16M58S`, `2026-10-28T00:00:00+05:30`, `creator: The Indophile`) on author's online check; not verifiable offline. |
| Response "Not changed" (`:49–53`) | **CONFIRMED** *(defensible)* | `"about 600"` in running text/titles (with exact `601`/`598`/`3` on `texts.html`, `README.md`, `llms.txt`), absence of the 942-text corpus, and reliance on named research files are disclosed and defensible. |

### Part 2 — Round-4 Required Corrections Status & Diff / Site / Script Audit

| Item | Verdict | Evidence (file, line, your number) |
|---|---|---|
| Diff `docs/checks/verify_20261204b_response.md:5,39–40,60` | **CONFIRMED** | Qualified cell-rebuild inference (`:5`), honestly recorded that home-page credits and `"every verse"` cleanup were only completed after the third check (`:39–40`), and linked the third check (`:60`). |
| Diff `docs/PAPER.md:126` & `docs/PAPER.pdf` citing `docs/certification.md` for Tulu word lists | **WRONG** | `PAPER.md:126` says `"Earlier, broader searches, listed in docs/certification.md, also covered ... and word lists that included Tulu"`. `docs/certification.md` contains zero occurrences of `Tulu` or word lists (verified via `rg -in tulu docs/certification.md` → 0 hits). |
| Diff `docs/PAPER.md:128` & `docs/PAPER.pdf`: `47` figures, `2,688` variants, `1,268` sheets, `7/9` planted trials | **CONFIRMED** | Confirmed against `siri-solver/reports/exhaustion/LEDGER.md:101–102` (W115/W116: `47` figures, `2,688` variants, `1,268` sheets, `0` passing new-word criterion, `150`-cell planted texts pass `7/9` after echo-filter amendment). Properly scoped to `"new Kannada words"` in `PAPER.md:128`. |
| Diff counts: `598` rows in `32` named works/sources, `3` unidentified, `66` no verse ref, `58` of `59` chapters | **CONFIRMED** | Recomputed from `site/data/hidden_passages.json` and `data/hidden_passages.csv`: `598` named rows across `32` named source labels, `3` `Other` / `Source not identified` (all `loc == ''`), `66` named rows with empty `loc`, `58` of `59` chapters (ch. `3` absent). |
| Script reproducibility (`repo_copy`): `build_hidden_passages.py`, `check_positions.py`, `check_identity.py`, `check_cards.py` (no `--write`), `check_ch20_demo.py` (no `--write`), `build_untraced.py`, `build_data_zip.py`, `build_chapter_pages.py`, `unittest` | **CONFIRMED** | All 9 exited `0`. `build_hidden_passages.py` matched `github_repo/site/data/hidden_passages.json` (`463,233` B, 0 changed files). `check_positions.py`, `check_identity.py`, `check_cards.py`, `check_ch20_demo.py`, `build_untraced.py`, `build_chapter_pages.py`, and `unittest` (`39` tests OK) changed `0` files. `build_data_zip.py` reproduced all `21` members of `site/siribhuvalaya-data.zip` (`3,317,182` B = `3.3` MB decimal, matching `layout.js:6`); all `20` repo-backed members matched `github_repo` byte-for-byte (raw zip bytes differ only in zip entry timestamps). |
| `site/llms.txt:3`: `"hidden texts (Bhagavad Gītā and Jain verses read down the chapters), and two videos"` | **WRONG / STILL OPEN** | Two errors in one line: (1) omits `"or up"` (`106` of `601` read upward, contradicting `llms.txt:8` `"read down or up"`); (2) advertises `"two videos"` when Part 2 is not public yet (contradicting `llms.txt:11` `"not public yet"`). |
| `site/texts.html:6,9,12,160` | **OVERCLAIM** *(minor)* | Meta descriptions (`:6,9,12`) say `"Read letters down"` (omit upward); lede (`:160`) says `"Take one letter from each line or verse"` (22 of 601 rules take two sounds, and 165 take long-verse / short-line / half-verse subsets). |
| `site/play.html:6,9,12` SEO meta description | **STILL OPEN** *(minor)* | Still says `"see whether it reads as Kannada or as chance"`, whereas the visible verdict at `:351` was properly weakened to `"This scores above all 200 shuffles."` |
| `site/chapters.html:6,9,12,15`, `site/chapter.html:6,8,11,14`, `scripts/build_chapter_pages.py:49–50` | **STILL OPEN** *(minor)* | `<title>` still says `"English translation"` (not `"English draft"`), and generated `chapter-N.html` `<meta name="description">` embeds the unchecked machine chapter summary without qualification. |
| `site/read.html`, `site/date.html`, `site/help.html`, `site/layout.js`, `README.md` | **CONFIRMED** | Full read found no remaining false, overstated, or unfair statements in these five files (minor note: `README.md:4–5` credits Yellappa Shastri, Srikantaiah, and Ananthasubba Rao while leaving the unnamed copyist of ch. 34–59 to `PAPER.md`, `layout.js`, and the zip README). |

---

## (b) Ranked List of Corrections Still Required (with Exact Replacement Wording)

### 1. [HIGH — BROKEN] `scripts/check_positions.py:115–140` — Enforce the docstring's unreadable-cell rules on non-line strands and at row endpoints

- **Problem:** `passes(want, picks)` does not know whether the strand is a line strand (`unit == 'line'`) or its direction (`down` vs `up`), so it silently allows bogus non-pick `?` cells on non-line strands (B2) and arbitrary out-of-order `?` or `>64` cells at index `0` or `-1` of any row (B3, B5).
- **Exact replacement for `scripts/check_positions.py:115–140`:**
```python
def passes(want, picks, is_line, direction):
    """want = the row's cells. They must be the picks of successive units; a pick with an unreadable cell may be passed over,
    and the row may begin or end inside a pick (a window of the search is counted in sounds)."""
    flat = [(c, ok, j) for j, p in enumerate(picks) for c, ok in p]
    at = {c: i for i, (c, _, _) in enumerate(flat)}
    # On non-line strands every listed unreadable cell must be a pick of the strand (in `at`).
    # On a line strand, whose division leaves unreadable cells out, it must lie in reading order
    # relative to its neighbours in the strand's direction.
    for i, c in enumerate(want):
        if READABLE[c] or c in at: continue
        if not is_line: return False
        near = [RANK[x] for x in want[max(0, i - 1):i + 2]]
        ordered = (near == sorted(near)) if direction == 'down' else (near == sorted(near, reverse=True))
        if len(near) < 2 or not ordered or len(set(near)) < len(near): return False
    want = [c for c in want if READABLE[c] or c in at]
    if any(c not in at for c in want): return False
    idx = [at[c] for c in want]
    if idx != sorted(idx): return False
    inside = set(idx)
    return all(not all(ok for _, ok in picks[flat[i][2]]) for i in range(idx[0], idx[-1] + 1) if i not in inside)

tally, fails = collections.Counter(), []
for n, r in enumerate(ROWS, 1):
    want = [tuple(map(int, t.split('.'))) for t in r['cells'].split()]
    want = [c if len(c) == 4 else (r['ch'][0], *c) for c in want]
    is_line = parse(r['where'])[0] == 'line'
    ok = True
    for ch in r['ch']:  # a row lies in one chapter; rows of the search that name two are checked in each
        part = [c for c in want if c[0] == ch]
        ok = ok and any(passes(part, s, is_line, r['dir']) for s in strands(ch, r['where'], r['dir'], r['set'] == 'table'))
```
*(Also verify `601 of 601` still pass after this change: we confirmed all `17` non-line `?` cells are in `at`, and both line `?` cells sit in strict `down` rank order `20151 < 20246 < 20247` and `6101 < 6122 < 6123`.)*

### 2. [HIGH — WRONG] `site/index.html:6,9,12,13,114` and `site/llms.txt:3` — Remove claims that both/two videos can be watched now (and fix `"read down"` in `llms.txt:3`)

- **Problem:** Part 2 is not public yet, yet `index.html:6,9,12,13` advertise `"both videos"`, `index.html:114` says `"Watch the videos"`, and `llms.txt:3` says `"read down the chapters), and two videos"`.
- **Exact replacement in `site/index.html`:**
  - Lines `6, 9, 12, 13` (all five occurrences of `"both videos"` in `<meta>`, OG, Twitter, and JSON-LD): replace
    > `about 600 hidden passages from other books, both videos, and free data.`
    with:
    > `about 600 hidden passages from other books, a video (part 2 coming soon), and free data.`
  - Line `114`: replace
    > `<h2 class="sec-h">Watch the videos</h2>`
    with:
    > `<h2 class="sec-h">Watch the film</h2>`
- **Exact replacement in `site/llms.txt:3`:**
  - Current:
    > `This site has every grid, the decoded Kannada text of all 59 chapters with first English drafts, the hidden texts (Bhagavad Gītā and Jain verses read down the chapters), and two videos.`
  - Replace with:
    > `This site has every grid, the decoded Kannada text of all 59 chapters with first English drafts (29 of 20,640 have none), the hidden texts (Bhagavad Gītā and Jain verses read down or up fixed letter positions), and a two-part film (part 1 public, part 2 not public yet).`

### 3. [HIGH — WRONG] `docs/PAPER.md:126` (and rebuild `docs/PAPER.pdf`) & `docs/checks/verify_20261204c_response.md:15` — Fix inaccurate citation to `docs/certification.md`

- **Problem:** `docs/certification.md` does not list Tulu word lists, nor does it list the `47` drawn shapes, `2,688` variants, or `seven of nine` planted trials (those are only in the working research ledger `siri-solver/reports/exhaustion/LEDGER.md`).
- **Exact replacement in `docs/PAPER.md:126`:**
  - Current:
    > `Earlier, broader searches, listed in `docs/certification.md`, also covered Malayalam, Gujarati, Bengali, Odia, Hindi and Pali, about 1.9 billion sounds of text in other languages, 14 alternative sound tables, and word lists that included Tulu; none gave running text.`
  - Replace with:
    > `Earlier, broader searches (most summarised in `docs/certification.md`) also covered Malayalam, Gujarati, Bengali, Odia, Hindi and Pali, about 1.9 billion sounds of text in other languages, and 14 alternative sound tables, and an earlier dictionary check included a Tulu word list; none gave running text.`
- **Exact replacement in `docs/checks/verify_20261204c_response.md:15`:**
  - Replace `Listed in `docs/certification.md`` with `Summarised in `docs/certification.md` (wider language searches) and the working run ledger (`47` shapes, `2,688` variants, `7/9` planted trials; Tulu word list)`.
- Rebuild `docs/PAPER.pdf` and refresh `site/siribhuvalaya-data.zip`.

### 4. [MEDIUM — WRONG] `scripts/build_data_zip.py:28` (and rebuild `site/siribhuvalaya-data.zip`) — Include `598` and remove self-contradiction in `siribhuvalaya/README.txt`

- **Problem:** `siribhuvalaya/README.txt` says `"601 passages ... matched to other books"` and omits `598`, contradicting both its own next sentence (`3 have no book identified`) and `verify_20261204c_response.md:30`.
- **Exact replacement in `scripts/build_data_zip.py:28`:**
  - Current:
    ```python
    lines[i:i] = [f'hidden_passages.csv {len(rows)} passages spelled by letters at fixed places in each line or verse and matched to other books: chapters, letter position, direction, source and verse, the source letters beside the grid letters, the share of letters that match, and the grid cells. {nv} rows have no verse reference and {nb} have no book identified; their reference_status column says so.',
    ```
  - Replace with:
    ```python
    lines[i:i] = [f'hidden_passages.csv {len(rows)} passages spelled by letters at fixed places in each line or verse ({len(rows) - nb} matched to 32 named works and sources, {nb} with no book identified): chapters, letter position, direction, source and verse, the source letters beside the grid letters, the share of letters that match, and the grid cells. {nv} rows have no verse reference and {nb} have no book identified; their reference_status column says so.',
    ```
- Run `python3 scripts/build_data_zip.py`.

### 5. [MEDIUM — OVERCLAIM] `site/texts.html:194–195` — Match `docs/PAPER.md:126,128` limits on negative searches

- **Exact replacement in `site/texts.html:194`:**
  - Append to the final sentence:
    > `The test passages had fewer errors than the hidden passages we did find, so weaker text in these languages could have been missed; these results cover only the positions and libraries we searched.`
- **Exact replacement in `site/texts.html:195`:**
  - Replace `None gave new text. A planted text was found in seven of nine trials.` with:
    > `None gave a route with new Kannada words. A planted text was found in seven of nine trials, and the broader negative result on figure routes was not calibrated.`

### 6. [MEDIUM — STILL OPEN] Tighten remaining validation loopholes in `scripts/check_cards.py` and `scripts/check_ch20_demo.py`

- **In `scripts/check_cards.py:37–44`:**
  - Check direction matches `h['rule']` (`'up' in h['rule']` → `order == sorted(order, reverse=True)`, else `order == sorted(order)`).
  - Verify `rk` is actually the rank list of letter index `ui` rebuilt from the grid interval `[vs, ve]`, and verify `units` matches the rebuilt letters of `[vs, ve]` (closes C4, C5, C6).
- **In `scripts/check_ch20_demo.py:44–49`:**
  - Assert `[l['v'] for l in C['lines']] == list(range(288, 334))` and `all(l['ok'][1] is None for l in C['lines'])` (closes D3 and guards `--write` against truncated line lists).
  - Filter `1 <= int(v) <= 64` at line `18` for consistency with `check_positions.py`.

### 7. [LOW — STILL OPEN] Stale SEO metadata on `site/play.html`, `site/chapters.html`, `site/chapter.html`, `scripts/build_chapter_pages.py`, and `site/texts.html`

- **`site/play.html:6,9,12`:** Replace `"see whether it reads as Kannada or as chance."` with `"and test it against 200 shuffles of the same letters."`
- **`site/texts.html:6,9,12`:** Replace `"Read letters down the chapters"` with `"Read letters down or up the chapters"`.
- **`scripts/build_chapter_pages.py:49–50` (and `site/chapter.html:8,11,14`, `site/chapters.html:6,9,12,15`):** Replace `"English translation"` with `"English draft"` in `<title>` / OG / Twitter titles, and prefix `{summary}` in `desc` with `"Machine summary (unchecked): {summary}"`. Regenerate all 59 `chapter-N.html` pages.

---

## (c) Commands Run

All commands were prefixed with `rtk` per project rules, and no command wrote inside `github_repo`. After testing, `repo_copy` and `paper_pdf.txt` were removed to preserve disk space; the audit scripts (`audit_numbers.py`, `run_scripts_audit.py`, `mutation_tests.py`) and `VERIFY.md` remain in this output folder.

```bash
rtk ls -la siri-solver/runs/work_20261204_adv5/gemini && rtk proxy df -h ~/Documents/Siribhoovalaya
rtk proxy rsync -a --exclude=.git --exclude=site/img '--exclude=site/*.jpg'  siri-solver/runs/work_20261204_adv5/gemini/repo_copy/ && rtk proxy du -sh siri-solver/runs/work_20261204_adv5/gemini/repo_copy
rtk proxy rg -n "2,?688|7/9|7 of 9|seven of nine|W115" siri-solver/reports/ siri-solver/runs/work_20261129* docs/
rtk proxy rg -in "tulu|47|2,688|2688" docs/certification.md siri-solver/reports/exhaustion/LEDGER.md siri-solver/reports/T3_fable.md
rtk proxy rg -in "tulu" docs/ siri-solver/reports/
rtk proxy python3 siri-solver/runs/work_20261204_adv5/gemini/audit_numbers.py
rtk proxy python3 siri-solver/runs/work_20261204_adv5/gemini/run_scripts_audit.py
# (Inside run_scripts_audit.py, run in repo_copy/ with full before/after SHA-256 tree checks:)
#   python3 scripts/build_hidden_passages.py
#   python3 scripts/check_positions.py
#   python3 scripts/check_identity.py
#   python3 scripts/check_cards.py
#   python3 scripts/check_ch20_demo.py
#   python3 scripts/build_untraced.py
#   python3 scripts/build_data_zip.py
#   python3 scripts/build_chapter_pages.py
#   python3 -m unittest
rtk proxy pdftotext docs/PAPER.pdf siri-solver/runs/work_20261204_adv5/gemini/paper_pdf.txt && rtk proxy rg -n "17,110|113, not 112|107 per million|exact run of eight|seven of nine|Tulu|19 such cells" siri-solver/runs/work_20261204_adv5/gemini/paper_pdf.txt
rtk proxy rg -n "seven|nine|2,688" siri-solver/runs/work_20261204_adv5/gemini/paper_pdf.txt | grep -E "47|2,688|seven|nine|trial"
rtk proxy rg -in "video|film|part 2|VuMNYTDJAuA|coming soon|both videos|two videos" site/{index,read,chapters,chapter,texts,date,play,help}.html site/llms.txt site/layout.js README.md
rtk proxy python3 siri-solver/runs/work_20261204_adv5/gemini/mutation_tests.py
rtk ls -la docs/checks/
rtk proxy rg -n -o ".{0,80}No English draft yet.{0,80}" site/chapter-19.html | head -n 5
rtk ls site/ | grep -v "chapter-"
rtk proxy python3 -c "..." # inspected rank neighbours of the two line-strand '?' cells (rows 245 and 477)
rtk proxy rm -rf siri-solver/runs/work_20261204_adv5/gemini/repo_copy siri-solver/runs/work_20261204_adv5/gemini/paper_pdf.txt
```
