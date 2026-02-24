import os

from openai import OpenAI
import dotenv

dotenv.load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL")
)

MODEL = "gpt-4o-mini"


def calculate_cost(input_tokens, output_tokens):
    if MODEL != "gpt-4o-mini":
        return ValueError(f"Pricing data is currently unavailable for model: {MODEL}")

    input_token_cost = 0.15
    output_token_cost = 0.60

    input_cost = (input_tokens / 1_000_000) * input_token_cost
    output_cost = (output_tokens / 1_000_000) * output_token_cost

    return input_cost + output_cost


def main():
    query = input("Enter a message: ")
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
                "content": query
            },
        ]
    )

    response = completion.choices[0].message.content
    usage = completion.usage

    print(f"You: {query}")
    print(f"Assistant: {response}")
    try:
        total_cost = calculate_cost(usage.prompt_tokens, usage.completion_tokens)
        print(f"Cost: ${total_cost:.6f}")
    except ValueError as e:
        print(f"Unable to calculate cost: {e}")


if __name__ == "__main__":
    main()
