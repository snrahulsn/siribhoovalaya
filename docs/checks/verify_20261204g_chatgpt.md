# Adversarial verification — 4 December 2026, round 8

I copied the repository with the exclusions required by `BRIEF.md`, ran the commands in that copy, checked claims against the CSV/JSON and reading-order data with separate Python code, and compared the copy to the original. No repository file was edited.

## 1. Builds, checks, and file parity — CONFIRMED

All commands exited 0. Their **last output lines** were:

| Command | Last line |
|---|---|
| `python3 scripts/build_hidden_passages.py` | `['Amitagati, Sāmāyikapāṭha', 'Anagāradharmāmṛta', 'Bhagavad Gītā', 'Caityabhakti', 'Dhavalā edition (quoted verses)', 'Jinasahasranāma', 'Kalyāṇamandira', 'Kasāyapāhuḍa', 'Mahābhārata (opening verse)', 'Mahāsubhāṣita-saṃgraha (anthology)', 'Nirvāṇabhakti', 'Nirvāṇakāṇḍa', 'Niyamasāra', 'Nārāyaṇa hymn', 'Nītisāra', 'Oṃkāra verse (oṃkāraṃ bindusaṃyuktaṃ)', 'Padmanandi-pañcaviṃśati', 'Padmasiṃha, Jñānasāra', 'Pātrakesari-stotra', 'Samayasāra', 'Samaṇasuttaṃ', 'Samādhibhakti', 'Siddhabhakti', 'Tiloyapaṇṇatti', 'Uttarapurāṇa', 'Vaiṣṇava prayer verse (smṛte sakala-kalyāṇa)', 'Vimal Bhakti Saṅgrah', 'Vīrabhakti', 'Ācāryabhakti', 'Ādipurāṇa (Jinasahasranāma)', 'Śāntibhakti', 'Ṛṣimaṇḍala']` |
| `python3 scripts/check_positions.py` | `601 of 601 rows pass` |
| `python3 scripts/check_identity.py` | `0 failures` |
| `python3 scripts/check_cards.py` | `68 cards; 3552 grid letters checked; 0 failures; 0 marks or counts reset; 0 cards laid out again; 0 rows of data/hidden_texts.csv rewritten` |
| `python3 scripts/check_ch20_demo.py` | `46 verse records; 0 failures []` |
| `python3 scripts/check_the_checks.py` | `26 altered files tried; 0 accepted` |
| `python3 scripts/build_untraced.py` | `47 stretches; 12335 letters; 7 in the second-letter Kannada layer; 7 pass two language checks` |
| `python3 scripts/build_data_zip.py`, first run | Exact `ZIP` line below |
| `python3 scripts/build_data_zip.py`, second run | Exact same `ZIP` line below |
| `python3 -m unittest` | `OK` |
| `python3 -m siritools walk 15` | `key stored  5 6 7 / 1 4 8 / 3 2 9   match: True` |

`ZIP` (last line from **each** zip run):

```text
3363153 ['siribhuvalaya/PAPER.pdf', 'siribhuvalaya/README.txt', 'siribhuvalaya/certification.md', 'siribhuvalaya/checks/audit_round1.md', 'siribhuvalaya/checks/audit_round2.md', 'siribhuvalaya/checks/audit_round3.json', 'siribhuvalaya/checks/audit_round3.md', 'siribhuvalaya/checks/decoys_jain_texts.json', 'siribhuvalaya/checks/verify_20261204_chatgpt.md', 'siribhuvalaya/checks/verify_20261204_gemini.md', 'siribhuvalaya/checks/verify_20261204_response.md', 'siribhuvalaya/checks/verify_20261204b_chatgpt.md', 'siribhuvalaya/checks/verify_20261204b_gemini.md', 'siribhuvalaya/checks/verify_20261204b_response.md', 'siribhuvalaya/checks/verify_20261204c_chatgpt.md', 'siribhuvalaya/checks/verify_20261204c_gemini.md', 'siribhuvalaya/checks/verify_20261204c_response.md', 'siribhuvalaya/checks/verify_20261204d_chatgpt.md', 'siribhuvalaya/checks/verify_20261204d_gemini.md', 'siribhuvalaya/checks/verify_20261204d_response.md', 'siribhuvalaya/checks/verify_20261204e_chatgpt.md', 'siribhuvalaya/checks/verify_20261204e_gemini.md', 'siribhuvalaya/checks/verify_20261204e_response.md', 'siribhuvalaya/checks/verify_20261204f_chatgpt.md', 'siribhuvalaya/checks/verify_20261204f_gemini.md', 'siribhuvalaya/checks/verify_20261204f_response.md', 'siribhuvalaya/grids.csv', 'siribhuvalaya/hidden_passages.csv', 'siribhuvalaya/siribhuvalaya.csv', 'siribhuvalaya/untraced_stretches.csv']
```

Both zip runs yielded SHA-256 `990d220c5b1a67d2422d7369aaeb85339e94cac765a3721901559513d520c782`. The archive has 30 members; all 29 with repository counterparts match those counterparts byte for byte. The remaining member is the generated `README.txt`. After all commands and restored mutation probes, `diff -r` against the original, excluding `.git`, `chapter-*.html`, and `__pycache__`, found **zero differences**.

## 2. Corrected sentences — CONFIRMED

