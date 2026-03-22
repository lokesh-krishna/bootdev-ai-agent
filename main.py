import os
import argparse
from prompts import system_prompt
from dotenv import load_dotenv
from google import genai
from google.genai import types
from call_function import available_functions, call_function


# Load variables from .env and access the api_key
def main():
    load_dotenv()
    my_api_key = os.environ.get("GEMINI_API_KEY")

    # Raise error if api key is empty
    if not my_api_key:
        raise RuntimeError("api_key not available")

    # Accept user input and add flag for verbose output
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    # Create client and generate content
    client = genai.Client(api_key=my_api_key)
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt, tools=[available_functions]
        ),
    )

    # Check if response was successful before printing it
    if not response.usage_metadata:
        raise RuntimeError("failed api request")
    elif args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        if not response.function_calls:
            print(f"Response:\n{response.text}")
        else:
            function_results = []
            for i in response.function_calls:
                function_call_result = call_function(i)
                if not function_call_result.parts:
                    raise Exception("parts list is empty")
                elif function_call_result.parts[0].function_response is None:
                    raise Exception("Not a function response object")
                elif function_call_result.parts[0].function_response.response is None:
                    raise Exception("Actual function result not available")
                else:
                    function_results.append(function_call_result.parts[0])
                    print(
                        f"-> {function_call_result.parts[0].function_response.response}"
                    )

    else:
        if not response.function_calls:
            print(f"Response:\n{response.text}")
        else:
            function_results = []
            for i in response.function_calls:
                function_call_result = call_function(i)
                if not function_call_result.parts:
                    raise Exception("parts list is empty")
                elif function_call_result.parts[0].function_response is None:
                    raise Exception("Not a function response object")
                elif function_call_result.parts[0].function_response.response is None:
                    raise Exception("Actual function result not available")
                else:
                    function_results.append(function_call_result.parts[0])


if __name__ == "__main__":
    main()
