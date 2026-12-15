import json, sys
model_output = sys.stdin.read()

assert 'Water hydrates cells' in model_output
print('PASS')
