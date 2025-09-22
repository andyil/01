import sys
import json
import base64
import zlib

fields = set(sys.argv[1].split(','))
for line in sys.stdin:
    j = json.loads(line)
    for field in fields:
        x = j[field]
        as_bytes = base64.b64decode(x)
        decom = zlib.decompress(as_bytes)
        as_str = decom.decode('utf-8')
        j[field] = as_str
    print(json.dumps(j))

