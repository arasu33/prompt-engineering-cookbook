import json, sys
model_output = sys.stdin.read()

assert model_output.startswith('{') and model_output.endswith('}')
assert 'status' in model_output and 'result' in model_output
assert 'missing' in model_output or 'processed' in model_output
print('PASS')
