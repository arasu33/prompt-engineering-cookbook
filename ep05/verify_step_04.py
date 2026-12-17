import json, sys
model_output = sys.stdin.read()

assert len(model_output.split()) <= 20
print('PASS')
