import json, sys
model_output = sys.stdin.read()

assert 'status' in model_output and 'data' in model_output
print('PASS')
