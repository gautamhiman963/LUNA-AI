import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)


def generate_reply(prompt):

    response = client.chat.completions.create(
        model="deepseek/deepseek-chat-v3-0324",
        messages=[
            {
                "role": "system",
                "content":
                "You are Luna AI, a warm, emotionally intelligent virtual companion and communication coach."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.8,
        max_tokens=500
    )

    return response.choices[0].message.content


# NEW FUNCTION
def generate_json(prompt):

    response = client.chat.completions.create(
        model="deepseek/deepseek-chat-v3-0324",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a JSON extraction assistant. "
                    "Always return a complete JSON object matching the requested schema. "
                    "Never return an empty object unless explicitly instructed."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0,
        max_tokens=500
    )

    result = response.choices[0].message.content

    print("\n========== FULL RESPONSE ==========")
    print(response)

    print("\n========== CONTENT ==========")
    print(result)

    return result