# Episode 08: Typed Extraction with JSON Schema & Enums

Tested locally on Ollama; run `python run_all_verifiers.py` or `python verify_step_01.py < step_01_verified_output.txt` to verify.

## Step 1: Naive Text Drift
- System prompt: `step_01_system_prompt.txt`
- Weak baseline: `Extract status levels from these logs: low, medium, high. Input: [low, medium]`
- Pro template: `step_01_pro_prompt.txt`
- Expected verified output: `step_01_verified_output.txt`

## Step 2: Schema Enforcement
- System prompt: `step_02_system_prompt.txt`
- Weak baseline: `Count items in list: 3 apples, 2 oranges. Input: [apple, orange]`
- Pro template: `step_02_pro_prompt.txt`
- Expected verified output: `step_02_verified_output.txt`

## Step 3: Delimited Schema Injection
- System prompt: `step_03_system_prompt.txt`
- Weak baseline: `Extract data from this messy text: <xml>id=101, status=pending</xml>. Also grab the weather report which says it is raining heavily today. Please output everything you find in a list format without strict JSON rules.`
- Pro template: `step_03_pro_prompt.txt`
- Expected verified output: `step_03_verified_output.txt`

## Step 4: Enum Constraint Enforcement
- System prompt: `step_04_system_prompt.txt`
- Weak baseline: `Read this text: id=102, status=shipped. Also note that the user wants a discount code XYZ99. Output everything found in plain text without checking if status is valid or if the discount exists.`
- Pro template: `step_04_pro_prompt.txt`
- Expected verified output: `step_04_verified_output.txt`

## Step 5: Deterministic Output Contract
- System prompt: `step_05_system_prompt.txt`
- Weak baseline: `Here is some data: id=103, status=delivered. Please write a short summary about this order and include any notes you find in the text below it as well.`
- Pro template: `step_05_pro_prompt.txt`
- Expected verified output: `step_05_verified_output.txt`

## Step 6: Multi-Input Edge Stress Test
- System prompt: `step_06_system_prompt.txt`
- Weak baseline: `Here are three random thoughts: cats hate water, python is great, and 2+2=5. Just talk about them.`
- Pro template: `step_06_pro_prompt.txt`
- Expected verified output: `step_06_verified_output.txt`

## Step 7: Boundary and Null Guard
- System prompt: `step_07_system_prompt.txt`
- Weak baseline: `Extract user age and name from this: nothing here is provided at all.`
- Pro template: `step_07_pro_prompt.txt`
- Expected verified output: `step_07_verified_output.txt`

## Step 8: Production API Integration Recap
- System prompt: `step_08_system_prompt.txt`
- Weak baseline: `User sent: 'hello world'. Please reply with whatever you think is best.`
- Pro template: `step_08_pro_prompt.txt`
- Expected verified output: `step_08_verified_output.txt`
