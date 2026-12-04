"""Build site/data/untraced_stretches.json and data/untraced_stretches.csv: stretches at hidden letter positions
that read like language by a repetition test but match no book in the reference library. They are candidates
for a reader, not identified texts, and are not counted among the hidden passages.

Inputs (data/build_inputs/): unknown_stretches_index.csv (52 regions, one letter per line with its grid cells),
unknown_stretches_checks.json (which of four language checks passed), and the passage table built before this
(site/data/hidden_passages.json). A region is left out when at least half of its cells belong to listed passages
(mostly known text read upward); smaller overlaps are named on the row. Letters are re-read here from the grid cells through the line division, and must equal the letters the search stored."""
import csv, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent)); import line_cells
R = pathlib.Path(__file__).resolve().parents[1]; SITE = R / 'site/data'; B = R / 'data/build_inputs'
SYM = line_cells.SYM
GRID = {(g['chapter'], g['sheet'], g['row']): g['cells'].split() for g in line_cells.GR}
CHK = json.load(open(B / 'unknown_stretches_checks.json', encoding='utf-8'))
ORD = {1: 'last', 2: 'second-to-last', 3: 'third-from-last'}
def where(pos):
    k = int(pos[1:])
    if pos[0] == 'E': return (ORD.get(k) or f'{k}th-from-last') + ' letter of line'
    return ({1: 'first', 2: 'second', 3: 'third'}.get(k) or f'{k}th') + ' letter of line'
HP = json.load(open(SITE / 'hidden_passages.json', encoding='utf-8'))['rows']
LISTED = {}
for r in HP:
    name = r['book'] + (' ' + r['loc'].replace('v. ', '') if r['loc'] and r['book'] == 'Bhagavad Gītā' else '')
    for t in (r.get('cells') or '').split():
        a = t.split('.'); LISTED.setdefault(tuple(map(int, a if len(a) == 4 else [r['ch'][0]] + a)), name)
out = []; dropped = []
for u in csv.DictReader(open(B / 'unknown_stretches_index.csv', encoding='utf-8')):
    c = CHK[u['id']]
    ch, pos = int(u['chapter']), u['position']; k = int(pos[1:])
    a, b = int(u['first_line']) - 1, int(u['last_line']) - 1  # the index counts lines from 1
    picks = [(l[k - 1] if pos[0] == 'S' else l[-k]) for i, l in enumerate(line_cells.line_aksharas(ch)) if len(l) >= k and a <= i <= b]
    read = [''.join(SYM.get(int(v), '?') if (v := GRID[(ch, sh, rw)][col - 1]).isdigit() else '?' for sh, rw, col in ak) for ak in picks]
    assert [line_cells.nz(x) for x in read] == [line_cells.nz(x) for x in u['roman'].split(' ')], u['id']  # same letters as the search stored
    cells = [f'{sh}.{rw}.{col}' for ak in picks for sh, rw, col in ak]
    hit = [LISTED[(ch, sh, rw, col)] for ak in picks for sh, rw, col in ak if (ch, sh, rw, col) in LISTED]
    share = len(hit) / len(cells)
    if share >= 0.5: dropped.append((u['id'], round(share, 2))); continue
    names = [n for n in dict.fromkeys(hit) if hit.count(n) >= 10]
    out.append({'id': u['id'], 'ch': ch, 'where': where(pos), 'dir': 'down', 'lines': [a + 1, b + 1],
                'n': len(read), 'read': ' '.join(read), 'cells': ' '.join(cells), 'kannada_layer': u['known_kannada_layer'] == 'yes',
                'tests': c['tests_passed'], 'listed_share': round(share, 2), 'listed': names, 'near': u['near_matches'] if u['near_matches'] != 'none' else ''})
(SITE / 'untraced_stretches.json').write_text(json.dumps({'rows': out}, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
with open(R / 'data/untraced_stretches.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['id', 'chapter', 'letter_position', 'direction', 'first_line', 'last_line', 'letters', 'grid_letters', 'cells', 'second_letter_kannada_layer', 'language_checks_passed', 'share_in_listed_passages', 'listed_passages_inside', 'near_match_unconfirmed'])
    for r in out: w.writerow([r['id'], r['ch'], r['where'], r['dir'], *r['lines'], r['n'], r['read'], r['cells'], 'yes' if r['kannada_layer'] else 'no', ' '.join(r['tests']), r['listed_share'], '; '.join(r['listed']), r['near']])
print('left out (half or more is listed passages):', dropped)
print(len(out), 'stretches;', sum(r['n'] for r in out), 'letters;', sum(r['kannada_layer'] for r in out), 'in the second-letter Kannada layer;', sum(bool(r['tests']) for r in out), 'pass two language checks')
