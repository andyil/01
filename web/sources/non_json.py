import sys
import json



for line in sys.stdin:
    try:
        j = json.loads(line)
    except:
        print(line)

