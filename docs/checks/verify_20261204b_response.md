# Second adversarial check of the paper and the site, 4 December 2026: what was changed

ChatGPT and Gemini were each asked again to check every factual sentence and number of `docs/PAPER.md`, the passage table and every page of the site against the grids and the source files, working separately and writing their own code. Their reports are `verify_20261204b_chatgpt.md` and `verify_20261204b_gemini.md`. They describe the paper, data and site as they stood before the corrections below. File paths in them that start with `siri-solver/` or `research/` are working folders that are not in this repository.

Both reports found that all 601 grid readings rebuild from their listed cells. That alone does not authenticate a source label. Gemini located all 48 source excerpts of its sample in the source files, with spelling differences. ChatGPT found 40 of its 50 as exact strings; the other ten were then located in the named source files by their runs of eight letters (62 % to 100 % of the runs present; the stored excerpts are spelled by the search's own rules). The source library is not in this repository, so this last check cannot be repeated from it.

## Passage table

| Finding | Checked | Change |
|---|---|---|
| 24 rows of the whole-book search do not sit at their stated position (ChatGPT) | The whole-book search cuts a letter differently from the first search: a consonant cluster stays with its vowel. Under that division all rows pass. Gemini's own check also passes 601 of 601 | Paper section 2 now states both ways of cutting a letter. `scripts/check_positions.py` rebuilds every strand from the published files and checks all 601 rows |
| 51 or 52 Gītā excerpts run into a neighbouring verse that the address does not name (both) | Confirmed | The address now names every verse the excerpt touches; 56 addresses changed, no other field. Stated in section 2 |
| The chapter 29 passage of Gītā 14.18 is under 60 % on that verse alone (both) | Confirmed: 59.6 % on 14.18, 61.8 % with the end of 14.17 | Listed as 14.17–18. The third candidate, 17.3–4 at 57 %, is now named in the paper as not counted |
| 110 and 15 passages below 75 % and 65 % are counts of rounded scores (Gemini) | Confirmed: 112 and 17 unrounded | Paper corrected; `scripts/check_identity.py` prints the counts |
| An edit-distance score puts more passages below 60 % (Gemini) | Recomputed against the best-fitting stretch of the source: 14 passages, lowest 48.5 % | Stated in section 2, with the script |
| Seven rows of the whole-book search continue a first-search row of the same Gītā verse on the same strand; 21 pairs of rows share half or more of their cells (Gemini) | Confirmed: 103 pairs share a cell, 21 share half or more of the shorter row, 33,729 listed cells are 32,432 distinct cells | All rows are kept and the overlap is stated in the abstract and in section 2 with these numbers |
| The letter-by-letter cards showed a match count that differed from the lit tiles in 42 of 68 cards (Gemini) | Confirmed | `scripts/check_cards.py` checks every card letter against the grid and lights a pair only when the two letters are equal. Every card's count now equals the audited count in `data/hidden_texts.csv`; six cards were laid out again to reach it |
| A card could sit under a row that names another book | Confirmed for two cards | A card is attached only to a row of the same book; 66 of 68 are attached. The two others are not shown |
| The chapter 20 demonstration on the site was not checked against the table (ChatGPT) | — | `scripts/check_ch20_demo.py` checks its letters against the grid and its three columns against the table rows |

## Paper

| Finding | Checked | Change |
|---|---|---|
| Pages 145–146 and 147 of the 1918 volume are scan numbers; nine passages, not seven, were first labelled only by that volume (Gemini) | Confirmed on the page text: printed pages 136–137 and 138; two more passages in chapter 26 are *Pātrakesari-stotra* verse 43 | Corrected |
| Chapter 8, verse 250 does not name Amoghavarṣa; the author is named elsewhere (Gemini) | Confirmed in the verse file | Locators corrected and the numbering stated; the Gommaṭa locators now use the same verse numbers |
| "4–229 coded cells" after the last verse: one of the 229 is unreadable (Gemini) | Confirmed | Corrected |
| The fourth-from-last position also has one *Tiloyapaṇṇattī* passage in chapter 43 (Gemini) | Confirmed | Added |
| 11,822 windows per million for the subset of real sources (Gemini) | The saved control file gives 3,916 windows in 330,909 letters, 11,834 per million | Corrected to the saved file |
| "Prakrit in the first letters, Sanskrit in the line ends" is a language claim the table does not test (ChatGPT) | The table gives the source of each passage, not the language of the grid letters | Abstract now says the language is that of the source work |
| "No mention before 1950" reads as proof of absence (both) | — | Heading and site now say no mention was found |
| Stretches that pass the repetition test but match no book were not published (user request) | 70 windows merge into 52 regions; 47 remain after leaving out those mostly covered by listed passages | Published in `data/untraced_stretches.csv` and on the site under "No source found"; not among the 601 |

## Site

| Finding | Change |
|---|---|
| Title and metadata gave the author as fact (both) | "attributed to Ācārya Kumudendu" |
| "We used AI to turn all 59 chapters back into Kannada" hides the earlier readers (both) | `llms.txt` credits Yellappa Shastri, Srikantaiah and Ananthasubba Rao. The home page named only Yellappa Shastri "and his colleagues" until the third check (`verify_20261204c_response.md`) |
| "Every verse has an English draft": 29 of 20,640 have none (both) | The help page gives 20,611. The README, the chapter list, the chapter pages and the zip were corrected only after the third check |
| The reading page: "252 of 263" verse numbers in sequence cannot be recomputed from the published data; the AI that found the keys had been given hints (both) | The sentence on verse numbers is removed. The page now says what `python -m siritools walk 15` shows: a program given only the numbers of chapter 15 finds the same walk and key. The key rule is given with its count, 39 of 43 neighbouring pairs |
| The example 28 · 3 for *kā* uses the long-drawn vowel (Gemini) | 28 · 2 |
| "One page, five texts": the stretch covers three pages and one column reads upward (Gemini) | Reworded |
| "Matched letter by letter against printed editions" (both) | Reworded: the text of the source and the share of letters that match |
| Languages: Tulu had only a word list; "full libraries of each" (both) | Reworded with the size of the search and the two languages that had planted tests |
| Shapes: "dozens of shapes", "only the wheel" (Gemini) | Reworded; 47 shapes and 2,688 routes |
| Spelling: "about equally" (both) | "both kinds of spelling, from the first chapter to the last" |
| Queens: the poem does not call them queens of Bharata; not all older lives were searched (both) | Reworded |
| "The poem's own route beats them all": true on the first page of 47 of 59 chapters (Gemini) | Reworded; the page states that a short stretch can score high by chance |
| A correction "goes into the download automatically": the zip is not rebuilt by the workflow (Gemini) | "goes into the site automatically" |
| Size of the zip in the menu (Gemini) | Corrected |
| Rows with no verse reference or no book were not marked (user request) | A grey tag on each such row, a filter, and counts at the top of the page: 66 rows with the verse not located, 3 with the book not identified |

## Not changed

- The film's title in the page metadata says "9th-Century"; it is the title of the published film.
- One card that is not shown on the site keeps the source text as the source page prints it, with a break inside one word.
- The 942-text library of the whole-book search is still not in the repository.

A third check followed these corrections: `verify_20261204c_chatgpt.md`, `verify_20261204c_gemini.md` and `verify_20261204c_response.md`.

## Checks to run

```bash
python3 scripts/build_hidden_passages.py   # 601 rows from the inputs in data/build_inputs
python3 scripts/check_positions.py         # every cell at its stated position
python3 scripts/check_identity.py          # letters and identity from the cells; overlap counts
python3 scripts/check_cards.py             # the 68 letter-by-letter cards
python3 scripts/check_ch20_demo.py         # the chapter 20 demonstration
python3 scripts/build_untraced.py          # the 47 stretches with no source found
```
