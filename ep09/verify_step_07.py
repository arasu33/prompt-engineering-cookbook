import json, sys
model_output = sys.stdin.read()

assert model_output == '{"status": "empty", "message": "No data provided"}'
assert '"status"' in model_output
print('PASS')
