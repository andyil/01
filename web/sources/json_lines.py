import json
import sys

for line in sys.stdin:
    j = json.loads(line)
    print(json.dumps(j))