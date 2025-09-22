import csv
import sys
import json

for i, line in enumerate(sys.stdin):
    print(json.dumps(line))