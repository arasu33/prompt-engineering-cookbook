# Episode 13: Scratchpad Reasoning Fields Before Final Answers

Tested locally on Ollama; run `python run_all_verifiers.py` or `python verify_step_01.py < step_01_verified_output.txt` to verify.

## Step 1: Naive Text Drift
- System prompt: `step_01_system_prompt.txt`
- Weak baseline: `Summarize this API error: Gateway timeout after three retries.`
- Pro template: `step_01_pro_prompt.txt`
- Expected verified output: `step_01_verified_output.txt`

## Step 2: Delimiter Isolation
- System prompt: `step_02_system_prompt.txt`
- Weak baseline: `Explain the timeout and give a result.`
- Pro template: `step_02_pro_prompt.txt`
- Expected verified output: `step_02_verified_output.txt`

## Step 3: Schema Enforcement
- System prompt: `step_03_system_prompt.txt`
- Weak baseline: `Analyze the error and provide details.`
- Pro template: `step_03_pro_prompt.txt`
- Expected verified output: `step_03_verified_output.txt`

## Step 4: Sentinel Boundary Enforcement
- System prompt: `step_04_system_prompt.txt`
- Weak baseline: `Analyze this data: {"id": 1, "val": 99}. Output your thoughts then the result as plain text.`
- Pro template: `step_04_pro_prompt.txt`
- Expected verified output: `step_04_verified_output.txt`

## Step 5: Deterministic AST Schema Locking
- System prompt: `step_05_system_prompt.txt`
- Weak baseline: `Return user info for ID 1 in any format you prefer without specific keys.`
- Pro template: `step_05_pro_prompt.txt`
- Expected verified output: `step_05_verified_output.txt`

## Step 6: Verification Contract Validation
- System prompt: `step_06_system_prompt.txt`
- Weak baseline: `Calculate sum of 5 and 3 and explain your math steps freely.`
- Pro template: `step_06_pro_prompt.txt`
- Expected verified output: `step_06_verified_output.txt`

## Step 7: Boundary and Null Guard
- System prompt: `step_07_system_prompt.txt`
- Weak baseline: `Input is null for name and age is missing. Please guess values or return an empty object if unsure about the schema requirements.`
- Pro template: `step_07_pro_prompt.txt`
- Expected verified output: `step_07_verified_output.txt`

## Step 8: Production Python API Integration
- System prompt: `step_08_system_prompt.txt`
- Weak baseline: `User sends random text like 'hello world' and expects a chat reply without any JSON structure or validation rules applied.`
- Pro template: `step_08_pro_prompt.txt`
- Expected verified output: `step_08_verified_output.txt`
