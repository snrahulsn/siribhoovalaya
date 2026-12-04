# Reading the Siribhūvalaya by machine: observations, methods, and an invitation to check them

Rahul Natarajan, independent researcher

4 December 2026. Not peer reviewed. Replaces the version of 15 November 2026 (doi:10.5281/zenodo.24250246).

---

## Abstract

The *Siribhūvalaya* is a Kannada Jain poem written in numbers: 1,268 surviving grids of 27 × 27 cells, each number standing for one of 64 sounds. Read in the known order, the numbers give a Kannada poem. Earlier readers reported that the poem also carries other texts, spelled by letters at fixed positions in its lines. We report the extent of that layer.

1. Matched against reference texts, letters at fixed positions give 600 passages (about 34,000 grid letters) in 58 of the 59 chapters. Every passage was re-read from its grid cells and kept at 60 % identity or better. The largest sources are the Bhagavad Gītā (214 passages), the Prakrit *Tiloyapaṇṇattī* (85), the hymn anthology *Vimal Bhakti Saṅgrah* (55), Jinasena's *Jinasahasranāma* (50, and 27 more shared with his *Ādipurāṇa*) and Indranandi's *Nītisāra* (27). Of the 600, 95 were found by a whole-book search against 942 texts and one more by a language test.
2. Different positions carry different languages: Prakrit mostly in the first letters of long verses, Sanskrit mostly in the line ends. The second letters of long verses carry a Kannada text, which in chapters 33–40 follows the list of Jinas in *Tiloyapaṇṇattī* book 4.
3. Controls on the first search: shuffled letters gave no matches at 75 % identity; letters from positions that should carry nothing gave about 1 % false windows at 65 %; ten unrelated books gave 24.5 matching windows per million letters, against 183 per million across the 72-text library; 20 of 20 planted verses were found. The whole-book search gave no hits on shuffled strands.
4. The poem places its author at the court of the ninth-century king Amoghavarṣa. Four lines of evidence point later: old p- and new h- spellings used side by side; hidden passages from Amitagati, who wrote in the 10th or early 11th century; the name Gommaṭa, first dated for Bāhubali's image in 1118; and two queens of Bharata otherwise known from the *Bharatēśa Vaibhava* (about 1557). No mention of the poem before 1950 was found. A ninth-century date for the text as it survives is unlikely; if the queens' names were taken from the *Bharatēśa Vaibhava*, parts of it are as late as the sixteenth century or later. No single argument proves the direction of borrowing.
5. Searches for running Tamil, Telugu, Marathi, Apabhraṃśa and Ardhamāgadhī text found none.
6. A machine English draft of all 17,122 lines of the main poem was compared, for chapters 9–14, with the Hindi meanings printed in the Delhi edition. The same language model that made the draft graded 700 of 963 meanings as the same sense; no human has checked this.
7. Stretches at hidden positions with little or no known text pass a language-independent repetition test about twice as often as shuffled letters; most match no book we have.

All results are machine-checked only; we ask scholars to check and correct them.

## 1. The poem and its pages

The corpus has 1,268 sheets in 59 chapters, 924,372 cells in all. Each sheet is a 27 × 27 grid of 729 numbered cells, and each number stands for one of 64 sounds: 27 vowels, 33 consonants and four signs. Vīrasena's *Dhavalā* describes a Digambara list of sounds of the same shape; the list dates neither this poem nor its code order.

Most chapters are read by a walk inside each of nine 9 × 9 blocks, followed by a chapter-specific block order. Nine chapters (1, 18, 19, 27, 36, 45, 50, 55, 59) use a single path across the whole page; the other 50 use blocks. On every page of the 50 block chapters, the step numbers of the walk inside each 9 × 9 block form a magic square: every row, column and both diagonals sum to 369. On every page of the nine whole-page chapters, the step numbers form a 27 × 27 magic square summing to 9,855.

The decoded text has 17,122 line records and 20,640 distinct verse labels; a line record and a verse label are different units. Editorial totals of 1,270 sheets, 56 chapters, 600,000 ślokas, 6,000 sūtras and 718 languages are claims, not counts of what survives.

