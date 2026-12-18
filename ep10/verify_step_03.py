import json, sys
model_output = sys.stdin.read()

assert model_output.startswith('{')
assert 'currency' in model_output
assert 'date' in model_output
print('PASS')
