# Adversarial Confirmation — Round 6 (4 December 2026)

Independent hostile verification of the post–round-5 corrections. Read-only against `github_repo`, `siri-solver`, and `research`; all script and mutation tests were run on an isolated `repo_copy` (excluding `.git`, `site/img`, and `site/*.jpg`), which was deleted on completion. No network access and no external contact.

**Summary:** The underlying data (`601` rows, `598` named / `3` unidentified, `66` no verse ref, `47` untraced stretches, `20,640` verses / `29` empty English drafts), `docs/PAPER.md` / `docs/PAPER.pdf` internal numbers, all 8 build/check/test scripts, all 59 static chapter pages, and byte-reproducible `site/siribhuvalaya-data.zip` (`SHA-256 ebed070d8bc8e90704d6aaa13c27b873e657527f85e9b3ef75897f18b4b4e844`, all 23 repo-backed members byte-identical) **all pass cleanly**. However, **4 BLOCKING issues remain**: all three validators still accept specific wrong-data mutations (`check_positions.py`: P9/P10/P11/P12; `check_cards.py`: C7/C10; `check_ch20_demo.py`: D6/D7), and `site/texts.html:9,12,15` (`<title>`, `og:title`, `twitter:title`) still omits `"nearly all"` despite `verify_20261204d_response.md:27` claiming titles were fixed.

---

## (a) Verification Table

