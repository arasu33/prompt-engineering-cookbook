import json, sys
model_output = sys.stdin.read()

assert 'no_data' in model_output or 'Input missing' in model_output
print('PASS')
