# Episode 09: Few-Shot Formatting with Normal & Edge-Case Examples

Tested locally on Ollama; run `python run_all_verifiers.py` or `python verify_step_01.py < step_01_verified_output.txt` to verify.

## Step 1: Naive Text Summary Fails
- System prompt: `step_01_system_prompt.txt`
- Weak baseline: `Summarize this API error: GET /users failed with 502 Bad Gateway after retrying twice.`
- Pro template: `step_01_pro_prompt.txt`
- Expected verified output: `step_01_verified_output.txt`

## Step 2: Sentinel Value Handling
- System prompt: `step_02_system_prompt.txt`
- Weak baseline: `Write a summary for this weird input with special symbols inside it, but make sure you don't break the rules or use any fancy formatting that might confuse the system later on.`
- Pro template: `step_02_pro_prompt.txt`
- Expected verified output: `step_02_verified_output.txt`

## Step 3: Schema Validation Enforced
- System prompt: `step_03_system_prompt.txt`
- Weak baseline: `Summarize this API error: POST /orders failed with 400 Bad Request due to missing field.`
- Pro template: `step_03_pro_prompt.txt`
- Expected verified output: `step_03_verified_output.txt`

## Step 4: Delimiter Isolation for Schema
- System prompt: `step_04_system_prompt.txt`
- Weak baseline: `Summarize this: {text}. Output JSON.`
- Pro template: `step_04_pro_prompt.txt`
- Expected verified output: `step_04_verified_output.txt`

## Step 5: Constrained Schema Enforcement
- System prompt: `step_05_system_prompt.txt`
- Weak baseline: `Format data: {data}. Use JSON.`
- Pro template: `step_05_pro_prompt.txt`
- Expected verified output: `step_05_verified_output.txt`

## Step 6: Multi-Input Edge Stress Test
- System prompt: `step_06_system_prompt.txt`
- Weak baseline: `Here are some items: apple, banana, {"id": 1}, car, dog. Summarize this mess and ignore the JSON part.`
- Pro template: `step_06_pro_prompt.txt`
- Expected verified output: `step_06_verified_output.txt`

## Step 7: Boundary and Null Guard
- System prompt: `step_07_system_prompt.txt`
- Weak baseline: `Summarize this:`
- Pro template: `step_07_pro_prompt.txt`
- Expected verified output: `step_07_verified_output.txt`
