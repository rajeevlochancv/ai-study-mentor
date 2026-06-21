from ollama import chat

def ask_llm(question: str):

    response = chat(
        model="qwen2.5:3b",
        messages=[
            {
                "role": "user",
                "content": question
            }
        ]
    )

    return response["message"]["content"]