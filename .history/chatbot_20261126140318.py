
import requests
import json
url = "http://localhost:11434/api/chat"

print("Welcome to the chatbot! Type 'exit' to quit.")
messages=[
    {
        "role": "system",
        "content":(
        "You are a helpful assistant."
        "Do not invent facts. If you are unsure, say so. "
        "If the user corrects a factual mistake, "
        "reconsider your answer instead of repeating it. "
        "Never claim someone has died without reliable evidence."
         )
    }
]
def retrieve_knowledge(question):
    with open("knowledge.txt", "r", encoding="utf-8") as file:
        knowledge = file.read()

    return knowledge
print(retrieve_knowledge("Who is Zayn Malik?"))
while True:
    question = input("You: ")
    knowledge = retrieve_knowledge(question)

    user_content = f"""
    Knowledge:
    {knowledge}

    Question: {question}
    """
    if question.lower() == "exit":
        print("Bot: Bye! See you again soon!")
        break

    messages.append({
    "role": "user",
    "content": user_content 
    })

    payload = {
        "model": "qwen2.5:1.5b",
        "messages": messages,
        "stream": True
    }       

    response = requests.post(url, json=payload,stream=True, timeout=180)
    

    answer = ""
    print("Bot: ", end="", flush=True)
    for line in response.iter_lines():
        if line:
            chunk=json.loads(line)
            text=chunk["message"]["content"]
            print(text,end="", flush=True)
            answer+=text

    print()

    messages.append({
        "role": "assistant",
        "content": answer
    })
    
