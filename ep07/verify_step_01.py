import json, sys
model_output = sys.stdin.read()

import json
try:
  d = json.loads(model_output)
except json.JSONDecodeError:
  assert False, 'Invalid JSON'
assert 'severity' in d and 'team' in d
print('PASS')
