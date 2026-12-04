# Adversarial Confirmation — Round 8 (4 December 2026)

Independent adversarial check of `the repository` (read-only). All build, check, test, walk, diff, and mutation runs were executed on an isolated copy (`./repo_copy`, excluding `.git` and `site/chapter-*.html`) inside this working folder, which was deleted upon completion.

---

## Task 1 — Builds, checks, tests, walk, zip parity, and diff

**Verdict: CONFIRMED**

All commands exited `0` in `./repo_copy`:

| Command | Exit | Last line of output |
|---|---|---|
| `python3 scripts/build_hidden_passages.py` | 0 | `['Amitagati, Sāmāyikapāṭha', 'Anagāradharmāmṛta', 'Bhagavad Gītā', 'Caityabhakti', 'Dhavalā edition (quoted verses)', 'Jinasahasranāma', 'Kalyāṇamandira', 'Kasāyapāhuḍa', 'Mahābhārata (opening verse)', 'Mahāsubhāṣita-saṃgraha (anthology)', 'Nirvāṇabhakti', 'Nirvāṇakāṇḍa', 'Niyamasāra', 'Nārāyaṇa hymn', 'Nītisāra', 'Oṃkāra verse (oṃkāraṃ bindusaṃyuktaṃ)', 'Padmanandi-pañcaviṃśati', 'Padmasiṃha, Jñānasāra', 'Pātrakesari-stotra', 'Samayasāra', 'Samaṇasuttaṃ', 'Samādhibhakti', 'Siddhabhakti', 'Tiloyapaṇṇatti', 'Uttarapurāṇa', 'Vaiṣṇava prayer verse (smṛte sakala-kalyāṇa)', 'Vimal Bhakti Saṅgrah', 'Vīrabhakti', 'Ācāryabhakti', 'Ādipurāṇa (Jinasahasranāma)', 'Śāntibhakti', 'Ṛṣimaṇḍala']` *(summary line above: `97 new; 601 rows; 32 named books; 58 chapters; min id 0.6 0 463233`)* |
| `python3 scripts/check_positions.py` | 0 | `601 of 601 rows pass` |
| `python3 scripts/check_identity.py` | 0 | `0 failures` |
| `python3 scripts/check_cards.py` | 0 | `68 cards; 3552 grid letters checked; 0 failures; 0 marks or counts reset; 0 cards laid out again; 0 rows of data/hidden_texts.csv rewritten` |
| `python3 scripts/check_ch20_demo.py` | 0 | `46 verse records; 0 failures []` |
| `python3 scripts/check_the_checks.py` | 0 | `26 altered files tried; 0 accepted` |
| `python3 scripts/build_untraced.py` | 0 | `47 stretches; 12335 letters; 7 in the second-letter Kannada layer; 7 pass two language checks` |
| `python3 scripts/build_data_zip.py` (run 1) | 0 | `3363153 ['siribhuvalaya/PAPER.pdf', 'siribhuvalaya/README.txt', 'siribhuvalaya/certification.md', 'siribhuvalaya/checks/audit_round1.md', ..., 'siribhuvalaya/untraced_stretches.csv']` (30 members) |
| `python3 scripts/build_data_zip.py` (run 2) | 0 | `3363153 ['siribhuvalaya/PAPER.pdf', 'siribhuvalaya/README.txt', 'siribhuvalaya/certification.md', 'siribhuvalaya/checks/audit_round1.md', ..., 'siribhuvalaya/untraced_stretches.csv']` (30 members) |
| `python3 -m unittest` | 0 | `OK` *(preceding line: `Ran 39 tests in 3.256s`)* |
| `python3 -m siritools walk 15` | 0 | `key stored  5 6 7 / 1 4 8 / 3 2 9   match: True` |

- **Zip determinism and member parity:** `site/siribhuvalaya-data.zip` produced the exact same SHA-256 across the original repository and both rebuilds:
  `990d220c5b1a67d2422d7369aaeb85339e94cac765a3721901559513d520c782` (`3,363,153` bytes, `30` members). All `29` repository-backed members are byte-identical to their repository counterparts; `siribhuvalaya/README.txt` matches every checked count (`1,268` pages, `6` cells `> 64`, `20,640` rows / `29` without English, `601` passages, `598` matched to `32` named works and sources, `3` with no book identified, `66` with no verse reference, six rounds of `verify_*.md`).
- **Diff against original:** `diff -rq -x .git -x 'chapter-*.html' -x '__pycache__' the repository ./repo_copy` exited `0` with empty output — **0 files changed** by any build or check.

