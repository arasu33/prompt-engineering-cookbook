import json, sys
model_output = sys.stdin.read()

import json
d = json.loads(model_output)
assert d['severity'] == 'high' and d['team'] == 'api'
print('PASS')
