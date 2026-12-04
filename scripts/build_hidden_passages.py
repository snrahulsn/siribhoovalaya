"""Build site/data/hidden_passages.json: 517 rows of HIDDEN_PASSAGES_v4_loci.csv + 101 K5 groups (29 Nov 2026)."""
import csv, json, hashlib, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[1] / 'data/build_inputs'  # copies of the research-run files, see README there
V4 = ROOT / 'HIDDEN_PASSAGES_v4_loci.csv'
V3 = ROOT / 'HIDDEN_PASSAGES_v3_loci.csv'  # rows not in v3 = newly found (30 Nov 2026)
KEY = lambda r: (r['chapter'], r['layer'], r['direction'], r['source'][:30])
OLD = {KEY(r) for r in csv.DictReader(open(V3, encoding='utf-8'))}
K5 = ROOT / 'k5_new_passages.json'
OUT = pathlib.Path(__file__).resolve().parents[1] / 'site/data/hidden_passages.json'
NAME = {
 'Bhagavad Gita': 'Bhagavad Gītā', 'Tiloyapannatti': 'Tiloyapaṇṇatti', 'Jinasahasranama': 'Jinasahasranāma',
 'Vimal Bhakti Sangrah': 'Vimal Bhakti Saṅgrah', 'Nitisara': 'Nītisāra', 'Adipurana/Jinasahasranama': 'Ādipurāṇa (Jinasahasranāma)',
 'Caityabhakti': 'Caityabhakti', 'Nirvana-kanda': 'Nirvāṇakāṇḍa', 'Amitagati Samayikapatha': 'Amitagati, Sāmāyikapāṭha',
 'Satkhandagama/Dhavala ed.': 'Ṣaṭkhaṇḍāgama (Dhavalā)', 'Samadhibhakti': 'Samādhibhakti',
 'MDJG13': 'Tattvānuśāsana / Nītisāra volume (1918)', 'MDJG13 volume': 'Tattvānuśāsana / Nītisāra volume (1918)',
 'Amitagati': 'Amitagati, Sāmāyikapāṭha', 'Srutavatara (2007 ed. p.496)': 'Śrutāvatāra', 'Siddhabhakti': 'Siddhabhakti',
 'Santibhakti': 'Śāntibhakti', 'Other': 'Other', 'Niyamasara': 'Niyamasāra', 'Samayasara': 'Samayasāra',
 'Samanasuttam': 'Samaṇasuttaṃ', 'Kalyanamandira/Bhaktamara vol.': 'Kalyāṇamandira',
 'vimal_bhakti': 'Vimal Bhakti Saṅgrah', 'adipurana_jinasena': 'Ādipurāṇa', 'jinasahasranama': 'Jinasahasranāma',
 'harivamsapurana': 'Harivaṃśapurāṇa', 'jain_stotra_anthology': 'Jain hymn anthology', 'uttarapurana': 'Uttarapurāṇa',
 'caityabhakti': 'Caityabhakti', 'padmanandi': 'Padmanandi-pañcaviṃśati', 'samadhibhakti': 'Samādhibhakti',
 'satkhandagama_5': 'Ṣaṭkhaṇḍāgama (Dhavalā)', 'satkhandagama_8': 'Ṣaṭkhaṇḍāgama (Dhavalā)', 'satkhandagama_9': 'Ṣaṭkhaṇḍāgama (Dhavalā)',
 'mahapurana_puspadanta_1': 'Mahāpurāṇa of Puṣpadanta', 'pravacanasara': 'Pravacanasāra', 'vaikhanasa': 'Vaikhānasa text',
 'nirvanabhakti': 'Nirvāṇabhakti', 'bhagavata': 'Bhāgavata Purāṇa', 'madhvamahabharatatatparya': 'Mahābhārata-tātparya-nirṇaya',
 'kasayapahuda_1': 'Kasāyapāhuḍa', 'rsimandala': 'Ṛṣimaṇḍala', 'kalyanamandira': 'Kalyāṇamandira', 'siddhabhakti': 'Siddhabhakti',
 'anagaradharmamrta': 'Anagāradharmāmṛta',
}
POS = {'E1': 'last letter', 'E2': 'second-to-last letter', 'E2E1': 'last two letters', 'S1S2': 'first two letters'}
UNIT = {'short_line': 'short line', 'long_verse': 'long verse', 'pada': 'quarter-verse', 'half_verse': 'half-verse'}
def k5_where(rule):
    p = rule.split('.')
    if p[0] == 'B':
        return POS[p[1]] + ' of line', p[2]
    unit, kind, pos, order, d = p[1], p[2], p[3], p[4], p[5]
    name = POS[pos] if kind != 'varna' else {'E1': 'last sound', 'E2': 'second-to-last sound', 'E2E1': 'last two sounds', 'S1S2': 'first two sounds'}[pos]
    w = f"{name} of {UNIT[unit]}" + (', alternate halves' if order != 'natural' else '')
    return w, d
