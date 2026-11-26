import requests
url="http://localhost:11434/api/chat"
payload={
    "model":"qwen2.5:1.5b",
    "messages":[
        {
            "role":"user",
            "content":[
                {
                    "text":"Explain what an LLM is in 2 sentences."
                 
                }
            ],
            "stream":False
        }
        response = requests.post(url, json=payload)
        data=response.json()
        answer=data["message"]["content"]
    ]
}