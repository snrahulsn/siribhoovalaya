# Adversarial Confirmation — Round 7 (4 December 2026)

Independent hostile verification of the pre-publication repository (`github_repo`, read-only). All script, zip, and mutation runs were executed on an isolated `repo_copy` (excluding `.git`, `site/img`, and `site/*.jpg`) inside this output folder and deleted on completion. No network access and no external contact.

---

## (a) Verification Table

| Item | Verdict | Evidence |
|---|---|---|
| Round-6 response row 1 (`check_positions.py`) | **CONFIRMED** | `scripts/check_positions.py:120,125–133` rejects duplicate cells (`len(set(want)) != len(want)`), enforces strict pick order (`any(a >= b ...)`), and on line strands requires any non-pick unreadable cell to stand directly before a listed pick in both `want` and reading rank (`RANK[nxt] == RANK[c] + 1`) whose code is `61–64`. All round-6 blocking mutations (ChatGPT reversed `?`, Gemini P9–P12) now fail (`check_the_checks.py`: 8/8 rejected). |
| Round-6 response row 2 (`PAPER.md` §2 & `PAPER.pdf`) | **CONFIRMED** | `docs/PAPER.md:37` now states `"Every readable cell sits at the stated position"` and specifies the 19 unreadable cells in 11 passages (17 on verses/half-verses; 2 on line strands directly before a nasal or visarga sign that is the picked letter). `docs/PAPER.pdf` (lines 85–91) carries identical text. |
| Round-6 response row 3 (`check_cards.py`) | **CONFIRMED** | `scripts/check_cards.py:65–68` enforces contiguous sequential `vi`, exact correspondence `bool(p[0]) == (p[3] is not None and p[3] >= 0)`, and `(h['work'], h['verse']) == (CSV[i]['text'], CSV[i]['verse'])`. All round-6 blocking mutations (Gemini C7, C10, and C9) now fail (`check_the_checks.py`: 8/8 rejected). |
| Round-6 response row 4 (`check_ch20_demo.py`) | **CONFIRMED** | `scripts/check_ch20_demo.py:70` rejects match marks on both non-passage columns and empty places (`k not in PASSAGE or not l['u'][k]`). Round-6 blocking mutations (Gemini D6, D7) now fail (`check_the_checks.py`: 5/5 rejected). |
| Round-6 response row 5 (`site/texts.html` & `site/index.html`) | **CONFIRMED** | `site/texts.html:9,12,15` (`og:title`, `twitter:title`, `<title>`) all read `"Hidden texts in the Siribhūvalaya: about 600 passages, nearly all matched to other books"`. `site/texts.html:160` reads `"All but three are matched to one of more than 20 books"` and `site/index.html:107` reads `"nearly all matched to the Bhagavad Gītā, Jain texts and other books"`. |
| Round-6 response row 6 (`PAPER.md` §4A & §5) | **CONFIRMED** | `docs/PAPER.md:89` reads `"All 113 listed passages come from Prakrit works"` (matching Abstract `:14` and data); `docs/PAPER.md:103` reads `"These controls were run on an earlier state of the first search (476 passages, about 72 reference texts)"`. Both appear verbatim in `docs/PAPER.pdf`. |
| Round-6 response row 7 (zip `README.txt`) | **CONFIRMED** | `scripts/build_data_zip.py:28` and `siribhuvalaya/README.txt` inside `site/siribhuvalaya-data.zip` read `"each line, verse or half-verse"`. |
| All 9 build, check, and test scripts on `repo_copy` | **CONFIRMED** | Every command exited `0` with `0` added, removed, or modified files (`241` files hashed before/after each step): `build_hidden_passages.py` (`hidden_passages.json` byte-identical, `463,233` B, `SHA-256 31e7156d81ea95580a2865237586046c8e494869559aa9b483a23d700d18b681`), `check_positions.py` (`601 of 601`), `check_identity.py` (`0 failures`), `check_cards.py` (`68` cards, `3,552` grid letters, `0` failures), `check_ch20_demo.py` (`46` records, `0` failures), `check_the_checks.py` (`21 altered files tried; 0 accepted`, all files restored byte-for-byte), `build_untraced.py` (`47` stretches, `12,335` letters), `build_chapter_pages.py` (`59` pages), `python3 -m unittest` (`39/39` OK). |
| `build_data_zip.py` (twice), member parity, and zip `README.txt` | **CONFIRMED** | Two consecutive runs exited `0`, changed `0` files, and both matched `github_repo/site/siribhuvalaya-data.zip` (`3,353,911` B, `SHA-256 86680aa64384016ea026cf4027baed2c1d85efd367cce376a910b179dd444aa8`). All `27` members matched; all `26` repo-backed members are byte-identical to their repository counterparts. Every factual claim in `siribhuvalaya/README.txt` (`1,268` pages, `6` cells `>64`, `20,640` rows / `29` empty English, `601` / `598` / `32` / `3` / `66`, `each line, verse or half-verse`, five rounds of `verify_*.md`, credits) is true. |
| `PAPER.md` §2, §4A, §5 (para 1), §7 & `PAPER.pdf` parity | **CONFIRMED** | Every sentence in §2 (positions & unreadable cells), §4A (`113/113` `first letter of long verse` rows are Prakrit: `79` *Tiloyapaṇṇatti*, `16` *Nirvāṇakāṇḍa*, `12` *Dhavalā* Prakrit quotes/hymn, `2` *Niyamasāra*, `2` *Samayasāra*, `1` *Samaṇasuttaṃ*, `1` Padmasiṃha *Jñānasāra*), §5 para 1, and §7 (including `docs/certification.md` scope and working-records Tulu note) agrees with the data and with `scripts/check_positions.py`. Full token diff of `docs/PAPER.md` vs `pdftotext docs/PAPER.pdf` shows `0` textual or numerical differences (only line-wrap hyphenation and a repeated page-break table header). |
| Grid check of rows `245` and `477` (`hidden_passages.json`) | **CONFIRMED** | **Row 245** (ch. 30, `last letter of line`, `down`, Bhagavad Gītā `18.11–18.12`): listed `?` cell `(30, 28, 12, 11)` (rank `20246`, preceded by `20245` `ṭ` code `38`) stands directly before `(30, 28, 11, 12)` (rank `20247`, code `62` visarga `ḥ`), which is the last letter (akshara `53` of `54`) of line `463` (0-based `462`) in `lines_best.json`. **Row 477** (ch. 50, `last letter of line`, `down`, *Vīrabhakti* `v. 3`): listed `?` cell `(50, 9, 1, 24)` (rank `6122`, preceded by `6121` `m` code `52`) stands directly before `(50, 9, 27, 25)` (rank `6123`, code `61` nasal `ṃ`), which is the last letter (akshara `12` of `13`) of line `118` (0-based `117`) in `lines_best.json`. All `17` other unreadable cells are direct verse/half-verse picks (`19` total across `11` passages). |
| Site pages, `llms.txt`, `layout.js`, and `README.md` | **1 BLOCKING (in `README.md`)** | All 8 HTML pages (`index`, `texts`, `chapters`, `chapter`, `date`, `read`, `play`, `help`), `site/data/ch20_lanes.json`, `site/llms.txt`, and `site/layout.js` are free of false statements or contradictions (independently recomputed: `114,365` words in `play_keys.txt`; `39` of `43` neighbouring block-chapter pairs follow the key rule; ch. 20 vv. `288–333` span `3` pages [sheets `15–17`]; `20,640` verses / `29` empty / `20,611` drafted; zip `3.35 MB` ≈ `3.4 MB`; `68` rows / `64` distinct verses / `67` passing in `hidden_texts.csv`). **One false statement found in `README.md:21`**: the `hidden_passages.csv` row claims it is rebuilt by `scripts/build_hidden_passages.py`, which only writes `site/data/hidden_passages.json` (`scripts/build_data_zip.py` writes `data/hidden_passages.csv`). *(YouTube `uploadDate` in `site/index.html:13` remains unverified offline, per round-6 response.)* |

