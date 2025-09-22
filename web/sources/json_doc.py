import json
import sys

j = json.load(sys.stdin)
print(json.dumps(j))