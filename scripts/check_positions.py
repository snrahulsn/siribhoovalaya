"""Check that every cell of every passage in site/data/hidden_passages.json sits at the position its row states.

Units, all from published files:
  line                 a line of data/build_inputs/lines_best.json (scripts/line_cells.py maps its letters to cells)
  long verse           a verse record marked kind = long in site/data/verses_*.json (data/verses.csv, column kind)
  short line           a verse record marked kind = short
  half-verse           a verse record cut in two at the middle syllable (a syllable = consonants + vowel)
A "sound" is one grid cell. A "letter" is a written unit, and the two searches cut it differently:
  first search (set = table)      a consonant without a vowel counts as a letter of its own (as in lines_best.json);
                                  a verse is long when it has 30 or more such letters
  whole-book search (set = search) a consonant cluster stays with its vowel as one letter; long and short are the
                                  kind field of the verse record
'alternate halves' takes the units in the order 1st, 3rd, 5th ... then 2nd, 4th ... (or the other way round).

A row passes when its cells are, in order, the cells picked by its rule from successive units, with no unit
skipped except units whose picked letter holds an unreadable cell. An unreadable cell listed in a row must be a pick
of its strand. The line division leaves unreadable cells out, so on a line strand (and only there) it must instead
stand directly before a listed pick that is a sign 61-64, in the row and in reading order: a sign belongs to the
letter before it, so the unread cell is the rest of the picked letter. No cell may be listed twice. A cell is
unreadable when it is '?' or holds a number above 64. Prints a count per rule and every failure."""
import collections, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent)); import line_cells
SITE = pathlib.Path(__file__).resolve().parents[1] / 'site/data'
ROWS = json.load(open(SITE / 'hidden_passages.json', encoding='utf-8'))['rows']
CODE, VERSES = {}, collections.defaultdict(list)
for g in line_cells.GR:
    for col, (v, o) in enumerate(zip(g['cells'].split(), g['order'].split()), 1):
        CODE[(g['chapter'], int(o))] = (int(v) if v.isdigit() and 1 <= int(v) <= 64 else None, (g['chapter'], g['sheet'], g['row'], col))
READABLE = {c: v is not None for v, c in CODE.values()}
RANK = {c: k[1] for k, (v, c) in CODE.items()}
for f in sorted(SITE.glob('verses_*.json')):
    for v in json.load(open(f, encoding='utf-8')): VERSES[v['chapter']].append(v)

def syllables(cells, keep_loose):
    """Written syllables of a run of (code, cell). keep_loose: also return stray consonants and unreadable cells."""
    out, start, pending = [], 0, False
    for i, (c, _) in enumerate(cells):
        if c is not None and 28 <= c <= 60:
            if not pending: start = i
            pending = True
        elif c is not None and 1 <= c <= 27:
            a = start if pending else i
            out.append((a, cells[a:i + 1])); pending = False
        elif c is not None and 61 <= c <= 64 and out and not pending:
            a, _u = out[-1]; out[-1] = (a, cells[a:i + 1])
        else:
            if pending and keep_loose: out.append((start, cells[start:i]))
            pending = False
            if keep_loose: out.append((i, [cells[i]]))
    if pending and keep_loose: out.append((start, cells[start:]))
    return out

def letters_v1(cells):
    """First-search letters: vowel, consonant + vowel, or a lone consonant; a sign 61-64 joins the letter before it."""
    out, pending = [], None
    for x in cells:
        c = x[0]
        if c is not None and 1 <= c <= 27:
            out.append((0, [pending, x] if pending else [x])); pending = None
        elif c is not None and 28 <= c <= 60:
            if pending: out.append((0, [pending]))
            pending = x
        else:
            if pending: out.append((0, [pending])); pending = None
            if c is not None and out: out[-1][1].append(x)
            else: out.append((0, [x]))
    if pending: out.append((0, [pending]))
    return out

