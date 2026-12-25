import json, sys
model_output = sys.stdin.read()

assert "user_id" in model_output
assert "status" in model_output
assert "extra_field" not in model_output
print('PASS')
