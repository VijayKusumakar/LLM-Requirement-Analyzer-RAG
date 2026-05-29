import json
import re

def parse_response(response):

    try:

        # Remove markdown code blocks
        cleaned_response = re.sub(r"```json|```", "", response)

        # Remove extra spaces/newlines
        cleaned_response = cleaned_response.strip()

        parsed = json.loads(cleaned_response)

        return parsed

    except Exception as e:

        print("Parsing Error:", e)

        return None