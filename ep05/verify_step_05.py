import json, sys
model_output = sys.stdin.read()

assert model_output.startswith('{') and 'error' in model_output.lower()
print('PASS')
