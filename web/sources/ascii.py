import json

for x in range(ord('a'), ord('z')+1):
    print(json.dumps({'character': chr(x), 'ascii': x}))