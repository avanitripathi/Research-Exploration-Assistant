import os
from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()


client = OpenAI(
    api_key=os.getenv("BLUESMIND_API_KEY"),
    base_url=os.getenv("BLUESMIND_BASE_URL")
)


def ask_llm(prompt):
    """Send a prompt to Bluesmind and return the model response."""
    response = client.chat.completions.create(
        model=os.getenv("BLUESMIND_MODEL"),
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a research report assistant for UTD JURS students. "
                    "Follow the user's instructions exactly."
                )
            },
            {"role": "user", "content": prompt}
        ],
        max_tokens=100
    )

    answer = response.choices[0].message.content.strip()

    if "how about you" in answer.lower() or "doing well" in answer.lower():
        return (
            "LLM response failed: Bluesmind returned a default greeting. "
            "The API key works, but the selected model/API route is not processing prompts correctly."
        )

    return answer