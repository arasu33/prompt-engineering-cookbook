import json, sys
model_output = sys.stdin.read()

import json
d = json.loads(model_output)
assert 'action' in d and 'target' in d
print('PASS')
