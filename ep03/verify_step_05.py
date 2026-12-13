import json, sys
model_output = sys.stdin.read()

assert model_output.strip().startswith('{')
assert '}' in model_output
assert '<SYS>' not in model_output.split('{')[1]
assert '</SYS>' not in model_output.split('}')[0]
print('PASS')