---

## Task 2 — Corrected sentences verified against code and data

### 2a. `README.md` (`data/hidden_passages.csv` rebuild)
**Verdict: CONFIRMED**
- `README.md:21` states: `Rebuilt from data/build_inputs/ by scripts/build_hidden_passages.py (which writes site/data/hidden_passages.json) and then scripts/build_data_zip.py (which writes this CSV from it).`
- Code check: `scripts/build_hidden_passages.py:9,232` writes only `site/data/hidden_passages.json` from `data/build_inputs/` (plus `site/data/symbols.json`, `grids_*.json`, `hidden_texts.json`); `scripts/build_data_zip.py:6,12` reads `site/data/hidden_passages.json` and writes `data/hidden_passages.csv` (and updates `site/siribhuvalaya-data.zip`).

### 2b. `site/read.html` step 2 ("The order")
**Verdict: CONFIRMED**
- `site/read.html:76` states: `A page is nine blocks of 9 × 9 (nine chapters read the whole page as one walk instead). A key says which block comes first. Inside a block, start in the middle of the top row and step diagonally up and right, wrapping at the edges. When the next cell is already read, step down instead. Go on until all 81 cells are read.`
- Independent check against all `1,268` pages (`59` chapters) in `data/order.csv`:
  - `50` chapters (`2–17, 20–26, 28–35, 37–44, 46–49, 51–54, 56–58`) use nine `9 × 9` blocks; in **every** block of **every** page (`0` mismatches), the walk is the exact Siamese magic-square walk starting at `(0, 4)`, stepping `(-1, +1) mod 9`, and stepping `(+1, 0) mod 9` when the next cell is already visited, covering all `81` cells.
  - `9` chapters (`1, 18, 19, 27, 36, 45, 50, 55, 59`) use the same Siamese walk over the whole `27 × 27` page (`0` mismatches).
  - `site/data/ch15_page1.json` follows the same walk (cell 9 at `[10, 3]` steps down to cell 10 at `[11, 3]`), and `python3 -m siritools walk 15` (`siritools/find.py:36-52`) independently recovers `start (row 0, col 4), step (-1, 1), when taken (1, 0)` and chapter 15 key `5 6 7 / 1 4 8 / 3 2 9` (`match: True`).

### 2c. `site/index.html` (hidden-passage sentences)
**Verdict: CONFIRMED** *(with minor phrasing notes listed under Minor)*
- Checked every sentence mentioning hidden passages against `site/data/hidden_passages.json` (`601` rows; `598` with a named source across `32` labels; `3` with `book == "Other"`):
  - `site/index.html:6,9,12,13` (`meta`, `og`, `twitter`, JSON-LD): `"about 600 hidden passages, nearly all matched to known works"` — `601` rows, `598/601` (`99.5%`) matched to named sources (`593/601 = 98.7%` even excluding the 5 single-verse/hymn/footnote-verse rows). True.
  - `site/index.html:86`: `"Hidden inside, read down or up the edges of its lines, are about 600 passages, all but three matched to a known work, among them the Bhagavad Gītā and Jain scriptures."` — `601` passages, `598` (`601 - 3`) matched to one of `32` named works/sources (`3` have `book == "Other"`), including `215` Bhagavad Gītā and Jain scriptures. (See Minor notes on `"a known work"` for 4 single-verse/unattributed-footnote rows and `"edges of its lines"` for 5 interior/4th-from-last rows.)
  - `site/index.html:107`: `"Letters read down or up each chapter spell about 600 passages, nearly all matched to the Bhagavad Gītā, Jain texts and other works."` — True.
  - `site/index.html:128`: `"About 600 hidden passages, chapter twenty, and when the poem was written."` — True.

