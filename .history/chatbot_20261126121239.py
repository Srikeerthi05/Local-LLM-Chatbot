import requests
url="http://localhost:11434/api/chat"

question=input("You: ")
payload={
    "model":"qwen2.5:1.5b",
    "messages":[
        {
            "role":"user",
            "content":"Explain what an LLM is in 2 sentences."
        }
    ],
            "stream":False
}              
response = requests.post(url, json=payload)
data=response.json()
answer=data["message"]["content"]
print(answer)
    