SITE = OUT.parent
SYM = {x['code']: x['letter'] for x in json.load(open(SITE / 'symbols.json', encoding='utf-8'))}
GRID = {(g['chapter'], g['sheet'], g['row']): g['cells'].split() for f in SITE.glob('grids_*.json') for g in json.load(open(f, encoding='utf-8'))}
rows = []
BHAKTI = {'Siddhabhakti': 'Siddhabhakti', 'Samādhibhakti': 'Samādhibhakti', 'Vīrabhakti': 'Vīrabhakti', 'Ācāryabhakti': 'Ācāryabhakti'}
FULL = {tuple(k.split('|')): v for k, v in json.load(open(ROOT / 'cell_overrides.json', encoding='utf-8')).items()}
for r in csv.DictReader(open(V4, encoding='utf-8')):
    bc = '' if r['verse_start'].startswith(r['book_chapter'] + '.') else r['book_chapter']
    loc = ' '.join(x for x in [bc, ('v. ' + r['verse_start'] + ('–' + r['verse_end'] if r['verse_end'] not in ('', r['verse_start']) else '')) if r['verse_start'] else ''] if x)
    book = NAME[r['work_name']]
    if book == 'Siddhabhakti' and r['address_work'] in BHAKTI: book = BHAKTI[r['address_work']]  # the file holds several bhaktis
    if KEY(r) in FULL: r['cells'] = FULL[KEY(r)]  # strand cells the first extraction passed over (see README)
    rows.append({'ch': [int(r['chapter'])], 'where': r['layer'], 'dir': r['direction'], 'book': book,
                 'loc': loc, 'n': int(r['letters'] or len(r['source'])), 'id': round(float(r['identity']), 2) if r['identity'] else None, 'text': r['source'], 'read': r['strand'], 'cells': ' '.join(c.replace(':', '.') for c in r['cells'].split(';')), 'set': 'table', **({'new': '2026-11-30'} if KEY(r) not in OLD else {})})
import sys; sys.path.insert(0, str(pathlib.Path(__file__).parent)); import line_cells
import difflib
def _k5_row(x, cells, rule):
    w, d = k5_where(rule)
    chs = sorted({c for c, *_ in cells})  # chapters the listed cells actually lie in
    return {'ch': chs, 'where': w, 'dir': d, 'book': NAME[x['work']], 'loc': '', 'n': 40, 'id': round(1 - x['dist'] / 40, 2), 'text': x['source'],
            'read': ''.join(SYM.get(int(v), '?') if (v := GRID[(c, sh, rw)][col - 1]).isdigit() else '?' for c, sh, rw, col in cells),
            'cells': ' '.join(f'{c}.{sh}.{rw}.{col}' if len(chs) > 1 else f'{sh}.{rw}.{col}' for c, sh, rw, col in cells), 'set': 'search', 'new': '2026-11-29'}
