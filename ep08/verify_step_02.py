import json, sys
model_output = sys.stdin.read()

import json
d = json.loads(model_output)
assert 1 <= d['count'] <= 5
print('PASS')
