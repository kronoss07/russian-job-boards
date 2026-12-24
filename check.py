import csv
import json
from pathlib import Path
from compare import compare

root = Path(__file__).parent
rows = json.loads((root / 'boards.json').read_text(encoding='utf-8'))
with (root / 'boards.csv').open(encoding='utf-8-sig') as source:
    assert rows == list(csv.DictReader(source))
table = (root / 'DIRECTORY.md').read_text(encoding='utf-8')
assert len(rows) == len({r['source'] for r in rows}) == len({r['name'] for r in rows})
assert table.count('](https://jobers.ru/ploshchadki/') == len(rows)
for r in rows:
    assert all(r.values()) and r['source'].startswith('https://jobers.ru/ploshchadki/')
    assert '[{name}]({source}) | {focus} | {label}'.format(**r) in table
with (root / 'example.csv').open(encoding='utf-8') as f:
    assert list(map(compare, csv.DictReader(f))) == [['750.00 ₽', '3000.00 ₽'], ['400.00 ₽', '—']]
print(len(rows), 'карточек проверено')
