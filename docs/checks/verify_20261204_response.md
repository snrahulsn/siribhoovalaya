# Adversarial check of the paper, 4 December 2026: what was changed

This is the first of two checks made that day. Counts in it are those of that time; `verify_20261204b_response.md` gives the second check and the present counts.

Two language models, ChatGPT and Gemini, were each asked to check every factual sentence and number of `docs/PAPER.md` against the grids, the passage table and the source pages, working separately and writing their own code. Their reports are `verify_20261204_chatgpt.md` and `verify_20261204_gemini.md`. They describe the paper and data as they stood before the corrections below; file paths in them refer to the research workspace, most of which is not in this repository. Each finding was re-checked against the data before anything was changed.

| Finding (both reports unless noted) | Checked | Change |
|---|---|---|
| Five passages in chapters 55–57 labelled Śrīcandra, *Vairāgya-maṇimālā*, are verses 25–31 of Amitagati's *Dvātriṃśatikā* (1918 volume pp. 145–146; Śrīcandra begins p. 147) | Confirmed on the page text | Relabelled; the Śrīcandra dating argument is withdrawn from the paper and the site |
| Chapter 27 passage is *Pātrakesari-stotra* v. 50, not Vādirāja; chapter 58 passage is Padmasiṃha's *Jñānasāra* | Confirmed | Relabelled |
| The match score divided by the source length when the source excerpt was shorter, not by the grid letters as the paper says | Confirmed in the build script | Score now always the share of grid letters; 123 passages are below 75 % and 17 below 65 % |
| One passage labelled Gītā is a verse of the *Mahāsubhāṣita-saṃgraha* | Confirmed | Relabelled |
| "Twelve passages skip one to four units" is wrong | Recounted: 74 passages pass over unreadable cells only; two language-test passages had skipped readable vowels | Paper corrected; the two passages re-read with every cell. Gītā 13.23 stands at 64 %; Gītā 14.18 falls under 60 % and is removed |
| Six whole-book-search rows listed two chapters but gave cells for one | Confirmed. Three of them hold the verse in both chapters | Each chapter placement is its own row with its own cells |
| A quarter-verse row in chapter 38 is the main poem read in order for half its length (Gemini) | Confirmed | Removed; the density rule now also runs on every 20-cell window |
| One passage was the same grid letters matched twice, in a hymn and in its anthology reprint (Gemini) | Confirmed | Counted once |
| The decoy ratio of about 480 compared ten decoys with a seven-text subset, not the whole library (Gemini) | Confirmed in the rebuild report | Paper now gives 24.5 against 183 windows per million for the full library, and names the subset |
| *Dhavalā* rows: six *Tiloyapaṇṇattī* footnote verses, five from one hymn, one unattributed verse, not seven and five (Gemini) | Confirmed in the passage table | Paper corrected |
| *Siddhabhakti* label covered other hymns; the Madhva label is a common prayer verse (Gemini) | Confirmed | Relabelled |
| Position labels said "two letters" where the rule takes two sounds (Gemini) | Confirmed | Labels corrected |
| Chapter 9 "lines 144–148" are verse numbers; Sumanājī is not in chapter 7 (Gemini) | Confirmed | Locators corrected |
| 589 Old Kannada entries should be 587; Ardhamāgadhī was tested against six texts, not one | Confirmed in the search metadata | Corrected |
| The 600-row table could not be rebuilt from the repository | Confirmed | Inputs added in `data/build_inputs/`; `scripts/build_hidden_passages.py` now runs from the repository alone. The 942-text search library is still not included |
| Passages from the whole-book search had no verse reference | — | Gītā rows now carry verse numbers located in the GRETIL text; the 69 rows still without a reference are marked in the data and on the site |

Not changed: an edit-distance score would rate 59 passages below 60 % (Gemini); the paper keeps one stated score, the share of grid letters that align with the source. The date conclusion was already conditional and is now worded so that the sixteenth-century reading depends on the two queens' names.

After these changes the table again holds 600 passages: 505 from the first search and the language test, 95 from the whole-book search.