| Item | Verdict | Evidence |
|---|---|---|
| Response Scripts #1 (`check_positions.py`, `:11`): verse/half-verse `?` must be a pick; line-strand `?` next in reading order; row 327 & far-end `?` fail | **BROKEN** | Round-5 failures are now caught (`rc=1`): P1 wrong readable cell, P2 row 327 `5.13.27→5.10.20`, P3 bogus `?` on verse strand row 3, P4/P5a/P5b far `?` at start/end of verse and line strands, P6 `>64` cell at row start, P7 reversed order, P8 skipped unit. **Still passes (`rc=0`, `601 of 601`) on 4 wrong-data mutations:** **P9** swapping row 245's `?` (`rk=20246`) with its next cell (`rk=20247`) puts `20247` before `20246` on a `down` row (`abs(RANK[x]-RANK[c])==1` ignores direction); **P10** duplicating row 245's `?` both before and after `20247`; **P11** duplicating readable cell `1.10.19` in row 1 (`idx != sorted(idx)` is non-strict); **P12** inserting an unrelated adjacent `?` cell `(15,9,3,27)` (`rk=6373`) next to line-strand pick `(15,9,2,19)` (`rk=6374`) in row 25. *(Real data is clean: rows 245 and 477 `?` cells sit at `20246→20247` (`ṭ?ḥ`) and `6122→6123` (`m?ṃ`), genuinely inside the final letter of `lines_best` ch. 30 line 462 and ch. 50 line 117.)* |
| Response Scripts #2 (`check_cards.py`, `:12`): title, letters, picked-letter ranks, and reading direction checked | **BROKEN** | Round-5 failures are now caught (`rc=1`): C1 flipped mark, C2 `Wrong title`, C3 `GARBAGE` non-picked unit, C4 wrong `p[0]`, C5 wrong rank spelling same letter (`[2855]→[2842]`), C6a/C6b reversed verses on `down` and `up` cards. **Still passes (`rc=0`) on 2 blocking mutations:** **C10** setting `p[3]=-1` on a populated grid letter (`card 0`, `p[0]='b'`) bypasses lines `66–70` (`3,551` letters checked instead of `3,552`, leaving the grid letter unverified); **C7** swapping `p[3]` between two equal-letter pairs (`card 0` pairs 5 and 18, both `'k'`) leaves `h['verses']` sorted and passes out-of-order pair references. *(Minor: C8 stray `…`/`:`/`?` in non-picked unit passes `bare()`; C9 corrupting `h['work']`/`h['verse']` passes.)* |
| Response Scripts #3 (`check_ch20_demo.py`, `:13`): require verse records `288–333` and check non-passage column 1 | **BROKEN** | Round-5 failures are now caught (`rc=1`): D1 wrong mark on populated cell, D2 deleted verse 288, D3 reversed lines, D4 wrong letter `u[3]`, D5 stray mark in col 1 (`ok[1]=True`), D8 wrong lane dir in col 2. **Still passes (`rc=0`) on stray marks on blank cells in cols 0, 2, 3:** line `59` filters `if l['u'][k]`, so line `68` never checks or clears `l['ok'][k]` when `l['u'][k]==''` (33 short verses in col 0 + verse 308 in cols 2 & 3). **D6** (`v.288 ok[0]=True`) and **D7** (`v.308 ok[2]=True`) both exit `0`. *(Minor: D9 corrupting `lanes[1]['book']`/`dir` exits `0`.)* |
| Response Scripts #4 (`build_data_zip.py`, `:14`): fixed member dates, byte-identical zip across builds | **CONFIRMED** | `scripts/build_data_zip.py:39–41` sets `ZipInfo(n, (2026, 12, 4, 0, 0, 0))` and `external_attr = 0o644 << 16`. Two runs on `repo_copy` gave identical `SHA-256 ebed070d8bc8e90704d6aaa13c27b873e657527f85e9b3ef75897f18b4b4e844` (`3,338,898` B) matching `github_repo/site/siribhuvalaya-data.zip`, `0` changed files, all `23` repo-backed members byte-identical to repository files (`24` entries total including `README.txt`). |
| All 8 standard build/check/test scripts on `repo_copy` | **CONFIRMED** | All exited `0` with `0` changed files: `build_hidden_passages.py` (byte-identical `hidden_passages.json`, `SHA-256 31e7156d81ea95580a2865237586046c8e494869559aa9b483a23d700d18b681`, `463,233` B), `check_positions.py` (`601/601`), `check_identity.py` (`0` failures), `check_cards.py` (`68` cards, `3,552` letters, `0` failures), `check_ch20_demo.py` (`46` records, `0` failures), `build_untraced.py` (`47` stretches), `build_chapter_pages.py` (`59` pages, byte-identical), `python3 -m unittest` (`39/39` OK). |
| Response Paper #1 (`docs/PAPER.md:126`, `PAPER.pdf`, `verify_20261204c_response.md:15`): Tulu & `docs/certification.md` | **CONFIRMED** | `PAPER.md:126` (and rebuilt `PAPER.pdf` lines `407–409`) now states wider searches (`Malayalam, Gujarati, Bengali, Odia, Hindi and Pali, ~1.9B sounds, 14 tables`) are summarised in `docs/certification.md` (verified at `certification.md:141–144`) and separately notes `"a dictionary test on 464 unread letter columns, kept in the working records, included a Tulu word list"` (verified in `siri-solver/reports/exhaustion/LEDGER.md:111,180`, W125). `verify_20261204c_response.md:15` was also updated to match. |
| `docs/PAPER.md` §2 (`:37`) vs what `check_positions.py` actually checks | **OVERCLAIM** *(minor)* | `PAPER.md:37` states `"Every cell sits at the stated position ... (scripts/check_positions.py rebuilds every strand and checks all 601)"`. For `17/19` listed `?` cells (verse/half-verse strands) the script verifies pick membership; for the `2/19` `?` cells on line strands (rows `245`, `477`), `lines_best.json` omits unreadable cells so the script only checks `abs(RANK[x]-RANK[c])==1` adjacency to a listed pick (even though direct grid inspection confirms both cells are part of the final letter). |
| Response Site #1 (`:26`): film availability (part 2 never watchable now) | **CONFIRMED** | Checked all site pages and `llms.txt`: `index.html:6,9,12,13` say `"the film"`, `:89` `"Part 1 now, part 2 soon"`, `:114` `"Watch the film"`, `:124–128` disabled `"coming soon"`; `date.html:56` `"coming soon"`; `llms.txt:3,11` `"part 1; part 2 is not public yet"` / `"not public yet"`. Zero occurrences of `"both videos"`, `"two videos"`, or `"Watch the videos"` remain. |
| Response Site #2 (`:27`): hidden passages make clear 3 have no book identified or say `"nearly all"` | **STILL OPEN / OVERCLAIM** | Fixed in `index.html:6,9,12,13,86,107`, `texts.html:6,9,12,160`, `llms.txt:8`, `README.md:7`, and zip `README.txt`. **Missed in `site/texts.html:9, 12, 15`**: `<title>`, `og:title`, and `twitter:title` still read `"Hidden texts in the Siribhūvalaya: about 600 passages matched to other books"` without `"nearly all"`, contradicting `verify_20261204d_response.md:27` (`"in the titles, descriptions and running text"`). |
| Response Site #3 (`:28`): `"each line, verse or half-verse"` | **CONFIRMED** | `site/texts.html:160` updated. *(Minor: 22 of 601 rows specify two sounds, which `PAPER.md:95` notes usually spell one written letter; zip `README.txt` still says `"each line or verse"`.)* |
| Response Site #4 (`:29`): negative search wording on `texts.html:194–195` | **CONFIRMED** | `texts.html:194` now reads `"At the places and in the books we searched, the real grids gave none. The test passages had fewer errors than the hidden passages we did find, so weaker text in these languages could have been missed."` `texts.html:195` now reads `"None gave a route with new Kannada words. A planted text was found in seven of nine trials, so a hidden text could have been missed."` True to `PAPER.md:126,128` and `LEDGER.md:102`. |
| Response Site #5 (`:30`): `"rough English draft"` and `"Machine summary, not checked:"` | **CONFIRMED** | `chapters.html:6,9,12,15`, `chapter.html:6,8,11,14,64`, `help.html:6,9,12`, `build_chapter_pages.py:25–26,51–52`, and all `59` static `chapter-N.html` pages updated (`0` occurrences of `"English translation"` in any `chapter-N.html`, `59/59` have `"Machine summary, not checked:"` in meta and visible caveat, `29/29` empty verses show `"No English draft yet"`). *(Minor: `help.html:9,12,15` title still says `"translation"` and `chapters.html:46` says `"rough English translation"`.)* |
| Response Site #6 (`:31`): `play.html` description | **CONFIRMED** | `site/play.html:6,9,12` now reads `"test it against 200 shuffles of the same letters."` |
| Response Site #7 (`:32`): `"down or up"` in `llms.txt` and `texts.html` | **CONFIRMED** | `site/llms.txt:3,8` and `site/texts.html:6,9,12` all read `"down or up"`. |
| Response Site #8 (`:33`): zip `README.txt` includes `598` | **CONFIRMED** | `siribhuvalaya/README.txt` reads `"601 passages spelled by letters at fixed places in each line or verse (598 matched to 32 named works and sources, 3 with no book identified)... 66 rows have no verse reference and 3 have no book identified"`. |
| Response Site #9 (`:34`): YouTube upload time in `index.html:13` | **CONFIRMED** *(unverified offline)* | `site/index.html:13` updated to `uploadDate: "2026-10-28T04:41:16+05:30"`, `duration: "PT16M58S"`. Change is present; exact YouTube timestamp and `creator: The Indophile` cannot be verified offline without network access. |
| `docs/PAPER.md` full top-to-bottom internal & data consistency check | **CONFIRMED** *(2 minor notes)* | Recomputed against `hidden_passages.json`, `hidden_passages.csv`, `untraced_stretches.csv`, `grids.csv`, `verses.csv`, `lines_best.json`, and `verses_*.json`: `59` ch., `1,268` sheets, `924,372` cells, `3,669` `?` (`0.397%`), `6` `>64`; `20,640` verse records; `17,110` lines in `lines_best.json`; `601` rows (`598` in `32` named sources + `3` `Other`; `532` verse given, `66` no verse ref, `3` no book); Section 3 source table matches `hidden_passages.json` 1-to-1 (sum `601`); position table matches (`256+173+113+28+18+6+7=601`); `97` `new` (`95` search + `2` language-test Gītā `13.22–23` at `0.67` and `14.17–18` at `0.62`); `7` continuing Gītā rows in ch. `14,21,23,24,26` sharing `3–19` of `40` cells; `113/113` `first letter of long verse` rows are Prakrit (incl. Padmasiṃha's Prakrit *Jñānasāra*); `28` short-line rows in `11` ch. (`42–59`), `14` from *Vimal Bhakti Saṅgrah*; `4` 4th-from-last rows; `47` untraced stretches; nasal `61` = `18` (ch. 1–23) / `21,351` (ch. 24–59), visarga `62` = `5` / `2,326`; all `14` Section 6 verse citations exist and contain the cited names; Section 8 sums `700+222+33+8=963` (ch. 12 = `69`); `50/59` chapters end on last cell, other `9` trail `4–229` cells (`4–228` readable). *(Minor internal tensions: Abstract `:14` says `"all 113"` Prakrit vs §4A `:89` `"Mostly Prakrit"`; §5 `:103` cites the `"476"`-passage control snapshot vs §2 `:39`'s `"514"` without noting 476 was the earlier snapshot.)* |

