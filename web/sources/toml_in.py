import sys
import tomllib
import json

rb = sys.stdin.read()
print(json.dumps(tomllib.loads(rb)))