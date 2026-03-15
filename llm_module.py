import requests

API_URL = "http://127.0.0.1:5000/v1/completions"

def generate_text(prompt):

    payload = {
        "prompt": prompt,
        "max_tokens": 200,
        "temperature": 0.7
    }

    try:
        response = requests.post(API_URL, json=payload)

        if response.status_code == 200:
            data = response.json()
            return data["choices"][0]["text"]

    except:
        return "LLM Error"

    return "Generation Failed"