import json, sys
model_output = sys.stdin.read()

assert model_output.startswith('{')
assert 'example.com' in model_output
assert len(model_output) < 200
print('PASS')
