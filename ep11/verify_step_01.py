import json, sys
model_output = sys.stdin.read()

import json
try:
    d = json.loads(model_output)
except:
    assert False
print('PASS')
