# Sixth adversarial check, 4 December 2026: final gate

ChatGPT and Gemini were each asked for a last short pass: the corrections of the fifth check, every build and check script on a clean copy, the changed paragraphs of the paper against the grids, and one more read of the site and the README. Their reports are `verify_20261204f_chatgpt.md` and `verify_20261204f_gemini.md`; they describe the repository before the corrections below.

Both found every script passing with no file changed, the passage table and the zip rebuilt byte for byte, all 26 members of the zip that have a repository file equal to it, `check_the_checks.py` rejecting all 21 altered files, the paper's sections 2, 4A, 5 and 7 in agreement with the data, and rows 245 and 477 as the paper describes them (an unread cell directly before a visarga and a nasal sign that end lines 463 and 118 of chapters 30 and 50). Neither found an error in the data or the paper. They found four sentences to correct:

| Finding | Change |
|---|---|
| README: `hidden_passages.csv` said to be rebuilt by `build_hidden_passages.py`, which writes only the JSON (Gemini) | The README names both scripts: the builder writes the JSON and `build_data_zip.py` writes the CSV from it |
| The reading page left out the step down when the next cell of the walk is already read (ChatGPT) | Added |
| "all but three matched to one of more than 20 books": some named sources are a single common verse or a hymn, not a book (ChatGPT) | "matched to a known work" on the home page and the hidden-texts page; titles say "nearly all matched to known works" |
| "Take one letter from each line, verse or half-verse": 22 rows take two sounds (ChatGPT) | "one letter, or in a few cases two sounds" |

The further ways they found to make a check script accept altered data (a row with no chapter or with a cell of another chapter; a card removed; punctuation added to a stored verse letter; a changed column direction in the chapter 20 demonstration) exposed no error in the published files. Each is now rejected, and `scripts/check_the_checks.py` runs 26 such trials.

A seventh, last check followed: `verify_20261204g_chatgpt.md`, `verify_20261204g_gemini.md` and `verify_20261204g_response.md`.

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
