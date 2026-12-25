import json, sys
model_output = sys.stdin.read()

import json
try:
  d = json.loads(model_output)
  assert 'status' in d and 'retry_count' in d
except Exception:
  assert False
print('PASS')
