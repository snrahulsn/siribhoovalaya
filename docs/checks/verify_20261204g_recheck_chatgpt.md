# Round 9 verification — 4 December 2026

I read the published repository without editing it. All mutations and rebuilds ran in `./repo_copy`, made with the required `rsync` exclusions. Counts below come from my own Python reads of `site/data/hidden_passages.json` and the corresponding CSV, not from page counters.

## 1. Home-page intro — CONFIRMED

`site/index.html:86` describes about 600 passages, all but three matched to a known work or verse. The JSON has **601** rows: **598** have `book != "Other"` and **3** have `book == "Other"` (rows **491, 492, 498**). All 601 rows name one chapter; **495** read down and **106** read up. They occur in **58** distinct chapters (chapter 3 has none). Thus “each chapter” describes the per-chapter reading method, not a claim that every chapter yielded a passage. The source labels include `Bhagavad Gītā` and named Jain works and verses.

## 2. Hidden-texts lede — CONFIRMED

`site/texts.html:160` says all but three are matched to a known work or verse. The same JSON count is **598 of 601** named-source rows and **3** `Other` rows. The 47 separately displayed untraced stretches are not part of these 601 passages.

## 3. Tags and tiles — CONFIRMED

At `site/texts.html:318–320`, the grey **“No verse number given”** tag is rendered exactly when `book != "Other"` and `loc` is empty. The tile at line 412 uses the same predicate. These are the following **66 one-based JSON rows**:

46, 47, 291, 293, 303, 305, 310, 314, 326, 330, 335, 336, 338, 345, 352, 359, 377, 378, 381, 385, 386, 387, 391, 397, 398, 405, 410, 417, 422, 427, 433, 434, 439, 442, 449, 450, 451, 452, 453, 454, 455, 456, 465, 466, 480, 481, 482, 486, 494, 503, 505, 506, 507, 511, 524, 525, 526, 527, 529, 545, 559, 570, 595, 596, 597, 601.

Every one has an empty `loc`, so the row gives no verse number. The CSV independently marks exactly these 66 `no verse reference`. **“Book not identified”** applies to the **3** `Other` rows (491, 492, 498). **“No source found”** appears on the **47** rows of `site/data/untraced_stretches.json`, in a separate list. The CSV status totals are 532 `verse given`, 66 `no verse reference`, and 3 `no book identified`.

## 4. Identity comparison and mutation checks — CONFIRMED

On the published files, `python3 scripts/check_identity.py` exits 0 with **“0 failures”**. Independently comparing all **12 CSV columns** derived from each of the **601** JSON rows found **0 mismatches**.

On the copy, I changed only `site/data/hidden_passages.json` for each trial, then restored its original bytes:

| Trial | `check_identity.py` result |
|---|---|
| Remove the last row | Exit 1: `600 rows against 601 in data/hidden_passages.csv` |
| Change row 1 book | Exit 1: `FAIL 1 differs from its row of data/hidden_passages.csv` |
| Change row 1 verse reference | Exit 1: same CSV-row failure |
| Append `zzzz` to row 1 source text | Exit 1: same CSV-row failure |

The JSON SHA-256 was restored to `31e7156d81ea95580a2865237586046c8e494869559aa9b483a23d700d18b681`. `scripts/check_the_checks.py` then exited 0 with **“31 altered files tried; 0 accepted”**: all 31 trials printed `rejected`, and the hashes of its three JSON targets and two CSV files were unchanged.

## 5. Response and README wording — CONFIRMED

`docs/checks/verify_20261204g_response.md` correctly describes the three wording edits, the **66** tagged rows, the **598/3** source split, **58** represented chapters, and **22** two-sound rows (counted independently from `where`). Its two cited round-8 reports do end `VERDICT: NO BLOCKING ISSUES`. The seven groups `verify_20261204{,b,c,d,e,f,g}_*.md` each have ChatGPT, Gemini, and response files: **7 rounds, 21 files**. The trial lists in `scripts/check_the_checks.py` have **10 + 5 + 10 + 6 = 31** mutations, including five under `check_identity.py`, so the README's “seven rounds” and “31 ways” are correct. I found no false statement or wrong number in the requested response or sentence.

## 6. Data ZIP — CONFIRMED

The original `site/siribhuvalaya-data.zip` and both sequential rebuilds on the copy are byte-identical: SHA-256 `59720dbd1ac8492554b4f12e4af98eaa33071d1e17ead3d7bd394aa1fddf50fc`, **3,377,922 bytes** each. That is **3.377922 MB**, which rounds to the **“3.4 MB”** label in `site/layout.js:6`. Each rebuild exited 0; `data/hidden_passages.csv` remained unchanged. A recursive comparison of the copy and original, with `.git`, `site/chapter-*.html`, and `__pycache__` excluded, found no differences.

VERDICT: NO BLOCKING ISSUES
