import json, sys
model_output = sys.stdin.read()

assert model_output.startswith('{')
assert '"count"' in model_output
assert '"items"' in model_output
print('PASS')
