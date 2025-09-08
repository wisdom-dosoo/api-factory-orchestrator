import requests
import json

def generate_api_idea():
    """Uses a LOCAL LLM (Ollama) to generate a new API micro-SaaS idea."""

    prompt = """
    You are an expert AI product manager for developer tools. Generate a single idea for a highly specific, valuable API-based micro-SaaS product for software developers.
    The idea must:
    1. Solve a very specific, tedious problem in coding, testing, or data handling.
    2. Be explainable in one sentence.
    3. Be implementable with a single POST or GET endpoint.
    4. Have a clear use case that would make a developer say "I need this now."

    Format your response as a valid JSON object with the following keys:
    - "name": A catchy, technical name for the API (e.g., "SQLGuard API")
    - "description": A one-sentence description.
    - "endpoint": The main endpoint URL (e.g., "/validate-sql")
    - "input_example": A clear JSON example of the input the endpoint would take.
    - "output_example": A clear JSON example of the output it would return.
    - "target_audience": The primary developer subreddit to market to (e.g., "r/Python", "r/webdev").
    """

    # The payload for the Ollama API request
    payload = {
        "model": "llama3.1", # Use the model you pulled
        "prompt": prompt,
        "stream": False,
        "format": "json" # Instruct the model to output JSON
    }

    try:
        # Send the request to the local Ollama server
        response = requests.post(
            "http://localhost:11434/api/generate",
            json=payload
        )
        response.raise_for_status()  # Raises an exception for bad status codes (4xx or 5xx)

        # Parse the response
        response_data = response.json()
        idea_data = response_data["response"]
        
        # The response is a JSON string, parse it into a Python dictionary
        idea_dict = json.loads(idea_data)
        return idea_dict

# Error handling
    except requests.exceptions.RequestException as e:
        print(f"Network error contacting the Ollama server: {e}")
        print("Is Ollama running? Start it with the command: `ollama serve`")
    except json.JSONDecodeError as e:
        print(f"Failed to decode JSON from the model's response: {e}")
        print("Raw response was:", response_data["response"])
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

    return None

# Example usage
if __name__ == "__main__":
    # Check if Ollama is running before trying to generate an idea
    try:
        health_check = requests.get("http://localhost:11434/api/tags", timeout=5)
        if health_check.status_code == 200:
            print("✅ Ollama server is running. Generating new API idea...")
            new_idea = generate_api_idea()
            if new_idea:
                print("\nNew API Idea Generated:")
                print(json.dumps(new_idea, indent=2)) # Pretty print the JSON
            else:
                print("Idea generation failed.")
        else:
            print("❌ Ollama server is not responding correctly.")
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to the Ollama server. Please start it by running: `ollama serve`")