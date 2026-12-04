"""Check the letter-by-letter cards (site/data/hidden_texts.json) against the grids and their match marks.

Each card spells one source verse: pairs of [grid letter, source letter, match, verse index], and the verse records
the grid letters were taken from (title, letters, index of the picked letter, chapter, first rank, last rank, ranks
of the picked letter's cells). For every card this script checks that
  - each verse record it names is a record of site/data/verses_*.json (same chapter, first and last rank, title and
    letters; the picked letter's cells are that letter of the record), and the records follow one another in the
    direction the rule states,
  - the picked letter of each verse record is at the position the card's rule names (first, last, second-to-last ...),
  - the cells at the stored ranks spell exactly the grid letter shown,
then lights each pair whose two letters are equal (e = ē and o = ō; an unreadable cell never matches) and sets
the card's count [letters that match, letters of the source verse]. The count must equal the audited count in
data/hidden_texts.csv. Where the stored layout gives another count, the letters are laid out again by the alignment
of siritools, and that row's two letter columns in the CSV are taken from the same layout.

By default nothing is written: the script exits 1 if the files on disk differ from the checked layout. With --write
it writes the marks, counts and layouts to site/data/hidden_texts.json and data/hidden_texts.csv. Exits 1 on any failure."""
import json, pathlib, re, sys
SITE = pathlib.Path(__file__).resolve().parents[1] / 'site/data'
SYM = {x['code']: x['letter'] for x in json.load(open(SITE / 'symbols.json', encoding='utf-8'))}
LET, COD = {}, {}
for f in SITE.glob('grids_*.json'):
    for g in json.load(open(f, encoding='utf-8')):
        for v, o in zip(g['cells'].split(), g['order'].split()):
            LET[(g['chapter'], int(o))] = SYM.get(int(v), '?') if v.isdigit() else '?'
            COD[(g['chapter'], int(o))] = int(v) if v.isdigit() and 1 <= int(v) <= 64 else None
def unit_ranks(ch, vs, ve, apart=()):
    """The letters of a verse record, each as the reading ranks of its cells (a consonant without a vowel is a letter).
    A sign 61-64 joins the letter before it, except the signs named in `apart`, which stand alone: the cards were
    cut with signs 63 and 64 standing alone."""
    out, pending = [], []
    for r in range(vs, ve + 1):
        c = COD[(ch, r)]
        if c is not None and 1 <= c <= 27: out.append(pending + [r]); pending = []
        elif c is not None and 28 <= c <= 60:
            if pending: out.append(pending)
            pending = [r]
        else:
            if pending: out.append(pending); pending = []
            if c is not None and out and c not in apart: out[-1].append(r)
            else: out.append([r])
    if pending: out.append(pending)
    return out
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from siritools import align, script
import csv
CP = SITE.parents[1] / 'data/hidden_texts.csv'; CSV = list(csv.DictReader(open(CP, encoding='utf-8', newline='')))
WRITE = '--write' in sys.argv
VREC = {(v['chapter'], v['start']): v for f in SITE.glob('verses_*.json') for v in json.load(open(f, encoding='utf-8'))}
bare = lambda s: re.sub(r'[\s?:…]', '', s)  # letters only: the two files mark an unreadable cell differently
def same_unit(ch, stored, ranks):
    """A stored letter against the grid: equal, or one of the two ways the cards write a cell differently
    (signs 63 and 64 as '?'; the vowels 14 and 15 after their consonant without the vowel sign)."""
    codes = [COD[(ch, q)] for q in ranks]; grid = ''.join(LET[(ch, q)] for q in ranks)
    return stored == grid or (stored == '?' and codes in ([63], [64])) or (codes[-1] in (14, 15) and stored and grid.startswith(stored) and len(stored) < len(grid))
