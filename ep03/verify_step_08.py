import json, sys
model_output = sys.stdin.read()

assert "error" in model_output.lower() or "hello" in model_output.lower()
print('PASS')