for x in json.load(open(K5, encoding='utf-8')):
    if x['cells']:
        rows.append(_k5_row(x, x['cells'], x['rule'])); continue
    # Line-rule finds were stored without cells; recover them from the line division. A group may hold the
    # same verse in two chapters under two line rules (K5 grouped by source). For each chapter x line rule,
    # scan the whole strand for the 40 sounds that match the source best. The best placement of the group
    # is always kept; a second chapter is kept as its own row when it matches at 75 % or better.
    cand = []
    for ch in x['chapters']:
        for rule in [r for r in x['rules'] if r.startswith('B.')]:
            best = (-1,); q = 0
            while True:
                c = line_cells.cells_for(ch, rule, q)
                if not c or len(c) < 40: break
                t = ''.join(SYM.get(int(v), '?') if (v := GRID[(ch, sh, rw)][col - 1]).isdigit() else '?' for sh, rw, col in c)
                sc = difflib.SequenceMatcher(None, line_cells.nz(t), line_cells.nz(x['source'])).ratio()
                if sc > best[0]: best = (sc, ch, rule, c)
                q += 1
            if best[0] >= 0: cand.append(best)
    cand.sort(key=lambda b: -b[0])
    for k, (sc, ch, rule, c) in enumerate(cand):
        if k == 0 or (sc >= 0.75 and ch not in {b[1] for b in cand[:k]}):
            rows.append(_k5_row(x, [[ch, *cc] for cc in c], rule))
# One source of truth: 'read' = the grid letters of the listed cells; 'id' = identity of those letters
# against the best-aligned stretch of the source text, one metric for every row.
def _norm(s):
    for a, b in [('ē', 'e'), ('ō', 'o'), ('ṅ', 'ṃ'), ('ñ', 'ṃ'), ('ṝ', 'ṛ')]: s = s.replace(a, b)
    return re.sub('[^a-zāīūṛḷṃḥṭḍṇśṣ]', '', s.lower())
def _ident(s, t):
    s, t = _norm(s), _norm(t)
    if len(t) > len(s):  # compare with the source window of the same length that matches best
        return max(sum(b.size for b in difflib.SequenceMatcher(None, s, t[j:j + len(s)], autojunk=False).get_matching_blocks()) / max(1, len(s))
                   for j in range(len(t) - len(s) + 1))
    return sum(b.size for b in difflib.SequenceMatcher(None, s, t, autojunk=False).get_matching_blocks()) / max(1, len(s))  # share of grid letters
# The Gītā reference text: GRETIL, sounds only, one half-verse per line; a line ending 'cc' closes a verse.
# Line-end marks ('aa', 'cc') and speaker lines (… uvāca) are not verse text and are left out of the clean text.
_G = ROOT / 'bhagavadgita_gretil.txt'
_CNT = [47, 72, 43, 42, 29, 47, 30, 28, 34, 42, 55, 20, 34, 27, 20, 24, 28, 78]
_LAB = [f'{c + 1}.{v + 1}' for c in range(18) for v in range(_CNT[c])]
_GS, _GO, _GV, _k, _cur = '', [], [], 0, ''
for _ln in _G.read_text(encoding='utf-8').split('\n')[2:]:  # the first two lines are the file header
    _GS += _norm(_ln); _GO += [_k] * len(_ln)
    if not (_ln.endswith('uvāca') and len(_ln) < 30): _cur += re.sub('(aa|cc)$', '', _ln)
    if _ln.endswith('cc'): _GV.append(_cur); _cur = ''; _k += 1
assert _k == 700 and len(_GV) == 700
def _gita_locate(r):
    """Verse number(s) of a Gītā row that has none, from where its source letters stand in the GRETIL text."""
    t = _norm(r['text'])
    m = difflib.SequenceMatcher(None, _GS, t, autojunk=False).find_longest_match(0, len(_GS), 0, len(t))
    if m.size < 12: return
    j = m.a - m.b
    a, b = _GO[max(j, 0)], _GO[min(j + len(t) - 1, len(_GO) - 1)]
    r['loc'] = 'v. ' + (_LAB[a] if a == b else f'{_LAB[a]}–{_LAB[b]}')
