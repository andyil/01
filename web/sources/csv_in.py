import csv
import sys
import json

reader = csv.DictReader(sys.stdin)
for line in reader:
    print(json.dumps(line))