### 2d. `site/texts.html` (lede, titles, tiles, and tags)
**Verdict: CONFIRMED** *(with minor labelling/phrasing notes listed under Minor)*
- Checked against `site/data/hidden_passages.json` (`601` rows), `data/hidden_passages.csv` (`601` rows), `site/data/untraced_stretches.json` (`47` rows), and `data/untraced_stretches.csv` (`47` rows):
  - Titles (`site/texts.html:9,12,15`): `"Hidden texts in the Siribhūvalaya: about 600 passages, nearly all matched to known works"` and meta descriptions (`:6,9,12`): `"about 600 passages, nearly all matched to a known work"` — True (`601` rows, `598` named).
  - Lede (`site/texts.html:160`):
    - `"one letter, or in a few cases two sounds, from each line, verse or half-verse"`: `579` rows take one letter and `22` rows (`3.7%`) take two sounds (`9` last two sounds of short line, `7` last two sounds of long verse, `5` last two sounds of half-verse alternate halves, `1` first two sounds of long verse). All `601` units are lines (`436`), long/short verses (`159`), or half-verses (`6`; independently verified that all `6` `alternate halves` rows exclusively use the 2nd half of consecutive verses, strictly in order).
    - `"58 of the 59 chapters"`: `58` distinct chapters covered (`1–2, 4–59`; only chapter `3` has none).
    - `"about 600 passages"`: `601` passages.
    - `"All but three are matched to a known work"`: `598` of `601` have `book != "Other"`, `3` have `book == "Other"` (`rows 491, 492, 498`). (See Minor note on the 4 single-verse/footnote rows.)
    - `"Some run down the first letters, some down the last, and some upward"`: `495` down, `106` up; includes first-letter (`120`) and last-letter (`272`) rules.
  - Tiles (`site/texts.html:412`) and tags (`:178,185,318-320,332-333`):
    - Dynamically renders `601` hidden passages, `32` sources, `58` of 59 chapters, `97` newly found, `66` `verse not located` (`r.book !== 'Other' && !r.loc`, matching `66` `no verse reference` in `data/hidden_passages.csv`), `3` `book not identified` (`r.book === 'Other'`, matching `3` `no book identified` in `data/hidden_passages.csv`), and `47` `more stretches with no source found` (`untraced_stretches.json` == `data/untraced_stretches.csv`, all `47` have `dir == 'down'`, matching hardcoded `"read down"` at `:333`).
    - Tags `"Verse not located"` (`66` rows), `"Book not identified"` (`3` rows), and `"No source found"` (`47` untraced rows) match the JSON and CSV counts exactly. (See Minor note on 4 single-verse rows displaying `"Verse not located"`.)

---

## Task 3 — Validator holes (Round 7 + 6 new alterations)

