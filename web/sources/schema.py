import sys
import json


schema = {}
for i, line in enumerate(sys.stdin):
    j = json.loads(line)
    for k, v in j.items():
        if v is None:
            nones = 1
        else:
            nones = 0
        if k in schema:
            schema[k]['types'].add(type(v).__name__)
            schema[k]['count'] += 1
            schema[k]['nones'] += nones
        else:

            schema[k] = {'types': set([type(v).__name__]), 'count': 1, 'nones': nones}
total = i+1

for k, v in schema.items():
    r = {'field': k}
    v['types'] = list(v['types'])
    v['total'] = total
    r.update(v)
    print(json.dumps(r))


