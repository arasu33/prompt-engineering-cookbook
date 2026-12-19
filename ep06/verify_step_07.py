import json, sys
model_output = sys.stdin.read()

assert model_output.startswith("{")
assert "empty_input" in model_output
assert "400" in model_output
print('PASS')
