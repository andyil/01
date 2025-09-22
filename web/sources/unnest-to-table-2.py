import sys
import json
import base64
import zlib

list_path = sys.argv[1]
column_name = sys.argv[2]
column_value = sys.argv[3]
column_prefix = sys.argv[4]


for line in sys.stdin:
    j = json.loads(line)

    parts = list_path.split('.')
    list_node = j
    for p in parts:
        if p in list_node:
            list_node = list_node[p]
        else:
            print(f'{p} not in {list(list_node.keys())}')
            exit(30)

    copy = j.copy()
    for elem in list_node:
        column = elem[column_name]
        value = elem[column_value]
        copy[f'{column_prefix}{column}'] = value

    print(json.dumps(copy))

