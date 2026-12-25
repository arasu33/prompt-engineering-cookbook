# Episode 14: Prompt Decomposition: Extract, Verify, Format Templates

Tested locally on Ollama; run `python run_all_verifiers.py` or `python verify_step_01.py < step_01_verified_output.txt` to verify.

## Step 1: Vague Ticket Summary
- System prompt: `step_01_system_prompt.txt`
- Weak baseline: `Summarize this API error: Gateway timeout after 3 retries. The system is struggling with high latency and needs a quick summary of the issue for the engineering team.`
- Pro template: `step_01_pro_prompt.txt`
- Expected verified output: `step_01_verified_output.txt`

## Step 2: Schema Enforcement
- System prompt: `step_02_system_prompt.txt`
- Weak baseline: `Describe the error: Gateway timeout after 3 retries.`
- Pro template: `step_02_pro_prompt.txt`
- Expected verified output: `step_02_verified_output.txt`

## Step 3: Schema Enforcement
- System prompt: `step_03_system_prompt.txt`
- Weak baseline: `List the items in Order #9921 and their prices as a simple text list.`
- Pro template: `step_03_pro_prompt.txt`
- Expected verified output: `step_03_verified_output.txt`

## Step 4: Verification Contract
- System prompt: `step_04_system_prompt.txt`
- Weak baseline: `Check if Order #9921 is valid and return true or false based on your guess.`
- Pro template: `step_04_pro_prompt.txt`
- Expected verified output: `step_04_verified_output.txt`

## Step 5: Multi-Input Edge Stress Test
- System prompt: `step_05_system_prompt.txt`
- Weak baseline: `Tell me about synthetic commerce APIs and AI workflow engineering while also discussing weather patterns in Tokyo today, but make it sound casual.`
- Pro template: `step_05_pro_prompt.txt`
- Expected verified output: `step_05_verified_output.txt`

## Step 6: Boundary and Null Guard
- System prompt: `step_06_system_prompt.txt`
- Weak baseline: `Summarize the sales report for the quarter where no data was uploaded yet.`
- Pro template: `step_06_pro_prompt.txt`
- Expected verified output: `step_06_verified_output.txt`

## Step 7: Production Python Integration Recap
- System prompt: `step_07_system_prompt.txt`
- Weak baseline: `Hey, just give me a quick chat response about e-commerce trends without worrying about errors or format.`
- Pro template: `step_07_pro_prompt.txt`
- Expected verified output: `step_07_verified_output.txt`
