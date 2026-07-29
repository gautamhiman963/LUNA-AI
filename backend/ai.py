from openai import OpenAI

from backend.config import (
    OPENROUTER_API_KEY,
    OPENROUTER_BASE_URL,
    MODEL,
    MAX_TOKENS,
    TEMPERATURE,
    JSON_TEMPERATURE,
    CHAT_SYSTEM_PROMPT,
    JSON_SYSTEM_PROMPT,
)

client = OpenAI(
    api_key=OPENROUTER_API_KEY,
    base_url=OPENROUTER_BASE_URL,
)


def _generate(messages, temperature):
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            temperature=temperature,
            max_tokens=MAX_TOKENS,
        )

        return response.choices[0].message.content

    except Exception as e:

        print("OpenRouter Error:", e)

        return ""


def generate_reply(prompt):

    messages = [
        {
            "role": "system",
            "content": CHAT_SYSTEM_PROMPT,
        },
        {
            "role": "user",
            "content": prompt,
        },
    ]

    return _generate(
        messages,
        TEMPERATURE,
    )


def generate_json(prompt):

    messages = [
        {
            "role": "system",
            "content": JSON_SYSTEM_PROMPT,
        },
        {
            "role": "user",
            "content": prompt,
        },
    ]

    result = _generate(
        messages,
        JSON_TEMPERATURE,
    )

    return result