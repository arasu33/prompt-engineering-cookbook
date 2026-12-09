import json, sys
model_output = sys.stdin.read()

assert model_output.startswith('{')
assert 'apple' in model_output
assert 'banana' in model_output
assert 'cherry' in model_output
print('PASS')
