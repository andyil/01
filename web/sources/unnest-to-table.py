import sys
import json
import base64
import zlib

field = sys.argv[1]
for line in sys.stdin:
    j = json.loads(line)

    x = j[field]
    if x is None:
        continue

    copy = j.copy()
    for elem in x:
        name = elem['name']
        value = elem['value']
        copy[name] = value
    del copy[field]
    print(json.dumps(copy))

