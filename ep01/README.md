# Episode 01: How LLMs Read Prompts: Tokens, Context Windows & Truncation

Tested locally on Ollama; run `python run_all_verifiers.py` or `python verify_step_01.py < step_01_verified_output.txt` to verify.

## Step 1: Token Budget Awareness
- System prompt: `step_01_system_prompt.txt`
- Weak baseline: `Write a short story about a robot who learns to paint but then gets confused when the canvas runs out of space because it is too small for all the colors he wants to use.`
- Pro template: `step_01_pro_prompt.txt`
- Expected verified output: `step_01_verified_output.txt`

## Step 2: Token Counting Basics
- System prompt: `step_02_system_prompt.txt`
- Weak baseline: `Write a short story about a cat named Whiskers who loves fishing but accidentally catches a fish that talks back. The fish tells Whiskers it used to be a wizard before turning into a normal fish. Whiskers is confused and asks for advice on how to handle this magical situation while still trying to catch dinner.`
- Pro template: `step_02_pro_prompt.txt`
- Expected verified output: `step_02_verified_output.txt`

## Step 3: Predict Length Impact
- System prompt: `step_03_system_prompt.txt`
- Weak baseline: `Explain why tokens matter in LLMs.`
- Pro template: `step_03_pro_prompt.txt`
- Expected verified output: `step_03_verified_output.txt`

## Step 4: Schema Enforcement
- System prompt: `step_04_system_prompt.txt`
- Weak baseline: `List three random fruits in any format you like.`
- Pro template: `step_04_pro_prompt.txt`
- Expected verified output: `step_04_verified_output.txt`

## Step 5: Delimiter Isolation
- System prompt: `step_05_system_prompt.txt`
- Weak baseline: `Please extract the name and age from the following text: John is 30 years old. Use a delimiter to separate the two values.`
- Pro template: `step_05_pro_prompt.txt`
- Expected verified output: `step_05_verified_output.txt`

## Step 6: Verification Contracts
- System prompt: `step_06_system_prompt.txt`
- Weak baseline: `Count the words in this sentence: The quick brown fox jumps over the lazy dog`
- Pro template: `step_06_pro_prompt.txt`
- Expected verified output: `step_06_verified_output.txt`

## Step 7: Multi-Input Edge Stress Test
- System prompt: `step_07_system_prompt.txt`
- Weak baseline: `Here are three tasks: list fruits, write a poem about rain, and calculate 5+5. Just do them all in one go without worrying about format.`
- Pro template: `step_07_pro_prompt.txt`
- Expected verified output: `step_07_verified_output.txt`