def _gita_clean(r):
    """Replace the source excerpt of a Gītā row by the clean verse text that its grid letters match best."""
    v = re.findall(r'\d+\.\d+', r['loc'])
    a, b = _LAB.index(v[0]), _LAB.index(v[-1])
    lo, hi = max(0, a - 1), min(699, b + 1)
    span = ''.join(_GV[lo:hi + 1])  # the verse(s) and one neighbour on each side
    sn, tn, n = _norm(r['read']), _norm(span), len(_norm(r['read']))
    assert len(tn) == len(span)
    j = 0 if len(tn) <= n else max(range(len(tn) - n + 1), key=lambda j: sum(x.size for x in difflib.SequenceMatcher(None, sn, tn[j:j + n], autojunk=False).get_matching_blocks()))
    r['text'] = span[j:j + n]
    # the address names every verse the excerpt touches
    touched, at = [], 0
    for k in range(lo, hi + 1):
        if at < j + len(r['text']) and at + len(_GV[k]) > j: touched.append(k)
        at += len(_GV[k])
    r['loc'] = 'v. ' + (_LAB[touched[0]] if len(touched) == 1 else f'{_LAB[touched[0]]}–{_LAB[touched[-1]]}')
for r in rows:
    toks = [list(map(int, t.split('.'))) for t in r['cells'].split()]
    r['read'] = ''.join(SYM.get(int(v), '?') if (v := GRID[(c, sh, rw)][col - 1]).isdigit() else '?'
                        for c, sh, rw, col in ([r['ch'][0], *t] if len(t) == 3 else t for t in toks))
    r['n'] = len(toks)
    if r['book'] == 'Bhagavad Gītā':
        if not re.search(r'\d+\.\d+', r['loc']): _gita_locate(r)
        if re.search(r'\d+\.\d+', r['loc']) and 'anthology' not in r['loc']: _gita_clean(r)
        elif 'anthology' in r['loc']:  # matched no Gītā verse: a verse of the anthology itself
            r['book'], r['loc'] = 'Mahāsubhāṣita-saṃgraha (anthology)', r['loc'].replace('anthology sequence ', '')
    r['_id'] = _ident(r['read'], r['text']); r['id'] = round(r['_id'], 2)
rows = [r for r in rows if r['_id'] >= 0.6]  # retention bar of the passage table
# The 'Śrutāvatāra' rows match a Kannada text printed in the appendix of the 2007 Siribhūvalaya edition itself
# (reports/DATING_DOSSIER.md): the editors' own reading of this poem, not an outside work. Not counted.
rows = [r for r in rows if r['book'] != 'Śrutāvatāra']
# A strand must skip letters: if its cells cover more than half of the reading-order span they run through,
# it is the main poem read nearly in order (short quarter-verses), not a hidden text. Not counted.
ORD = {(g['chapter'], g['sheet'], g['row'], k + 1): int(o) for f in SITE.glob('grids_*.json') for g in json.load(open(f, encoding='utf-8')) for k, o in enumerate(g['order'].split())}
def _dense(r):
    by = {}
    for t in r['cells'].split():
        p = list(map(int, t.split('.'))); p = p if len(p) == 4 else [r['ch'][0], *p]
        by.setdefault(p[0], []).append(ORD[tuple(p)])
    return max(len(v) / (max(v) - min(v) + 1) for v in by.values())
