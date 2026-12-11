import json, sys
model_output = sys.stdin.read()

assert 'a' in model_output and 'b' in model_output
print('PASS')
