import csv
from pathlib import Path
from collections import Counter

path = Path('orders.csv')
with path.open(newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))

cities = [r['city'] for r in rows]
print(Counter(c for c in cities))
print(Counter(c.strip().lower() for c in cities))