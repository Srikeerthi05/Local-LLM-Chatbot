
import requests
import json
url = "http://localhost:11434/api/chat"

print("Welcome to the chatbot! Type 'exit' to quit.")
messages=[
    {
        "role": "system",
        "content":(
        "You are a helpful assistant. "
        "Do not invent facts. If you are unsure, say so. "
        "If the user corrects a factual mistake, "
        "reconsider your answer instead of repeating it. "
        "Never claim someone has died without reliable evidence."
        "Answer questions using the provided knowledge. "
        "If the knowledge does not contain the answer, say you don't know. "
        "Do not add unsupported facts. "
         )
    }
]
def retrieve_knowledge(question):
    with open("knowledge.txt", "r", encoding="utf-8") as file:
        knowledge = file.read()

    facts = knowledge.splitlines()
    stop_words = {
    "who", "what", "when", "where", "why", "how",
    "is", "was", "did", "does", "the", "a", "an",
    "he", "his", "him", "and", "to", "of",
    "zayn", "malik"
}

    question_words = [
        word.strip("?!.,'\"")
        for word in question.lower().split()
        if word.strip("?!.,'\"") not in stop_words
    ]
    if not question_words:
        return "\n".join(facts[:3])
    relevant_facts = []

    for fact in facts:
        fact_lower = fact.lower()

        for word in question_words:
            if word in fact_lower:
                relevant_facts.append(fact)
                break

    if not relevant_facts:
        return "No relevant information found in the knowledge file."

    return "\n".join(relevant_facts)
while True:
    question = input("You: ")

    if question.lower().strip() == "exit":
     print("Bot: Bye! See you again soon!")
     break

    knowledge = retrieve_knowledge(question)
    if knowledge == "No relevant information found in the knowledge file.":
        print("Bot: I don't have enough information in my knowledge file to answer that.")
        continue
    user_content = f"""
    Knowledge:
    {knowledge}

    Question: {question}
    """

    messages.append({
    "role": "user",
    "content": user_content 
    })

    payload = {
        "model": "qwen2.5:1.5b",
        "messages": messages,
        "stream": True
    }       
     
    try:
        response = requests.post(
            url,
            json=payload,
            stream=True,
            timeout=180
        )
        response.raise_for_status()

    except requests.exceptions.RequestException as e:
        print("Bot: Could not connect to Ollama. Make sure it is running.")
        print(f"Error: {e}")
        messages.pop()  # Remove the user message from conversation history
        continue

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
    
