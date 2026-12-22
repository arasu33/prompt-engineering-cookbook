import json, sys
model_output = sys.stdin.read()

assert "price" in model_output and "stock" in model_output
print('PASS')
