# Third adversarial check of the paper and the site, 4 December 2026: what was changed

After the corrections of the second check, ChatGPT and Gemini were each asked once more to check every factual sentence and number of `docs/PAPER.md`, the passage table, the check scripts and every page of the site, working separately and writing their own code. Their reports are `verify_20261204c_chatgpt.md` and `verify_20261204c_gemini.md`. They describe the repository as it stood before the corrections below. File paths in them that start with `siri-solver/` or `research/` are working folders that are not in this repository.

Both reports recomputed the numbers of the passage table and found them as stated: the builder reproduces `site/data/hidden_passages.json` byte for byte; 601 of 601 rows sit at their stated positions; 112 and 17 passages are below 75 % and 65 %; 14 are below 60 % by edit distance; 103 pairs of passages share a cell and 21 share half or more; 33,729 listed cells are 32,432 distinct cells. Neither could authenticate every source quotation, because the 942-text library of the whole-book search is not in this repository.

## Paper

| Finding | Checked | Change |
|---|---|---|
| "75 % identity on 40-sound windows" is not the rule the whole-book search used (ChatGPT) | The saved rule is an exact run of eight sounds and at most ten edits in a window of 40, with two filters | Section 2 states the rule as run |
| Two line inventories are used without saying which (both) | 17,122 line records in the research draft; 17,110 lines in `lines_best.json` | Sections 1 and 9 say which count belongs to which |
| 19 unreadable cells are listed inside 11 passages and are left out of the identity (Gemini) | Confirmed. Counted as letters that do not match, every passage stays at 60 % or above; 113 fall below 75 % and 18 below 65 % | Stated in section 2; `scripts/check_identity.py` prints both counts |
| The decoy rate (24.5 per million) is from a later run than the 183 per million it is compared with (Gemini) | The run that gave the decoy figure indexed 85 texts, 53.3 million letters, 5,714 windows: 107 per million | Both figures are given, in the summary and in section 5 |
| The wider language searches and the 47 drawn shapes were on the site but not in the paper (ChatGPT) | The wider language searches are summarised in `docs/certification.md`; the 47 shapes, their 2,688 variants, the seven of nine planted trials and the Tulu word list are in the working records only | Added to section 7 with their limits |

## Check scripts

| Finding | Change |
|---|---|
| `check_positions.py` dropped unreadable cells before checking and read a number above 64 as a letter (Gemini) | A listed unreadable cell must be a pick of its strand; a number above 64 is unreadable. 601 of 601 still pass. The fourth check showed the first version of this test was too loose, and it was tightened (`verify_20261204d_response.md`) |
| `check_cards.py` and `check_ch20_demo.py` rewrote the files they check (both) | They write nothing unless run with `--write`, and fail if the files on disk differ from the checked result |
| `check_cards.py` did not check the verse records a card names (Gemini) | Each must be a record of `site/data/verses_*.json`, in reading order |
| `check_ch20_demo.py` did not tie the columns to the table rows (ChatGPT) | Rule, direction and cells are checked against the row |

## Site, README and download

| Finding | Change |
|---|---|
| "More than 600 passages from other books": three of the 601 have no book identified (ChatGPT) | "About 600" in running text; the counts 601, 598 and 3 in the README and `llms.txt` (and, after the fourth check, in the zip) |
| Rows with no book identified showed the label twice and a stray verse number (Gemini) | One grey tag; these rows carry no verse reference |
| A stretch with no source found showed its number of cells as its number of letters (Gemini) | The number of letters |
| The home page named only "Yellappa Shastri and his colleagues"; the footer said earlier work was used for "validating our output" (Gemini) | The home page names Yellappa Shastri, Srikantaiah and Ananthasubba Rao. The footer says the work rests on theirs and on the copyist of chapters 34 to 59, and thanks S. Srikanta Sastri and T. V. Venkatachala Sastry |
| Structured data gave the author and three languages as fact (ChatGPT) | Author removed; language Kannada |
| "64 sounds of Kannada" (Gemini) | "a Jain list of 64 sounds: 27 vowels, 33 consonants and 4 signs" |
| "39 of 43 neighbouring pairs of chapters" (Gemini) | "of the 43 neighbouring pairs of chapters that are read in blocks" |
| The date page: no credit for the spelling and two-queens arguments; Gommaṭa stated without its limit; the 1951 notice is known from a 2007 reprint; the heading said the poem "says the ninth century" (both) | Credit to T. V. Venkatachala Sastry; the earlier use as a title of Cāmuṇḍarāya and "not proved" are stated; the reprint is stated; the heading says the poem names a ninth-century king |
| Languages and shapes on the site lacked the paper's limits (both) | The page says weaker text could have been missed, and that planted texts were found in seven of nine shape trials |
| Empty English drafts were shown under a "Rough machine translation" tag; pages said every verse has English (both) | The 29 verses show "No English draft yet"; the pages say almost every verse |
| Chapter summaries are machine-made and unchecked (ChatGPT) | Said on the chapter list and on each chapter page |
| The play page called a high score "reads as Kannada" (ChatGPT) | "This scores above all 200 shuffles" |
| The menu did not mark the current page on `chapter-N.html` (Gemini) | Fixed |
| `site/data/chapters.json` carried four unused, stale fields (Gemini) | Removed |
| README: 69 rows "with no verse reference"; chapters 1–8 grids said to be read from the archive scans; the five Śrutāvatāra verses not marked as left out of the 601 (Gemini) | 66 and 3; chapters 1–8 from the printed number sheets, as the paper says; the exclusion is stated |
| The zip's README: all rows said to have English and a book (both) | Counts given; credit to the earlier readers and the sources of the grids added |
| The home page showed a player for part 2 of the film, which is not public yet (own check) | Marked "coming soon" until the film is public; the page descriptions that still said "both videos" were corrected after the fourth check |
| Video date and length in the structured data could not be checked offline (ChatGPT) | Checked against the public video page: 16 min 58 s, uploaded 28 October 2026 Indian time |

A fourth check followed these corrections: `verify_20261204d_chatgpt.md`, `verify_20261204d_gemini.md` and `verify_20261204d_response.md`.

## Not changed

- Titles and running text say "about 600 passages" and not "601 candidate passages"; the exact counts and the tags for rows without a verse or a book are on the hidden-texts page.
- The 942-text library of the whole-book search is still not in the repository, so the source text of those passages cannot be re-searched from it.
- The language of the grid letters, the reading of the marked letters and the dating arguments rest on the research files named in the paper, not on the passage table alone.

## Checks to run

```bash
python3 scripts/build_hidden_passages.py   # 601 rows from the inputs in data/build_inputs
python3 scripts/check_positions.py         # every cell at its stated position
python3 scripts/check_identity.py          # letters and identity from the cells; overlap counts
python3 scripts/check_cards.py             # the 68 letter-by-letter cards (writes nothing without --write)
python3 scripts/check_ch20_demo.py         # the chapter 20 demonstration (writes nothing without --write)
python3 scripts/build_untraced.py          # the 47 stretches with no source found
python3 -m unittest
```
