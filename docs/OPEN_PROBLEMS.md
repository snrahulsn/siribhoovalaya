# Open problems

Start here if you want to work on the Siribhūvalaya. Everything below is unsolved. Each item says what has
already been tried, so nobody has to repeat it. Details and numbers are in [PAPER.md](PAPER.md), sections 7 to 11.

The data you need is in [`data/`](../data): every grid, the reading order, every verse in Kannada letters, and
the location of every hidden passage.

## 1. Nobody who reads Old Kannada has checked the text

The English draft of all 17,122 lines was made by language models. For chapters 9 to 14 it was compared with
the Hindi meanings printed in the Delhi edition: 700 of 963 had the same sense. Later chapters are much less
certain (311 of 436 lines in chapter 24 are marked uncertain).

**Wanted:** a reader of Old Kannada to check even one chapter. Every verse on
[siribhoovalaya.com](https://siribhoovalaya.com/chapters.html) has a "Suggest a correction" link.

## 2. No expert has checked the hidden passages

About 600 passages from other works are spelled by letters at fixed places in the lines. Twelve of the first 514
have unresolved verse references, one matches a Hindi commentary instead of the source verse, and two source
excerpts could not be found again. Only the *Nītisāra*, the *Tiloyapaṇṇattī*, the Gītā and one hymn volume were
compared with printed editions.

**Wanted:** Prakrit and Sanskrit readers to check passages against images of the printed sources, and a
collation of the *Nītisāra* witnesses.

## 3. Stretches that look like text but match no book

47 stretches at the same letter positions pass a repetition test and match none of the works we searched
(`data/untraced_stretches.csv`). Some may be chance. Three listed passages also have no book identified.

**Wanted:** the source of any of them.

## 4. Other languages

The poem speaks of 718 languages. We found Kannada, Sanskrit and Prakrit. Searches for running Tamil (52 works),
Telugu (22 works), Marathi, Apabhraṃśa, Ardhamāgadhī, Malayalam, Gujarati, Bengali, Odia, Hindi and Pali found
none. The searches would miss hidden text with many errors, and they cover only the positions and libraries we
used.

**Wanted:** a search with a different method, or with texts we did not have.

## 5. The reading figures

The poem names wheels, lotuses, swans, peacocks and other figures. Only the wheel and the nine-square reading
are worked out. 47 figures in 2,688 variants were tried on all 1,268 sheets and gave no new Kannada words.

**Wanted:** a reproducible route through the grid for any other named figure.

## 6. Texts earlier readers reported that we could not reproduce

The four Vedas, Vālmīki's Rāmāyaṇa and the *Tattvārtha Sūtra* were not found. The Gītā verse 8.13 that earlier
readers placed in chapter 13 was not reproduced by the columns we tested.

**Wanted:** the exact rule earlier readers used, or a new one that works.

## 7. The date

The poem names a ninth-century king. Its spellings, names and the books inside it point later
([the evidence](https://siribhoovalaya.com/date.html)). The date is not settled.

**Wanted:** dated manuscripts or citations of the works hidden in the poem, and a palaeographer's view of the
archive sheets (only 87 cells on three sheets have been examined).

## 8. One author or several

Measures of style drift gradually from about chapter 25 to chapter 59. A change of author cannot be separated
from a change in spelling or copying.

## 9. The claims about science

Statements in the poem about medicine, astronomy and large numbers cannot be tested until the readings are
stable (see problem 1).

---

Found something? Open an issue at <https://github.com/snrahulsn/siribhoovalaya/issues>. A correction that
names a cell error, a better source reading, or a fair test that reproduces a passage by chance is the most
useful kind.
