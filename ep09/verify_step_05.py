import json, sys
model_output = sys.stdin.read()

assert 'id' in model_output
assert 'val' in model_output
assert len(model_output) < 100
print('PASS')
