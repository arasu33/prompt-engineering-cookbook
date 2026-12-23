# Episode 12: Markdown Tables & CSV Matrices Without Column Drift

Tested locally on Ollama; run `python run_all_verifiers.py` or `python verify_step_01.py < step_01_verified_output.txt` to verify.

## Step 1: Final Schema Contract
- System prompt: `step_01_system_prompt.txt`
- Weak baseline: `Draft a table for users with Name, Age, Role and entry John 30 Admin.`
- Pro template: `step_01_pro_prompt.txt`
- Expected verified output: `step_01_verified_output.txt`

## Step 2: Deterministic Delimiter Enforcement
- System prompt: `step_02_system_prompt.txt`
- Weak baseline: `Convert this messy text to a table: Name|Age
Alice|30
Bob|25`
- Pro template: `step_02_pro_prompt.txt`
- Expected verified output: `step_02_verified_output.txt`

## Step 3: Constrained Schema Validation
- System prompt: `step_03_system_prompt.txt`
- Weak baseline: `Create a table for sales data with columns product and revenue.`
- Pro template: `step_03_pro_prompt.txt`
- Expected verified output: `step_03_verified_output.txt`

## Step 4: Verification Contract Assertion
- System prompt: `step_04_system_prompt.txt`
- Weak baseline: `Parse this CSV: id,name,value
1,Alice,100`
- Pro template: `step_04_pro_prompt.txt`
- Expected verified output: `step_04_verified_output.txt`

## Step 5: Multi-Input Edge Stress Test
- System prompt: `step_05_system_prompt.txt`
- Weak baseline: `parse this messy csv with pipes and commas: a|b,c | d,e,f
x,y,z | 1,2,3
null|null|null`
- Pro template: `step_05_pro_prompt.txt`
- Expected verified output: `step_05_verified_output.txt`

## Step 6: Boundary and Null Guard Implementation
- System prompt: `step_06_system_prompt.txt`
- Weak baseline: `handle this broken row: name|age|city
Alice|30|
Bob||New York`
- Pro template: `step_06_pro_prompt.txt`
- Expected verified output: `step_06_verified_output.txt`

## Step 7: Production Python API Integration Recap
- System prompt: `step_07_system_prompt.txt`
- Weak baseline: `import json
from fastapi import FastAPI
app = FastAPI()
@app.post('/parse')
def parse_csv(csv: str):
    return {"data": csv}
# Test input: "a,b\n1,2"`
- Pro template: `step_07_pro_prompt.txt`
- Expected verified output: `step_07_verified_output.txt`
