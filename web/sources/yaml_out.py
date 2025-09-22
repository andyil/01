# /// script
# dependencies = [
# "PyYAML",
# ]
# ///

import yaml
import sys
import json

js = []
for line in sys.stdin:
    j = json.loads(line)
    js.append(j)


if len(js) == 1:
    yaml.dump(js[0], sys.stdout)
else:
    yaml.dump({"values": js}, sys.stdout)



