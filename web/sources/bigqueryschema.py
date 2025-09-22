import json
import sys

columns = set()

for line in sys.stdin:
    j = json.loads(line)
    columns.update(j.keys())

schema = []
for c in columns:
    field = {'name': c, 'type': 'STRING', 'mode': 'NULLABLE'}
    schema.append(field)

print(json.dumps(schema, indent=2))
