# Build inputs for `site/data/hidden_passages.json`

Copies of the research-run files that `scripts/build_hidden_passages.py` and `scripts/line_cells.py` read, so the passage table can be rebuilt from this repository alone:

```bash
python3 scripts/build_hidden_passages.py
```

| File | What it is |
|---|---|
| `HIDDEN_PASSAGES_v4_loci.csv` | The passage table from the first search, with source addresses and grid cells (517 rows before the build filters). |
| `HIDDEN_PASSAGES_v3_loci.csv` | The earlier version, used only to mark rows as newly found. |
| `k5_new_passages.json` | The 101 groups from the whole-book search (29 Nov 2026). |
| `lines_best.json` | The line division of every chapter, used to place each letter position on the grid. |
| `k5_library_works.json` | Metadata of the 942 reference entries of the whole-book search (titles, languages, sizes). The texts themselves are not included. |
| `k5_search_report.md` | The run report of the whole-book search. |
| `bhagavadgita_gretil.txt` | The Bhagavad Gītā from GRETIL (Göttingen Register of Electronic Texts in Indian Languages), sounds only, one half-verse per line, used to give verse numbers to Gītā rows from the whole-book search. |
| `jinasahasranama.txt` | The *Jinasahasranāma*, sounds only, used to list under that hymn the whole-book passages first labelled *Ādipurāṇa* or by an anthology. |
| `cell_overrides.json` | Cell lists of the passages re-read by hand with every cell of the strand (the two language-test passages). |
| `unknown_stretches_index.csv`, `unknown_stretches_checks.json` | The windows that passed the repetition test and their language checks, read by `scripts/build_untraced.py` to write `data/untraced_stretches.csv`. |

The SHA-256 of the two passage sources is written into `hidden_passages.json` under `sources`.

```
a39dbdad23b32671abe6277083dd60251a25f8046e2f2997592608f35df31a2d  HIDDEN_PASSAGES_v3_loci.csv
b62a3b9c1c7486284553908fb77641a4ae278c51575332945fdff3d00b2c8dd8  HIDDEN_PASSAGES_v4_loci.csv
68e40bd3b6208c982c1839cafd6521b83849813c21e9755de3e0fab5982d3e08  bhagavadgita_gretil.txt
cb3cc6c9be08e4cf41065c1b4d994d859c8a53034cc59f1f7156659f80f01d56  cell_overrides.json
f49f822dd1027dd926f1c4b163ca1e8ee5e410c9bbb60d448f5c45b05c0dfb0f  jinasahasranama.txt
9c80f7f2606e7b3cba42ddcf40b1c2892e5dfb88c5e7f700468530a54d12ac84  k5_library_works.json
7adb504a7bdf8e987cd872678acfd6cc7399f8b2282653d03a0d6b7c43df970d  k5_new_passages.json
856639d08e55bbec36e0ec5ab4345d169c0b61427e02431f7110c03c71aed8ab  k5_search_report.md
d60a2e969275f333c18619e8b4d2f20c55540afc00105db338a1884230bcbb04  lines_best.json
24105df323ceb40525dd9fbb7a14dc6c25557f29ac3daacde3a63011dddd2aba  unknown_stretches_checks.json
6e474c13e2a4f08252be58545c46240f75821b807a64f5ecf736124b59c4c1e4  unknown_stretches_index.csv
```
