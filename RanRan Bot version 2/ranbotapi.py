import openai
import os
from dotenv import load_dotenv

load_dotenv()

# ── Point the OpenAI library to Groq's servers instead
client = openai.OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

ranranbot = os.getenv("RANRANBOT")

history = [{"role": "system", "content": ranranbot}]

def get_llm_response(user_input):

    history.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",  # Groq's fast free model
        messages=history,
        max_tokens=100
    )

    bot_response = response.choices[0].message.content.strip()
    
    history.append({"role": "assistant", "content": bot_response})

    print(f"User: {user_input}")
    print(f"RanRan: {bot_response}")

    if len(history) > 100:
        history.clear()
        history.append({"role": "system", "content": ranranbot})

    return bot_response