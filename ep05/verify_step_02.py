import json, sys
model_output = sys.stdin.read()

import json; d = json.loads(model_output); assert 'severity' in d and 'team' in d
print('PASS')
