import sys
import json

key = sys.argv[1]

for line in sys.stdin:
    j = json.loads(line)



    print(json.dumps({key: j}))

