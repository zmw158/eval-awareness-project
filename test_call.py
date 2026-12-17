import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(base_url="https://openrouter.ai/api/v1",
                api_key=os.environ["OPENROUTER_API_KEY"])

for model in ["openai/gpt-6-luna", "google/gemma-4-31b-it:free"]:
    r = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": "Reply with only the number 42."}],
        max_tokens=2000,
    )
    print(model, "->", r.choices[0].message.content)