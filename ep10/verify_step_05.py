import json, sys
model_output = sys.stdin.read()

assert model_output.startswith('{') and 'price' in model_output and 'date' in model_output
print('PASS')
