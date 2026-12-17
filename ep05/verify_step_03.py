import json, sys
model_output = sys.stdin.read()

assert model_output.startswith("{") and model_output.endswith("}")
print('PASS')
