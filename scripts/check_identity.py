"""Re-read every passage of site/data/hidden_passages.json from its grid cells and recompute its identity.

For each row: the letters at its cells (site/data/grids_*.json, symbols.json) must equal its `read` field, and
the identity recomputed from `read` and `text` must round to its `id` field and be 0.60 or more.
Identity = letters of the grid reading that align, in order, with the best-matching stretch of the source,
divided by the grid letters. Also printed: the counts below 75 % and 65 % (unrounded), the same passages counted
by edit distance against the best-fitting stretch of the source (a stricter measure), and how many cells are shared.
An unreadable cell listed in a passage is written '?' and is left out of the identity; the script also prints the
counts with every '?' counted as a letter that does not match.
Last, every row must equal its row of data/hidden_passages.csv (written by scripts/build_data_zip.py), so a row
removed or changed in one file only is caught. The source labels themselves are not checked against an edition here."""
import collections, csv, difflib, itertools, json, pathlib, re, sys
SITE = pathlib.Path(__file__).resolve().parents[1] / 'site/data'
ROWS = json.load(open(SITE / 'hidden_passages.json', encoding='utf-8'))['rows']
SYM = {e['code']: e['letter'] for e in json.load(open(SITE / 'symbols.json', encoding='utf-8'))}
GRID = {(g['chapter'], g['sheet'], g['row']): g['cells'].split() for f in SITE.glob('grids_*.json') for g in json.load(open(f, encoding='utf-8'))}

def norm(s):
    for a, b in [('ē', 'e'), ('ō', 'o'), ('ṅ', 'ṃ'), ('ñ', 'ṃ'), ('ṝ', 'ṛ')]: s = s.lower().replace(a, b)
    return re.sub('[^a-zāīūṛḷṃḥṭḍṇśṣ]', '', s)
def aligned(a, b): return sum(m.size for m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks())
def identity(read, text):
    a, b = norm(read), norm(text)
    if len(b) > len(a): return max(aligned(a, b[j:j + len(a)]) for j in range(len(b) - len(a) + 1)) / len(a)
    return aligned(a, b) / len(a)
def edit_identity(read, text):
    """1 - (fewest edits that turn the grid reading into some stretch of the source) / grid letters."""
    a, b = norm(read), norm(text); prev = [0] * (len(b) + 1)
    for i, x in enumerate(a, 1):
        cur = [i] + [0] * len(b)
        for j, y in enumerate(b, 1): cur[j] = min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (x != y))
        prev = cur
    return 1 - min(prev) / len(a)
def cells(r):
    out = [tuple(map(int, t.split('.'))) for t in r['cells'].split()]
    return [c if len(c) == 4 else (r['ch'][0], *c) for c in out]

fails, ids, eds, sets, idq, nq = [], [], [], [], [], []
for n, r in enumerate(ROWS, 1):
    cs = cells(r); sets.append(set(cs))
    letters = ''.join(SYM.get(int(v), '?') if v.isdigit() else '?' for v in (GRID[c[:3]][c[3] - 1] for c in cs))
    i = identity(r['read'], r['text']); ids.append(i); eds.append(edit_identity(r['read'], r['text']))
    q = r['read'].count('?'); nq.append(q); idq.append(i * len(norm(r['read'])) / (len(norm(r['read'])) + q))
    if letters != r['read']: fails.append((n, 'letters at the cells differ from the read field'))
    if len(cs) != r['n']: fails.append((n, 'cell count'))
    if round(i, 2) != r['id']: fails.append((n, f'identity {i:.4f} against stored {r["id"]}'))
    if i < 0.6: fails.append((n, f'identity {i:.4f} below 0.60'))
CSV = list(csv.DictReader(open(SITE.parents[1] / 'data/hidden_passages.csv', encoding='utf-8', newline='')))
if len(CSV) != len(ROWS): fails.append((0, f'{len(ROWS)} rows against {len(CSV)} in data/hidden_passages.csv'))
for n, (r, c) in enumerate(zip(ROWS, CSV), 1):
    want = [' '.join(map(str, r['ch'])), r['where'], r['dir'], 'Source not identified' if r['book'] == 'Other' else r['book'], r['loc'], str(r['n']), str(r['id']), r['text'], r['read'], r['cells']]
    if want != [c[k] for k in ('chapters', 'letter_position', 'direction', 'source', 'source_reference', 'letters', 'identity', 'source_text', 'grid_letters', 'cells')]: fails.append((n, 'differs from its row of data/hidden_passages.csv'))
share = collections.Counter()
where = collections.defaultdict(list)
for k, s in enumerate(sets):
    for c in s: where[c].append(k)
for ks in where.values():
    for a, b in itertools.combinations(ks, 2): share[(a, b)] += 1
half = sum(k / min(len(sets[a]), len(sets[b])) >= 0.5 for (a, b), k in share.items())
print(len(ROWS), 'passages;', sum(r['n'] for r in ROWS), 'cells listed;', len(where), 'distinct')
print('identity: lowest %.3f; below 75 %%: %d; below 65 %%: %d' % (min(ids), sum(i < .75 for i in ids), sum(i < .65 for i in ids)))
print("unreadable cells listed: %d in %d passages; with each counted as a letter that does not match: lowest %.3f; below 75 %%: %d; below 65 %%: %d; below 60 %%: %d" % (sum(nq), sum(x > 0 for x in nq), min(idq), sum(i < .75 for i in idq), sum(i < .65 for i in idq), sum(i < .6 for i in idq)))
print('by edit distance: lowest %.3f; below 60 %%: %d' % (min(eds), sum(e < .6 for e in eds)))
print('pairs of passages sharing a cell:', len(share), '; sharing half or more of the shorter:', half)
print(len(fails), 'failures')
for f in fails: print('FAIL', *f)
sys.exit(1 if fails else 0)
