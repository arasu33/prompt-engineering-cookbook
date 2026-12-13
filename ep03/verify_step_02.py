import json, sys
model_output = sys.stdin.read()

assert 'ERROR' not in model_output and 'blue' in model_output
print('PASS')
