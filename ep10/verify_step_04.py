import json, sys
model_output = sys.stdin.read()

assert 'count' in model_output and 'date' in model_output and 'null' not in model_output
print('PASS')
