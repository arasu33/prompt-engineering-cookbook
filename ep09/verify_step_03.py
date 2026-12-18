import json, sys
model_output = sys.stdin.read()

import json
d = json.loads(model_output)
assert 'status' in d and 'code' in d and 'field' in d
print('PASS')
