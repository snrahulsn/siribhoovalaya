"""Build site/data/hidden_passages.json: 517 rows of HIDDEN_PASSAGES_v4_loci.csv + 101 K5 groups (29 Nov 2026)."""
import csv, json, hashlib, pathlib, re
ROOT = pathlib.Path('/Users/rahulnatarajan/Documents/Siribhoovalaya/siri-solver')
V4 = ROOT / 'reports/HIDDEN_PASSAGES_v4_loci.csv'
V3 = ROOT / 'reports/HIDDEN_PASSAGES_v3_loci.csv'  # rows not in v3 = newly found (30 Nov 2026)
KEY = lambda r: (r['chapter'], r['layer'], r['direction'], r['source'][:30])
OLD = {KEY(r) for r in csv.DictReader(open(V3, encoding='utf-8'))}
K5 = ROOT / 'runs/work_20261129_k5/out/new_passages.json'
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
    unit, pos, order, d = p[1], p[3], p[4], p[5]
    w = f"{POS[pos]} of {UNIT[unit]}" + (', alternate halves' if order != 'natural' else '')
    return w, d
SITE = OUT.parent
SYM = {x['code']: x['letter'] for x in json.load(open(SITE / 'symbols.json', encoding='utf-8'))}
GRID = {(g['chapter'], g['sheet'], g['row']): g['cells'].split() for f in SITE.glob('grids_*.json') for g in json.load(open(f, encoding='utf-8'))}
rows = []
for r in csv.DictReader(open(V4, encoding='utf-8')):
    bc = '' if r['verse_start'].startswith(r['book_chapter'] + '.') else r['book_chapter']
    loc = ' '.join(x for x in [bc, ('v. ' + r['verse_start'] + ('–' + r['verse_end'] if r['verse_end'] not in ('', r['verse_start']) else '')) if r['verse_start'] else ''] if x)
    rows.append({'ch': [int(r['chapter'])], 'where': r['layer'], 'dir': r['direction'], 'book': NAME[r['work_name']],
                 'loc': loc, 'n': int(r['letters'] or len(r['source'])), 'id': round(float(r['identity']), 2) if r['identity'] else None, 'text': r['source'], 'read': r['strand'], 'cells': ' '.join(c.replace(':', '.') for c in r['cells'].split(';')), 'set': 'table', **({'new': '2026-11-30'} if KEY(r) not in OLD else {})})
import sys; sys.path.insert(0, str(pathlib.Path(__file__).parent)); import line_cells
for x in json.load(open(K5, encoding='utf-8')):
    if not x['cells']:  # line-rule finds were stored without cells; recover them from the line division
        x['cells'] = [[x['chapters'][0], *c] for c in line_cells.cells_for(x['chapters'][0], x['rule'], int(x['q']))]
    w, d = k5_where(x['rule'])
    rows.append({'ch': x['chapters'], 'where': w, 'dir': d, 'book': NAME[x['work']], 'loc': '',
                 'n': 40, 'id': round(1 - x['dist'] / 40, 2), 'text': x['source'], 'read': ''.join(SYM.get(int(v), '?') if (v := GRID[(c, sh, rw)][col - 1]).isdigit() else '?' for c, sh, rw, col in x['cells']), 'cells': ' '.join(f'{c}.{sh}.{rw}.{col}' if len(x['chapters']) > 1 else f'{sh}.{rw}.{col}' for c, sh, rw, col in x['cells']), 'set': 'search', 'new': '2026-11-29'})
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
    if best and score(best) >= 4: best['hx'] = i
    else: miss.append((h['work'], h['verse'], h['chapters'], best and score(best)))
print('detail attached', len(HT) - len(miss), 'missed', miss)
OUT.write_text(json.dumps({'sources': {str(V4.name): hashlib.sha256(V4.read_bytes()).hexdigest(), str(K5.relative_to(ROOT)): hashlib.sha256(K5.read_bytes()).hexdigest()}, 'rows': rows}, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
books = sorted({r['book'] for r in rows if r['book'] != 'Other'})
print(sum('new' in r for r in rows), 'new;', len(rows), 'rows;', len(books), 'named books;', len({c for r in rows for c in r['ch']}), 'chapters; min id', min(r['id'] for r in rows if r['id'] is not None), sum(r['id'] is None for r in rows), OUT.stat().st_size)
print(books)
