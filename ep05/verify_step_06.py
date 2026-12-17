import json, sys
model_output = sys.stdin.read()

assert len(model_output.split()) <= 60 and 'null' not in model_output
print('PASS')
