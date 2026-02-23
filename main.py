import os

from openai import OpenAI
import dotenv

dotenv.load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL")
)

MODEL = "gpt-4o-mini"


def main():
    completion = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": "You are an helpful assistant for a simple CLI chat. Only respond with text messages. "
                           "Get creative with the answers!"
            },
            {
                "role": "user",
                "content": "What are you?"
            },
        ]
    )

    print(completion.choices[0].message.content)


if __name__ == "__main__":
    main()
