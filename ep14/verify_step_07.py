import json, sys
model_output = sys.stdin.read()

assert 'result' in model_output and 'format' in model_output
print('PASS')
