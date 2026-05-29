import ollama

def get_llm_response(prompt):

    response = ollama.chat(
        model='tinyllama',
        messages=[
            {
                'role': 'user',
                'content': prompt
            }
        ],
        options={
            "temperature": 0
        }
    )

    return response['message']['content']