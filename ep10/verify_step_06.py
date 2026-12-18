import json, sys
model_output = sys.stdin.read()

assert '400' in model_output or 'error' in model_output.lower()
print('PASS')
