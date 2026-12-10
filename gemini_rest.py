import os
import requests
from dotenv import load_dotenv

# Step 1: Load environment variables
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key is missing!")

# Step 2: API endpoint
url = "https://generativelanguage.googleapis.com/v1beta/interactions"

# Step 3: Request headers
headers = {
    "x-goog-api-key": api_key,
    "Content-Type": "application/json"
}

def ask_gemini(question):
    data = {
        "model": "gemini-3.8-flash",
        "input": question
    }

    try:
        response = requests.post(
            url,
            headers=headers,
            json=data,
            timeout=60
        )
        response.raise_for_status()
        result = response.json()
        return result["steps"][-1]["content"][0]["text"]
    except requests.exceptions.RequestException as error:
        print("\nAPI request failed:", error)
    except (KeyError, IndexError, TypeError):
        print("\nUnexpected API response structure.")

    return None


def main():
    print("=" * 44)
    print("          PYTHON AI CHATBOT")
    print("=" * 44)

    name = input("\nEnter your name: ").strip() or "You"
    print(f"\nWelcome {name}!")
    print("Ask me anything. Type 'exit' to quit.")

    while True:
        question = input(f"\n{name}: ").strip()
        if question.lower() == "exit":
            print("\nThank you for using the chatbot!")
            break
        if not question:
            continue

        answer = ask_gemini(question)
        if answer:
            print("\nAI:")
            print(answer)


if __name__ == "__main__":
    main()