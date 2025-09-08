import requests
import json

#
def generate_fastapi_code(api_idea_dict):
    """Takes an API idea dictionary and uses a local LLM to generate the Python FastAPI code."""

    idea = api_idea_dict

    prompt = f"""
    You are an expert Python FastAPI developer. Write the code for a single API endpoint based on the following specification.

    API NAME: {idea['name']}
    DESCRIPTION: {idea['description']}
    ENDPOINT: {idea['endpoint']}
    INPUT EXAMPLE: {json.dumps(idea['input_example'], indent=2)}
    OUTPUT EXAMPLE: {json.dumps(idea['output_example'], indent=2)}

    Instructions:
    1. Write only the code for the new endpoint function and its Pydantic model.
    2. Use the existing app instance and dependency injection from the template: `api_key_info: dict = Depends(get_api_key)`.
    3. Include comprehensive error handling.
    4. Use strong, specific Python types.
    5. Do not repeat the existing template code (like the health check). Only generate the NEW code that would be inserted after the placeholder.
    6. Output only the raw Python code with no additional text, markdown, or explanations.

    The code must be production-ready.
    """

    payload = {
        "model": "llama3.1",
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post("http://localhost:11434/api/generate", json=payload)
        response.raise_for_status()
        generated_code = response.json()["response"]
        return generated_code.strip()

    except Exception as e:
        print(f"An error occurred during code generation: {e}")
        return None

# Test the function
if __name__ == "__main__":
    sample_idea = {
        "name": "JSONValidator Pro",
        "description": "An API that validates JSON against a schema and provides detailed error reports.",
        "endpoint": "/validate",
        "input_example": {"json_data": {"name": "John"}, "schema": {"type": "object", "properties": {"name": {"type": "string"}}}},
        "output_example": {"is_valid": True, "errors": []},
        "target_audience": "r/webdev"
    }
    code = generate_fastapi_code(sample_idea)
    if code:
        print("Generated Code:")
        print(code)
    else:
        print("Code generation failed.")