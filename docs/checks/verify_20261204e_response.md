# Fifth adversarial check, 4 December 2026: last pass before publication

ChatGPT and Gemini were each asked to confirm the corrections of the fourth check, to try again to make the check scripts accept altered data, and to read the paper once more from top to bottom for contradictions. Their reports are `verify_20261204e_chatgpt.md` and `verify_20261204e_gemini.md`; they describe the repository before the corrections below. File paths in them that start with `siri-solver/` or `research/` are working folders that are not in this repository.

Both confirmed the data and the paper's numbers again: 601 passages in 58 chapters, 598 under 32 named sources and three with no book identified, 66 without a verse reference, 47 stretches with no source, 33,729 listed cells and 32,432 distinct, 112 and 17 below 75 % and 65 % (113 and 18 with the 19 unreadable cells counted), the source and position tables, the verse locators, and the byte-for-byte rebuild of the table, the chapter pages and the zip. Neither found an error in the 601 rows. Both found ways in which a check script still accepted altered data, and one title without "nearly all".

| Finding | Change |
|---|---|
| `check_positions.py`: on a line strand, an unreadable cell swapped with its neighbour, listed twice, or taken from beside another pick was accepted; a readable cell listed twice was accepted (both) | No cell may be listed twice; picks must follow one another strictly; on a line strand a listed unreadable cell must stand directly before a listed pick that is a sign 61-64, in the row and in reading order. The two real cases (rows 245 and 477) are an unread cell before a visarga and before a nasal sign |
| Section 2 said "every cell sits at the stated position" without the two line-strand cells (both) | Section 2 says every readable cell, and states where the 19 unreadable cells stand |
| `check_cards.py`: a grid letter cut loose from its verse record, verse indices out of order, or a wrong verse label were accepted (Gemini) | Each grid letter must have its verse record, the records must be taken one after another, and work and verse must equal `data/hidden_texts.csv` |
| `check_ch20_demo.py`: a match mark on an empty place was accepted (Gemini) | Rejected |
| Title of the hidden-texts page: "about 600 passages matched to other books" (both) | "about 600 passages, nearly all matched to other books"; "traced" is now "matched" in the lede and on the home page |
| Section 4A said "mostly Prakrit" where the summary says all 113; section 5 gave 476 passages without saying it was an earlier state (Gemini) | "All 113 listed passages come from Prakrit works"; "an earlier state of the first search (476 passages…)" |
| The zip's README left out half-verses (ChatGPT) | "each line, verse or half-verse" |

`scripts/check_the_checks.py` now keeps these trials: it alters the three data files in 21 ways (the ones both models used, and the earlier ones), runs the script that checks each file, and fails if any altered file is accepted.

A sixth, short check followed: `verify_20261204f_chatgpt.md`, `verify_20261204f_gemini.md` and `verify_20261204f_response.md`.

## Not changed

- The 942-text library of the whole-book search is not in the repository.
- The upload time of the first film in the page's structured data was read from the public video page and cannot be checked offline.

## Checks to run

```bash
python3 scripts/build_hidden_passages.py
python3 scripts/check_positions.py
python3 scripts/check_identity.py
python3 scripts/check_cards.py
python3 scripts/check_ch20_demo.py
python3 scripts/check_the_checks.py
python3 scripts/build_untraced.py
python3 -m unittest
```
