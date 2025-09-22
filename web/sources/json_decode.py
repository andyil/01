import sys
import json


fields = set(sys.argv[1].split(','))
for line in sys.stdin:
    j = json.loads(line)
    for field in fields:
        x = j[field]
        j[field] = json.loads(x)
    print(json.dumps(j))

