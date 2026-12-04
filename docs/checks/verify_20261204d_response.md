# Fourth adversarial check, 4 December 2026: the corrections of the third check, re-checked

ChatGPT and Gemini were each asked to check the corrections made after the third check: every row of `verify_20261204c_response.md`, every sentence that had changed, the check scripts (including by changing the data and seeing whether the script fails), and a last full read of the site. Their reports are `verify_20261204d_chatgpt.md` and `verify_20261204d_gemini.md`. They describe the repository before the corrections below. File paths in them that start with `siri-solver/` or `research/` are working folders that are not in this repository.

Both reports again recomputed the numbers of the passage table, the paper and the site as stated, and found the 601 rows themselves clean. What they found was in the check scripts, which could pass on altered data, and in wording that the third round had missed.

## Check scripts

| Finding | Change | Shown by |
|---|---|---|
| `check_positions.py` accepted an unreadable cell that is not a pick of its strand, on verse strands and at the ends of a row (both) | On a verse or half-verse strand a listed unreadable cell must be a pick. On a line strand, whose division leaves unreadable cells out, it must stand directly before a listed pick that is a sign 61-64, in the row and in reading order (the two such cells, in rows 245 and 477, do: the unread cell is the letter the sign belongs to). No cell may be listed twice. 601 of 601 pass | Moving the unreadable cell of row 327 to another unreadable cell, putting a far cell in front of row 1, or swapping the unreadable cell of row 245 with its neighbour now fails |
| `check_cards.py` did not check a card's verse title or letters, the place of the picked letter in its verse, or the direction (both) | Title and letters must equal the verse record; the picked letter's cells must be that letter of the record; the records must run in the direction the rule states | A changed title, a changed letter, another cell that spells the same letter, and a reversed card each fail |
| `check_ch20_demo.py` did not require verse records 288 to 333, and left the column without a passage unchecked (both) | Both are required | Removing a line, or adding a mark in that column, fails |
| The zip was not the same bytes on each build (ChatGPT) | Member dates are fixed; two builds give the same file | SHA-256 of two builds |

## Paper

| Finding | Change |
|---|---|
| Section 7 cited `docs/certification.md` for the Tulu word list, which that file does not hold (Gemini) | The sentence says the wider searches are summarised there and that the dictionary test with the Tulu word list is in the working records |

## Site, README and download

| Finding | Change |
|---|---|
| Page descriptions still promised "both videos"; headings said "Watch the videos"; `llms.txt` said "two videos" (both) | "the film"; part 2 is marked as not public yet wherever it is named |
| "about 600 passages from other books": three have no book identified (ChatGPT) | "about 600 passages, all but three matched to" a book, or "nearly all matched to other books", in the titles, descriptions and running text |
| "Take one letter from each line or verse" leaves out half-verses (both) | "each line, verse or half-verse" |
| "The real grids gave none"; "None gave new text" (both) | "At the places and in the books we searched, the real grids gave none"; "None gave a route with new Kannada words. A planted text was found in seven of nine trials, so a hidden text could have been missed" |
| Titles and descriptions said "English translation" and "Kannada and English"; chapter descriptions carried the machine summary without saying so (both) | "rough English draft"; "Machine summary, not checked:" before each summary |
| The play page's description said "see whether it reads as Kannada or as chance" (Gemini) | "test it against 200 shuffles of the same letters" |
| `llms.txt` and the hidden-texts descriptions said "read down" only (Gemini) | "down or up" |
| The zip's README did not give 598 (Gemini) | 598 matched to 32 named works and sources, 3 with no book identified |
| The video's upload date was a day with a placeholder time (both) | The time shown on the public video page: 28 October 2026, 04:41 Indian time; length 16 min 58 s |

A fifth check followed: `verify_20261204e_chatgpt.md`, `verify_20261204e_gemini.md` and `verify_20261204e_response.md`.

## Not changed

- The 942-text library of the whole-book search is not in the repository.
- Running text says "about 600"; the exact counts are on the hidden-texts page, in the README and in the zip.

## Checks to run

```bash
python3 scripts/build_hidden_passages.py
python3 scripts/check_positions.py
python3 scripts/check_identity.py
python3 scripts/check_cards.py
python3 scripts/check_ch20_demo.py
python3 scripts/build_untraced.py
python3 -m unittest
```
