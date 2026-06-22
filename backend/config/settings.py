from dotenv import load_dotenv
import os

load_dotenv()

MODEL_NAME = os.getenv(
    "OLLAMA_MODEL",
    "qwen2.5:3b"
)