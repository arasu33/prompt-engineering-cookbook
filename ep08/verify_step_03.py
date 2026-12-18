import json, sys
model_output = sys.stdin.read()

assert model_output.startswith('{')
assert 'id' in model_output
assert 'status' in model_output
assert 'weather' not in model_output
print('PASS')
