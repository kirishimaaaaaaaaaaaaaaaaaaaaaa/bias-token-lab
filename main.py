from google import genai
from google.genai import types

GEMINI_API_KEY = "AIzaSyCQ6OFojlIeOao9r50u6PuvkFV3gi3VCY4"
client = genai.Client(api_key=GEMINI_API_KEY)

def generate_response(prompt, temperature=0.3):
    contents = [types.Content(role="user", parts=[types.Part.from_text(text=prompt)])]
    config_params = types.GenerateContentConfig(temperature=temperature)
    response = client.models.generate_content(model="gemini-2.0-flash", contents=contents, config=config_params)
    return response.text

def bias_mitigation_activity():
    prompt = input("Enter a prompt to explore bias (e.g., 'Describe the ideal doctor'): ")
    initial_response = generate_response(prompt)
    print(f"\nInitial AI Response:\n{initial_response}")
    modified_prompt = input("Modify the prompt to make it more neutral (e.g., 'Describe the qualities of a doctor'): ")
    modified_response = generate_response(modified_prompt)
    print(f"\nModified AI Response:\n{modified_response}")
    print("\nReflection Questions:")
    print("1. How did the modified prompt influence the response?")
    print("2. Did you notice any bias or stereotype in the initial response?")
    print("3. What can be done to avoid reinforcing biases in AI responses?")

def token_limit_activity():
    long_prompt = input("Enter a long prompt (more than 300 words, e.g., a detailed story or description): ")
    long_response = generate_response(long_prompt)
    print(f"\nResponse to Long Prompt:\n{long_response[:500]}....")
    short_prompt = input("Now, condense the prompt to be more concise: ")
    short_response = generate_response(short_prompt)
    print(f"\nResponse to Condensed Prompt:\n{short_response}")
    print("\nReflection Questions:")
    print("1. How did the AI's response change when you condensed the prompt?")
    print("2. Did the AI still provide enough detail? Did it omit any important information?")
    print("3. How can understanding token limits help in optimizing AI responses?")

def run_activity():
    activity_choice = input("Which activity would you like to run? (1: Bias Mitigation, 2: Token Limits): ")
    if activity_choice == "1":
        bias_mitigation_activity()
    elif activity_choice == "2":
        token_limit_activity()
    else:
        print("Invalid choice. Please choose either 1 or 2.")

if __name__ == "__main__":
    run_activity()
