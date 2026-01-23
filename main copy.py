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




def generate_content(model, messages, available_functions):
    return client.models.generate_content(model=model, 
                                          contents=messages, 
                                          config=types.GenerateContentConfig(system_instruction=system_prompt,
                                                                             tools=[available_functions]
                                                                             )
                                        )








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

        #obj_response = client.models.generate_content(model=model, 
        #                                              contents=messages, 
        #                                              config=types.GenerateContentConfig(system_instruction=system_prompt,
        #                                                                                 tools=[available_functions]
        #                                                                                 )
        #                                              )

        obj_response = generate_content(model, messages, available_functions)
        
        if obj_response.usage_metadata is None:
            raise RuntimeError("Error: Failed API request")
        else:  
            #Handle and return the output message from the response object
            #Initialise return_text to an empty string because we can't append to a None
            return_text = ""

            #Create a list to hold the tool parts, onto which we will add the function response part
            tool_parts =[]

            #Then any function-call parts, which may or may not exist
            for candidate in obj_response.candidates:
                #Add the current candidates content to the messages list of the response object, to inform further decisions
                messages.append(candidate.content)

                for part in candidate.content.parts:
                    if part.text is not None:
                        #First, the simple string that is returned.
                        return_text += part.text
                        tool_parts.append(part)

                    if part.function_call is not None:
                        #Add to the return string if the part is not None
                        fc = part.function_call
                        
                        if len(return_text) > 0:
                            return_text += "\n"
                        return_text += f"Calling function: {fc.name}({fc.args})"
            
                        #Call the function                        
                        function_call_result = call_function(fc, bool_verbose)
                        
                        if (not function_call_result.parts
                            or not function_call_result.parts[0].function_response
                            or function_call_result.parts[0].function_response.response is None):

                            raise Exception("Function call returned no response")
                        
                        else:
                            #Add .parts[0] to a list
                            tool_parts.append(function_call_result.parts[0])

                            function_response = function_call_result.parts[0].function_response.response

                            # Convert the list of responses into a message with a role of user, and append it
                            messages.extend(types.Content(role="user", parts=[types.Part.from_function_response(name=fc.name, response=function_response, ) ], ))

                            # Call generate_content up to a maximum of 20 times
                            loop_count = 1
                            while loop_count <=20:
                                loop_count += 1
                                try:
                                    pass

                                    #Finished if no candidates contain a function call AND response.text is not empty
                                    #  In which case, print the final response and exit the loop

                                except Exception as e:
                                    return f"Error: {e}"
                            

                            if bool_verbose:
                                print(f"-> {function_response}")

                            
            #This was when we were just returning the built string of what would theoretically be called
            #print(return_text)
            if bool_verbose:                
                print(f"User prompt: {user_prompt}")      
                print(f"Prompt tokens: {obj_response.usage_metadata.prompt_token_count}")
                print(f"Response tokens: {obj_response.usage_metadata.candidates_token_count}")


if __name__ == "__main__":
    main()





    

    
    
    

    
    