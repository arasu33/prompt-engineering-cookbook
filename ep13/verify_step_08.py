import json, sys
model_output = sys.stdin.read()

assert model_output.startswith('{')
assert 'error' in model_output or 'data' in model_output
assert len(model_output) > 10
print('PASS')
