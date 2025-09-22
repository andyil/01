import sys
import json

fields = sys.argv[1]

fields = fields.split(',')

for line in sys.stdin:
    j = json.loads(line)

    for field in fields:
        if field in j:
            del j[field]

    print(json.dumps(j))