### Part A — Round-7 validator holes
**Verdict: CONFIRMED** — All five Round-7 holes are now rejected (and included in `scripts/check_the_checks.py`'s 26 trials):

1. **Row with no chapter (`r['ch'] = []`)** in `site/data/hidden_passages.json` → `scripts/check_positions.py` exits `1` (raises `IndexError` at `:140` on 3-part cells; fails `bool(r['ch'])` at `:141` with `FAIL 1 [] ...` on 4-part cells).
2. **Cell of another chapter (`+ " 2.1.1.1"`)** in `site/data/hidden_passages.json` → `scripts/check_positions.py` exits `1` (`FAIL 1 [1] first letter of long verse down Tiloyapaṇṇatti`).
3. **A card removed (`d.pop()`)** in `site/data/hidden_texts.json` → `scripts/check_cards.py` exits `1` (`FAIL (67, '', 'the number of cards differs from data/hidden_texts.csv')`).
4. **Punctuation added to a stored verse letter (`u[0] += ':'`)** in `site/data/hidden_texts.json` → `scripts/check_cards.py` exits `1` (`FAIL (0, 'Verse 72', 'the stored letters are not the letters of the verse record, or the picked letter is not at the stored place')`).
5. **Changed column direction in ch. 20 demo (`d['lanes'][1]['dir'] = 'up'`)** in `site/data/ch20_lanes.json` → `scripts/check_ch20_demo.py` exits `1` (`46 verse records; 1 failures ['the four columns must be first, second, second-to-last and last letters, read down, down, up and down']`).

### Part B — Six new alterations tested on `./repo_copy`
**Verdict: CONFIRMED (no published-data error revealed)** — All six alterations below were accepted (`rc = 0`) by the check scripts, and each file was restored byte-for-byte after testing. Direct checks of the published files confirm **none** of the six exposes an error in the published data (listed under Minor):

1. **Delete the last row of `site/data/hidden_passages.json`** (`600` rows instead of `601`) → accepted (`rc = 0`) by both `check_positions.py` (`600 of 600 rows pass`) and `check_identity.py` (`0 failures`), as neither compares row count against `data/hidden_passages.csv` or the build inputs.
   - *Published data check:* `hidden_passages.json` and `data/hidden_passages.csv` both have `601` rows, rebuilt byte-for-byte by `build_hidden_passages.py` and `build_data_zip.py`. No error in published data.
2. **Fabricate `book`, `loc`, and set `text = read`, `id = 1.0` on row 1 of `site/data/hidden_passages.json`** → accepted (`rc = 0`) by both `check_positions.py` and `check_identity.py` (neither checks `book`/`loc`/`text` against `data/build_inputs/`).
   - *Published data check:* `build_hidden_passages.py` regenerates `site/data/hidden_passages.json` byte-for-byte from `data/build_inputs/`. No error in published data.
3. **Truncate row 1 of `site/data/hidden_passages.json` to a single cell (`n = 1`, `read = text = first char`, `id = 1.0`)** → accepted (`rc = 0`) by both `check_positions.py` and `check_identity.py` (no minimum passage length enforced).
   - *Published data check:* Published `hidden_passages.json` lengths span `n = 28` to `250` cells (`0` degenerate short rows). No error in published data.
4. **Corrupt `chapters` (`[99]`) and `source_text` (`"Completely wrong Sanskrit verse text"`) on card 0 of `site/data/hidden_texts.json`** → accepted (`rc = 0`) by `check_cards.py`.
   - *Published data check:* In all `68` published cards, `h['chapters']` matches the exact set of chapters present in `h['verses']` (`0` mismatches) and `source_text` is non-empty (`0` empty). No error in published data.
5. **Change `rule` unit type from `"long verse"` to `"short line"` on card 0 of `site/data/hidden_texts.json`** → accepted (`rc = 0`) by `check_cards.py` (`:61,71` only inspects `rule.startswith(pos)` and `rule.endswith('read up')`, not verse `kind`).
   - *Published data check:* All `67` single-kind cards have verse `kind` matching their stated `rule`; card 66 (*Sāmāyikapāṭha* 23) has `40` `short` verses in ch. 57 and `19 short + 10 long` in ch. 58, matching its stated rule (`"last letter of every short verse of chapter 57, running on into every verse of chapter 58, read down"`). No error in published data.
6. **Corrupt `lanes[1]['book']`, `lanes[3]['lang']`, and `lanes[3]['en']` in `site/data/ch20_lanes.json`** → accepted (`rc = 0`) by `check_ch20_demo.py` (`:53-58` checks `k`/`dir` for all 4 lanes and `book` for lanes 0, 2, 3, but not lane 1 `book` or any lane's `lang`/`en`).
   - *Published data check:* Inspected all 4 published lanes in `site/data/ch20_lanes.json`: lane 0 (`Tiloyapaṇṇatti 1.2`, Prakrit), lane 1 (`A Kannada phrase`, Kannada; actual grid letters `vahiivarāśilekkadanukaga` contain `rāśi lekkada`), lane 2 (`Bhagavad Gītā 1.21`, Sanskrit), lane 3 (`Nītisāra 91`, Sanskrit). No error in published data.

---

## Task 4 — `docs/checks/verify_20261204f_response.md` and `README.md` "six rounds" sentence

**Verdict: CONFIRMED**

- **`docs/checks/verify_20261204f_response.md`:** Every factual statement checked against the data, scripts, and round-7 reports (`verify_20261204f_chatgpt.md`, `verify_20261204f_gemini.md`):
  - Line 1 (`Sixth adversarial check`): matches the six `verify_20261204{,b,c,d,e,f}_*.md` series in `docs/checks/`.
  - Line 5: accurately summarizes both reports (`26` repo-backed zip members before adding round 7's 3 files, `21` trials in `check_the_checks.py` before adding the 5 new ones). Independently re-verified rows `245` and `477` against `grids_*.json` and `data/build_inputs/lines_best.json`:
    - Row `245` (ch. 30, `last letter of line`, down, Bhagavad Gītā `18.11–18.12`): `?` at `(30, 28, 12, 11)` (rank `20246`) stands directly before code `62` (visarga) at `(30, 28, 11, 12)` (rank `20247`), the last letter of 1-based line `463`.
    - Row `477` (ch. 50, `last letter of line`, down, *Vīrabhakti* `v. 3`): `?` at `(50, 9, 1, 24)` (rank `6122`) stands directly before code `61` (nasal sign) at `(50, 9, 27, 25)` (rank `6123`), the last letter of 1-based line `118`.
  - Lines 9–12: all four table changes are present in `README.md:21`, `site/read.html:76`, `site/index.html:6,9,12,13,86,107`, and `site/texts.html:6,9,12,15,160`; `22` rows indeed use a two-sound rule.
  - Line 14: all five named validator mutations are now rejected and `scripts/check_the_checks.py` runs `26` trials (`10 + 10 + 6`).
- **`README.md:25` ("six rounds" sentence):**
  - Lists the exact six file series (`verify_20261204_*.md` through `verify_20261204f_*.md`), each present in `docs/checks/` with `*_chatgpt.md`, `*_gemini.md`, and `*_response.md` (`18` files total). The following sentence accurately states `check_the_checks.py` runs `26` trials. All other numbers in `README.md` (`1,268` pages, `59` chapters, `6` cells `> 64`, `20,640` verses, `20,611` drafted / `29` empty, `64` symbols = `27 + 33 + 4`, `601` / `598` / `32` / `3` / `66`, `47` untraced stretches, `68` rows / `64` distinct verses = `34 + 25 + 5` in `hidden_texts.csv`, Śrutāvatāra `177/275 = 64.4%` ≈ `64 %`) match the data.

---

## Task 5 — Full audit of `docs/PAPER.md` (Abstract, §§ 2, 4A, 5, 7) and site files

**Verdict: CONFIRMED**

- **`docs/PAPER.md` Abstract (:9–21), § 2 (:33–43), § 4A (:89), § 5 (:101–107), § 7 (:124–130), and `docs/PAPER.pdf`:**
  - Verified directly against repository data: `1,268` sheets, `59` chapters, `924,372` cells (`3,669` `?`, `6` `> 64`); `601` passages, `33,729` listed cells, `32,432` distinct cells (`"about 32,400"`), `58` of `59` chapters; top sources Bhagavad Gītā (`215`), *Tiloyapaṇṇattī* (`85`), *Jinasahasranāma* (`65`), *Ādipurāṇa (Jinasahasranāma)* (`27`), *Vimal Bhakti Saṅgrah* (`54`), *Nītisāra* (`27`); `95` whole-book search (`set == 'search'`), `2` language-test (`ch. 27` Gītā `13.22–13.23` at `0.67`, `ch. 29` Gītā `14.17–14.18` at `0.62`), `7` of the `95` continuing a first-search passage of the same Gītā verse on the same strand sharing `3` to `19` of `40` cells in chapters `14, 21, 23, 24, 26`.
  - § 2: `19` unreadable cells in `11` passages (`17` verse/half-verse picks + rows `245` and `477`); identity min `0.604`, `< 75 %`: `112` (`113` counting `?` as mismatch), `< 65 %`: `17` (`18` counting `?`); edit-distance `< 60 %`: `14`, lowest `16/33 = 0.4848` (`48 %`); `103` cell-sharing pairs, `21` sharing `≥ 50 %` of the shorter; `k5_library_works.json` has `942` entries (`587` Old Kannada, `2` Kannada, `62` Sanskrit, `46` Tamil, `43` Marathi, `22` Telugu, `18` Apabhraṃśa, `6` Ardhamāgadhī); `k5_search_report.md` confirms `927,691` strands, `945,231,137` sounds, `399` of `514` recovered, `101` groups (`30` Gītā).
  - § 4A: `113/113` `first letter of long verse` passages are Prakrit (`79` *Tiloyapaṇṇatti*, `16` *Nirvāṇakāṇḍa*, `12` *Dhavalā* Prakrit quotes/hymn, `2` *Niyamasāra*, `2` *Samayasāra*, `1` *Samaṇasuttaṃ*, `1` Padmasiṃha *Jñānasāra*).
  - § 5 & § 7: Consistent with `docs/certification.md` and `data/build_inputs/k5_library_works.json` (`docs/PAPER.pdf` carries the checked wording verbatim). *(As in earlier rounds, historical control runs on 476 passages and the external 942-text corpus are outside the repository and cannot be re-executed here.)*
- **`site/index.html`:** All counts (`64` sounds, `1,268` grids, `59` chapters, `20,000+` verses, `about 600` passages, `1557`) verified. *(See Minor notes on line 86.)*
- **`site/texts.html`:** Verified ch. 20 vv. `288–333` (`46` verse records spanning `3` pages, sheets `15–17`), all stat tiles (`601`, `32`, `58`, `97`, `66`, `3`, `47`), search negative summaries (`1.9` billion sounds, `14` tables, `47` shapes / `2,688` routes / `7` of `9` trials), and `"No source found"` section (`47` stretches, all `dir == 'down'`).
- **`site/read.html`:** Verified `64` sounds (`27` vowels, `33` consonants, `4` signs), example codes (`1 = ಅ a`, `2 = ಆ ā`, `28 = ಕ್ k`), `9` whole-page chapters, Siamese walk in all `50` block chapters, chapter `14` and `15` keys (`6 7 8 / 1 5 9 / 4 3 2` → `5 6 7 / 1 4 8 / 3 2 9`), key rule holding for `39` of `43` neighbouring block-chapter pairs, `1,268` pages.
- **`site/date.html`:** Verified Amoghavarṣa (`ch. 8 v. 249`), Vīrasena (`ch. 9 v. 144`), mixed old `p-`/new `h-` spellings across ch. `1–59` (`posa` `2` verses, `hosa` `56` verses; `pēḷ` ch. `1–59`, `hōg` ch. `1–59`), `26` Amitagati *Sāmāyikapāṭha* passages, `Gomaṭadeva` (`ch. 1 v. 19`), `Gomaṭeśvara` (`ch. 3 v. 87`), `Kusumājī` (`ch. 5 v. 52`, `ch. 7 v. 158`), `Sumanājī` (`ch. 5 v. 53`).
- **`site/chapters.html`:** Verified `59` chapters, `20,640` verses (`chapters.json` sum = `20,640`, `search_index.json` = `20,640`), `29` without English draft (`siribhuvalaya.csv` and `search_index.json` both have `29` empty English drafts).
- **`site/help.html`:** Verified `20,640` verses, `20,611` with machine English draft, and GitHub workflow (`.github/workflows/approve.yml:11,34-36` requires `2` approvals including a maintainer and triggers `pages.yml`; `scripts/apply_correction.py` credits the contributor in `corrected_by` on the verse).
- **`site/play.html`:** Verified `729` numbers per page, `200` shuffles (`:348`), words of `6`+ sounds (`:326`), and `114,365` words in `site/data/play_keys.txt`.
- **`site/llms.txt`:** Verified every count (`20,000+`, `1–64`, `27×27`, `1,268` pages, `59` chapters, `29` of `20,640`, `50` block / `9` whole-page chapters, `601` / `598` / `32` / `3`, `58` of `59` chapters) and archive citations.
- **`site/layout.js` (header & footer):** Verified zip size label (`3.4 MB` vs actual `3,363,153` bytes = `3.36 MB`), all scholarly credits, and archival source citations (`ch. 1–8` printed edition; `ch. 9–59` National Archives of India, Abhilekh Patal, Acc. 507).

---

## Minor

1. **Validator coverage gaps (Task 3, none exposing any error in published data):**
   - `scripts/check_positions.py` and `scripts/check_identity.py` do not check total row count against `data/hidden_passages.csv` (deleting a row passes), do not enforce a minimum passage length (truncating a row to `1` cell passes), and do not verify `book`/`loc`/`text` against `data/build_inputs/`.
   - `scripts/check_cards.py` does not verify `h['chapters']`, `h['source_text']`, or whether the `verses` match the `long`/`short` unit type named in `h['rule']`.
   - `scripts/check_ch20_demo.py` does not verify `lanes[1]['book']` or any lane's `lang`/`en` fields.
2. **Slight phrasing imprecisions on `site/index.html` and `site/texts.html` (non-blocking):**
   - `site/index.html:86` (`"all but three matched to a known work"`) and `site/texts.html:160` (`"All but three are matched to a known work"`): of the `598` rows with `book != "Other"`, `2` are the standalone *Oṃkāra* benediction verse (rows `46–47`), `1` is a stock Vaiṣṇava prayer verse (row `378`), and `1` (row `518`) is an unattributed Prakrit benediction verse quoted in a *Dhavalā* vol. 1 footnote (`docs/PAPER.md:47`). Calling them `"a known source"` or `"a known work or verse"` (matching `README.md:7` and `site/llms.txt:8`, `"works and sources"`) would be even tighter.
   - `site/index.html:86` (`"read down or up the edges of its lines"`): `596` of `601` rows (`99.2%`) lie at the first, second-to-last, or last position of lines/verses/second half-verses; `4` rows are `4th-from-last of long verse` and `1` row (row `380`) is `12th letter of short line`.
   - `site/texts.html:320`: `4` single-verse rows (`rows 46–47` `Oṃkāra verse`, `row 336` `Mahābhārata (opening verse)`, `row 378` `Vaiṣṇava prayer verse`) have `loc == ""` (matching `reference_status == "no verse reference"` in `data/hidden_passages.csv`) and therefore display the grey `"Verse not located"` tag even though the `book` label already names the specific single verse.

---

VERDICT: NO BLOCKING ISSUES
