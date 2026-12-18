import json, sys
model_output = sys.stdin.read()

import json
d = json.loads(model_output)
assert isinstance(d['date'], str) and len(d['date']) == 10
assert d['amount'] is None
print('PASS')
