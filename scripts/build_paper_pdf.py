"""docs/PAPER.md -> docs/PAPER.pdf (Python-Markdown, then headless Chrome). Usage: python3 scripts/build_paper_pdf.py"""
import markdown, pathlib, subprocess, tempfile
R = pathlib.Path(__file__).resolve().parents[1]
CSS = "@page{size:A4;margin:22mm 20mm}body{font-family:Georgia,'Noto Serif',serif;font-size:10.5pt;line-height:1.45;color:#111}h1{font-size:18pt;line-height:1.2}h2{font-size:13pt;margin-top:1.4em}table{border-collapse:collapse;margin:.6em 0;font-size:9.5pt}td,th{border-bottom:1px solid #ccc;padding:3px 8px;text-align:left}td:last-child,th:last-child{text-align:right}code{font-size:9pt}hr{border:0;border-top:1px solid #ccc}"
html = '<!doctype html><meta charset=utf-8><style>' + CSS + '</style>' + markdown.markdown((R / 'docs/PAPER.md').read_text(encoding='utf-8'), extensions=['tables'])
with tempfile.TemporaryDirectory() as d:
    f = pathlib.Path(d) / 'paper.html'; f.write_text(html, encoding='utf-8')
    subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                    f'--print-to-pdf={R / "docs/PAPER.pdf"}', f.as_uri()], check=True, capture_output=True)
print((R / 'docs/PAPER.pdf').stat().st_size)
