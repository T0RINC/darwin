# Builds index.html from the template, the engine files and the bank. Run: python3 build.py
import json, pathlib
root = pathlib.Path(__file__).parent
bank = json.loads((root / 'bank.json').read_text(encoding='utf-8'))
seed = json.dumps(bank, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
engine = '\n'.join((root / f).read_text(encoding='utf-8') for f in ['geo-data.js', 'maps.js', 'voyage.js', 'engine.js'])
html = (root / 'template.html').read_text(encoding='utf-8')
html = html.replace('<!--EMBLEM-->', (root / 'tools' / 'emblem.svg.txt').read_text(encoding='utf-8'))
html = html.replace('<!--SEED-->', seed).replace('<!--ENGINE-->', engine)
(root / 'index.html').write_text(html, encoding='utf-8')
code = (root / 'Code.gs.template').read_text(encoding='utf-8')
(root / 'Code.gs').write_text(code, encoding='utf-8')
print('built', len(html), 'bytes')
