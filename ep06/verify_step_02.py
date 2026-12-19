import json, sys
model_output = sys.stdin.read()

import json
import re
d = json.loads(model_output)
assert re.match(r'^high$|^low$', d['severity'])
print('PASS')
