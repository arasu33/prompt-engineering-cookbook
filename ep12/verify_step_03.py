import json, sys
model_output = sys.stdin.read()

assert 'schema' in model_output
assert 'product' in model_output
assert 'revenue' in model_output
print('PASS')
