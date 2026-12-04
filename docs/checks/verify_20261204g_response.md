# Seventh adversarial check, 4 December 2026: confirmation before publication

ChatGPT and Gemini were each asked to confirm the corrections of the sixth check on a copy of the repository: every build and check script, the four corrected sentences against the data and the code, the closed gaps in the check scripts, and one more read of the paper and the site. Their reports are `verify_20261204g_chatgpt.md` and `verify_20261204g_gemini.md`; they describe the repository before the changes below.

Both end with "NO BLOCKING ISSUES": every script passes and changes no file, the zip rebuilds to the same bytes twice, the walk inside a block as the reading page words it gives the stored order in all 9,396 blocks of the 50 chapters read in blocks, 22 of the 601 rows take two sounds, 58 chapters carry passages, and 598 rows name a source while 3 do not. Neither found a false sentence or a wrong number in the paper or on the site.

Gemini listed three wordings that could be tighter. All three are changed:

| Note | Change |
|---|---|
| "matched to a known work": four of the 598 rows are a single common verse (rows 46, 47, 378) or a verse quoted in a footnote (row 518), not a work | "a known work or verse" on the home page and the hidden-texts page |
| Home page, "read down or up the edges of its lines": 5 of the 601 rows take the fourth-from-last or the twelfth letter | "in letters read down or up each chapter" |
| The grey tag "Verse not located" also stood on rows whose source is itself one verse | The tag and the count now read "No verse number given"; it stands on the same 66 rows |

Both models then re-checked these changes and the new comparison in `scripts/check_identity.py`; their reports, `verify_20261204g_recheck_chatgpt.md` and `verify_20261204g_recheck_gemini.md`, end with "NO BLOCKING ISSUES". After a note in Gemini's re-check, the sentence and the filter above the passage list were reworded to match the tag ("no verse number, or whose book we could not name").

## What the check scripts do not check

Both models altered fields of the data that no check script reads and reported that the scripts still pass. None of these trials showed an error in the published files.

- `scripts/check_identity.py` now also compares every row of `site/data/hidden_passages.json` with its row of `data/hidden_passages.csv`, so a row removed, shortened or relabelled in one file only is caught. `scripts/check_the_checks.py` runs 31 trials, five of them against this comparison.
- The source label, verse reference and source excerpt of a passage are not checked against an edition by any script here. They are rebuilt from `data/build_inputs/` by `scripts/build_hidden_passages.py`, byte for byte; the editions are not in this repository.
- `scripts/check_cards.py` checks the letters, their grid positions, the marks and the counts of a card, not its source verse text or its chapter list. `scripts/check_ch20_demo.py` does not check the English lines of the demonstration.

## Checks to run

```bash
python3 scripts/build_hidden_passages.py
python3 scripts/build_data_zip.py
python3 scripts/check_positions.py
python3 scripts/check_identity.py
python3 scripts/check_cards.py
python3 scripts/check_ch20_demo.py
python3 scripts/check_the_checks.py
python3 scripts/build_untraced.py
python3 -m unittest
```
