import json, sys
model_output = sys.stdin.read()

assert model_output.startswith('{')
assert '"value"' in model_output
assert '"text"' in model_output
print('PASS')
