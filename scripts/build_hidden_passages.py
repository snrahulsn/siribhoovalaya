"""Build site/data/hidden_passages.json: 517 rows of HIDDEN_PASSAGES_v4_loci.csv + 101 K5 groups (29 Nov 2026)."""
import csv, json, hashlib, pathlib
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
rows = []
for r in csv.DictReader(open(V4, encoding='utf-8')):
    loc = ' '.join(x for x in [r['book_chapter'], ('v. ' + r['verse_start'] + ('–' + r['verse_end'] if r['verse_end'] not in ('', r['verse_start']) else '')) if r['verse_start'] else ''] if x)
    rows.append({'ch': [int(r['chapter'])], 'where': r['layer'], 'dir': r['direction'], 'book': NAME[r['work_name']],
                 'loc': loc, 'n': int(r['letters'] or len(r['source'])), 'id': round(float(r['identity']), 2) if r['identity'] else None, 'text': r['source'], 'set': 'table', **({'new': '2026-11-30'} if KEY(r) not in OLD else {})})
for x in json.load(open(K5, encoding='utf-8')):
    w, d = k5_where(x['rule'])
    rows.append({'ch': x['chapters'], 'where': w, 'dir': d, 'book': NAME[x['work']], 'loc': '',
                 'n': 40, 'id': round(1 - x['dist'] / 40, 2), 'text': x['source'], 'set': 'search', 'new': '2026-11-29'})
rows.sort(key=lambda r: (r['ch'][0], r['where'], r['book']))
OUT.write_text(json.dumps({'sources': {str(V4.name): hashlib.sha256(V4.read_bytes()).hexdigest(), str(K5.relative_to(ROOT)): hashlib.sha256(K5.read_bytes()).hexdigest()}, 'rows': rows}, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
books = sorted({r['book'] for r in rows if r['book'] != 'Other'})
print(sum('new' in r for r in rows), 'new;', len(rows), 'rows;', len(books), 'named books;', len({c for r in rows for c in r['ch']}), 'chapters; min id', min(r['id'] for r in rows if r['id'] is not None), sum(r['id'] is None for r in rows), OUT.stat().st_size)
print(books)
