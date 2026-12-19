import json, sys
model_output = sys.stdin.read()

import json
d = json.loads(model_output)
assert isinstance(d, dict) and len(d) >= 1
print('PASS')
