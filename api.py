from fastapi import FastAPI
from pydantic import BaseModel

from prompt_builder import build_prompt
from llm_client import get_llm_response
from response_parser import parse_response
from validator import validate_output, correct_actor

app = FastAPI()

class RequirementRequest(BaseModel):
    requirement: str

@app.post("/analyze_requirement")
def analyze_requirement(request: RequirementRequest):

    prompt = build_prompt(request.requirement)

    response = get_llm_response(prompt)

    parsed_data = parse_response(response)

    if not parsed_data:
        return {
            "error": "Parsing failed"
        }

    parsed_data = correct_actor(parsed_data)

    is_valid, message = validate_output(parsed_data)

    if not is_valid:

        return {
            "error": message
        }

    return parsed_data