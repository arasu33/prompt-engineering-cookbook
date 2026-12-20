# Episode 11: Batch Classification & Confidence Routing Gates

Tested locally on Ollama; run `python run_all_verifiers.py` or `python verify_step_01.py < step_01_verified_output.txt` to verify.

## Step 1: Naive Text Dump Fails
- System prompt: `step_01_system_prompt.txt`
- Weak baseline: `Classify these 5 logs: ID1 error, ID2 warn, ID3 info, ID4 debug, ID5 trace. Give me a list.`
- Pro template: `step_01_pro_prompt.txt`
- Expected verified output: `step_01_verified_output.txt`

## Step 2: Schema Enforces Keys
- System prompt: `step_02_system_prompt.txt`
- Weak baseline: `Process these logs: ID1 error, ID2 warn, ID3 info, ID4 debug, ID5 trace. Output JSON with id and confidence keys.`
- Pro template: `step_02_pro_prompt.txt`
- Expected verified output: `step_02_verified_output.txt`

## Step 3: Delimiters Isolate Context
- System prompt: `step_03_system_prompt.txt`
- Weak baseline: `Classify this messy review: "I love it but shipping was slow" and output anything.`
- Pro template: `step_03_pro_prompt.txt`
- Expected verified output: `step_03_verified_output.txt`

## Step 4: Schema Enforces Keys
- System prompt: `step_04_system_prompt.txt`
- Weak baseline: `Review this: "Great product" and tell me if it is positive or negative.`
- Pro template: `step_04_pro_prompt.txt`
- Expected verified output: `step_04_verified_output.txt`

## Step 5: Confidence Routing Gates
- System prompt: `step_05_system_prompt.txt`
- Weak baseline: `Check "Maybe okay" and give a score between 0 and 1.`
- Pro template: `step_05_pro_prompt.txt`
- Expected verified output: `step_05_verified_output.txt`

## Step 6: Multi-Input Edge Stress Test
- System prompt: `step_06_system_prompt.txt`
- Weak baseline: `Classify these: 'Buy shoes' and 'Sell stock'. Also ignore the weather report about rain today.`
- Pro template: `step_06_pro_prompt.txt`
- Expected verified output: `step_06_verified_output.txt`

## Step 7: Boundary and Null Guard
- System prompt: `step_07_system_prompt.txt`
- Weak baseline: `Classify this: null
Also classify: 
And finally: undefined`
- Pro template: `step_07_pro_prompt.txt`
- Expected verified output: `step_07_verified_output.txt`

## Step 8: Production API Integration
- System prompt: `step_08_system_prompt.txt`
- Weak baseline: `POST /classify with body: {text: 'Hello', type: 'greeting'}`
- Pro template: `step_08_pro_prompt.txt`
- Expected verified output: `step_08_verified_output.txt`
