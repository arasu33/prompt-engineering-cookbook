import json, sys
model_output = sys.stdin.read()

assert model_output.startswith('{')
assert 'status' in model_output
assert 'label' in model_output
assert 'confidence' in model_output
print('PASS')
