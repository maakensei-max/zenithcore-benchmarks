import csv
import json
from pathlib import Path

root = Path(__file__).resolve().parent
evidence = json.loads((root / 'zenithcore-5x5.json').read_text(encoding='utf-8'))
with (root / 'zenithcore-5x5.csv').open(encoding='utf-8', newline='') as source:
    rows = list(csv.DictReader(source))

groups = [{name: (value if name in ('arm', 'group') else (int(value) if value else None))
           for name, value in row.items()} for row in rows]
if groups != evidence['groups'] or evidence['window_seconds'] != 300:
    raise SystemExit('Published CSV and JSON disagree.')
totals = [sum(row['correct'] for row in groups if row['arm'] == arm)
          for arm in ('native', 'zenith')]
native, zenith = [next(row for row in groups if row['arm'] == arm and row['group'] == 'matched')
                  for arm in ('native', 'zenith')]
if totals != evidence['summary']['windows'][1] or native['correct'] != zenith['correct']:
    raise SystemExit('Published correct-task counts disagree.')
print(f'{totals[0]} -> {totals[1]} correct tasks ({totals[1] / totals[0]:.2f}x)')
print(f'Matched correct tasks: {native["correct"]}')
metrics = {
    'Model tokens': (native['input_tokens'] + native['output_tokens'],
                     zenith['input_tokens'] + zenith['output_tokens']),
    'Model requests': (native['model_requests'], zenith['model_requests']),
    'Active task time (ms)': (native['duration_ms'], zenith['duration_ms']),
}
for name, (before, after) in metrics.items():
    print(f'{name}: {before:,} -> {after:,} ({1 - after / before:.2%} reduction)')