def halves(cells):
    u = syllables(cells, False); m = len(u)
    cut = u[min((m + 1) // 2, m - 1)][0] if (m + 1) // 2 < m else len(cells)
    return [cells[:cut], cells[cut:]] if m else [[], cells]

def verse_units(ch, unit):
    recs = [(v['kind'], [CODE[(ch, r)] for r in range(v['start'], v['end'] + 1)]) for v in VERSES[ch]]
    if unit == 'long verse': return [c for k, c in recs if k == 'long']
    if unit == 'short line': return [c for k, c in recs if k == 'short']
    return [h for _, c in recs for h in halves(c)]

ORD = {'first': 1, 'second': 2, 'third': 3, 'last': 1, 'second-to-last': 2, 'third-from-last': 3}
def parse(where):
    """-> (unit, side, k, sounds, alternate)"""
    alt = where.endswith(', alternate halves'); w = where.replace(', alternate halves', '')
    m = re.fullmatch(r'(last two sounds|first two sounds) of (.+)', w)
    if m: return m.group(2), 'E' if m.group(1).startswith('last') else 'S', 2, True, alt
    m = re.fullmatch(r'(\d+)th-from-last (?:letter )?of (.+)', w)
    if m: return m.group(2), 'E', int(m.group(1)), False, alt
    m = re.fullmatch(r'(\d+)th letter of (.+)', w)
    if m: return m.group(2), 'S', int(m.group(1)), False, alt
    m = re.fullmatch(r'(first|second|third|last|second-to-last|third-from-last) letter of (.+)', w)
    return m.group(2), 'S' if m.group(1) in ('first', 'second', 'third') else 'E', ORD[m.group(1)], False, alt

def strands(ch, where, direction, first_search=False):
    """Every strand the rule allows: lists of picks, each pick a list of (cell, readable)."""
    unit, side, k, sounds, alt = parse(where)
    if unit == 'line':
        L = line_cells.line_aksharas(ch)
        picks = [[((ch, *c), True) for c in (l[k - 1] if side == 'S' else l[-k])] for l in L if len(l) >= k]
        yield picks if direction == 'down' else picks[::-1]; return
    if first_search:  # long and short by the count of first-search letters
        allv = [[CODE[(ch, r)] for r in range(v['start'], v['end'] + 1)] for v in VERSES[ch]]
        units = [c for c in allv if (len(letters_v1(c)) >= 30) == (unit == 'long verse')]
    else: units = verse_units(ch, unit)
    for order in (['odd', 'even'] if alt else ['natural']):
        us = units if order == 'natural' else (units[::2] + units[1::2] if order == 'odd' else units[1::2] + units[::2])
        if direction == 'up': us = us[::-1]
        picks = []
        for cells in us:
            if sounds:
                if len(cells) >= 2: picks.append([(cells[i][1], cells[i][0] is not None) for i in ((-2, -1) if side == 'E' else (0, 1))])
            else:
                s = letters_v1(cells) if first_search else syllables(cells, True)
                if len(s) >= k: picks.append([(c[1], c[0] is not None) for c in (s[k - 1] if side == 'S' else s[-k])[1]])
        yield picks

def passes(want, picks, line_strand=False):
    """want = the row's cells. They must be the picks of successive units; a pick with an unreadable cell may be passed over,
    and the row may begin or end inside a pick (a window of the search is counted in sounds)."""
    if len(set(want)) != len(want): return False  # no cell twice
    flat = [(c, ok, j) for j, p in enumerate(picks) for c, ok in p]
    at = {c: i for i, (c, _, _) in enumerate(flat)}
    # An unreadable cell listed in a row must be a pick of the strand. The line division leaves unreadable cells
    # out, so on a line strand it must instead stand directly before a listed pick that is a sign 61-64 (the sign's own letter).
    for i, c in enumerate(want):
        if READABLE[c] or c in at: continue
        if not line_strand: return False
        nxt = want[i + 1] if i + 1 < len(want) else None
        if not (nxt in at and nxt[0] == c[0] and RANK[nxt] == RANK[c] + 1 and CODE[(c[0], RANK[nxt])][0] in (61, 62, 63, 64)): return False
    want = [c for c in want if READABLE[c] or c in at]
    if any(c not in at for c in want): return False
    idx = [at[c] for c in want]
    if any(a >= b for a, b in zip(idx, idx[1:])): return False
    inside = set(idx)
    return all(not all(ok for _, ok in picks[flat[i][2]]) for i in range(idx[0], idx[-1] + 1) if i not in inside)

tally, fails = collections.Counter(), []
for n, r in enumerate(ROWS, 1):
    want = [tuple(map(int, t.split('.'))) for t in r['cells'].split()]
    want = [c if len(c) == 4 else (r['ch'][0], *c) for c in want]
    ok = bool(r['ch']) and {c[0] for c in want} == set(r['ch'])  # every cell lies in a chapter the row names
    for ch in r['ch']:  # a row lies in one chapter; rows of the search that name two are checked in each
        part = [c for c in want if c[0] == ch]
        ok = ok and any(passes(part, s, parse(r['where'])[0] == 'line') for s in strands(ch, r['where'], r['dir'], r['set'] == 'table'))
    tally[(r['where'], 'pass' if ok else 'FAIL')] += 1
    if not ok: fails.append((n, r['ch'], r['where'], r['dir'], r['book']))
for (w, v), c in sorted(tally.items()): print(f'{c:4d} {v}  {w}')
print(len(ROWS) - len(fails), 'of', len(ROWS), 'rows pass')
for f in fails: print('FAIL', *f)
sys.exit(1 if fails else 0)
