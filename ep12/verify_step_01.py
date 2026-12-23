import json, sys
model_output = sys.stdin.read()

assert model_output.count('|') > 0 and 'John' in model_output
print('PASS')
