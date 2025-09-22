import csv
import sys
import json
from csv import DictWriter

out = None

for i, line in enumerate(sys.stdin):
    j = json.loads(line)
    if i == 0:
        out = DictWriter(sys.stdout, fieldnames=list(j.keys()))
        out.writeheader()
    out.writerow(j)