**a. README rebuild.** `README.md:21` correctly says `scripts/build_hidden_passages.py` writes the JSON and `scripts/build_data_zip.py` writes the CSV from it. The actual writes are at `scripts/build_hidden_passages.py:232` and `scripts/build_data_zip.py:6–12`. The CSV has 601 rows and its `reference_status` values are 532 “verse given,” 66 “no verse reference,” and 3 “no book identified.”

**b. Block walk.** `site/read.html:76` agrees with `siritools/find.py:36–56` and `data/order.csv`. Independently starting at zero-based `(0,4)`, stepping `(-1,+1)` with wrap, and stepping `(+1,0)` when the diagonal target was read produced 81 unique cells. That path exactly matched the stored 81 consecutive ranks in **all 9,396 blocks on 1,044 pages of 50 block chapters**, with zero mismatches. The other 9 chapters have 224 whole-page grids. Chapter 15's key from the order data is `5 6 7 / 1 4 8 / 3 2 9`, as printed, and its demo path begins `(9,4), (17,5), (16,6)` in zero-based whole-page coordinates (`site/data/ch15_page1.json`).

**c. Home page.** All hidden-passage claims at `site/index.html:6,9,12,86,107` agree with `site/data/hidden_passages.json`: 601 passages (reasonably “about 600”), 598 with a named source and 3 with `book == "Other"`. “All but three matched to a known work” and “nearly all matched to known works” describe those counts accurately.

**d. Hidden-texts page.** `site/texts.html:6,9,12,15,160,174–185,318–332,408–413` agrees with the data: 601 rows, 58 represented chapters (chapter 3 absent), and exactly **22** “two sounds” rows. The other 579 rows take one letter. There are 66 named-source rows with no verse location, rendered “Verse not located”; 3 rows with `book == "Other"`, rendered “Book not identified”; and 47 separate rows in both `site/data/untraced_stretches.json` and `data/untraced_stretches.csv`, rendered “No source found.” Those 47 are not included in the 601.

## 3. Validator alterations — CONFIRMED

The five holes named in round 7 are now rejected. `scripts/check_the_checks.py:16,20,22,37,41–54` applies each change to a copied JSON file, runs the relevant checker, and restores the original bytes. Its 26/26 rejection result includes: empty `ch`, a cell from chapter 2 inserted into a chapter 1 row (`check_positions.py`); a removed card and a colon added to a stored verse letter (`check_cards.py`); and a changed chapter-20 column direction (`check_ch20_demo.py`). The baseline files pass the checkers before alteration.

I also made six **new** one-field alterations, ran the indicated checker, and restored each file byte for byte. All six were **accepted**:

| Alteration | Checker accepting it |
|---|---|
| Change passage 1's `book` to “Invented work” | `check_positions.py` |
| Change passage 1's `loc` to `v. 9999` | `check_identity.py` |
| Flip passage 1's `new` flag | `check_positions.py` |
| Append `zzzz` to passage 1's source `text` | `check_identity.py` |
| Replace card 1's `source_text` with “Invented source verse” | `check_cards.py` |
| Replace lane 1's English `en` with “Invented translation” | `check_ch20_demo.py` |

These are validator limits concerning source metadata and presentation text. They do **not** establish an error in the unchanged published data. In particular, `check_identity.py:24–27,51–57` checks the best matching stretch and recomputed identity; it does not authenticate a source excerpt against an external edition.

## 4. Response and round count — CONFIRMED

`docs/checks/verify_20261204f_response.md:5–15` accurately states the four corrections and the five closed holes. Its 21-trial and 27-member archive counts describe the **earlier** round; the current script has 26 trials and the current archive has 30 members after the round-f files were included. The six `verify_20261204{,b,c,d,e,f}_response.md` files and corresponding ChatGPT/Gemini reports exist, so “six rounds” at `README.md:25` is correct. I found no false claim in the response.

## 5. Final paper and site read — CONFIRMED

I re-read `docs/PAPER.md` abstract and sections 2, 4A, 5 and 7, plus `site/index.html`, `texts.html`, `read.html`, `date.html`, `chapters.html`, `help.html`, `play.html`, `llms.txt` and the `layout.js` footer. I found no sentence demonstrably false and no number contradicted by the data. Independent spot counts support the main numerical claims: `data/grids.csv` has 1,268 pages, 924,372 cells, 3,669 unreadable tokens and 6 values above 64; `data/build_inputs/lines_best.json` has 17,110 later-divided lines; `data/verses.csv` and the site verse JSON have 20,640 records across 59 chapters; 29 lack a translation and 20,611 have one. The passage JSON has 113 first-letter-of-long-verse rows, including the source counts named in the paper, and 47 separate untraced stretches. `site/play.html:348–350` actually runs 200 shuffles, and its 58 dictionary shards contain 114,365 word lines, matching `site/play.html:136`. The archive is 3,363,153 bytes, consistent with the footer's 3.4 MB label (`site/layout.js:6`).

The historical dating and authorship discussion is presented as qualified evidence in `docs/PAPER.md:112–128` and `site/date.html:61–70`; the repository data do not contradict those qualifications. The paper distinguishes the 17,122 original line records from its 17,110 later line division (`docs/PAPER.md:29`), so those two totals are not a conflict.

## Minor

The six fresh alterations above demonstrate unvalidated metadata and display fields. None revealed wrong published data. No other minor factual issue found.

VERDICT: NO BLOCKING ISSUES
