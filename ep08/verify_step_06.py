import json, sys
model_output = sys.stdin.read()

assert model_output.startswith('{') and 'thoughts' in model_output
print('PASS')
