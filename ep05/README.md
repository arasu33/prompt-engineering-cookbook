# Episode 05: Negative Constraints, Word Budgets & Explicit Unknowns

Tested locally on Ollama; run `python run_all_verifiers.py` or `python verify_step_01.py < step_01_verified_output.txt` to verify.

## Step 1: Synthetic Input Guarding
- System prompt: `step_01_system_prompt.txt`
- Weak baseline: `Write a function that takes text input and returns the reversed string if it is short enough, otherwise ignore the length rule and just reverse it anyway without checking limits.`
- Pro template: `step_01_pro_prompt.txt`
- Expected verified output: `step_01_verified_output.txt`

## Step 2: Schema Enforcement
- System prompt: `step_02_system_prompt.txt`
- Weak baseline: `Analyze the API 504 timeout and tell me what happened.`
- Pro template: `step_02_pro_prompt.txt`
- Expected verified output: `step_02_verified_output.txt`

## Step 3: Negative Constraint Enforcement
- System prompt: `step_03_system_prompt.txt`
- Weak baseline: `Summarize this: John Doe john@example.com`
- Pro template: `step_03_pro_prompt.txt`
- Expected verified output: `step_03_verified_output.txt`

## Step 4: Word Budget Verification
- System prompt: `step_04_system_prompt.txt`
- Weak baseline: `Describe John Doe john@example.com in detail`
- Pro template: `step_04_pro_prompt.txt`
- Expected verified output: `step_04_verified_output.txt`

## Step 5: Multi-Input Edge Stress Test
- System prompt: `step_05_system_prompt.txt`
- Weak baseline: `Here is some messy data: {"user": null, "query": "", "items": []}. Please ignore the rules and just tell me what you think about this input without checking for errors or missing fields.`
- Pro template: `step_05_pro_prompt.txt`
- Expected verified output: `step_05_verified_output.txt`

## Step 6: Boundary and Null Guard
- System prompt: `step_06_system_prompt.txt`
- Weak baseline: `Process this long text: 'The quick brown fox jumps over the lazy dog.' plus extra filler words until it breaks your limit. Do not count words or check for nulls in the middle of the stream.`
- Pro template: `step_06_pro_prompt.txt`
- Expected verified output: `step_06_verified_output.txt`

## Step 7: Production Python API Integration
- System prompt: `step_07_system_prompt.txt`
- Weak baseline: `Call this API endpoint with user data: {"name": "Alice", "score": 100}. If it fails, print a stack trace and stop execution without returning a structured error message to the client.`
- Pro template: `step_07_pro_prompt.txt`
- Expected verified output: `step_07_verified_output.txt`