---

## (b) Corrections Still Required (Ranked)

### 1. [BLOCKING — BROKEN] `scripts/check_positions.py:116–141` — Reject reversed/duplicated unreadable cells, duplicate readable cells, and arbitrary adjacent `?` cells on line strands

- **Why blocking:** Validator passes (`rc=0`, `601 of 601`) on wrong data: P9 (reversed `?` order on row 245), P10 (duplicated `?` on row 245), P11 (duplicated readable cell on row 1), and P12 (adjacent non-pick `?` inserted on line strand row 25).
- **Exact replacement for `scripts/check_positions.py:116–141`:**
```python
def passes(want, picks, line_strand=False, direction='down'):
    """want = the row's cells. They must be the picks of successive units; a pick with an unreadable cell may be passed over,
    and the row may begin or end inside a pick (a window of the search is counted in sounds)."""
    if len(set(want)) != len(want): return False
    flat = [(c, ok, j) for j, p in enumerate(picks) for c, ok in p]
    at = {c: i for i, (c, _, _) in enumerate(flat)}
    # An unreadable cell listed in a row must be a pick of the strand. The line division leaves unreadable cells
    # out, so on a line strand it must instead sit immediately before a listed pick in reading order (as the
    # unread vowel before a sign 61-64) or immediately after one, respecting the strand's reading direction.
    step = 1 if direction == 'down' else -1
    for i, c in enumerate(want):
        if READABLE[c] or c in at: continue
        if not line_strand: return False
        ok_prev = i > 0 and want[i - 1] in at and want[i - 1][0] == c[0] and RANK[c] - RANK[want[i - 1]] == step
        ok_next = i + 1 < len(want) and want[i + 1] in at and want[i + 1][0] == c[0] and RANK[want[i + 1]] - RANK[c] == step
        if not (ok_prev or ok_next): return False
        # Require the neighbour pick to be a trailing sign (61-64) preceded by this unreadable cell in reading order,
        # so an unrelated '?' from a neighbouring letter or next line cannot be grafted onto a line strand.
        if not (ok_next and CODE[(c[0], RANK[want[i + 1]])][0] in (61, 62, 63, 64)): return False
    want = [c for c in want if READABLE[c] or c in at]
    if any(c not in at for c in want): return False
    idx = [at[c] for c in want]
    if any(a >= b for a, b in zip(idx, idx[1:])): return False
    inside = set(idx)
    return all(not all(ok for _, ok in picks[flat[i][2]]) for i in range(idx[0], idx[-1] + 1) if i not in inside)

tally, fails = collections.Counter(), []
for n, r in enumerate(ROWS, 1):
    want = [tuple(map(int, t.split('.'))) for t in r['cells'].split()]
    want = [c if len(c) == 4 else (r['ch'][0], *c) for c in want]
    ok = True
    for ch in r['ch']:  # a row lies in one chapter; rows of the search that name two are checked in each
        part = [c for c in want if c[0] == ch]
        ok = ok and any(passes(part, s, parse(r['where'])[0] == 'line', r['dir']) for s in strands(ch, r['where'], r['dir'], r['set'] == 'table'))
```
*(Both real line-strand `?` cells — row 245 `20246 → 20247 (62, ḥ)` and row 477 `6122 → 6123 (61, ṃ)` — satisfy this strictly, so all 601 real rows pass while P9, P10, P11, and P12 all fail.)*

