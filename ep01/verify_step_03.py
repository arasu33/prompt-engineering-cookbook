import json, sys
model_output = sys.stdin.read()

lines = [ln for ln in model_output.splitlines() if ln.strip()]
assert len(lines) >= 1 and len(model_output.strip()) >= 1
print('PASS')
