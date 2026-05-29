from llm_client import get_llm_response
from response_parser import parse_response

def retry_with_correction(original_response, validation_error):

    correction_prompt = f"""
The following JSON output is invalid.

Validation Error:
{validation_error}

Invalid JSON:
{original_response}

Correct the JSON.

Rules:
- Return ONLY valid JSON
- Do not include markdown
- Do not include explanations
"""

    corrected_response = get_llm_response(correction_prompt)

    parsed_corrected = parse_response(corrected_response)

    return parsed_corrected