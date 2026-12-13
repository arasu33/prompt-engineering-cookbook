import json, sys
model_output = sys.stdin.read()

assert 'FAIL' not in model_output
print('PASS')
