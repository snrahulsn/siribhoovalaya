"""Map the line-rule K5 passages (rule B.*, stored without cells) onto grid cells.

lines_best.json holds each chapter as lines of aksharas in reading order. Each akshara is
one or more cells; we walk the chapter's cells in reading order and consume cells until
their letters spell the akshara. Each cell is one sound, so the K5 sound offset q counts
cells along the strand of picked aksharas."""
import json, pathlib
SITE = pathlib.Path(__file__).resolve().parents[1] / 'site/data'
LINES = pathlib.Path('/Users/rahulnatarajan/Documents/Siribhoovalaya/siri-solver/runs/work_20261128h/K5_D1/colab/data/legacy_priority/lines_best.json')
SYM = {x['code']: x['letter'] for x in json.load(open(SITE / 'symbols.json', encoding='utf-8'))}
for _c in (14, 15): SYM[_c] = 'ḷ'  # vowel ḷ: lines_best writes it as one letter
GR = [g for f in SITE.glob('grids_*.json') for g in json.load(open(f, encoding='utf-8'))]
_lines = json.load(open(LINES, encoding='utf-8'))

def chapter_cells(ch):
    out = []
    for g in GR:
        if g['chapter'] != ch: continue
        for col, (v, o) in enumerate(zip(g['cells'].split(), g['order'].split())):
            out.append((g['sheet'], int(o), g['row'], col + 1, SYM.get(int(v), '?') if v.isdigit() else '?'))
    out.sort()
    return [(s, r, c, l) for s, _, r, c, l in out if l != '?' and any(ch.isalpha() for ch in l)]  # lines_best drops unreadable cells and marks

NZ = str.maketrans({'ē': 'e', 'ō': 'o', 'ñ': 'ṃ', 'ṅ': 'ṃ', 'ṇ': 'ṃ', 'n': 'ṃ', 'm': 'ṃ', 'ṝ': 'ṛ'})
nz = lambda t: t.translate(NZ)  # spelling folds used by lines_best (long e/o, nasal before a stop)

def line_aksharas(ch):
    """[(line_no, [cells of each akshara])] or None if the walk fails."""
    cells = chapter_cells(ch); i = 0; res = []; bad = [0]
    for ln in _lines[str(ch)]:
        row = []
        for ak in ln:
            got = ''; take = []
            while i < len(cells) and len(got) < len(ak):
                take.append(cells[i][:3]); got += cells[i][3]; i += 1
            if nz(got) != nz(ak): bad[0] += 1
            row.append(take)
        res.append(row)
    n = sum(len(l) for l in res)
    return res if bad[0] <= 0.01 * n else None

def cells_for(ch, rule, q, n=40):
    side, k, d = rule[2], int(rule[3:].split('.')[0]), rule.split('.')[-1]
    L = line_aksharas(ch)
    if L is None: return None
    picks = [(l[k - 1] if side == 'S' else l[-k]) for l in L if len(l) >= k]
    if d == 'up': picks = picks[::-1]
    flat = [c for ak in picks for c in ak]
    return flat[q:q + n]

if __name__ == '__main__':
    print('chapters walked', [ch for ch in range(1, 60) if line_aksharas(ch) is None], 'failed')
