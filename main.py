from prompt_builder import build_prompt
from llm_client import get_llm_response
from response_parser import parse_response
from validator import validate_output
from validator import validate_output, correct_actor
from retry_handler import retry_with_correction


requirement = """
The system shall lock the account after 3 failed login attempts.
"""

prompt = build_prompt(requirement)

response = get_llm_response(prompt)

print("\nRAW RESPONSE:\n")
print(response)

parsed_data = parse_response(response)
parsed_data = correct_actor(parsed_data)

print("\nPARSED JSON:\n")
print(parsed_data)

if parsed_data:

    is_valid, message = validate_output(parsed_data)

    print("\nVALIDATION:\n")
    print(is_valid, "-", message)

    if not is_valid:

        print("\nRETRYING WITH CORRECTION...\n")

        corrected_data = retry_with_correction(
            response,
            message
        )

        print("\nCORRECTED OUTPUT:\n")
        print(corrected_data)