# Siribhūvalaya — the numbers, the letters, the hidden texts

The Siribhūvalaya is a Kannada Jain poem attributed to Ācārya Kumudendu, written entirely in numbers from 1 to 64,
set in grids of 27 × 27. The way to read it, and the text of chapters 1 to 33, are the work of Yellappa Shastri, Karlamangalam Srikantaiah and
K. Ananthasubba Rao. This repository holds a digital reading of the whole poem built on theirs, made with AI models:
every grid, its reading order, every verse in letters (20,611 of the 20,640 with a first machine English draft), and
601 passages spelled by letters at fixed places in its lines: 598 matched to 32 other works and sources, three with no
book identified (`site/data/hidden_passages.json`).

Website and film: [siribhoovalaya.com](https://siribhoovalaya.com) · Paper (Zenodo, latest version): [doi:10.5281/zenodo.24250245](https://doi.org/10.5281/zenodo.24250245); this version: [doi:10.5281/zenodo.24842635](https://doi.org/10.5281/zenodo.24842635)

Want to work on it? [docs/OPEN_PROBLEMS.md](docs/OPEN_PROBLEMS.md) lists what is unsolved and what has already been tried. To cite: see [CITATION.cff](CITATION.cff).

## Data (`data/`)

The same tables are on [Kaggle](https://www.kaggle.com/datasets/spinynorman/siribhoovalaya-grids-verses-and-hidden-passages) (with a [starter notebook](https://www.kaggle.com/code/spinynorman/read-a-siribhoovalaya-verse-from-its-number-grids)) and [Hugging Face](https://huggingface.co/datasets/xrahul16/siribhoovalaya).

| File | What it holds |
|---|---|
| `grids.csv` | Every number grid: one row per grid row (27 numbers), 1,268 pages, 59 chapters. `?` marks a cell that could not be read (about 4 in 1,000); six cells hold a number above 64 and are treated as unread. |
| `order.csv` | The reading rank of every cell, in the same layout as `grids.csv` (0 = read first in the chapter). |
| `verses.csv` | Each verse as a run of reading ranks (`first_rank` to `last_rank`), with `kind` (long or short). 20,640 verses and lines. |
| `symbols.csv` | The sound of each number: 27 vowels, 33 consonants and 4 sounds that follow a vowel. |
| `siribhuvalaya.csv` | Every verse in Kannada letters, in Roman letters split into words, and a machine English draft (not checked by a reader; 29 verses have none). |
| `hidden_passages.csv` | All 601 hidden passages: chapter, letter position, direction, source and verse, the source letters beside the grid letters, the share of grid letters that match, and the grid cell of every letter. `reference_status` marks the 66 rows with no verse reference and the 3 with no book identified. Rebuilt from `data/build_inputs/` by `scripts/build_hidden_passages.py` (which writes `site/data/hidden_passages.json`) and then `scripts/build_data_zip.py` (which writes this CSV from it). |
| `untraced_stretches.csv` | 47 stretches at the same letter positions that pass a repetition test but match no book we have: chapter, position, grid letters, cells, and the share already inside listed passages. Not among the 601; some may be chance. Written by `scripts/build_untraced.py`. |
| `hidden_texts.csv` | 68 passages spelled by one letter from each verse (64 distinct verses: 34 of the Bhagavad Gītā, 25 from Jain texts, 5 headed Śrutāvatāra), with the rule, the grid letters beside the source letters, and the scores. 67 pass all four checks; the five Śrutāvatāra verses are weak (64 % against the noisy print). The paper leaves that text out of the 601 passages: it is most likely the 2007 editors' own reading of this strand, not an outside work. |

`docs/PAPER.md` is the paper: what we observed, how, and where we may be wrong. `docs/checks/verify_20261204_*.md`, `verify_20261204b_*.md`, `verify_20261204c_*.md`, `verify_20261204d_*.md`, `verify_20261204e_*.md`, `verify_20261204f_*.md` and `verify_20261204g_*.md` are seven rounds of adversarial checks of the paper, the data and the site, by ChatGPT and Gemini, each with what was changed in response. `scripts/check_positions.py`, `check_identity.py`, `check_cards.py` and `check_ch20_demo.py` re-check the passage table and the site's examples against the grids; `scripts/check_the_checks.py` alters the data in 31 ways and confirms that each check then fails. `docs/certification.md` says what was confirmed and how; `docs/checks/` holds the independent audits that rebuilt
every hidden text from the raw numbers and tested it against 1,000 shuffles and 1,000 decoy verses.

## Tools (`siritools/`, Python 3.9+, standard library only)

```bash
python -m siritools read 15 --verse 1                 # a verse rebuilt from the numbers, with the cell of each letter
python -m siritools route 15 1 --route spiral-in --square 1      # read a page or square along a shape
python -m siritools walk 15                           # recover a chapter's walk and key from the raw numbers
python -m siritools column 32 --group long --pos E1   # last letter of every long verse of chapter 32, read down
python -m siritools align --passage 0 --shuffles 200 --decoys    # score a column against a known text, shuffles, decoys
python -m siritools search "ಜಿನೇನ್ದ್ರ"                  # a Kannada or Roman string in every chapter and column rule
python -m siritools audit                             # rebuild all 68 hidden passages and re-score them
python -m siritools soundmap                          # the 1-64 sound table against shuffled tables
python scripts/search_null.py                         # the whole Gītā search on real vs 20 shuffled copies (~30 min)
python -m unittest                                    # run the tests
```

Every command takes `--json`. `docs/TOOLS.md` has a worked example of each, with real output, and describes the
modules for use from Python. The alignment is a plain one for exploring; the certified figures come from the audits in
`docs/checks/`.

## Sources

- The printed edition of chapters 1-8: the grids of chapters 1-8 in `data/grids.csv` come from its number sheets.
- National Archives of India, Abhilekh Patal, Accession 507: item NAIDLB00002349 (chapters 1-20), item NAIDLB00002350
  (chapters 21-40) and item NAIDLB00002351 (chapters 41-59). The grids of chapters 9-59 are transcribed from these papers.

## How the reading works

Most pages are nine squares of 9 × 9. Inside each square the numbers are read along the walk that builds a magic
square: start in the middle of the top row, go up and to the right, come back in from the opposite edge, and step
down when the next cell is already read. The nine squares are read in an order that changes from chapter to chapter
(the chapter's key). Each number is one of the 64 sounds, in the traditional order: vowels, then consonants, then
the four sounds that follow a vowel.

## Help

The English is a first draft and is weakest in the last chapters. If you read Old Kannada, please
[suggest a correction](../../issues/new?template=correction.yml). Found another reading shape or hidden text?
[Tell us](../../issues/new?template=finding.yml).

## Licence

Data and documents: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — please credit siribhoovalaya.com.
Code: MIT.
