import sys
import json
import base64
import zlib

for line in sys.stdin:
    j = json.loads(line)

    fields = list(j.keys())

    print(json.dumps(fields))

