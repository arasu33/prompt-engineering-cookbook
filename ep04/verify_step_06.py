import json, sys
model_output = sys.stdin.read()

assert model_output.startswith('{') and model_output.endswith('}')
assert 'analysis' in model_output and 'poem_snippet' in model_output
assert 'calculation' in model_output
print('PASS')
