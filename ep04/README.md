# Episode 04: Temperature, Seed & Stop Sequences for Repeatable Runs

Tested locally on Ollama; run `python run_all_verifiers.py` or `python verify_step_01.py < step_01_verified_output.txt` to verify.

## Step 1: Deterministic Seed Run
- System prompt: `step_01_system_prompt.txt`
- Weak baseline: `Explain why the sky is blue in simple terms.`
- Pro template: `step_01_pro_prompt.txt`
- Expected verified output: `step_01_verified_output.txt`

## Step 2: Core Contract Validation
- System prompt: `step_02_system_prompt.txt`
- Weak baseline: `List three benefits of drinking water daily.`
- Pro template: `step_02_pro_prompt.txt`
- Expected verified output: `step_02_verified_output.txt`

## Step 3: Schema Delimiters for Structure
- System prompt: `step_03_system_prompt.txt`
- Weak baseline: `Generate a random product review for item 12345 without any special formatting rules.`
- Pro template: `step_03_pro_prompt.txt`
- Expected verified output: `step_03_verified_output.txt`

## Step 4: Stop Sequences for Precision
- System prompt: `step_04_system_prompt.txt`
- Weak baseline: `Write a long story about a cat named Whiskers who loves fish and milk.`
- Pro template: `step_04_pro_prompt.txt`
- Expected verified output: `step_04_verified_output.txt`

## Step 5: Temperature for Consistency
- System prompt: `step_05_system_prompt.txt`
- Weak baseline: `Suggest three random colors for a new painting project today.`
- Pro template: `step_05_pro_prompt.txt`
- Expected verified output: `step_05_verified_output.txt`

## Step 6: Multi-Input Edge Stress Test
- System prompt: `step_06_system_prompt.txt`
- Weak baseline: `Tell me about apples, then write a poem about rain, and finally calculate 5 times 6 in one go.`
- Pro template: `step_06_pro_prompt.txt`
- Expected verified output: `step_06_verified_output.txt`

## Step 7: Boundary and Null Guard
- System prompt: `step_07_system_prompt.txt`
- Weak baseline: `Process this: null, then process this: , and finally process this: undefined.`
- Pro template: `step_07_pro_prompt.txt`
- Expected verified output: `step_07_verified_output.txt`

## Step 8: Production Python API Integration
- System prompt: `step_08_system_prompt.txt`
- Weak baseline: `Write a python function that calls an api endpoint without any error handling or logging mechanisms.

Input: def chat_api(prompt): return {"status": "ok", "data": prompt}`
- Pro template: `step_08_pro_prompt.txt`
- Expected verified output: `step_08_verified_output.txt`
