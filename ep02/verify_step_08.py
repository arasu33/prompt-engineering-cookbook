import json, sys
model_output = sys.stdin.read()

assert 'empty' in model_output
print('PASS')
