import json, sys
model_output = sys.stdin.read()

assert model_output.strip().startswith('{')
assert '}' in model_output
assert '"name"' in model_output
assert '"preference"' in model_output
print('PASS')
