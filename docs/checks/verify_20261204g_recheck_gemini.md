# Short Re-Check — Round 9 (4 December 2026)

Read-only checks were run directly against `the repository` (untouched). All mutation, build, test, and zip-rebuild checks were run on an isolated copy (`./repo_copy`, excluding `.git` and `site/chapter-*.html`), which was deleted afterward.

---

## 1. `site/index.html` intro paragraph — CONFIRMED

- **Checked text (`site/index.html:86`):** `"Hidden inside, in letters read down or up each chapter, are about 600 passages, all but three matched to a known work or verse, among them the Bhagavad Gītā and Jain scriptures."`
- **Evidence against `site/data/hidden_passages.json`:**
  - `601` passages total (`"about 600"`), every row within a single chapter (`len(r['ch']) == 1` for all `601`, spanning `58` of `59` chapters; only chapter `3` has none).
  - Directions: `495` read `down` and `106` read `up` (`495 + 106 = 601`). Replacing the older `"edges of its lines"` with `"in letters read down or up each chapter"` accurately covers all `601` rows, including the `4` `4th-from-last of long verse` rows and `1` `12th letter of short line` row (`row 380`).
  - Matching: `598` of `601` rows have `book != "Other"` across `32` named works, hymns, anthologies, and standalone/quoted verses; `3` rows have `book == "Other"` (`rows 491, 492, 498`, chapters `51–52`). Adding `"or verse"` accurately accounts for the standalone/quoted single-verse rows (`46, 47` *Oṃkāra* verse, `336` *Mahābhārata* opening verse, `378` Vaiṣṇava prayer verse, `518` Prakrit benediction verse quoted in a *Dhavalā* vol. 1 footnote).
  - Includes `215` *Bhagavad Gītā* passages and hundreds of Jain scriptures/hymns (*Tiloyapaṇṇatti* `85`, *Jinasahasranāma* `65`, *Vimal Bhakti Saṅgrah* `54`, *Ādipurāṇa (Jinasahasranāma)* `27`, Amitagati *Sāmāyikapāṭha* `26`, *Caityabhakti* `22`, *Nirvāṇakāṇḍa* `17`, etc.).

---

## 2. `site/texts.html` lede — CONFIRMED

- **Checked text (`site/texts.html:160`):** `"All but three are matched to a known work or verse, among them the Bhagavad Gītā, the Nītisāra and Jain hymns."`
- **Evidence against `site/data/hidden_passages.json`:**
  - `601` passages across `58` of `59` chapters (`579` one-letter rules, `22` two-sound rules).
  - `598` (`601 - 3`) have a named work, hymn, anthology, or known verse (`32` distinct labels); `3` have `book == "Other"` (`rows 491, 492, 498`).
  - Includes *Bhagavad Gītā* (`215`), *Nītisāra* (`27`), and Jain hymns (*Jinasahasranāma*, *Caityabhakti*, *Samādhibhakti*, *Vimal Bhakti Saṅgrah*, etc.).

---

## 3. `site/texts.html` tags and stat tiles — CONFIRMED

- **"No verse number given" grey tag and tile:**
  - **Code predicate:** `site/texts.html:320` emits `<span class="noref">No verse number given</span>` when `r.book !== 'Other' && !r.loc`. The stat tile at `site/texts.html:412` uses the exact same filter (`R.filter(r => r.book !== 'Other' && !r.loc).length`, labelled `'no verse number given'`).
  - **Exact rows and count:** **66 rows** (1-based indices: `46, 47, 291, 293, 303, 305, 310, 314, 326, 330, 335, 336, 338, 345, 352, 359, 377, 378, 381, 385, 386, 387, 391, 397, 398, 405, 410, 417, 422, 427, 433, 434, 439, 442, 449, 450, 451, 452, 453, 454, 455, 456, 465, 466, 480, 481, 482, 486, 494, 503, 505, 506, 507, 511, 524, 525, 526, 527, 529, 545, 559, 570, 595, 596, 597, 601`), across `17` named sources (*Jinasahasranāma* `24`, *Vimal Bhakti Saṅgrah* `20`, *Uttarapurāṇa* `4`, *Caityabhakti* `3`, *Oṃkāra verse* `2`, *Samādhibhakti* `2`, and `1` each of *Anagāradharmāmṛta*, *Kalyāṇamandira*, *Kasāyapāhuḍa*, *Mahābhārata (opening verse)*, *Nirvāṇabhakti*, *Nārāyaṇa hymn*, *Padmanandi-pañcaviṃśati*, *Siddhabhakti*, *Tiloyapaṇṇatti*, *Vaiṣṇava prayer verse*, *Ṛṣimaṇḍala*). Matches `reference_status == "no verse reference"` (`66` rows) in `data/hidden_passages.csv`.
  - **Truth of the label:** True for **all 66 rows**. Every one of the `66` rows has `loc == ""` and no verse number in `book` either (including the four single-verse rows `46, 47, 336, 378`, which name a standalone/opening verse without a verse number). Conversely, all `532` remaining named rows have a non-empty `loc` containing a verse/section number (`0` non-empty `loc` values lack digits).
  - *(Minor non-blocking note: `site/texts.html:178–179` still says `"whose verse, or whose book, we could not name"` / `"Verse or book not named"` for the `69 = 66 + 3` combined `noref` filter, which includes the `4` single-verse rows whose `book` names the verse while `loc` is empty.)*
- **"Book not identified":**
  - `site/texts.html:320` (`r.book === 'Other'`) and tile at `:412` (`R.filter(r => r.book === 'Other').length`).
  - **3 rows** (1-based rows `491, 492, 498`; all have `loc == ""` and `reference_status == "no book identified"` in `data/hidden_passages.csv`).
