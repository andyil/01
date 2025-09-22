import json
import sys

j = json.load(sys.stdin)
for x in j:
    print(json.dumps(x))