def _dense_window(r, w=20):
    # the same test on every run of 20 listed cells within one sheet: catches a row that is the main poem in order for part of its length
    cs = [(p if len(p) == 4 else [r['ch'][0], *p]) for p in (list(map(int, t.split('.'))) for t in r['cells'].split())]
    worst = 0
    for a in range(max(1, len(cs) - w + 1)):
        win = cs[a:a + w]
        if len({(c[0], c[1]) for c in win}) != 1: continue
        o = [ORD[tuple(c)] for c in win]
        worst = max(worst, len(o) / (max(o) - min(o) + 1))
    return worst
rows = [r for r in rows if _dense(r) <= 0.5 and _dense_window(r) <= 0.5]
# One passage, one row: when at least 90 % of a row's cells lie inside a longer row, the two are the same grid letters
# matched in two reference files (a hymn and its reprint in an anthology). Keep the longer; prefer the work's own title.
def _cset(r): return {tuple(p if len(p) == 4 else [r['ch'][0], *p]) for p in (list(map(int, t.split('.'))) for t in r['cells'].split())}
_cs = [_cset(r) for r in rows]; _drop = set()
for i, a in enumerate(_cs):
    for j, b in enumerate(_cs):
        if i != j and j not in _drop and len(a) < len(b) and len(a & b) >= 0.9 * len(a):
            _drop.add(i)
            if rows[j]['book'] == 'Vimal Bhakti Saṅgrah': rows[j]['book'], rows[j]['loc'] = rows[i]['book'], rows[i]['loc']
rows = [r for k, r in enumerate(rows) if k not in _drop]
# Labels by the work actually matched, not the volume it was found in (reports/DATING_DOSSIER.md §1).
for r in rows:
    c = r['ch'][0]
    if r['book'] == 'Tattvānuśāsana / Nītisāra volume (1918)':
        # Checked against the 1918 page images (research/sources/jainqq_003104): ch. 26-27 = Pātrakesari-stotra
        # vv. 43, 50 (p. 139; Vādirāja's Adhyātmāṣṭaka starts p. 140); ch. 55-57 = Amitagati's Dvātriṃśatikā
        # vv. 25-31 (pp. 145-146; Śrīcandra's Vairāgya-maṇimālā starts p. 147); ch. 58 = Padmasiṃha, Jñānasāra v. 61.
        r['book'] = {26: 'Pātrakesari-stotra', 27: 'Pātrakesari-stotra', 55: 'Amitagati, Sāmāyikapāṭha',
                     56: 'Amitagati, Sāmāyikapāṭha', 57: 'Amitagati, Sāmāyikapāṭha',
                     58: 'Padmasiṃha, Jñānasāra'}.get(c, 'Jain hymn anthology')
    elif r['book'] == 'Bhāgavata Purāṇa' and 'sarasvatīṃvyāsaṃ' in r['text']:
        r['book'] = 'Mahābhārata (opening verse)'
    elif r['book'] == 'Vaikhānasa text' and 'sahasraśīrṣaṃdevaṃ' in r['text']:
        r['book'] = 'Nārāyaṇa hymn'
    elif 'sumatipadmaprabha' in r['text'] or 'kuṃthuaramallimunisuvra' in r['text']:
        r['book'] = 'List of the 24 Jinas'
    elif r['book'] == 'Mahābhārata-tātparya-nirṇaya' and 'vrajāmiśa' in r['text']:
        r['book'] = 'Vaiṣṇava prayer verse (smṛte sakala-kalyāṇa)'  # a stock verse; the matched file was Madhva's work
    elif r['book'] == 'Ṣaṭkhaṇḍāgama (Dhavalā)':
        r['book'] = 'Dhavalā edition (quoted verses)'
    elif r['book'] == 'Samayasāra' and r['loc'] == 'single text v. 21':
        r['loc'] = 'gāthā 18 (21 in Jayasena’s numbering)'  # the source page prints both numbers: (18) and ॥21॥
