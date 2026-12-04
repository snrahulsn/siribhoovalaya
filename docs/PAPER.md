# Reading the Siribhūvalaya by machine: observations, methods, and an invitation to check them

Rahul Natarajan, independent researcher

4 December 2026. Not peer reviewed. Replaces the version of 15 November 2026.

---

## Abstract

The *Siribhūvalaya* is a Kannada Jain poem written in numbers: 1,268 surviving grids of 27 × 27 cells, each number standing for one of 64 sounds. Read in the known order, the numbers give a Kannada poem. We report that the poem also carries other texts, spelled by letters at fixed positions in its lines and read down the chapter.

1. Matched against printed editions, these letters give 618 passages (about 36,000 letters) from 33 named sources, in 58 of the 59 chapters. The largest sources are the Bhagavad Gītā (214 passages), the Prakrit *Tiloyapaṇṇattī* (85), the devotional anthology *Vimal Bhakti Saṅgrah* (56), Jinasena's *Jinasahasranāma* (50, and 27 more shared with the *Ādipurāṇa*) and Indranandi's *Nītisāra* (27). Of the 618, 104 were found by a whole-book search against 942 texts.
2. Different positions carry different languages: Prakrit mostly in the first letters of long verses, Sanskrit mostly in the line ends, and a separate Kannada text following *Tiloyapaṇṇattī* book 4 in the second letters of long verses.
3. Controls: shuffled letters give no matches at the 75 % level; letters from positions that should carry nothing give about 1 % false matches at 65 %; ten unrelated books give about 480 times fewer matches; a separate program written from the rules finds the same works; 20 of 20 planted verses are found.
4. The poem claims the ninth century. Five lines of evidence point later: mixed old p- and new h- spellings; hidden passages from works later than the ninth century (Amitagati, 10th–11th century; the *Nītisāra*); the name Gommaṭa, first recorded in 1118; two queens of Bharata otherwise known from the *Bharatēśa Vaibhava* (about 1557); and two script signs that appear only from chapter 24. No mention of the poem before 1950 was found. We conclude it is not a ninth-century text, and parts of it may be later than the sixteenth century. The direction of borrowing is not proven for any single work.
5. Searches for Tamil, Telugu, Marathi, Apabhraṃśa and Ardhamāgadhī found none.
6. A machine English draft of all 17,122 lines of the main poem was compared with the printed 1953 Hindi meanings for chapters 9–14; it gives the same sense for 703 of 963 printed meanings.
7. Stretches at hidden positions with little or no known text pass a language test about twice as often as shuffled letters (63 windows against 22–35); a few are Gītā verses, most match no book we have.

All results are machine-checked only; we ask scholars to check and correct them.

## 1. The poem and its pages

The corpus has 1,268 sheets in 59 chapters, 924,372 cells in all. Each sheet is a 27 × 27 grid of 729 numbered cells, and each number stands for one of 64 sounds: 27 vowels, 33 consonants and four signs. This matches a Digambara scheme of the same shape described in Vīrasena's *Dhavalā*; the scheme dates neither this poem nor its code order.

Most chapters are read by a walk inside each of nine 9 × 9 blocks, followed by a chapter-specific block order. Nine chapters (1, 18, 19, 27, 36, 45, 50, 55, 59) use a single path across the whole page; the other 50 use blocks. In each 9 × 9 block the step numbers of the walk form a magic square, with rows, columns and diagonals summing to 369; for whole pages this holds only in the nine whole-page chapters.

The decoded text has 17,122 line records and 20,640 distinct verse labels; a line record and a verse label are different units. Editorial totals of 1,270 sheets, 56 chapters, 600,000 ślokas, 6,000 sūtras and 718 languages are claims, not counts of what survives.

Chapters 1–8 come from the editors' printed number sheets. Chapters 9–59 come from transcriptions of papers held by the National Archives of India; about 0.4 % of cells could not be read and are marked unknown, not guessed. The reading method and the text of chapters 1–33 were established and printed by Yellappa Shastri, Karlamangalam Srikantaiah and K. Ananthasubba Rao. An unnamed copyist wrote out chapters 34–59. An archive note dated 16 March 1956 reads: "Chapters 1–33 have been decoded and printed. Chapters 34–59 are not printed and appear as follows." Aruhant Mehta later published the reading path as computer code. The archival papers document the modern transmission; their age does not date the poem.

