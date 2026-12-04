"""Check the chapter 20 demonstration on the hidden-texts page (site/data/ch20_lanes.json) and its match marks.

The demonstration shows verse records 288-333 of chapter 20 (each once, in order; checked) and four columns of letters: the first and second
letters of the long verses, and the second-to-last and last letters of every verse. This script checks that
  - every letter shown is the letter the grid gives at that place (letters counted as in the first search:
    a consonant without a vowel is a letter; a verse is long at 30 letters or more),
then, for the three columns that carry a listed passage, checks that the column is that passage (same rule and
direction as the row of site/data/hidden_passages.json, and at least four in five of its letters are cells of that
row), and marks a letter as matching when it is one of the row's cells and aligns with the row's source text. Run after build_hidden_passages.py.
By default nothing is written: the script exits 1 if the file on disk differs from the checked marks. --write writes them."""
import difflib, json, pathlib, re, sys
SITE = pathlib.Path(__file__).resolve().parents[1] / 'site/data'
SYM = {x['code']: x['letter'] for x in json.load(open(SITE / 'symbols.json', encoding='utf-8'))}
CODE, CELL = {}, {}
for g in json.load(open(SITE / 'grids_9_20.json', encoding='utf-8')):
    if g['chapter'] == 20:
        for col, (v, o) in enumerate(zip(g['cells'].split(), g['order'].split()), 1):
            CODE[int(o)] = int(v) if v.isdigit() and 1 <= int(v) <= 64 else None; CELL[int(o)] = f"{g['sheet']}.{g['row']}.{col}"
VERSE = {v['n']: v for v in json.load(open(SITE / 'verses_9_20.json', encoding='utf-8')) if v['chapter'] == 20}
def units(v):
    """The letters of a verse record, each as the list of reading ranks of its cells."""
    out, pending = [], []
    for r in range(v['start'], v['end'] + 1):
        c = CODE[r]
        if c is not None and 1 <= c <= 27: out.append(pending + [r]); pending = []
        elif c is not None and 28 <= c <= 60:
            if pending: out.append(pending)
            pending = [r]
        else:
            if pending: out.append(pending); pending = []
            if c is not None and out: out[-1].append(r)
            else: out.append([r])
    if pending: out.append(pending)
    return out
def letters(v): return [''.join(SYM.get(CODE[r], '?') if CODE[r] is not None else '?' for r in u) for u in units(v)]
def picked(v, k):
    """Cells of the letter that column k takes from verse record v."""
    u = units(v)
    return {CELL[r] for r in ([u[0], u[1] if len(u) > 1 else [], u[-2] if len(u) > 1 else [], u[-1]][k])}
def norm(s):  # as _norm in build_hidden_passages.py
    for a, b in [('ē', 'e'), ('ō', 'o'), ('ṅ', 'ṃ'), ('ñ', 'ṃ'), ('ṝ', 'ṛ')]: s = s.replace(a, b)
    return re.sub('[^a-zāīūṛḷṃḥṭḍṇśṣ]', '', s.lower())
P = SITE / 'ch20_lanes.json'; C = json.load(open(P, encoding='utf-8')); bad = []
if [l['v'] for l in C['lines']] != list(range(288, 334)): bad.append('the lines must be verse records 288 to 333, each once, in order')
for l in C['lines']:
    u = letters(VERSE[l['v']]); long_ = len(u) >= 30
    want = [u[0] if long_ else '', u[1] if long_ else '', u[-2] if len(u) > 1 else '', u[-1]]
    want = ['' if '?' in x else x for x in want]  # an unreadable sign is shown as a blank
    if want != l['u'] or long_ != l['long'] or ''.join(u) != l['roman']: bad.append(l['v'])
ROWS = [r for r in json.load(open(SITE / 'hidden_passages.json', encoding='utf-8'))['rows'] if 20 in r['ch']]
PASSAGE = {0: ('Tiloyapaṇṇatti', 'mahādhikāra 1 v. 2–3', 'Tiloyapaṇṇatti 1.2', 'first letter of long verse', 'down'), 2: ('Bhagavad Gītā', 'v. 1.21', 'Bhagavad Gītā 1.21', 'second-to-last letter of line', 'up'),
           3: ('Nītisāra', 'single text v. 91', 'Nītisāra 91', 'last letter of line', 'down')}
if [(l['k'], l['dir']) for l in C['lanes']] != [(0, 'down'), (1, 'down'), (2, 'up'), (3, 'down')]: bad.append('the four columns must be first, second, second-to-last and last letters, read down, down, up and down')
for k, (book, loc, label, where, direction) in PASSAGE.items():
    row = [r for r in ROWS if r['book'] == book and r['loc'] == loc]
    if len(row) != 1: bad.append(('no single table row', book, loc)); continue
    lane = C['lanes'][k]; lane['book'] = label; lane.pop('match', None); lane.pop('n', None)
    if (row[0]['where'], row[0]['dir'], lane['dir']) != (where, direction, direction): bad.append(('rule or direction differs from the table row', label))
    cells = set(row[0]['cells'].split())
    lines = [l for l in C['lines'] if l['u'][k]]
    if lane['dir'] == 'up': lines = lines[::-1]
    s, span = '', []
    for l in lines: a = len(s); s += norm(l['u'][k]); span.append((a, len(s)))
    hit = [False] * len(s)
    for b in difflib.SequenceMatcher(None, s, norm(row[0]['text']), autojunk=False).get_matching_blocks():
        hit[b.a:b.a + b.size] = [True] * b.size
    inside = [picked(VERSE[l['v']], k) <= cells for l in lines]  # the letter is one of the table row's own cells
    if sum(inside) < 0.8 * len(lines): bad.append(('column is not the table row', label, sum(inside), len(lines)))
    for l, (a, b), i in zip(lines, span, inside): l['ok'][k] = bool(i and b > a and all(hit[a:b]))
    print(label, ':', sum(inside), 'of', len(lines), 'letters shown are cells of the table row;', sum(l['ok'][k] for l in lines), 'match the source')
if any(l['ok'][k] is not None for l in C['lines'] for k in range(4) if k not in PASSAGE or not l['u'][k]): bad.append('a column with no listed passage, or an empty place, carries match marks')
print(len(C['lines']), 'verse records;', len(bad), 'failures', bad)
if bad: sys.exit(1)
C['source'] = {'checked_by': 'scripts/check_ch20_demo.py'}
out = json.dumps(C, ensure_ascii=False, separators=(',', ':'))
if '--write' in sys.argv: P.write_text(out, encoding='utf-8')
elif out != P.read_text(encoding='utf-8'): print('FAIL site/data/ch20_lanes.json differs from the checked marks; run with --write'); sys.exit(1)
