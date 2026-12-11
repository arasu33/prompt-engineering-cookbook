import json, sys
model_output = sys.stdin.read()

import json
d = json.loads(model_output)
assert 'code' in d and 'msg' in d
print('PASS')
