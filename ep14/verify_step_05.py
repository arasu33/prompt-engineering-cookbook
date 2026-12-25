import json, sys
model_output = sys.stdin.read()

assert model_output.startswith('{') and 'topic_a' in model_output and 'topic_b' in model_output
print('PASS')
