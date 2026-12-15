import json, sys
model_output = sys.stdin.read()

assert model_output == 'The sky appears blue because of Rayleigh scattering.'
print('PASS')
