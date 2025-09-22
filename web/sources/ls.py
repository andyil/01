import os
import sys
import json

p = sys.argv[1]

for f in os.listdir(p):
    print(json.dumps({'file': f}))
