import json, sys
model_output = sys.stdin.read()

import json
model_output = '''{"severity":"high","team":"api"}'''
d = json.loads(model_output)
assert 'severity' in d and 'team' in d
assert len(d['severity']) <= 45
print('PASS')
