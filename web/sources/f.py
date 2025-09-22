import sys
import json


f = sys.argv[1]

for line in sys.stdin:
    j = json.loads(line)

    print(f.format(**j))

