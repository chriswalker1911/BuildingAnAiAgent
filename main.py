import os 
import argparse
from prompts import system_prompt
from dotenv import load_dotenv
from google import genai
from google.genai import types
from call_function import available_functions
from call_function import call_function



def main():

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key == None:
        raise RuntimeError("Gemini API key not found. Please set the GEMINI_API_KEY environment variable.")

   #messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
   
 

    parse = argparse.ArgumentParser(description="ChatBot using Gemini API")
    parse.add_argument("user_prompt", type=str, help="User prompt")
    parse.add_argument("--verbose", action="store_true", help="Enable verbose output")

    args = parse.parse_args()

    messages = [types.Content(role='user', parts=[types.Part(text=args.user_prompt)])]
    client = genai.Client(api_key=api_key)

    response = client.models.generate_content( model = 'gemini-2.5-flash' 
                                              , contents=messages
                                              , config=types.GenerateContentConfig( tools=[available_functions], 
                                                                                    system_instruction=system_prompt
                                                                                    )
                                            )

    if response.usage_metadata is None: 
        raise RuntimeError("API request failed: No Usage metadata found")

    if response.function_calls:
        function_responses = []

        for function_call in response.function_calls:
            function_call_result = call_function(function_call, args.verbose)

            if not function_call_result.parts:
                raise Exception("API response error: No content parts found in function call")
            
            if function_call_result.parts[0].function_response is None:
                raise Exception("API response error: No function response found in function call content parts")

            if function_call_result.parts[0].function_response.response is None:
                raise Exception("API response error: No function response found in function call content parts")

            if args.verbose:
                print(f"->{function_call_result.parts[0].function_response.response}")
                #print(f"Calling function: {function_call.name}({function_call.args})")

            function_responses.append(function_call_result.parts[0])
    else:
        print(response.text)

    if args.verbose:
        print(f"User prompt: {args.user_prompt}\n")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}\n")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}\n")

if __name__ == "__main__":
    main()
