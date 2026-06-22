from ollama import chat
from backend.config.logger import logger

from backend.config.settings import (
    MODEL_NAME
            )
def ask_llm(question: str):

    response = chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": question
            }
        ]
    )
    logger.info(
    f"Question: {question}"
             )
    return response["message"]["content"]
