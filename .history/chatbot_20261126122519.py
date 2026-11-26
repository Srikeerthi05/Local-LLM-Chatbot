
import requests

url = "http://localhost:11434/api/chat"

print("Welcome to the chatbot! Type 'exit' to quit.")
messages=[]
while True:
    question = input("You: ")

    if question.lower() == "exit":
        print("Bot: Bye! See you again soon!")
        break

    payload = {
        "model": "qwen2.5:1.5b",
        "messages": [
            {
                "role": "user",
                "content": question
            }
        ],
        "stream": False
    }

    response = requests.post(url, json=payload, timeout=180)
    data = response.json()

    answer = data["message"]["content"]

    print("Bot:", answer)
    print()
