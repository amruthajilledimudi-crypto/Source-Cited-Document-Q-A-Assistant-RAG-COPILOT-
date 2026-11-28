
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

model = os.getenv("OPENROUTER_MODEL")

response = client.chat.completions.create(
    model=model,
    messages=[
        {
            "role": "user",
            "content": "Say hello to our hackathon team in two sentences."
        }
    ],
    max_tokens=1000,
    extra_body={
        "reasoning": {
            "effort": "none"
        }
    }
)

print("\nAI RESPONSE:")
print(response.choices[0].message.content)

print("\nFINISH REASON:")
print(response.choices[0].finish_reason)