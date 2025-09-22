import sys
import json

fields = set(sys.argv[1].split(','))
for line in sys.stdin:
    j = json.loads(line)
    new = j.copy()
    for k, v in j.items():
        if k not in fields:
            del new[k]
    print(json.dumps(new))