## 2. How the hidden passages are found

After converting each grid to Kannada letters, we divide the poem into verse and line units. A strand takes a stated letter position from successive units, in chapter order or in reverse. A matcher compares 40-letter windows of each strand with reference transcriptions of printed works. Each recorded passage gives the chapter, the position rule, the direction, the source and its verse address where known, the strand letters, the source letters, the identity, and the grid cell of every letter.

The first 514 passages came from searches at 65 % and 75 % identity on 40-letter windows; every retained passage has at least 30 letters and at least 60 % identity after grouping and trimming. Exact verse addresses were assigned to 502 of these 514, which touch 367 distinct source verses (Bhagavad Gītā 121, *Jinasahasranāma* 64, *Tiloyapaṇṇattī* 39, *Nītisāra* 21, Amitagati's *Bhāvanā-dvātriṃśatikā* 19, *Caityabhakti* 18, and others). Three further Gītā placements were found later.

A whole-book search then compared 927,691 strands (945 million sounds: letter positions, grid paths, cross-sheet columns and line positions) with 942 texts, at 75 % identity on 40-sound windows. It recovered 399 of the 514 known passages and found 101 further passage groups in 44 chapters, among them 30 from the Gītā. Shuffled strands gave no hit. Grid rows, spirals, rings and cross-sheet columns gave no hit. A looser search (windows of 24, 32 and 40 sounds) gave 162 more groups against 13 hits on shuffled strands, so about a dozen of these may be chance; they are not counted in the 618.

Several passages may come from the same source verse, share cells, or match a quotation carried by more than one reference volume. A source label alone does not authenticate a borrowed work. Higher identity and longer spans give stronger individual cases.

## 3. The passages

Passages by source. Some labels overlap (for example *Ādipurāṇa (Jinasahasranāma)*, and anthologies that reprint older hymns); they should not be summed as distinct works.

| Source | Passages |
|---|---:|
| Bhagavad Gītā | 214 |
| *Tiloyapaṇṇattī* | 85 |
| *Vimal Bhakti Saṅgrah* (anthology) | 56 |
| *Jinasahasranāma* | 50 |
| *Nītisāra* | 27 |
| *Ādipurāṇa (Jinasahasranāma)* | 27 |
| *Caityabhakti* | 22 |
| Amitagati, *Sāmāyikapāṭha* | 21 |
| *Nirvāṇakāṇḍa* | 17 |
| *Ṣaṭkhaṇḍāgama (Dhavalā)* | 15 |
| *Samādhibhakti* | 12 |
| *Ādipurāṇa* | 11 |
| *Tattvānuśāsana / Nītisāra* volume (1918) | 9 |
| *Śrutāvatāra* | 7 |
| *Siddhabhakti* | 7 |
| *Harivaṃśapurāṇa* | 4 |
| Jain hymn anthology | 4 |
| *Uttarapurāṇa* | 4 |
| *Śāntibhakti* | 4 |
| *Niyamasāra* | 2 |
| *Padmanandi-pañcaviṃśati* | 2 |
| *Samayasāra* | 2 |
| *Kalyāṇamandira* | 2 |
| One each: Puṣpadanta's *Mahāpurāṇa*, *Pravacanasāra*, *Samaṇasuttaṃ*, a Vaikhānasa text, *Nirvāṇabhakti*, *Bhāgavata Purāṇa*, *Mahābhārata-tātparya-nirṇaya*, *Kasāyapāhuḍa*, *Ṛṣimaṇḍala*, *Anagāradharmāmṛta* | 10 |
| Other | 4 |
| **Total** | **618** |

Passages by position.

| Position | Passages |
|---|---:|
| Last letter of a line | 253 |
| Second-to-last letter of a line | 176 |
| First letter of a long verse | 114 |
| Other positions in long verses (last, second-to-last, fourth- and fifth-from-last, first or last two letters) | 25 |
| Positions in short lines (last, last two, second-to-last, twelfth letter) | 28 |
| Positions in half- and quarter-verses | 15 |
| First letter of a line | 7 |
| **Total** | **618** |

**A grid-cell example.** In chapter 1, the first letters of the long verses match the opening of the *Tiloyapaṇṇattī* at 85 % identity over 46 letters. The strand starts `ṭavihakamsiviyalāṇi…`; the printed text starts `ṭavihakammaviyalāṇi…`. The first letter comes from sheet 1, row 6, column 16; the next from sheet 1, row 5, column 17. A reader can follow the cell list for the rest of the passage and compare each numbered cell with the letter table.

**How constrained the lines are.** In chapter 24, 413 of 436 lines carry at least one letter fixed by a matched hidden text: 97 carry one, 255 two, 61 three. In chapter 32, Gītā 12.4 runs through the last letters of about 47 consecutive long verses. As a rough guide to difficulty, of 32,812 lines of English poetry and drama, none fits the worked example's three fixed letters (first, second-to-last, last), and about 1 line in 3,889 fits a random triple by chance; in Kannada poetry (Kumāravyāsa, Pampa), three fixed letters fit about 1 line in 9,000. These figures treat positions as independent and measure chance, not effort.

## 4. The letter layers

**A. First letters of long verses** (a verse is long at 30 or more letters). Mostly Prakrit: the *Tiloyapaṇṇattī*, *Nirvāṇakāṇḍa* material and smaller Kundakunda passages. Some matches to *Dhavalā* volumes are older verses quoted there: seven of the first twelve *Dhavalā* passages match footnotes quoting the *Tiloyapaṇṇattī*. Chapter 17 has an unresolved opening-letter anomaly.

**B. Line endings.** The last or second-to-last letter of each line, read down or up. Mostly Sanskrit, chiefly in chapters 14–59: the Gītā, the *Nītisāra*, the *Jinasahasranāma* and *Ādipurāṇa*, Amitagati and devotional hymns. Passages run across chapter breaks, but jumps between source passages show that the result is not a continuous copy of any one work. The *Vimal Bhakti Saṅgrah* is an anthology of Prakrit and Sanskrit hymns with Hindi material; a match to it does not identify an original author or date.

**C. Marked letters.** The early printed edition marks letters inside verses. Their positions cluster near the twenty-seventh letter but vary by verse. Read in order, the marked letters give a Digambara invocation for scripture reading in the early chapters (aligned in detail for chapters 1–8, probably through chapter 10). This is a marked, variable-position rule, not a fixed twenty-seventh-letter rule.

**D–F. Smaller positions.** The fourth-from-last letter of long verses gives a small *Nītisāra* group in chapters 26–27, with one more in chapter 43. The fifth-from-last letter, read upward, gives a passage headed *Śrutāvatāra* in a later edition's appendix, across chapters 47–49; its attribution is unverified. Short-line positions give a few *Jinasahasranāma*, *Caityabhakti* and *Sāmāyikapāṭha* passages in chapters 43, 45, 49 and 55.

**G. Second letters of long verses.** A Kannada text in chapters 20–59. Chapters 24–32 describe Jina emblems; chapters 33–40 follow the ordered list of Jinas and their kevala trees found in *Tiloyapaṇṇattī* book 4; chapters 41–42 continue with the aśoka tree; later chapters turn to ascetics and conduct. The comparison is partly thematic, with uncertain readings and differences in tree names. It shows an ordered Kannada layer, not a word-for-word Kannada copy of the Prakrit source.

**Leftover stretches.** Of the windows at hidden positions with little or no known text, 63 pass a language-independent repetition test, against 22–35 for shuffled letters over six seeds. Three are Gītā verses not found by the matcher: 13.23 (chapter 27), 17.4 and 14.18 (chapter 29). A separate word test passed 112 of 14,967 unmatched windows, against 19 for shuffles. The best reads as Sanskrit about the Gītā itself (chapter 22, last letters: *cidānandaghane kṛṣṇenoktā svamukhato 'rjunaṃ vedatrayī…*, "told by Kṛṣṇa from his own mouth to Arjuna"). After the Mahābhārata opening verse in chapter 36 comes a Sanskrit worship list with the refrain *yaje*. No source was found for either. The test finds only 22–42 % of known real text at these lengths, so stretches that fail it are not shown to be noise.

## 5. Controls

Shuffling each strand gives a basic null: the high-identity windows did not recur in shuffled copies. A fairer null takes real letters from line positions 5–8, where no text was predicted. Among 472 such strands there was no match at 75 %, about one at 70 %, and an estimated 1 % false rate at 65 %.

A decoy search against ten other works (about 3.06 million letters) found 24.5 windows per million letters, against 11,822 per million in the real-source library. Shared quotations explain some decoy hits. An independent program written from the rules found the main named works. Blind audits of 100 random passages found none wholly absent, though some were partial. A planted-passage test recovered 20 of 20 altered passages. A rebuild from the grids regenerated 465 of 476 earlier passages exactly, and 15,317 of 15,327 of their cells. These controls test extraction and matching, not the historical identity of every source label.

Language models trained on 942 texts separate most languages from one another (AUC 0.78–1.00), but tell real lines from shuffled lines only at chance (AUC 0.50–0.53). They cannot by themselves show that an unknown string is meaningful text.

## 6. Date

The poem presents itself as a work of the ninth century, by Ācārya Kumudendu, teacher of the Rāṣṭrakūṭa king Amoghavarṣa. Five lines of evidence point later.

1. **Spelling.** Native words appear in both old p- and new h- forms (Pampa, in 941, writes *posa*; later Kannada writes *hosa*): 369 old and 374 new over 20 word pairs, with no step at chapter 24. A ninth-century text should use the old forms. The number code also has no distinct letters for old Kannada ḻ and ṟ. Later copying or deliberate archaism could affect this; the comparison cannot tell a sixteenth-century writer from a skilled modern one.
2. **Hidden works.** Amitagati's *Bhāvanā-dvātriṃśatikā* is by Amitagati I (about 943) or Amitagati II (993–1016); either is after the ninth century. The printed *Nītisāra* names a later teacher at verse 70: Nemicandra (about 980) in the 1918 print, Jinacandra at the same place in a manuscript reported in 1892. Verse 70 is not among the hidden passages, so this dates the poem only if the poem took its verses from that book. In chapter 23 the hidden *Nītisāra* opening reads *gīta-sāra* where the print has *nīti-sāra*, and *indra-vandita* where the print has *indra-nandita*. That suits adaptation for a Gītā setting but does not prove the direction of borrowing. The hidden *Nītisāra* does not repeat the one confirmed misprint of the 1918 edition, which weighs against copying from that print.
3. **Gommaṭa.** The poem uses Gomaṭadeva (chapter 1, line 12) and Gomaṭeśvara (chapter 3, line 22). The earliest dated records of the name for Bāhubali's image are inscriptions of 1118; the name was first a title of Cāmuṇḍarāya (about 981). This rests on the earliest known use, not proof of when the name was coined.
4. **Two queens.** Kusumājī and Sumanājī (chapter 5, lines 52–53; chapter 7, line 42) are queens of Bharata in Ratnākaravarṇi's *Bharatēśa Vaibhava* (about 1557). They were not found in Jinasena's *Ādipurāṇa*, Pampa's *Ādipurāṇa*, Puṣpadanta's *Mahāpurāṇa*, the *Cāmuṇḍarāya Purāṇa*, Hemacandra (volume 1), the *Uttarapurāṇa*, the *Harivaṃśa*, or the *Karṇāṭaka Kavicarite*. T. V. Venkatachala Sastry identified the two names and argued for a late date. An older common source cannot be ruled out.
5. **Two signs.** Number 61 (the nasal sign) occurs 18 times in chapters 1–23 and 21,351 times in chapters 24–59; number 62 (the visarga) 5 times and 2,326 times. The hidden texts follow the same change. Metre, p/h vocabulary, line length, unread cells and ḷ show no step at chapter 24. The data cannot tell a new writer from someone later re-making the numbers.

**No mention before 1950.** R. Narasimhachar's *Karṇāṭaka Kavicarite* (1907, 1919, 1929) names several Kumudendus, but none is linked to Vīrasena, Amoghavarṣa or a number poem, and the poem is not named. The Rāmāyaṇa poet Kumudendu (about 1275) has different family and teacher names. The earliest notice found is a newspaper item dated 30 November 1951, known from a 2007 reproduction. Every known copy comes from the people who worked on the poem in the 1950s. This is a bounded search.

**What does not date it.** *Hammīra* in chapter 5 (the 1953 reading; the 2007 reading has *hammāra*) and the *Turkīya lipi* named there date nothing securely. The doctrinal lists checked so far already occur in older *Tiloyapaṇṇattī* material. The 1941 and 1956 *Tiloyapaṇṇattī* editions and the Gītā comparison show no print-only reading. A sāṅgatya-like structure was found, but scansion in that metre was not proved.

**Conclusion.** The poem is not from the ninth century. Parts of it may have been written after the sixteenth century. No single argument proves the direction of borrowing.

## 7. What was not found

**Other languages.** Searches on the final line division found no running Tamil, Telugu, Marathi, Apabhraṃśa or Ardhamāgadhī text. A Tamil search (voicing and aspiration folded, as Tamil script writes neither) against 46 Tamil works and six more (*Tēvāram*, *Kamba Rāmāyaṇam*, *Nīlakēci*, *Peruṅkatai*, *Yacōtara Kāviyam*, *Vaḷaiyāpati*) found nothing; planted Tamil fragments with 5 % errors were all found (60 of 60). A search of 22 Telugu works found nothing in any chapter; planted Telugu fragments with about 6 % errors were all found (60 of 60). Apparent Tamil, Telugu and Marathi hits came from Sanskrit Gītā quotations inside those corpora. These results cover the positions searched and the libraries used.

**Reading figures.** Names of wheels, lotuses, swans, peacocks and other figures occur in the poem, but most lack a reproducible route through the grid. Only the wheel and the nine-square reading are worked out. Rows, columns, diagonals, spirals, rings, lotus and wheel candidates, and the classic picture-poem patterns gave no new readable text. A proposed temple figure did not spell its claimed phrase. Three Daṇḍin verse rules pass their published examples, but no 27 × 27 route of that kind was recovered.

**Claims in the poem.** The 718 languages: Vīrasena's commentary describes a Jina's teaching as understood in 18 major and 700 minor languages, and the poem uses the same figure (chapters 6, 9, 10). Hindu texts: a line of the Nārāyaṇa hymn (chapter 34, 80 % on 40 sounds), the Mahābhārata opening verse (chapter 36, 85 %) and a *Ṛṣimaṇḍala* verse (chapter 50, 75 %) were found; the four Vedas (the Yajurveda tested only through the *Maitrāyaṇī Saṃhitā*), Vālmīki's Rāmāyaṇa and the *Tattvārtha Sūtra* were not. The 600,000 verses: 1,268 sheets survive, with 20,640 verse labels. The Gītā 8.13 that earlier readers placed in chapter 13 was not reproduced by the columns tested.

## 8. The main Kannada poem

A machine English draft exists for all 17,122 lines in 59 chapters, with a second machine pass over every line the first marked uncertain. For chapters 9–14 it was compared with the Hindi meanings printed in the 1953 Delhi edition. Of 963 printed meanings, 703 were graded the same sense, 219 partial, 33 different and 8 unmatched (chapter 9: 151/36/7/0; 10: 198/33/4/5; 11: 165/42/5/3; 12: 30/35/4/0; 13: 78/28/3/0; 14: 81/45/10/0). The 1953 edition gives meanings for only 69 verses of chapter 12. The grading was done by a language model (Gemini) that also made the draft, not by a human reader; the comparison records omissions and reversals that need correction. Statements in the poem about medicine, astronomy and large numbers need stable readings before they can be tested.

## 9. Repeated verses and authorship

Of the addressed source verses, 116 occur more than once, in 273 placements. The placements do not follow the source's verse order (Gītā: Kendall τ −0.158, shuffle p = 0.128); the hidden verse does not match the subject of the Kannada lines carrying it better than random lines (92 scoreable passages: 0.641 against 0.801, p = 0.931); and repeat intervals show no excess at multiples of 9, 27 or 81. An apparent chapter 1 / chapter 59 bookend was not confirmed once exact verse addresses were assigned.

Whether the Kannada poem has one author cannot be told from the present text. Chapter measures (letter patterns, case endings, spelling habits, line length, rhyme, refrains) drift strongly from about chapter 25 to 59, but do not break at the printed/unprinted boundary after chapter 33, and spelling or transcription changes cannot be separated from a change of hand.

**Pages and chapter ends.** Lines run across page breaks (1,165 of 17,110 lines). In 50 of 59 chapters the last letter falls on the last cell of the last sheet; the other nine stop 4–229 cells short. Chapter ends are slightly noisier than the rest (8.4 % against 5.6 % broken letter runs in the last 150 letters), but no more so in chapters that fit than in those that do not (15 of 50 against 2 of 9; Fisher p = 1.0). Padding does not explain the fit, except perhaps in chapter 50 (350 abnormal letters).

**The archive papers.** One of the National Archives files has 60 photographed grid faces with handwritten Kannada digits on damaged sheets. A blind sample of 23 cells on one face matches chapter 3, sheet 8 (the next-best candidate matches 15 of 23). No age, provenance or copying-variant conclusion follows. A second file holds arithmetic diagrams and verse lines; it shows neither the decoding nor the construction of a 27 × 27 grid. At the chapter 24 change in the nasal sign, the later copy shows no visible change of hand. Inverting the known reading order shows that a person could fill a grid by hand; this neither identifies a maker nor dates the sheets.

## 10. Comparisons

Hidden letters are an old device: Psalm 119; Hrabanus Maurus (about 810); the knight's-tour verses of Rudraṭa and Vedānta Deśika; Boccaccio's *Amorosa visione*, three sonnets in one acrostic. The nearest in kind found is Qallir's piyyut *VaYe'ehav Omen*, where the first words of stanzas spell two verses of Esther: one book, the same language, read by words, with no cipher. No other work was found that carries passages from several outside books, in more than one language, at fixed letter positions, under a number cipher. This is a bounded search.

## 11. Limits, and how to check

No human expert has yet checked any match or translation. The open points are uncertain verse and line boundaries, normalization choices, overlapping matches, uncollated source variants, and the reference texts' own OCR. A full edition will need checks against the source images, review by Old Kannada and Prakrit scholars, and a collation of the *Nītisāra* witnesses.

To check a passage: take its cell list, convert each numbered cell with the sound table, follow the stated position rule and direction, and compare the result with an image of the printed source. The strongest challenge would identify a cell error, a better source reading, or a fair null that reproduces a named passage at comparable frequency.

## Data and credits

Edition: https://siribhoovalaya.com · Code and data: https://github.com/snrahulsn/siribhoovalaya. The grids, reading order and sound table are in `data/`; the 618 passages with their cell lists are in `site/data/hidden_passages.json`.

The reading method and the text of chapters 1 to 33 are the work of Yellappa Shastri, Karlamangalam Srikantaiah and K. Ananthasubba Rao. Chapters 34 to 59 were first written out by an unnamed copyist. S. Srikanta Sastri named the *Tiloyapaṇṇattī* and the *Nītisāra* among the embedded works; Sudharthi of Hassan published on the hidden Gītā; the Delhi editors described Gītā and positional readings. Our results independently recover and extend their findings. T. V. Venkatachala Sastry identified the two queens' names and argued for a late date. Aruhant Mehta published the reading path as code. Anil Kumar Jain described further reading figures. The manuscript papers are held by the National Archives of India.

Transcription, analysis and drafting were done with AI models from OpenAI, Anthropic, Google and xAI. The author directed the work and is responsible for it.