---

## (b) Corrections

### BLOCKING

1. **`README.md:21` — False rebuild instruction for `data/hidden_passages.csv`**
   - **Quoted false sentence:** `Rebuilt by \`scripts/build_hidden_passages.py\` from \`data/build_inputs/\`.` (in the table row for `hidden_passages.csv`).
   - **Why blocking:** `scripts/build_hidden_passages.py` writes only `site/data/hidden_passages.json` (lines 9, 232) and never writes `data/hidden_passages.csv`. `data/hidden_passages.csv` is written from `site/data/hidden_passages.json` by `scripts/build_data_zip.py` (line 12). By contrast, `docs/PAPER.md:158` states this accurately (`site/data/hidden_passages.json`, rebuilt by `scripts/build_hidden_passages.py`), and `README.md:22` accurately states that `untraced_stretches.csv` is written by `scripts/build_untraced.py`.
   - **Exact replacement for `README.md:21`:**
     - Current:
       `| \`hidden_passages.csv\` | All 601 hidden passages: chapter, letter position, direction, source and verse, the source letters beside the grid letters, the share of grid letters that match, and the grid cell of every letter. \`reference_status\` marks the 66 rows with no verse reference and the 3 with no book identified. Rebuilt by \`scripts/build_hidden_passages.py\` from \`data/build_inputs/\`. |`
     - Replace with:
       `| \`hidden_passages.csv\` | All 601 hidden passages: chapter, letter position, direction, source and verse, the source letters beside the grid letters, the share of grid letters that match, and the grid cell of every letter. \`reference_status\` marks the 66 rows with no verse reference and the 3 with no book identified. Rebuilt from \`data/build_inputs/\` by \`scripts/build_hidden_passages.py\` (which writes \`site/data/hidden_passages.json\`) followed by \`scripts/build_data_zip.py\` (which exports this CSV). |`

