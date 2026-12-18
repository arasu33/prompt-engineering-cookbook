import json, sys
model_output = sys.stdin.read()

import json
try:
    data = json.loads(model_output)
    assert 'message' in data and isinstance(data['message'], str)
    words = len(data['message'].split())
    assert 4 <= words <= 60
except (json.JSONDecodeError, AssertionError):
    raise
print('PASS')
