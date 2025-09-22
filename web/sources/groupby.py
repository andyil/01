import json
import sys


field = sys.argv[1]

current_group = []
previous_key = None

for line in sys.stdin:
    j = json.loads(line)
    current_key = j.get(field)
    if previous_key is None or previous_key != current_key:
        if current_group:
            print(json.dumps({field: previous_key, 'group': current_group}))
        current_group = []
        previous_key = current_key

    current_group.append(j)

if current_group:
    print(json.dumps({field: previous_key, 'group': current_group}))

