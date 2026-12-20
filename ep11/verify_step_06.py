import json, sys
model_output = sys.stdin.read()

assert model_output.startswith('{') and model_output.endswith('}')
assert '"input"' in model_output
assert '"label"' in model_output
print('PASS')
