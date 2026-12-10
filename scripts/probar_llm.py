import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("LLM_API_KEY"),
    base_url=os.getenv("LLM_BASE_URL"),
)
model = os.getenv("LLM_MODEL")

response = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": "Di hola en una frase"}],
)

print("Modelo:", model)
print("Respuesta:", response.choices[0].message.content)