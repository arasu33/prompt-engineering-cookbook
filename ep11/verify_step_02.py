import json, sys
model_output = sys.stdin.read()

import json
d = json.loads(model_output)
assert 'items' in d and len(d['items']) == 5
print('PASS')
