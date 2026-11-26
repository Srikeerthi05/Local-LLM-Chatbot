import requests
url="http://localhost:11434/api/chat"
payload={
    "model":"qwen2.5:1.5b",
    "messages":[
        {
            "role":"user",
            "content":[
                {
                    "type":"text",
                    "text":"Hello, how are you?"
                }
            ]
        }
    ]
}