import json, sys
model_output = sys.stdin.read()

assert model_output.startswith('{') and model_output.endswith('}')
assert 'status' in model_output and 'data' in model_output
assert 'ok' in model_output or 'error' in model_output
assert len(model_output.split()) >= 4 and len(model_output.split()) <= 50
print('PASS')
