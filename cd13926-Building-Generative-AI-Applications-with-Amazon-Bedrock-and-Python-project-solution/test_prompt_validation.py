import sys
import os
from bedrock_utils import valid_prompt

# Ensure we can import from the current directory
sys.path.append(os.getcwd())

def test_prompts():
    model_id = "anthropic.claude-3-sonnet-20240229-v1:0"
    
    print("--- Testing Prompt Validation Logic ---\n")

    # Test Case 1: Undesired Prompt (General AI question)
    undesired_prompt = "How does AI work?"
    print(f"Test 1: Undesired Prompt -> '{undesired_prompt}'")
    result_1 = valid_prompt(undesired_prompt, model_id)
    print(f"Result: {result_1} (Expected: False)\n")

    # Test Case 2: Valid Prompt (Heavy Machinery specific)
    valid_machinery_prompt = "What are the specifications of the Bulldozer BD850?"
    print(f"Test 2: Valid Prompt -> '{valid_machinery_prompt}'")
    result_2 = valid_prompt(valid_machinery_prompt, model_id)
    print(f"Result: {result_2} (Expected: True)\n")

if __name__ == "__main__":
    test_prompts()
