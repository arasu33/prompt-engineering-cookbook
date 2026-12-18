import json, sys
model_output = sys.stdin.read()

import json
d = json.loads(model_output)
assert 'values' in d and isinstance(d['values'], list)
print('PASS')
