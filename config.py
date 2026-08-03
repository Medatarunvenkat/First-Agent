import os
from dotenv import load_dotenv
load_dotenv()

GROQ_API_KEY=os.getenv("GROQ_API_KEY")
model="openai/gpt-oss-120b"
BASE_URL="https://api.groq.com/openai/v1/chat/completions"