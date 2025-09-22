# /// script
# dependencies = [
# "toml",
# ]
# ///

import toml
import sys
import json

js = []
for line in sys.stdin:
    j = json.loads(line)
    js.append(j)


if len(js) == 1:
    obj = toml.dumps(js[0])
else:
    obj = toml.dumps({"values": js})


print(obj)


