# /// script
# dependencies = [
# "xmltodict",
# ]
# ///

import xmltodict
import sys
import json

r = sys.stdin.read()


x = xmltodict.parse(r)


print(json.dumps(x))


