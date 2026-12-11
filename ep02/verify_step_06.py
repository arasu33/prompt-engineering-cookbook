import json, sys
model_output = sys.stdin.read()

assert "Rain" in model_output
print('PASS')
