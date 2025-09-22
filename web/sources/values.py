import sys
import json
import base64
import zlib

for line in sys.stdin:
    j = json.loads(line)

    values = list(j.values())

    print(json.dumps(values))

