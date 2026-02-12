from google import genai
import hello
import os
import time
from google.genai import types

def generate_response(prompt, temperature=0.5):

    try:
        client = genai.Client(api_key=hello.API_KEY)

        contents = [
            types.Content(
                role="user",

                parts=[
                    types.Part.from_text(text=prompt),
                ],
            ),
            ]
        
        generate_content_config = types.GenerateContentConfig(
                temperature=temperature,
                response_mime_type="text/plain"
            )
        
        response = client.models.generate_content(
            model = "gemini-2.0-flash",
            contents=contents,
            config=generate_content_config
        )


        return response.text
    except Exception as e :
        return f"Error generating response : {str(e)}"
    
def run_activity():
    print("Zero-Shot , ONE-SHOT & FEW SHOT LEARNING ACTIVITY")

    category= input("Enter a category (ex:animals,food)").strip()
    item = input(f"enter a specific {category} to classify: ").strip()

    if not category or not item:
        print("Please fill in both fields to run the activity")
        return
    
    zero_shot = f"Is {item} a {category}? Answer yes or no."
    print("\n ----Zero Shot----")
    print(f"Response: {generate_response(zero_shot, temperature=0.3,max_tokens=1024)}")

    one_shot = f"""Example:
Category:fruit
Item: apple
Answer: Yes apple is a fruit

Now you try:

Category : {category}
Item: {item}
Answer:"""
    print("\n --- ONE SHOT LEARNING---")
    print(f"Response: {generate_response(one_shot,temperature = 0.3, max_tokens=1024)}")
    
    few_shot = f"""Example:
Category:fruit
Item: apple
Answer: Yes apple is a fruit

Now you try:

Category : {category}
Item: {item}
Answer:"""
    print("\n --- FEW SHOT LEARNING---")
    print(f"Response: {generate_response(few_shot,temperature = 0.3, max_tokens=1024)}")

    creative_prompt = f"""Write a one sentence story about the given word.

Example 1 : Word : moon
Story: the moon winked at the lovers as they shared their firsr kisss..

word: {item}
Story:"""
    print("\n --- Creative Few-Shot EXAMPLE ---")
    print(f"Response: {generate_response(creative_prompt, temperature=0.7,max_tokens=1024)}")
if __name__ == "main":
    run_activity()

