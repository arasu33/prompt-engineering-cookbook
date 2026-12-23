import json, sys
model_output = sys.stdin.read()

assert 'id' in model_output
assert 'name' in model_output
assert 'value' in model_output
print('PASS')