- **"No source found":**
  - Heading at `site/texts.html:185`, tag `<span class="nosrc">No source found</span>` at `:332`, and tile `[U.length, 'more stretches with no source found']` at `:412`.
  - **47 stretches** in `site/data/untraced_stretches.json` (matching `47` rows in `data/untraced_stretches.csv`), kept separate from the `601` passages.

---

## 4. `scripts/check_identity.py` CSV parity and `scripts/check_the_checks.py` — CONFIRMED

- **Published files (read-only on original repo):** `python3 scripts/check_identity.py` exited `0` (`601 passages; 33729 cells listed; 32432 distinct`, `0 failures`).
- **JSON-only mutations on `./repo_copy/` (file restored byte-for-byte after each):**
  - Remove last row (`d['rows'].pop()`): **rejected** (`rc=1`, `FAIL 0 600 rows against 601 in data/hidden_passages.csv`).
  - Remove first row (`d['rows'].pop(0)`): **rejected** (`rc=1`, `601 failures`).
  - Change book (`d['rows'][0]['book'] = 'Wrong Book'`): **rejected** (`rc=1`, `FAIL 1 differs from its row of data/hidden_passages.csv`).
  - Change verse reference (`d['rows'][0]['loc'] = 'v. 9999'`): **rejected** (`rc=1`, `FAIL 1 differs from its row of data/hidden_passages.csv`).
  - Append to source text (`d['rows'][0]['text'] += 'xyz'`): **rejected** (`rc=1`, `FAIL 1 differs from its row of data/hidden_passages.csv`).
- **`scripts/check_the_checks.py` on `./repo_copy/`:**
  - Exited `0` and reported **`31 altered files tried; 0 accepted`** (`10` `check_positions.py` + `5` `check_identity.py` + `10` `check_cards.py` + `6` `check_ch20_demo.py`).
  - SHA-256 hashes of `hidden_passages.json`, `hidden_texts.json`, `ch20_lanes.json`, and `data/hidden_passages.csv` were identical before and after running the script, and `diff -rq` against the original repo found `0` differences.

---

## 5. `docs/checks/verify_20261204g_response.md` and `README.md` — CONFIRMED

- **`docs/checks/verify_20261204g_response.md`:** No false statements or wrong numbers found.
  - Correctly summarizes `verify_20261204g_chatgpt.md` and `verify_20261204g_gemini.md` (both `VERDICT: NO BLOCKING ISSUES`, `9,396` blocks in `50` block chapters, `22` of `601` two-sound rows, `58` chapters, `598` named / `3` unnamed).
  - Correctly cites rows `46, 47, 378` (standalone common verses) and row `518` (*Dhavalā* vol. 1 footnote verse `v. 21`), `5` rows at `4th-from-last of long verse` (`4`) or `12th letter of short line` (`1`), and `66` rows carrying `"No verse number given"`.
  - Correctly describes the new `check_identity.py` JSON-vs-CSV comparison (`31` trials total in `check_the_checks.py`, `5` against `check_identity.py`), `build_hidden_passages.py` byte-for-byte rebuild, and the actual scope of `check_cards.py` (does not check `source_text` or `chapters`) and `check_ch20_demo.py` (does not check lane `en` strings).
  - All `9` commands listed under `Checks to run` (`build_hidden_passages.py`, `build_data_zip.py`, `check_positions.py`, `check_identity.py`, `check_cards.py`, `check_ch20_demo.py`, `check_the_checks.py`, `build_untraced.py`, `python3 -m unittest`) exited `0` on `./repo_copy/` and left `0` file differences (`diff -rq` empty).
- **`README.md:25` ("seven rounds" and "31 ways"):**
  - Lists all seven series `verify_20261204_*.md` through `verify_20261204g_*.md`; all `21` files (`7 × 3`: `_chatgpt.md`, `_gemini.md`, `_response.md`) exist in `docs/checks/`.
  - `"alters the data in 31 ways and confirms that each check then fails"` matches `scripts/check_the_checks.py` (`31 altered files tried; 0 accepted`).

---

## 6. `scripts/build_data_zip.py` determinism, parity, and size — CONFIRMED

- **Two consecutive runs on `./repo_copy/`:**
  - Run 1: `3,377,922` bytes, `33` members, SHA-256 `59720dbd1ac8492554b4f12e4af98eaa33071d1e17ead3d7bd394aa1fddf50fc`.
  - Run 2: `3,377,922` bytes, `33` members, SHA-256 `59720dbd1ac8492554b4f12e4af98eaa33071d1e17ead3d7bd394aa1fddf50fc`.
  - Identical SHA-256 across both runs.
- **Original vs rebuilt:** `site/siribhuvalaya-data.zip` in the original repository has the exact same size (`3,377,922` bytes) and SHA-256 (`59720dbd1ac8492554b4f12e4af98eaa33071d1e17ead3d7bd394aa1fddf50fc`). All `32` repository-backed members match their repository files byte for byte (`0` mismatches); `siribhuvalaya/README.txt` accurately reflects `601` / `598` / `32` / `3` / `66` and `"seven rounds"`.
- **Size vs `site/layout.js:6` (`"3.4 MB"`):** `3,377,922` bytes = `3.378 MB` (decimal SI `10^6`), which rounds to `3.4 MB` (`3.22 MiB` binary). Fits the `"3.4 MB"` label.

---

VERDICT: NO BLOCKING ISSUES
