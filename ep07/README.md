# Episode 07: Strict JSON Outputs That Never Break json.loads

Tested locally on Ollama; run `python run_all_verifiers.py` or `python verify_step_01.py < step_01_verified_output.txt` to verify.

## Step 1: Naive Text Drift
- System prompt: `step_01_system_prompt.txt`
- Weak baseline: `Summarize this ticket: API 504 timeout after 3 retries.`
- Pro template: `step_01_pro_prompt.txt`
- Expected verified output: `step_01_verified_output.txt`

## Step 2: Schema Enforcement
- System prompt: `step_02_system_prompt.txt`
- Weak baseline: `Analyze ticket: API 504 timeout after 3 retries.`
- Pro template: `step_02_pro_prompt.txt`
- Expected verified output: `step_02_verified_output.txt`

## Step 3: Deterministic Output
- System prompt: `step_03_system_prompt.txt`
- Weak baseline: `Process ticket: API 504 timeout after 3 retries.`
- Pro template: `step_03_pro_prompt.txt`
- Expected verified output: `step_03_verified_output.txt`

## Step 4: Structured Data Extraction
- System prompt: `step_04_system_prompt.txt`
- Weak baseline: `Please extract the user name and email address from this text snippet about a customer order record.`
- Pro template: `step_04_pro_prompt.txt`
- Expected verified output: `step_04_verified_output.txt`

## Step 5: Schema Enforcement
- System prompt: `step_05_system_prompt.txt`
- Weak baseline: `Create a product entry for item 505 with price 29.99 and stock 10 but do not worry about field names or data types.`
- Pro template: `step_05_pro_prompt.txt`
- Expected verified output: `step_05_verified_output.txt`

## Step 6: Boundary and Null Guard
- System prompt: `step_06_system_prompt.txt`
- Weak baseline: `Calculate profit if revenue is 0 and cost is 0. Also tell me about a missing user ID.`
- Pro template: `step_06_pro_prompt.txt`
- Expected verified output: `step_06_verified_output.txt`

## Step 7: Production API Integration Recap
- System prompt: `step_07_system_prompt.txt`
- Weak baseline: `Hey bot, give me a random number and maybe a string if you feel like it today.`
- Pro template: `step_07_pro_prompt.txt`
- Expected verified output: `step_07_verified_output.txt`
