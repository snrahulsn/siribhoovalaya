"""Test the four validators: change the data in one place and confirm that the validator fails.

Each trial alters one of site/data/hidden_passages.json, hidden_texts.json or ch20_lanes.json, runs the script that
checks that file, and restores the file byte for byte. A trial is good when the script exits with an error.
Exits 1 if any altered file is accepted, or if a file was not restored."""
import hashlib, json, pathlib, subprocess, sys
R = pathlib.Path(__file__).resolve().parents[1]; D = R / 'site/data'
def cells(d, row): return d['rows'][row - 1]['cells'].split()
def put(d, row, c): d['rows'][row - 1]['cells'] = ' '.join(c)
def swap(c, i, j): c[i], c[j] = c[j], c[i]; return c

def p_other_unreadable(d): put(d, 327, ['5.10.20' if x == '5.13.27' else x for x in cells(d, 327)])
def p_far_cell_in_front(d): put(d, 1, ['8.27.27'] + cells(d, 1))
def p_unreadable_after_its_sign(d): c = cells(d, 245); i = c.index('28.12.11'); put(d, 245, swap(c, i, i + 1))
def p_unreadable_twice(d): c = cells(d, 245); i = c.index('28.12.11'); c.insert(i + 2, '28.12.11'); put(d, 245, c)
def p_readable_twice(d): c = cells(d, 1); c.insert(1, c[0]); put(d, 1, c)
def p_stray_unreadable_on_line(d): c = cells(d, 25); c.insert(c.index('9.2.19'), '9.3.27'); put(d, 25, c)
def p_order_swapped(d): put(d, 1, swap(cells(d, 1), 3, 4))
def p_pick_skipped(d): c = cells(d, 300); del c[5]; put(d, 300, c)
def p_no_chapter(d): d['rows'][0]['ch'] = []
def p_cell_of_other_chapter(d): c = cells(d, 1); put(d, 1, c + ['2.1.1.1'])

def i_last_row_removed(d): d['rows'].pop()
def i_book(d): d['rows'][0]['book'] = 'Invented work'
def i_verse(d): d['rows'][0]['loc'] = 'v. 9999'
def i_source_text(d): d['rows'][0]['text'] += 'zzzz'
def i_cut_to_one_cell(d): r = d['rows'][0]; r['cells'] = r['cells'].split()[0]; r['n'] = 1; r['read'] = r['text'] = r['read'][0]; r['id'] = 1.0

def c_title(d): d[0]['verses'][0][0] = 'Wrong title'
def c_letter(d): u = d[0]['verses'][0][1].split(' '); u[0] = 'xa'; d[0]['verses'][0][1] = ' '.join(u)
def c_colon_added(d): u = d[0]['verses'][0][1].split(' '); u[0] += ':'; d[0]['verses'][0][1] = ' '.join(u)
def c_last_card_removed(d): d.pop()
def c_other_rank(d): d[0]['verses'][0][6] = [2842]
def c_reversed(d): d[0]['verses'] = d[0]['verses'][::-1]
def c_verse_index_swapped(d): P = d[0]['pairs']; P[5][3], P[18][3] = P[18][3], P[5][3]
def c_verse_label(d): d[0]['verse'] = '9.99'
def c_letter_unlinked(d): next(p for p in d[0]['pairs'] if p[0] == 'b')[3] = -1
def c_mark(d): d[0]['pairs'][3][2] = 0

def d_line_removed(d): d['lines'] = d['lines'][1:]
def d_mark_in_column_without_passage(d): d['lines'][0]['ok'][1] = True
def d_mark_on_empty_place(d): d['lines'][0]['ok'][0] = True
def d_mark_on_unread_letter(d): next(l for l in d['lines'] if l['v'] == 308)['ok'][2] = True
def d_column_direction(d): d['lanes'][1]['dir'] = 'up'
def d_mark_flipped(d): l = next(l for l in d['lines'] if l['u'][3]); l['ok'][3] = not l['ok'][3]

TRIALS = [('hidden_passages.json', 'check_positions.py', [p_other_unreadable, p_far_cell_in_front, p_unreadable_after_its_sign, p_unreadable_twice, p_readable_twice, p_stray_unreadable_on_line, p_order_swapped, p_pick_skipped, p_no_chapter, p_cell_of_other_chapter]),
          ('hidden_passages.json', 'check_identity.py', [i_last_row_removed, i_book, i_verse, i_source_text, i_cut_to_one_cell]),
          ('hidden_texts.json', 'check_cards.py', [c_title, c_letter, c_colon_added, c_last_card_removed, c_other_rank, c_reversed, c_verse_index_swapped, c_verse_label, c_letter_unlinked, c_mark]),
          ('ch20_lanes.json', 'check_ch20_demo.py', [d_line_removed, d_mark_in_column_without_passage, d_mark_on_empty_place, d_mark_on_unread_letter, d_column_direction, d_mark_flipped])]
accepted = 0
for name, script, muts in TRIALS:
    P = D / name; orig = P.read_bytes(); before = hashlib.sha256(orig).hexdigest()
    if subprocess.run([sys.executable, str(R / 'scripts' / script)], capture_output=True).returncode != 0: print('FAIL', script, 'does not pass on the published file'); accepted += 1
    for m in muts:
        try:
            d = json.loads(orig); m(d); P.write_text(json.dumps(d, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
            rc = subprocess.run([sys.executable, str(R / 'scripts' / script)], capture_output=True).returncode
        finally: P.write_bytes(orig)
        print('rejected' if rc else 'ACCEPTED', script, m.__name__); accepted += rc == 0
    if hashlib.sha256(P.read_bytes()).hexdigest() != before: print('FAIL', name, 'not restored'); accepted += 1
print(sum(len(t[2]) for t in TRIALS), 'altered files tried;', accepted, 'accepted')
sys.exit(1 if accepted else 0)
