# /// script
# dependencies = [
#   "jsonpath-ng"
# ]
# ///


import json
import sys

path_expr = sys.argv[1]

from jsonpath_ng import jsonpath, parse

# A robust parser, not just a regex. (Makes powerful extensions possible; see below)
jsonpath_expr = parse(path_expr)

for line in sys.stdin:
    j = json.loads(line)
    rs = jsonpath_expr.find(j)
    for r in rs:
        print(json.dumps(r.value))