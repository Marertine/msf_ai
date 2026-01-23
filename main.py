import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from functions.get_files_info import schema_get_files_info, get_files_info
from functions.get_file_content import schema_get_file_content, get_file_content
from functions.run_python_file import schema_run_python_file, run_python_file
from functions.write_file import schema_write_file, write_file
from call_function import call_function


load_dotenv()

api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)




def generate_content(model, messages, available_functions, verbose):
    generated_response=client.models.generate_content(model=model, 
                                          contents=messages, 
                                          config=types.GenerateContentConfig(system_instruction=system_prompt,
                                                                             tools=[available_functions]
                                                                             )
                                        )


    if generated_response.usage_metadata is None:
        raise RuntimeError("Error: Failed API request")
    else:  
        #Then any function-call parts, which may or may not exist
        for candidate in generated_response.candidates:
            #Add the current candidates content to the messages list of the response object, to inform further decisions
            messages.append(candidate.content)

            #Check if we're finished
            if not generated_response.function_calls and generated_response.text:
                return generated_response.text  #Final answer as a string

            #Otherwise, handle function calls
            function_responses = []
            for function_call_part in generated_response.function_calls:
                function_call_result = call_function(function_call_part, verbose)

                if (not function_call_result.parts
                    or not function_call_result.parts[0].function_response
                    or function_call_result.parts[0].function_response.response is None):
                        
                        raise Exception("Function call returned no response")
                    
                else:
                    #Add .parts[0] to a list
                    function_responses.append(function_call_result.parts[0])

            if not function_responses:
                raise Exception("no function responses generated, exiting")
            
            # Convert the list of responses into a message with a role of user, and append it
            messages.append(types.Content(role="user", parts=function_responses))

            return None




def main():
    
    if len(sys.argv) == 1:
        # Len==1 means just self, no user parameters
        print('Nothing provided to pass to GenAI. Pass in a quote delimited string. eg\n uv run main.py "Why is Python so enamoured with indents?"')
        sys.exit(1)
    else:
        model="gemini-2.5-flash-001"        

        user_prompt = sys.argv[1]
        
        # sys.argv[0] = self
        # sys.argv[1] = user input
        # sys.argv[2] = "--verbose" (or None)                
        # Test to make sure --verbose is what is provided, in case he is sneaky with the test queries
        bool_verbose = (len(sys.argv) == 3 and sys.argv[2] == "--verbose")

        messages = [types.Content(role="user", parts=[types.Part(text=user_prompt)]),]

        available_functions = types.Tool(function_declarations=[schema_get_files_info,
                                         schema_get_file_content,
                                         schema_run_python_file,
                                         schema_write_file])

        # Call generate_content up to a maximum of 20 times
        loop_count = 0
        while loop_count < 20:
            loop_count += 1
            try:
                #Finished if no candidates contain a function call AND response.text is not empty
                #  In which case, print the final response and exit the loop


                final_text = generate_content(model, messages, available_functions, bool_verbose)
                
                if final_text is not None:
                    print("Final response:")
                    print(final_text)
                    break

            except Exception as e:
                print( f"Error: {e}")
                break                            



if __name__ == "__main__":
    main()





    

    
    
    

    
    