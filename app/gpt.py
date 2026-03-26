from openai import AsyncOpenAI
import config
import json
import db

client = AsyncOpenAI(api_key= config.get_config("groq_api_key"),
                     base_url="https://api.groq.com/openai/v1",)

async def answer(text, user_id):
    prompt = [
    {
        "role": "developer",
        "content": config.get_config("groq_prompt")
    },]

    history = db.get_history(user_id)
    history.append(
    {
        "role": "user",
        "content": text
    }

    )
    input = prompt+history
    response = await client.responses.create(
        model="openai/gpt-oss-120b",
        reasoning={"effort": "low"},
        input=input
    )

    history.append(
    {
        "role": "assistant",
        "content": response.output_text
    }
    )

    print(history)

    db.write_history(user_id, history)

    return response.output_text