# Whole-book-search rows carry the name of the first library file that matched. Where the matched letters stand
# in the Jinasahasranāma (which the Ādipurāṇa contains and the anthologies reprint), name that hymn.
_J = _norm((ROOT / 'jinasahasranama.txt').read_text(encoding='utf-8').replace('\n', ''))
for r in rows:
    if r['set'] == 'search' and r['book'] in ('Ādipurāṇa', 'Jain hymn anthology', 'Vimal Bhakti Saṅgrah', 'Uttarapurāṇa'):
        t = _norm(r['text'])
        m = difflib.SequenceMatcher(None, _J, t, autojunk=False).find_longest_match(0, len(_J), 0, len(t))
        j = max(0, m.a - m.b)
        if m.size >= 12 and _ident(t, _J[j:j + len(t)]) >= 0.75: r['book'] = 'Jinasahasranāma'
    if 'oṃkārāyanamo' in _norm(r['text']) or 'viṃdusayuktanity' in _norm(r['text']) or 'bindusaṃyuktaṃnity' in _norm(r['text']):
        r['book'] = 'Oṃkāra verse (oṃkāraṃ bindusaṃyuktaṃ)'  # a common benediction verse printed in many books
rows.sort(key=lambda r: (r['ch'][0], r['where'], r['book']))
# Attach each letter-by-letter entry of hidden_texts.json (tiles, meaning, grid viewer) to its passage row.
HT = json.load(open(OUT.parent / 'hidden_texts.json', encoding='utf-8'))
norm = lambda t: re.sub(r'[^a-zāīūṛṝḷēōṃḥṅñṭḍṇśṣ]', '', t.lower())
miss = []
for i, h in enumerate(HT):
    book = NAME.get(h['work'], h['work']).split(' (')[0]
    cand = [r for r in rows if set(r['ch']) & set(h['chapters']) and 'hx' not in r]
    src = norm(''.join(q[1] or '' for q in h['pairs']))
    def score(r):
        t = norm(r['text']); s = 0
        if any(src[k:k + 10] in t for k in range(0, max(1, len(src) - 10), 5)): s += 3
        if h['verse'] and re.search(r'(^|\D)' + re.escape(h['verse']) + r'(\D|$)', r['loc']) or any(re.search(r'v\. (\d+)–(\d+)', r['loc']) and int(m[0]) <= int(v) <= int(m[1]) for m in [re.search(r'v\. (\d+)–(\d+)', r['loc']) and re.search(r'v\. (\d+)–(\d+)', r['loc']).groups()] for v in [h['verse']] if v.isdigit() and m): s += 2
        if r['book'].startswith(book[:6]): s += 1
        if ('up' in h['rule']) == (r['dir'] == 'up'): s += 1
        return s
    best = max(cand, key=score, default=None)
    fam = lambda b: re.sub(r'[^a-zāīūṛṃṇśṣ]', '', b.split(', ')[-1].split(' (')[0].lower())[:8]
    same = best and (fam(best['book']) == fam(book) or all('Jinasahasranāma' in b for b in (best['book'], book)) or all('irvāṇa' in b for b in (best['book'], book)))
    if best and score(best) >= 4 and same: best['hx'] = i  # never under a row that names another book
    else: miss.append((h['work'], h['verse'], h['chapters'], best and score(best)))
print('detail attached', len(HT) - len(miss), 'missed', miss)
for r in rows:
    r.pop('_id', None)
    if r['book'] == 'Other': r['loc'] = ''  # the book is not identified, so a verse number says nothing
OUT.write_text(json.dumps({'sources': {str(V4.name): hashlib.sha256(V4.read_bytes()).hexdigest(), str(K5.name): hashlib.sha256(K5.read_bytes()).hexdigest()}, 'rows': rows}, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
books = sorted({r['book'] for r in rows if r['book'] != 'Other'})
print(sum('new' in r for r in rows), 'new;', len(rows), 'rows;', len(books), 'named books;', len({c for r in rows for c in r['ch']}), 'chapters; min id', min(r['id'] for r in rows if r['id'] is not None), sum(r['id'] is None for r in rows), OUT.stat().st_size)
print(books)