def norm(s): return script.norm(s, 'exact')  # the level of data/hidden_texts.csv: e = ē and o = ō; an unreadable cell never matches
POS = {'first': 0, 'last': -1, 'second-to-last': -2, 'fifth letter from the end': -5}
P = SITE / 'hidden_texts.json'; cards = json.load(open(P, encoding='utf-8')); bad = []; letters = changed = csv_changed = relaid = 0
if len(cards) != len(CSV): bad.append((len(cards), '', 'the number of cards differs from data/hidden_texts.csv'))
for i, h in enumerate(cards[:len(CSV)]):
    k = next(v for w, v in POS.items() if h['rule'].startswith(w))
    for title, units, ui, ch, vs, ve, rk in h['verses']:
        v = VREC.get((ch, vs))
        if not v or v['end'] != ve: bad.append((i, title, 'not a verse record of site/data/verses_*.json'))
        elif v['title'] != title or bare(v['letters']) != bare(units): bad.append((i, title, 'title or letters differ from the verse record'))
        else:
            n = len(units.split(' '))
            us = units.split(' ')
            if not any(len(U) == n and U[ui] == rk and all(same_unit(ch, a, b) for a, b in zip(us, U)) for U in (unit_ranks(ch, vs, ve), unit_ranks(ch, vs, ve, (63, 64)))): bad.append((i, title, 'the stored letters are not the letters of the verse record, or the picked letter is not at the stored place'))
    order = [(v[3], v[4]) for v in h['verses']]
    if order != sorted(order, reverse=h['rule'].endswith('read up')) or len(set(order)) != len(order): bad.append((i, h['verse'], 'verse records out of reading order'))
    vi = [p[3] for p in h['pairs'] if p[3] is not None and p[3] >= 0]
    if not vi or vi != list(range(vi[0], vi[0] + len(vi))): bad.append((i, h['verse'], 'the pairs do not take the verse records one after another'))
    if any(bool(p[0]) != (p[3] is not None and p[3] >= 0) for p in h['pairs']): bad.append((i, h['verse'], 'a grid letter without its verse record, or a verse record without a letter'))
    if (h['work'], h['verse']) != (CSV[i]['text'], CSV[i]['verse']): bad.append((i, h['verse'], 'work or verse differs from data/hidden_texts.csv'))
    for p in h['pairs']:
        if p[3] is not None and p[3] >= 0:
            title, units, ui, ch, vs, ve, rk = h['verses'][p[3]]; u = units.split(' '); letters += 1
            if not -len(u) <= ui < len(u): bad.append((i, title, 'no such letter in the verse record')); continue
            if (ui if k >= 0 else ui - len(u)) != k: bad.append((i, title, 'position'))
            if not (vs <= min(rk) and max(rk) <= ve): bad.append((i, title, 'ranks outside the verse'))
            if ''.join(LET[(ch, q)] for q in rk) != p[0] or u[ui] != p[0]: bad.append((i, title, 'letter'))
    # light the pairs that are equal; where the stored layout then disagrees with the audited count of
    # data/hidden_texts.csv, lay the letters out again by the alignment of siritools (the one behind that count)
    want = [int(CSV[i]['letters_matched']), int(CSV[i]['letters_in_source'])]
    G = [p for p in h['pairs'] if p[0]]; S = [p[1] for p in h['pairs'] if p[1]]
    new = []
    for p in h['pairs']:
        g = norm(p[0] or ''); new.append([p[0], p[1], int(bool(g) and '?' not in g and g == norm(p[1] or '')), p[3]])
    if [sum(q[2] for q in new), len(S)] != want:
        al = align.align([p[0] for p in G], S, 'exact'); relaid += 1
        new = [[q[0], '', 0, q[3]] for q in G[:al.start]]
        for gi, si in al.pairs:
            g = norm(G[gi][0]) if gi is not None else ''
            ok = int(si is not None and bool(g) and '?' not in g and g == norm(S[si]))
            new.append([G[gi][0] if gi is not None else '', S[si] if si is not None else '', ok, G[gi][3] if gi is not None else -1])
        new += [[q[0], '', 0, q[3]] for q in G[al.end:]]
        assert [q[0] for q in new if q[0]] == [q[0] for q in G] and [q[1] for q in new if q[1]] == S
    idn = [sum(q[2] for q in new), len(S)]
    if idn != want: bad.append((i, h['verse'], 'count differs from data/hidden_texts.csv', idn, want))
    changed += sum(a[2] != b[2] for a, b in zip(new, h['pairs'])) if len(new) == len(h['pairs']) else 0
    changed += idn != h['identity']; h['pairs'] = new; h['identity'] = idn
    gl = ' '.join(q[0] or '-' for q in new) + ' '; sl = ' '.join(q[1] or '-' for q in new) + ' '
    if (CSV[i]['grid_letters'].strip(), CSV[i]['source_letters'].strip()) != (gl.strip(), sl.strip()): CSV[i]['grid_letters'], CSV[i]['source_letters'] = gl, sl; csv_changed += 1
print(len(cards), 'cards;', letters, 'grid letters checked;', len(bad), 'failures;', changed, 'marks or counts reset;', relaid, 'cards laid out again;', csv_changed, 'rows of data/hidden_texts.csv rewritten')
for b in bad: print('FAIL', b)
if bad: sys.exit(1)
out = json.dumps(cards, ensure_ascii=False, separators=(',', ':'))
if not WRITE:
    stale = [n for n, d in (('site/data/hidden_texts.json', out != P.read_text(encoding='utf-8')), ('data/hidden_texts.csv', bool(csv_changed))) if d]
    if stale: print('FAIL', ', '.join(stale), 'differ from the checked layout; run with --write'); sys.exit(1)
    sys.exit(0)
P.write_text(out, encoding='utf-8')
if csv_changed:
    with open(CP, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(CSV[0].keys()), lineterminator='\n'); w.writeheader(); w.writerows(CSV)
