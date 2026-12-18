import json, sys
model_output = sys.stdin.read()

assert 'application/json' in model_output.lower() or '{' in model_output
print('PASS')