Chapters 1–8 come from the editors' printed number sheets; chapters 9–59 from transcriptions of papers held by the National Archives of India. Across the corpus, 0.4 % of cells could not be read and are marked unknown, not guessed. The reading method and the text of chapters 1–33 were established and printed by Yellappa Shastri, Karlamangalam Srikantaiah and K. Ananthasubba Rao. An unnamed copyist wrote out chapters 34–59. An archive note dated 16 March 1956 reads: "Chapters 1–33 have been decoded and printed. Chapters 34–59 are not printed and appear as follows." Aruhant Mehta later published the reading path as computer code. The archival papers document the modern transmission; their age does not date the poem.

## 2. How the hidden passages are found

The Delhi editors described reading the first letter of each verse downward, and a letter near the twenty-seventh, to obtain Prakrit and Sanskrit texts. K. Ananthasubba Rao's overview gives the first-letter opening of chapter 1, *aṭṭavihakammaviyala*, and lists further positions for chapters 20 onward. S. Srikanta Sastri named the *Tiloyapaṇṇattī* and the *Nītisāra* among works visible in chapters 20–33. Our reference library deliberately included the works these readers had named.

After converting each grid to Kannada letters, we divide the poem into verse and line units. A strand takes a stated letter position from successive units, in chapter order or in reverse. A matcher compares 40-letter windows of each strand with reference texts. Each recorded passage gives the chapter, the position rule, the direction, the source and its verse address where known, the grid letters, the source letters, the identity, and the grid cell of every letter. The grid letters of every passage are rebuilt from its cells, and its identity is the share of those letters that align with the best-matching stretch of the source. Every cell sits at the stated position. In 74 passages of the first search the cell list passes over one or more unreadable cells of its strand; no readable letter is skipped.