### 2. [BLOCKING — BROKEN] `scripts/check_cards.py:65–71` — Reject unlinked grid-letter pairs and out-of-order pair verse indices

- **Why blocking:** Validator passes (`rc=0`) on wrong data: C10 (setting `p[3] = -1` on a populated grid letter skips grid verification entirely) and C7 (swapping `p[3]` between two equal-letter pairs passes out-of-order verse references).
- **Exact replacement for `scripts/check_cards.py:65–71`:**
```python
    seen_vi = []
    for p in h['pairs']:
        has_grid = bool(p[0])
        has_vi = p[3] is not None and p[3] >= 0
        if has_grid != has_vi:
            bad.append((i, h['verse'], 'grid letter and verse index mismatch')); continue
        if has_vi:
            seen_vi.append(p[3])
            title, units, ui, ch, vs, ve, rk = h['verses'][p[3]]; u = units.split(' '); letters += 1
            if (ui if k >= 0 else ui - len(u)) != k: bad.append((i, title, 'position'))
            if not (vs <= min(rk) and max(rk) <= ve): bad.append((i, title, 'ranks outside the verse'))
            if ''.join(LET[(ch, q)] for q in rk) != p[0] or u[ui] != p[0]: bad.append((i, title, 'letter'))
    if seen_vi != list(range(len(h['verses']))): bad.append((i, h['verse'], 'pair verse indices out of order or incomplete'))
```
*(Verify on `hidden_texts.json` whether every card uses each verse index `0..len(h['verses'])-1` once in order; if a card intentionally skips unused trailing verses, check `seen_vi == sorted(seen_vi) and len(set(seen_vi)) == len(seen_vi)`.)*

