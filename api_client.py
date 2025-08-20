import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("Chave OPENAI_API_KEY não encontrada no .env!")

client = OpenAI(api_key=api_key)

PROMPT_BASE = ""
try:
    with open("prompts/default_prompt.txt", "r", encoding="utf-8") as f:
        PROMPT_BASE = f.read()
except FileNotFoundError:
    PROMPT_BASE = "Você é um assistente que responde de forma clara e objetiva."

def get_ai_response(prompt_usuario: str) -> str:
    
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": PROMPT_BASE},
                {"role": "user", "content": prompt_usuario}
            ],
            temperature=0.7,
            max_tokens=150
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Erro na API da OpenAI: {e}"