# /// script
# dependencies = [
# "dicttoxml",
# ]
# ///

from dicttoxml import dicttoxml
import sys
import json

js = []
for line in sys.stdin:
    j = json.loads(line)
    js.append(j)


x = dicttoxml(js)


print(x.decode('utf-8'))