### 3. [BLOCKING — BROKEN] `scripts/check_ch20_demo.py:70` — Reject stray match marks on blank cells in columns 0, 2, and 3

- **Why blocking:** Validator passes (`rc=0`) on wrong data: D6 (`v.288 ok[0] = True` on a short verse where `u[0] == ''`) and D7 (`v.308 ok[2] = True` on an unreadable letter where `u[2] == ''`).
- **Exact replacement for `scripts/check_ch20_demo.py:70`:**
  - Current:
    ```python
    if any(l['ok'][k] is not None for l in C['lines'] for k in range(4) if k not in PASSAGE): bad.append('a column with no listed passage carries match marks')
    ```
  - Replace with:
    ```python
    if any(l['ok'][k] is not None for l in C['lines'] for k in range(4) if k not in PASSAGE or not l['u'][k]): bad.append('a non-passage column or blank cell carries match marks')
    ```

### 4. [BLOCKING — OVERCLAIM / STILL OPEN] `site/texts.html:9, 12, 15` — Add `"nearly all"` to page/OG/Twitter titles

- **Why blocking:** States `"about 600 passages matched to other books"` without saying `"nearly all"` or `"all but three"`, contradicting the 3 unidentified rows and `verify_20261204d_response.md:27` (which states the qualifier was added to the titles).
- **Exact replacement in `site/texts.html:9, 12, 15` (all three occurrences):**
  - Current:
    `Hidden texts in the Siribhūvalaya: about 600 passages matched to other books`
  - Replace with:
    `Hidden texts in the Siribhūvalaya: about 600 passages, nearly all matched to other books`

### 5. [MINOR] `docs/PAPER.md:37` (and rebuild `PAPER.pdf` & zip) — State the 2-cell line-strand exception in Section 2

