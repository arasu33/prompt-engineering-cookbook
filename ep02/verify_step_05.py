import json, sys
model_output = sys.stdin.read()

assert "city" in model_output
print('PASS')
