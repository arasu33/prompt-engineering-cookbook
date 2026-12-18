# Episode 10: Handling Messy Inputs: Dates, Currencies & Nulls

Tested locally on Ollama; run `python run_all_verifiers.py` or `python verify_step_01.py < step_01_verified_output.txt` to verify.

## Step 1: Naive Date Parsing Fails
- System prompt: `step_01_system_prompt.txt`
- Weak baseline: `Extract the invoice date and missing fields from this text: Date: 2023-10-05, Amount: null. Write a summary.`
- Pro template: `step_01_pro_prompt.txt`
- Expected verified output: `step_01_verified_output.txt`

## Step 2: Core Contract Enforced
- System prompt: `step_02_system_prompt.txt`
- Weak baseline: `Handle invoice: Date 2023-10-05, Amount null. Output JSON.`
- Pro template: `step_02_pro_prompt.txt`
- Expected verified output: `step_02_verified_output.txt`

## Step 3: Schema-Driven Delimiter Injection
- System prompt: `step_03_system_prompt.txt`
- Weak baseline: `Parse this messy text: Price: $49.99, Date: 2023-10-05. Extract values loosely.`
- Pro template: `step_03_pro_prompt.txt`
- Expected verified output: `step_03_verified_output.txt`

## Step 4: Null-Safe AST Validation
- System prompt: `step_04_system_prompt.txt`
- Weak baseline: `Extract count and date from: Count: null, Date: 2023-10-05. Ignore nulls.`
- Pro template: `step_04_pro_prompt.txt`
- Expected verified output: `step_04_verified_output.txt`

## Step 5: Deterministic Contract Enforcement
- System prompt: `step_05_system_prompt.txt`
- Weak baseline: `Parse Price: $0.00, Date: 2023-10-05 loosely. Output text.`
- Pro template: `step_05_pro_prompt.txt`
- Expected verified output: `step_05_verified_output.txt`

## Step 6: Boundary Null Guard
- System prompt: `step_06_system_prompt.txt`
- Weak baseline: `handle this: amount is missing, date is 2024-12-31. just say ok if it looks fine.`
- Pro template: `step_06_pro_prompt.txt`
- Expected verified output: `step_06_verified_output.txt`

## Step 7: Production API Integration
- System prompt: `step_07_system_prompt.txt`
- Weak baseline: `make an api call for user data where name is null and date is weird. dont crash.`
- Pro template: `step_07_pro_prompt.txt`
- Expected verified output: `step_07_verified_output.txt`
