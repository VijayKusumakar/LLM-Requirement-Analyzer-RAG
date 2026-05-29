from vector_store import search_similar_requirements

from rag_prompt_builder import build_rag_prompt

from llm_client import get_llm_response

from response_parser import parse_response

def run_rag_pipeline(requirement):

    retrieved_docs = search_similar_requirements(
        requirement
    )

    print("\nRETRIEVED CONTEXT:\n")
    print(retrieved_docs)

    prompt = build_rag_prompt(
        requirement,
        retrieved_docs
    )

    response = get_llm_response(prompt)

    parsed = parse_response(response)
    print("\nRAW LLM RESPONSE:\n")
    print(response)

    return parsed