### MINOR

All three validator items below were tested on `repo_copy` (restored byte-for-byte after each trial) and expose **no error** in the published data (verified: `0` rows of `hidden_passages.json` have empty `ch` or foreign-chapter cells; `len(cards) == len(CSV) == 68`).

1. **`scripts/check_positions.py:141–144` — Empty `r['ch']` or cells from unlisted chapters are silently ignored (`rc=0` on `empty_ch` and `foreign_ch_cell`)**
   - **Fix:** Replace lines `141–144` with:
     ```python
     ok = bool(r['ch']) and {c[0] for c in want} == set(r['ch']) and len(set(want)) == len(want)
     for ch in r['ch']:  # a row lies in one chapter; rows of the search that name two are checked in each
         part = [c for c in want if c[0] == ch]
         ok = ok and any(passes(part, s, parse(r['where'])[0] == 'line') for s in strands(ch, r['where'], r['dir'], r['set'] == 'table'))
     ```
2. **`scripts/check_cards.py:54` & `:50` — Deleting trailing cards from `hidden_texts.json` (`delete_last_card`, `rc=0`) or inserting stray `:`/`?`/`…` into non-picked verse units (`stray_colon_unit`, `rc=0`) is accepted**
   - **Fix:** Check `if len(cards) != len(CSV): bad.append((len(cards), '', 'card count differs from data/hidden_texts.csv'))` before the loop on line 54; optionally compare reconstructed `unit_ranks` letters directly instead of stripping `?:…` with `bare()`.
3. **`scripts/check_ch20_demo.py:53–70` — Non-passage lane metadata (`C['lanes'][1]['book']`, `['dir']`) is unchecked (`lane1_meta`, `rc=0`)**
   - **Fix:** Verify `C['lanes'][1]['dir'] == 'down'` and the expected `book`/`where` labels for all four lanes.

---

## (c) Commands Run

All shell commands were prefixed with `rtk`; `github_repo` was never written to, and `repo_copy` plus all temporary helper scripts were deleted before finishing.

```bash
rtk proxy rsync -a --exclude=.git --exclude=site/img '--exclude=site/*.jpg'  siri-solver/runs/work_20261204_adv7/gemini/repo_copy/ && rtk proxy du -sh siri-solver/runs/work_20261204_adv7/gemini/repo_copy
rtk proxy python3 siri-solver/runs/work_20261204_adv7/gemini/run_checks.py
# Inside run_checks.py (hashing all 241 files in repo_copy before & after each command):
#   python3 scripts/build_hidden_passages.py
#   python3 scripts/check_positions.py
#   python3 scripts/check_identity.py
#   python3 scripts/check_cards.py
#   python3 scripts/check_ch20_demo.py
#   python3 scripts/check_the_checks.py
#   python3 scripts/build_untraced.py
#   python3 scripts/build_chapter_pages.py
#   python3 -m unittest
#   python3 scripts/build_data_zip.py  (run twice; compared SHA-256 and all 27 zip members against github_repo)
rtk proxy python3 siri-solver/runs/work_20261204_adv7/gemini/audit_details.py
rtk proxy pdftotext docs/PAPER.pdf siri-solver/runs/work_20261204_adv7/gemini/paper_pdf.txt && rtk proxy wc -l siri-solver/runs/work_20261204_adv7/gemini/paper_pdf.txt
rtk proxy python3 siri-solver/runs/work_20261204_adv7/gemini/audit_paper_and_data.py
rtk proxy python3 siri-solver/runs/work_20261204_adv7/gemini/audit_remaining.py
rtk proxy rm -rf siri-solver/runs/work_20261204_adv7/gemini/repo_copy siri-solver/runs/work_20261204_adv7/gemini/run_checks.py siri-solver/runs/work_20261204_adv7/gemini/audit_details.py siri-solver/runs/work_20261204_adv7/gemini/audit_paper_and_data.py siri-solver/runs/work_20261204_adv7/gemini/audit_remaining.py siri-solver/runs/work_20261204_adv7/gemini/paper_pdf.txt && rtk ls -la siri-solver/runs/work_20261204_adv7/gemini
```
