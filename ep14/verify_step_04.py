import json, sys
model_output = sys.stdin.read()

import json
data = json.loads(model_output)
assert isinstance(data, (dict, list)) and len(data) > 0
print('PASS')
