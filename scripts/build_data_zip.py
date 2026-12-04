"""Write data/hidden_passages.csv and refresh site/siribhuvalaya-data.zip: replace the old 68-row hidden_texts.csv with hidden_passages.csv
(all rows of site/data/hidden_passages.json) and add the paper. Other members are kept as they are."""
import csv, io, json, pathlib, zipfile
R = pathlib.Path(__file__).resolve().parents[1]
Z = R / 'site/siribhuvalaya-data.zip'
rows = json.loads((R / 'site/data/hidden_passages.json').read_text())['rows']
buf = io.StringIO(); w = csv.writer(buf)
w.writerow(['chapters', 'letter_position', 'direction', 'source', 'source_reference', 'reference_status', 'letters', 'identity', 'source_text', 'grid_letters', 'cells', 'found_by'])
for r in rows:
    st = 'no book identified' if r['book'] == 'Other' else ('verse given' if r['loc'] else 'no verse reference')
    w.writerow([' '.join(map(str, r['ch'])), r['where'], r['dir'], 'Source not identified' if r['book'] == 'Other' else r['book'], r['loc'], st, r['n'], r['id'], r['text'], r['read'], r['cells'], 'passage table' if r['set'] == 'table' else 'whole-book search'])
(R / 'data/hidden_passages.csv').write_text(buf.getvalue(), encoding='utf-8')  # the same table, in data/ beside the grids
old = zipfile.ZipFile(Z)
members = {i.filename: old.read(i.filename) for i in old.infolist() if not i.is_dir()}
old.close()
members.pop('siribhuvalaya/hidden_texts.csv', None)
members['siribhuvalaya/hidden_passages.csv'] = buf.getvalue().encode('utf-8')
pdf = R / 'docs/PAPER.pdf'
if pdf.exists(): members['siribhuvalaya/PAPER.pdf'] = pdf.read_bytes()
rd = members['siribhuvalaya/README.txt'].decode()
lines = [l for l in rd.split('\n') if not l.startswith('hidden_texts.csv') and not l.startswith('hidden_passages.csv') and not l.startswith('PAPER.pdf')]
i = next(k for k, l in enumerate(lines) if l.startswith('siribhuvalaya.csv')) + 1
nr = sum(1 for r in rows if not r['loc'] or r['book'] == 'Other')
lines[i:i] = [f'hidden_passages.csv {len(rows)} passages from other books spelled by one letter from each line: chapters, letter position, direction, source and verse, the source letters beside the grid letters, the share of letters that match, and the grid cells. {nr} rows have no verse reference; their reference_status column says so.',
              'PAPER.pdf           the paper: methods, results, controls, date, limits.']
members['siribhuvalaya/README.txt'] = '\n'.join(lines).encode()
with zipfile.ZipFile(Z, 'w', zipfile.ZIP_DEFLATED) as z:
    for n in sorted(members): z.writestr(n, members[n])
print(Z.stat().st_size, sorted(members))
