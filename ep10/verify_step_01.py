import json, sys
model_output = sys.stdin.read()

import json
d = json.loads(model_output)
assert 'date' in d and 'amount' in d
print('PASS')