- **Exact replacement in `docs/PAPER.md:37`:**
  - Current:
    `Every cell sits at the stated position, and no readable letter of a strand is skipped inside a passage. An unreadable cell is either passed over or listed as `?`: 19 such cells stand in 11 passages. They are left out of the identity; counted as letters that do not match, they leave every passage at 60 % or above and put 113, not 112, below 75 % and 18, not 17, below 65 % (`scripts/check_positions.py` rebuilds every strand and checks all 601).`
  - Replace with:
    `Every cell sits at the stated position, and no readable letter of a strand is skipped inside a passage. An unreadable cell is either passed over or listed as `?`: 19 such cells stand in 11 passages (17 on verse or half-verse strands checked directly as picks, and two on line strands—whose line division drops unreadable cells—standing immediately before the listed pick in reading order). They are left out of the identity; counted as letters that do not match, they leave every passage at 60 % or above and put 113, not 112, below 75 % and 18, not 17, below 65 % (`scripts/check_positions.py` rebuilds every strand and checks all 601).`

### 6. [MINOR] `docs/PAPER.md:89` & `:103` — Harmonise Section 4A with Abstract and clarify 476 vs 514 in Section 5

- **`docs/PAPER.md:89`:** Replace `Mostly Prakrit:` with `All 113 listed passages come from Prakrit works:` (matches Abstract `:14` and recomputed data).
- **`docs/PAPER.md:103`:** Replace `These controls were run on the first search (476 passages, about 72 reference texts)` with `These controls were run on an earlier 476-passage snapshot of the first search (about 72 reference texts)`.

### 7. [MINOR] Remaining minor wording and secondary validator polish

- **`site/help.html:9, 12, 15`:** Replace `Help correct the Siribhūvalaya translation` with `Help correct the Siribhūvalaya rough English draft` (optional consistency with `chapter.html` / `chapters.html`).
- **`scripts/check_cards.py` (secondary):** Also verify `h['work']` and `h['verse']` against `CSV[i]` (closes C9) and check `units` against reconstructed `unit_ranks` rather than stripping `?:…` via `bare()` (closes C8).
- **`scripts/check_ch20_demo.py` (secondary):** Check `C['lanes'][1]` header fields (closes D9).
- **`site/index.html:13`:** `uploadDate: "2026-10-28T04:41:16+05:30"` and `creator: "The Indophile"` cannot be independently verified offline without network access.

---

## (c) Commands Run

All shell commands were prefixed with `rtk` per workspace instructions; no command wrote inside `github_repo`. `repo_copy` was deleted after testing.

```bash
rtk proxy df -h ~/Documents/Siribhoovalaya && rtk proxy rsync -a --exclude=.git --exclude=site/img '--exclude=site/*.jpg'  siri-solver/runs/work_20261204_adv6/gemini/repo_copy/ && rtk proxy du -sh siri-solver/runs/work_20261204_adv6/gemini/repo_copy
rtk proxy python3 siri-solver/runs/work_20261204_adv6/gemini/run_all_checks.py
# (Inside run_all_checks.py, hashing repo_copy before & after each command:)
#   python3 scripts/build_hidden_passages.py
#   python3 scripts/check_positions.py
#   python3 scripts/check_identity.py
#   python3 scripts/check_cards.py
#   python3 scripts/check_ch20_demo.py
#   python3 scripts/build_untraced.py
#   python3 scripts/build_chapter_pages.py
#   python3 -m unittest
#   python3 scripts/build_data_zip.py   # run twice; compared SHA-256 and all 24 zip members
rtk proxy pdftotext docs/PAPER.pdf - | rtk proxy rg -n "Tulu|464|working records|certification\.md|seven of nine"
rtk proxy rg -in "tulu|w125|464" siri-solver/reports/exhaustion/LEDGER.md docs/certification.md
rtk proxy python3 siri-solver/runs/work_20261204_adv6/gemini/mutate_and_probe.py
rtk proxy python3 siri-solver/runs/work_20261204_adv6/gemini/check_paper_consistency.py
rtk proxy python3 siri-solver/runs/work_20261204_adv6/gemini/check_paper_details.py
rtk ls site/ | grep -v '^chapter-'
rtk proxy python3 -c "..." # verified all 59 chapter-N.html titles, meta summaries, caveats, and 29 empty-draft tags
rtk proxy rm -rf siri-solver/runs/work_20261204_adv6/gemini/repo_copy && rtk ls -la siri-solver/runs/work_20261204_adv6/gemini
```
