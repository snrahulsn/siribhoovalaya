# K5 library search, run locally (29 November 2026)

**Result.** 101 passage groups that are not in the 514-placement table. Same search on shuffled strands: 0 hits.

| Item | Value |
|---|---|
| Strands | 927,691 (K2 positional, joins, grid paths, cross-sheet pillars; plus S1-S12, S27, E1-E12 on the final line division) |
| Sounds searched | 945,231,137 |
| Library | 942 texts (`../work_20261128h/mirror/data_k3v3/library`) |
| Rule | exact 8-sound seed; 40-sound window; edit distance <= 10 (identity >= 0.75); >= 18 distinct bigrams; seeds with > 600 occurrences skipped |
| Folding | e/ē, o/ō, Dravidian l/r, nasal before a stop |
| Hits | 35,124 real windows; 0 on shuffled units |
| Known loci recovered (positive control) | 399 of 514 |
| New groups | 101 (32 at identity >= 0.85); 56 with grid cells, all 56 re-read from `release_v4/grids` and confirmed; 45 from line strands |
| Chapters with a new group | 44 |
| Grid rows, spirals, rings, pillars | no hits |
| Tamil, Telugu | no hits |
| Rāmāyaṇa, Tattvārthasūtra, Ṛg-, Sāma-, Atharvaveda, Maitrāyaṇī Saṃhitā | no hits |

By work: Bhagavad Gītā 30, Vimal Bhakti Saṅgrah (anthology) 18, Ādipurāṇa 11, Jinasahasranāma 9, Harivaṃśapurāṇa 4, stotra anthology 4, Uttarapurāṇa 4, others 21.

Notable: Nārāyaṇa sūkta line (ch. 34, matched in a Vaikhānasa text), the Mahābhārata opening verse nārāyaṇaṃ namaskṛtya (ch. 36), the Ṛṣimaṇḍala verse arham ity akṣaraṃ brahma (ch. 50).

Limits: a group is a machine match, not an edition; work attribution follows the first matching library file and shared verses may belong elsewhere; the Pravacanasāra hit matches commentary prose; groups are merged by shared source text, so the count is not a count of distinct verses. K6 (unknown-text search) not run: the K3 models score real and shuffled lines at chance (AUC 0.50-0.53).

Files: match.cpp, run.py, analyze.py, check.py, dedupe.py, out/new_passages.json, out/chNN.json.
