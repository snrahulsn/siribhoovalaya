"""Write data/hidden_passages.csv and refresh site/siribhuvalaya-data.zip: replace the old 68-row hidden_texts.csv with hidden_passages.csv
(all rows of site/data/hidden_passages.json) and add data/untraced_stretches.csv and the paper. Other members are kept as they are."""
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
un = R / 'data/untraced_stretches.csv'
if un.exists(): members['siribhuvalaya/untraced_stretches.csv'] = un.read_bytes()
for f in sorted((R / 'docs/checks').glob('verify_*.md')): members['siribhuvalaya/checks/' + f.name] = f.read_bytes()  # the adversarial checks and responses
pdf = R / 'docs/PAPER.pdf'
if pdf.exists(): members['siribhuvalaya/PAPER.pdf'] = pdf.read_bytes()
rd = members['siribhuvalaya/README.txt'].decode()
lines = [l for l in rd.split('\n') if not l.startswith('hidden_texts.csv') and not l.startswith('hidden_passages.csv') and not l.startswith('PAPER.pdf') and not l.startswith('untraced_stretches.csv')]
lines = [l.replace('a first English draft made by machine (not checked by a reader).', 'a first English draft made by machine (not checked by a reader; 29 rows have none).') if l.startswith('siribhuvalaya.csv') else l for l in lines]
i = next(k for k, l in enumerate(lines) if l.startswith('siribhuvalaya.csv')) + 1
nb = sum(r['book'] == 'Other' for r in rows); nv = sum(1 for r in rows if not r['loc'] and r['book'] != 'Other')
lines[i:i] = [f'hidden_passages.csv {len(rows)} passages spelled by letters at fixed places in each line, verse or half-verse ({len(rows) - nb} matched to {len({r["book"] for r in rows if r["book"] != "Other"})} named works and sources, {nb} with no book identified): chapters, letter position, direction, source and verse, the source letters beside the grid letters, the share of letters that match, and the grid cells. {nv} rows have no verse reference and {nb} have no book identified; their reference_status column says so.',
              'untraced_stretches.csv stretches at the same letter positions that pass a repetition test but match no book we have: chapter, position, letters, cells. Not among the passages above; some may be chance.',
              'PAPER.pdf           the paper: methods, results, controls, date, limits.']
lines = [l.replace('? marks a cell that could not be read.', '? marks a cell that could not be read; six cells hold a number above 64 and are treated the same way.') if l.startswith('grids.csv') and 'above 64' not in l else l for l in lines]
CREDIT = 'The reading method and the text of chapters 1 to 33 are the work of Yellappa Shastri, Karlamangalam Srikantaiah and K. Ananthasubba Rao; an unnamed copyist wrote out chapters 34 to 59. Grids of chapters 1 to 8 are from the printed edition, chapters 9 to 59 from papers in the National Archives of India (Abhilekh Patal, Acc. 507). See PAPER.pdf for the studies of S. Srikanta Sastri, T. V. Venkatachala Sastry and others.'
lines = [l for l in lines if not l.startswith('The reading method and the text of chapters 1 to 33')]
k = next(j for j, l in enumerate(lines) if l.startswith('The English is rough'))
lines[k:k] = [CREDIT]
lines = [l if not l.startswith('checks/') else 'checks/             the three independent audits, rebuilt from the raw numbers; the decoy test for the Jain texts; and seven rounds of adversarial checks of the paper by ChatGPT and Gemini (verify_*.md), with what was changed in response.' for l in lines]
members['siribhuvalaya/README.txt'] = '\n'.join(lines).encode()
with zipfile.ZipFile(Z, 'w', zipfile.ZIP_DEFLATED) as z:
    for n in sorted(members):  # fixed member dates, so the same contents give the same bytes
        info = zipfile.ZipInfo(n, (2026, 12, 4, 0, 0, 0)); info.compress_type = zipfile.ZIP_DEFLATED; info.external_attr = 0o644 << 16
        z.writestr(info, members[n])
print(Z.stat().st_size, sorted(members))
