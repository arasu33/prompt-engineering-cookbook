import json, sys
model_output = sys.stdin.read()

assert model_output.startswith('{')
assert 'id' in model_output
assert 'status' in model_output
assert len(model_output) < 100
print('PASS')
