import sys
import json

field = sys.argv[1]
delete = sys.argv[2]

for line in sys.stdin:
    j = json.loads(line)

    v = j[field]

    v = v.replace(delete, '')

    j[field] =v

    print(json.dumps(j))