The first search, at 65 % and 75 % identity on 40-letter windows against about 72 reference texts, gave 514 passages. Exact verse addresses were assigned to 502 of them, which touch 367 distinct source verses (Bhagavad Gītā 121, *Jinasahasranāma* 64, *Tiloyapaṇṇattī* 39, *Nītisāra* 21, Amitagati's *Bhāvanā-dvātriṃśatikā* 19, *Caityabhakti* 18, and others). Seven of those 514 matched a Kannada text printed under the heading *Śrutāvatāra* in the appendix of the 2007 *Siribhūvalaya* edition; that text is most likely the editors' own reading of this strand, not an outside work, so those seven are not counted. Two more fell below 60 % when re-read from their cells, and one was the same grid letters matched a second time in an anthology reprint; these are not counted either.

A whole-book search then compared 927,691 strands (945 million sounds: letter positions, grid paths, cross-sheet columns and line positions) with 942 texts at 75 % identity on 40-sound windows. The 942 entries are uneven: 587 are labelled Old Kannada and two Kannada, most of them short single vacanas; there are 62 Sanskrit, 46 Tamil, 43 Marathi, 22 Telugu and 18 Apabhraṃśa entries, and many entries are chapters of one book. The search recovered 399 of the 514 earlier passages and found 101 further passage groups, 30 of them from the Gītā. Nine of the 101 turned out to be the main poem read almost letter by letter for all or part of their length (the first or last two sounds of short quarter-verses), not a hidden text, and are not counted. Three of the remaining 92 groups hold the same Gītā verse in two chapters, at the last letter read down in one and the second-to-last read up in the other; each chapter is counted as its own passage, giving 95. Shuffled strands gave no hit; grid rows, spirals, rings and cross-sheet columns gave none either. A looser search (windows of 24, 32 and 40 sounds) gave 162 more groups against 13 hits on shuffled strands, so about a dozen of these may be chance; they are not counted.

Several passages may come from the same source verse, share cells, or match a quotation carried by more than one reference volume. A source label alone does not authenticate a borrowed work. Higher identity and longer spans give stronger individual cases: 123 of the 600 passages are below 75 % identity, and 17 below 65 %.

## 3. The passages

Passages by source. Some labels overlap: the *Ādipurāṇa* contains the *Jinasahasranāma*, Amitagati's *Sāmāyikapāṭha* and *Bhāvanā-dvātriṃśatikā* are one work under two titles, and the anthologies reprint older hymns. Seven passages first labelled by the 1918 volume that held them were checked against its pages: five in chapters 55–57 are verses 25–31 of Amitagati's *Dvātriṃśatikā* (pp. 145–146), not Śrīcandra's *Vairāgya-maṇimālā*, which begins on p. 147; the chapter 27 passage is verse 50 of the *Pātrakesari-stotra*, not Vādirāja's *Adhyātmāṣṭaka*; the chapter 58 passage is Padmasiṃha's *Jñānasāra*. Gītā passages from the whole-book search were given verse numbers by locating their source letters in the GRETIL text; one passage first labelled Gītā is a verse of the *Mahāsubhāṣita-saṃgraha* anthology. The *Dhavalā* passages are not from the *Dhavalā* commentary: of the twelve, six match *Tiloyapaṇṇattī* verses quoted in its footnotes, five match one hymn printed in a *Dhavalā* volume, and one matches an unattributed Prakrit benediction verse quoted in a footnote of volume 1. The file first labelled *Siddhabhakti* holds several hymns; its passages are listed under the hymn each belongs to. The verse first labelled by Madhva's *Mahābhārata-tātparya-nirṇaya* is a common Vaiṣṇava prayer verse (*smṛte sakala-kalyāṇa…*) that the work quotes.

| Source | Passages |
|---|---:|
| Bhagavad Gītā | 214 |
| *Tiloyapaṇṇattī* | 85 |
| *Vimal Bhakti Saṅgrah* (anthology) | 55 |
| *Jinasahasranāma* | 50 |
| *Nītisāra* | 27 |
| *Ādipurāṇa (Jinasahasranāma)* | 27 |
| *Caityabhakti* | 22 |
| Amitagati, *Sāmāyikapāṭha* | 26 |
| *Nirvāṇakāṇḍa* | 17 |
| *Dhavalā* edition (quoted verses and hymn) | 12 |
| *Samādhibhakti* | 13 |
| *Ādipurāṇa* | 11 |
| Jain hymn anthologies | 4 |
| *Pātrakesari-stotra*, *Ācāryabhakti* (3 each) | 6 |
| *Uttarapurāṇa* | 4 |
| *Śāntibhakti* | 4 |
| *Niyamasāra*, *Padmanandi-pañcaviṃśati*, *Samayasāra*, *Siddhabhakti* (2 each) | 8 |
| One each: *Samaṇasuttaṃ*, Padmasiṃha's *Jñānasāra*, the *Mahāsubhāṣita-saṃgraha*, the Nārāyaṇa hymn, *Nirvāṇabhakti*, the Mahābhārata opening verse, a Vaiṣṇava prayer verse, *Vīrabhakti*, *Kasāyapāhuḍa*, *Ṛṣimaṇḍala*, *Kalyāṇamandira*, Āśādhara's *Anagāradharmāmṛta* | 12 |
| Other | 3 |
| **Total** | **600** |

Passages by position. Half- and quarter-verse positions depend on metrical boundaries that are not secure.

| Position | Passages |
|---|---:|
| Last letter of a line | 256 |
| Second-to-last letter of a line | 172 |
| First letter of a long verse | 113 |
| Positions in short lines (last letter, second-to-last letter, twelfth letter, last two sounds) | 28 |
| Other positions in long verses (last letter, second-to-last, fourth-from-last, first or last two sounds) | 18 |
| Positions in half-verses | 6 |
| First letter of a line | 7 |
| **Total** | **600** |

**A grid-cell example.** In chapter 1, the first letters of the long verses match the opening of the *Tiloyapaṇṇattī* at 85 % identity over 46 letters. K. Ananthasubba Rao had already given this opening as *aṭṭavihakammaviyala*; the identification with the *Tiloyapaṇṇattī* is the new step. The grid letters start `ṭavihakamsiviyalāṇi…`; the printed text starts `ṭavihakammaviyalāṇi…`. The first letter, *ṭa*, is spelled by two cells: sheet 1, row 6, column 16 and sheet 1, row 5, column 17. A reader can follow the cell list for the rest of the passage and compare each numbered cell with the sound table.

**How constrained the lines are.** In chapter 24, 413 of 436 lines carry at least one letter that belongs to a passage of the first search: 97 carry one, 256 two, 60 three. In chapter 32, Gītā 12.4 runs through the last letters of about 48 consecutive long verses. The machine draft of many of these lines is uncertain, so this measures how many letters are fixed, not how well the lines read.

## 4. The letter layers

**A. First letters of long verses** (a verse is long at 30 or more letters). Mostly Prakrit: the *Tiloyapaṇṇattī*, *Nirvāṇakāṇḍa* material and smaller Kundakunda passages. Chapter 17 has an unresolved opening-letter anomaly.

**B. Line endings.** The last or second-to-last letter of each line, read down or up. Mostly Sanskrit, chiefly in chapters 14–59: the Gītā, the *Nītisāra*, the *Jinasahasranāma* and *Ādipurāṇa*, Amitagati and devotional hymns. Jumps between source passages show that the result is not a continuous copy of any one work. The *Vimal Bhakti Saṅgrah* is an anthology of Prakrit and Sanskrit hymns with Hindi material; a match to it does not identify an original author or date.

**C. Marked letters.** The early printed edition marks letters inside verses. Their positions cluster near the twenty-seventh letter but vary by verse. Read in order, the marked letters give a Digambara invocation for scripture reading in the early chapters (aligned in detail for chapters 1–8, probably through chapter 10). This is a marked, variable-position rule, not a fixed twenty-seventh-letter rule.

**D. Smaller positions.** The fourth-from-last letter of long verses gives a small group from the 1918 anthology volume (*Pātrakesari-stotra* verses 43 and 50) in chapters 26–27. Short-line positions give 28 passages in eleven chapters between 42 and 59, half of them from the *Vimal Bhakti Saṅgrah*; half-verse positions give six more. Where a position is given as two sounds, the two grid cells usually spell one written letter. The fifth-from-last letter, read upward in chapters 47–49, gives the text the 2007 edition prints as *Śrutāvatāra*.

**E. Second letters of long verses.** A Kannada text in chapters 20–59. Chapters 24–32 describe Jina emblems; chapters 33–40 follow the ordered list of Jinas and their kevala trees found in *Tiloyapaṇṇattī* book 4; chapters 41–42 continue with the aśoka tree; later chapters turn to ascetics and conduct. The comparison is partly thematic, with uncertain readings and differences in tree names. It shows an ordered Kannada layer, not a word-for-word copy of the Prakrit source.

**Leftover stretches.** Windows at hidden positions with little or no known text were tested for repeated syllable pairs and triples, which real text has and shuffled letters lack. Seventy windows passed, against 22–35 for shuffled letters over six seeds; 63 remain after removing stretches that are largely known text read upward. Two Gītā verses not found by the matcher were then identified in these stretches: 13.23 (chapter 27) and 14.18 (chapter 29). Re-read with every cell of the strand, 13.23 stands at 64 % and is counted; 14.18 falls just under 60 % and is not. A second test, which needed a window to pass at least two of four checks (word lists and a sound model did the work), passed 112 of 14,967 unmatched windows against 19 for shuffled letters; the 112 overlap heavily and lie on 60 strands, many of them repetitive Kannada or the known second-letter layer. The best reads as Sanskrit about the Gītā itself (chapter 22, last letters: *cidānandaghane kṛṣṇenoktā svamukhato 'rjunaṃ vedatrayī…*, "told by Kṛṣṇa from his own mouth to Arjuna"). After the Mahābhārata opening verse in chapter 36 comes a Sanskrit worship list with the refrain *yaje*. No source was found for either. The second test finds only 22–42 % of known real text at these lengths, so stretches that fail it are not shown to be noise.

## 5. Controls

These controls were run on the first search (476 passages, about 72 reference texts), not on the whole-book search. Shuffling each strand gave a basic null: the high-identity windows did not recur in shuffled copies at 75 %; at 65 % shuffled copies gave about 0.7 windows each. A fairer null took real letters from line positions 5–8, where no text was predicted. Among 472 such strands there was no match at 75 %, about one at 70 %, and an estimated 1 % false rate per window at 65 %. These rates apply to windows, not to the final passages, some of which were trimmed below 75 %.

A decoy search against ten other works (about 3.06 million letters) found 24.5 windows per million letters, against 11,822 per million in a seven-text subset of the real sources (0.33 million letters) and 183 per million across the full 72-text library (31.1 million letters). Shared quotations explain some decoy hits. A second program, written by another language model from the rules alone, found the five main named works. Blind checks of 100 random passages by two other language models found none wholly absent, though 13–23 % were only partial. A planted-passage test recovered 20 of 20 altered passages. A rebuild from the grids regenerated 465 of 476 passages exactly, and 15,317 of 15,327 of their cells; it used 85 reference texts against 72 in the original run, and the eleven differing passages are unresolved. These controls test extraction and matching, not the historical identity of every source label.

The whole-book search had a shuffle control (no hits) but no positional or decoy control. Language models trained on its 942 texts separate most languages from one another (AUC 0.78–1.00), but tell real lines from shuffled lines only at chance (AUC 0.50–0.53), so they cannot by themselves show that an unknown string is meaningful text.

## 6. Date

The poem names Vīrasena and Jinasena and places its author at the court of Amoghavarṣa, ruler of Mānyakheṭa (chapter 8, verses 249–250; chapter 9, verses 144–148). Karlamangalam Srikantaiah dated it about 800 CE. S. Srikanta Sastri, reviewing the chapters printed by 1953, found no evidence of a date later than the ninth century apart from seemingly modern Kannada. T. V. Venkatachala Sastry, in his introduction to the 2007 edition, argued for a late date from Middle Kannada forms, including the p-to-h change, from the sāṅgatya metre, from the naming of a Turkish script, and from the names of two queens. We tested four lines of evidence.

1. **Spelling.** Native words appear in both old p- and new h- forms (Pampa, in 941, writes *posa*; later Kannada writes *hosa*), as Venkatachala Sastry noted. Across 20 word pairs, letter-string matches give 369 old and 374 new forms throughout the poem, with no step at chapter 24; some hits fall inside Sanskrit words, so these are not exact word counts. Later copying or deliberate archaism could produce mixed forms, and the comparison cannot tell a sixteenth-century writer from a modern one.
2. **Hidden works.** Amitagati's *Bhāvanā-dvātriṃśatikā* (the *Sāmāyikapāṭha*) is by Amitagati I (about 943) or Amitagati II (993–1016); either is after the ninth century. Twenty-six passages match it, including five in chapters 55–57 (verses 25–31). The *Nītisāra* is placed by its 1918 editor after the thirteenth Vikrama century, because verse 70 of that print names Nemicandra; an 1892 note reports Jinacandra at the same place in a Deccan College manuscript and dates the author to 1524–1565. Verse 70 is not among the hidden passages, the two witnesses disagree, and an essay in the 2007 edition dates an Indranandi *Nītisāra* to 930; so the *Nītisāra* gives no secure date. In chapter 23 the hidden *Nītisāra* opening reads *gīta-sāra* where the print has *nīti-sāra*, and *indra-vandita* where the print has *indra-nandita*: this suits adaptation for a Gītā setting but does not prove the direction of borrowing. Each of these dates the poem only if the poem took the verses from these works, and not the reverse or from a common source.
3. **Gommaṭa.** The poem uses Gomaṭadeva (chapter 1, line 12) and Gomaṭeśvara (chapter 3, line 22). The earliest dated records of this name for Bāhubali's image are inscriptions of 1118; the name was earlier a title of Cāmuṇḍarāya (about 981). That the poem's names refer to the image is likely but not proved, and the argument rests on the earliest known use.
4. **Two queens.** Kusumājī (chapter 5, verse 52; chapter 7, verse 158) and Sumanājī (chapter 5, verse 53) are queens of Bharata in Ratnākaravarṇi's *Bharatēśa Vaibhava* (about 1557), as Venkatachala Sastry pointed out. We did not find them in Jinasena's *Ādipurāṇa*, Pampa's *Ādipurāṇa*, Puṣpadanta's *Mahāpurāṇa*, the *Cāmuṇḍarāya Purāṇa*, Hemacandra (volume 1, in translation), the *Uttarapurāṇa*, the *Harivaṃśa* or the *Karṇāṭaka Kavicarite*. Other Kannada lives of Bharata before 1557 could not be searched, so an older common source cannot be ruled out.

**No mention before 1950.** R. Narasimhachar's *Karṇāṭaka Kavicarite* (1907, 1919, 1929) names several Kumudendus, but none is linked to Vīrasena, Amoghavarṣa or a number poem, and the poem is not named. The Rāmāyaṇa poet Kumudendu (about 1275) has different family and teacher names. The earliest notice found is a newspaper item dated 30 November 1951, known only from a 2007 reproduction. Every known copy passed through the people who worked on the poem in the 1950s; the age and origin of the archive sheets are not established. This is a bounded search.

**What does not date it.** The number code has no letters for old Kannada ḻ and ṟ, but the same 64-sound list lacks them in any century. The nasal sign (number 61) occurs 18 times in chapters 1–23 and 21,351 times in chapters 24–59, and the visarga (62) 5 times and 2,326 times; their use grows gradually through the later chapters. This marks a change in how the numbers were written, not a date. *Hammīra* and the *Turkīya lipi* in chapter 5 date nothing securely. The doctrinal lists checked so far already occur in older *Tiloyapaṇṇattī* material. The hidden *Nītisāra* does not repeat the one confirmed misprint of the 1918 edition, and the Gītā comparison shows no reading found only in a modern print. A sāṅgatya-like structure was found, but scansion in that metre was not proved.

**Conclusion.** A ninth-century date for the poem as it survives is unlikely. The evidence points to composition or substantial reworking after the ninth century; if the queens' names were taken from the *Bharatēśa Vaibhava*, that work was done in the sixteenth century or later. It does not separate a sixteenth-century writer from a modern one, and no single argument proves the direction of borrowing.

## 7. What was not found

**Other languages.** Searches on the final line division found no running Tamil, Telugu, Marathi, Apabhraṃśa or Ardhamāgadhī text. A Tamil search (voicing and aspiration folded, as Tamil script writes neither) against 46 Tamil works and six more (*Tēvāram*, *Kamba Rāmāyaṇam*, *Nīlakēci*, *Peruṅkatai*, *Yacōtara Kāviyam*, *Vaḷaiyāpati*) found nothing. A search of 22 Telugu works found nothing. Planted Tamil and Telugu fragments with 5–6 % errors were all found (60 of 60 each); real hidden passages carry 15–35 % errors, so weaker hidden text could be missed. Ardhamāgadhī was tested against six texts, Apabhraṃśa against 18 entries. Apparent Tamil, Telugu and Marathi hits came from Sanskrit Gītā quotations inside those corpora; the one Apabhraṃśa match was a list of Jina names carried by the main poem itself, not a hidden text. These results cover the positions searched and the libraries used.

**Reading figures.** Names of wheels, lotuses, swans, peacocks and other figures occur in the poem, but most lack a reproducible route through the grid. Only the wheel and the nine-square reading are worked out. Rows, columns, diagonals, spirals, rings, lotus and wheel candidates, and the classic picture-poem patterns gave no new readable text; the significance of this negative result was not calibrated. A proposed temple figure did not spell its claimed phrase. Three Daṇḍin verse rules pass their published examples, but no 27 × 27 route of that kind was recovered.

**Claims in the poem.** The 718 languages: Vīrasena's commentary describes a Jina's teaching as understood in 18 major and 700 minor languages, and the poem uses the same figure (chapters 6, 9, 10). Hindu texts: a line of the Nārāyaṇa hymn (chapter 34) and the Mahābhārata opening verse (chapter 36) were found; the four Vedas (the Yajurveda tested only through the *Maitrāyaṇī Saṃhitā*), Vālmīki's Rāmāyaṇa and the *Tattvārtha Sūtra* were not. The 600,000 verses: 1,268 sheets survive, with 20,640 verse labels. The Gītā 8.13 that earlier readers placed in chapter 13 was not reproduced by the columns tested.

## 8. The main Kannada poem

A machine English draft exists for all 17,122 lines in 59 chapters: a first pass by one language model, and a second pass by another over every line the first marked uncertain. For chapters 9–14, the first pass was compared with the Hindi meanings printed in the Delhi edition (catalogued as 1953; the printing consulted mentions Yellappa Shastri's death in October 1957). Of 963 printed meanings, 700 were graded the same sense, 222 partial, 33 different and 8 unmatched (chapter 9: 151/36/7/0; 10: 198/33/4/5; 11: 165/42/5/3; 12: 27/38/4/0; 13: 78/28/3/0; 14: 81/45/10/0). The edition gives meanings for only 69 verses of chapter 12. The grading was done by the same model that made the draft, not by a human reader. These are early, clearly printed chapters; later chapters have many more uncertain lines (311 of 436 in chapter 24). Statements in the poem about medicine, astronomy and large numbers need stable readings before they can be tested.

## 9. Repeated verses, authorship and the pages

Among the first 514 passages, 116 exact source addresses occur more than once, in 273 placements. The placements do not follow the source's verse order (pooled concordance −0.077, shuffle p = 0.215); the hidden verse does not match the subject of the Kannada lines carrying it better than random lines (98 scoreable passages: 0.622 against 0.766, p = 0.881); and repeat intervals show no excess at multiples of 9, 27 or 81.

Whether the Kannada poem has one author cannot be told from the present text. Chapter measures (letter patterns, case endings, spelling habits, line length, rhyme, refrains) drift gradually from about chapter 25 to 59, with no abrupt step at chapter 24 or at the printed/unprinted boundary after chapter 33; spelling or transcription changes cannot be separated from a change of hand.

**Chapter ends.** 1,179 lines run across page breaks. In 50 of 59 chapters the last verse ends on the last cell of the last sheet; in the other nine, 4–229 coded cells follow the last verse boundary. Chapter ends have slightly more broken letter runs than the rest (8.4 % against 5.6 % in the last 150 letters), about equally in chapters that fit and those that do not (15 of 50 against 2 of 9 chapters with ends in the top 5 % of their own windows). With only nine chapters that do not fit, this test is weak, and it checks only one kind of padding.

**The archive papers.** One of the National Archives files has 60 photographed grid faces with handwritten Kannada digits on damaged sheets. On one face, the 23 cells reading `೧` were compared blind with the corpus: they match chapter 3, sheet 8 (the next-best sheet matches 15 of 23). Only 87 cells on three faces were inspected; no age, provenance or copying-variant conclusion follows. A second file holds arithmetic diagrams and verse lines; it shows neither the decoding nor the construction of a 27 × 27 grid. At the chapter 24 change in the nasal sign, the later copy shows no visible change of hand. Inverting the known reading order shows that a person could fill a grid by hand; this neither identifies a maker nor dates the sheets.

## 10. Comparisons

Hidden letters are an old device: Psalm 119; Hrabanus Maurus (about 810); the knight's-tour verses of Rudraṭa and Vedānta Deśika; Boccaccio's *Amorosa visione*, three sonnets in one acrostic. Su Hui's grid poem and multi-sense Sanskrit and Jain poems such as Meghavijaya's *Saptasandhāna* are other relatives. The nearest in kind we found is Qallir's piyyut *VaYe'ehav Omen*, where the first words of stanzas spell two verses of Esther: one book, the same language, read by words, with no cipher. In a short search we found no other work that carries passages from several outside books, in more than one language, at fixed letter positions, under a number cipher.

## 11. Limits, and how to check

No human expert has yet checked any match or translation. The open points are uncertain verse, line and half-verse boundaries, normalization choices, overlapping matches, uncollated source variants, and the reference texts' own OCR. Among the first 514 passages, twelve have unresolved addresses, one matches Hindi commentary rather than the source verse, and two have source excerpts that could not be found again in the saved reference files. Print comparisons were made for the *Nītisāra*, the *Tiloyapaṇṇattī* (1941 and 1956), the Gītā and the 1918 hymn volume only. The reference excerpts are machine-normalized strings, and some Gītā excerpts still carry verse-end marks. A full edition will need checks against the source images, review by Old Kannada and Prakrit scholars, and a collation of the *Nītisāra* witnesses.

To check a passage: take its cell list, convert each numbered cell with the sound table, follow the stated position rule and direction, and compare the result with an image of the printed source. The strongest challenge would identify a cell error, a better source reading, or a fair null that reproduces a named passage at comparable frequency.

## Data and credits

Edition: https://siribhoovalaya.com · Code and data: https://github.com/snrahulsn/siribhoovalaya. The grids, reading order and sound table are in `data/`; the 600 passages with their grid letters and cell lists are in `site/data/hidden_passages.json`, rebuilt by `scripts/build_hidden_passages.py` from the inputs in `data/build_inputs/`. The 942-text library of the whole-book search is not included; its metadata and results are.

The reading method and the text of chapters 1 to 33 are the work of Yellappa Shastri, Karlamangalam Srikantaiah and K. Ananthasubba Rao, who also described the first-letter and positional readings and the hidden Gītā. Chapters 34 to 59 were first written out by an unnamed copyist. S. Srikanta Sastri named the *Tiloyapaṇṇattī* and the *Nītisāra* among the embedded works and wrote an early review of the date. Sudharthi of Hassan published on the hidden Gītā. T. V. Venkatachala Sastry made the case for a late date from the language, the metre and the two queens. Manoharlal Shastri, the 1918 editor of the *Nītisāra* volume, and the 1892 note in the *Indian Antiquary* supplied the dates of the *Nītisāra* author. Our work rests on their number table, reading paths and positional readings; it confirms and extends their findings. Aruhant Mehta published the reading path as code. Anil Kumar Jain described further reading figures. The manuscript papers are held by the National Archives of India.

Transcription, analysis and drafting were done with AI models from OpenAI, Anthropic, Google and xAI. The author directed the work and is responsible for it.
