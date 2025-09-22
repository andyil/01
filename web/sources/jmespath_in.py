# /// script
# dependencies = [
#   "jmespath"
# ]
# ///


import json
import sys

path_expr = sys.argv[1]

import jmespath

expression = jmespath.compile(path_expr)


for line in sys.stdin:
    j = json.loads(line)
    r = expression.search(j)
    print(json.dumps(r))