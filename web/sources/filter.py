import sys
import json
import base64
import zlib

operation = sys.argv[1]
path = sys.argv[2]

assert operation in ('is-null', 'is-not-null', 'not-contains', 'equals', 'not-equals')
for line in sys.stdin:
    j = json.loads(line)

    parts = path.split('.')
    v = j
    for p in parts:
        v = v[p]

    if operation == 'is-null' and v is None:
        print(json.dumps(j))

    if operation == 'is-not-null' and v is not None:
        print(json.dumps(j))

    if operation == 'not-contains':
        operand = sys.argv[3]
        if operand not in v:
            print(json.dumps(j))

    if operation == 'equals':
        operand = sys.argv[3]
        if operand == str(v):
            print(json.dumps(j))

    if operation == 'not-equals':
        operand = sys.argv[3]
        if operand != str(v):
            print(json.dumps(j))






