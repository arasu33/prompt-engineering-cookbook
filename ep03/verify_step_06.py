import json, sys
model_output = sys.stdin.read()

assert model_output.strip().startswith('{')
assert '}' in model_output
assert '"temp"' in model_output
assert '"wind"' in model_output
assert '"rain"' in model_output
print('PASS')
