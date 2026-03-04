import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

def get_explanation(topic):
    prompt = f"""
You are an adaptive Machine Learning tutor.

Explain {topic} clearly using:
- Simple language
- Real-world analogy
- Small example

End with one short question to test understanding.
"""

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": "phi3",
                "prompt": prompt,
                "stream": False
            },
            timeout=300
        )

        print("STATUS:", response.status_code)
        print("RAW RESPONSE:", response.text)

        result = response.json()

        if "response" in result:
            return result["response"]
        else:
            return f"No response field found. Full result: {result}"

    except Exception as e:
        return f"Error: {e}"