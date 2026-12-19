import json, sys
model_output = sys.stdin.read()

assert 'example.com' in model_output
assert len(model_output) < 100
assert not model_output.endswith('STOP')
print('PASS')
