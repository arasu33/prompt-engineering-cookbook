import json, sys
model_output = sys.stdin.read()

import json
d = json.loads(model_output)
assert 'status' in d and 'reason' in d
print('PASS')
